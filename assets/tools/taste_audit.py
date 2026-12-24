# -*- coding: utf-8 -*-
"""A small taste / discipline audit for delivered decks.

`morph_transition.py` checks transitions; `morph_continuity.py` checks whether
named anchors are real continuity protagonists; this tool checks three
common "looks like a generic animated slide deck" failures:

  1. **Co-signal conflict** — soft signal yellow #E9DD3E and bright steel
     #79AAC3 are used on the same slide. Choose the paper+soft-yellow mode OR
     the paper+bright-steel-signal mode; do not run both as accents.
  2. **Object-animation cascade** — too many per-shape fade/wipe entrances.
     Morph is the main motion; object-level animation is the exception, not a
     reveal for every column/paragraph.
  3. **Prose wall** — a single visible paragraph longer than the given limit
     (default 60 non-space chars). Long explanation belongs in speaker notes,
     not on the slide.

It also prints, for human review: per-slide visible characters, field colours,
yellow coverage (from native fills, a lower bound), large steel area, and the
first unanchored big text.  These are warnings/information, not automatic
taste.

Usage:
  python taste_audit.py --check deck.pptx
  python taste_audit.py --check deck.pptx --max-paragraph 60 --max-object-animations 4
  python taste_audit.py --check deck.pptx --max-slide-chars 300

Exit code: 0 unless there is an ERROR. Reference/appendix slides are exempt
from the prose/chars checks (title match); pass --ref-regex to change it.
"""
from __future__ import annotations

import argparse
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

SOFT_YELLOW = "E9DD3E"
BRIGHT_STEEL = "79AAC3"
STEEL = {"50798F", "6694AE", "2E4C5E"}
YELLOW = {"E9DD3E", "FFEF00", "EDE026", "E4DA44", "FFEB00", "FFEC00"}
REF_RE = r"参考文献|references|bibliography|附录|appendix|致谢|acknowledg"


def _iter(shapes):
    for sh in shapes:
        yield sh
        if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
            yield from _iter(sh.shapes)


def _text(sh):
    return sh.text_frame.text if sh.has_text_frame else ""


def _colors(sh):
    out = []
    try:
        if sh.fill.type == 1:  # solid
            out.append(str(sh.fill.fore_color.rgb).upper())
    except Exception:
        pass
    if sh.has_text_frame:
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                try:
                    out.append(str(r.font.color.rgb).upper())
                except Exception:
                    pass
    return out


def _area(sh):
    return (sh.width / 914400.0) * (sh.height / 914400.0)


def audit(path: Path, max_paragraph, max_slide_chars, max_total_anim, max_slide_anim, ref_re):
    prs = Presentation(path)
    refs = re.compile(ref_re, re.I)
    errors, warnings, rows = [], [], []
    total_anim = 0
    z = zipfile.ZipFile(path)

    for idx, slide in enumerate(prs.slides, 1):
        slide_text = []
        chars = 0
        paras = []
        soft_yellow = False
        bright_steel = False
        yellow_area = 0.0
        steel_area = 0.0
        fill_colors = Counter()
        title_text = ""
        field_color = ""
        for sh in slide.shapes:
            if sh.name == "!!title":
                title_text = _text(sh).strip()
            if sh.name == "!!field":
                try:
                    if sh.fill.type == 1:
                        field_color = str(sh.fill.fore_color.rgb).upper()
                except Exception:
                    pass
        if not field_color:
            try:
                if slide.background.fill.type == 1:
                    field_color = str(slide.background.fill.fore_color.rgb).upper()
            except Exception:
                pass
        for sh in _iter(slide.shapes):
            if sh.name.startswith("chrome_"):
                continue
            txt = _text(sh)
            if txt:
                for p in sh.text_frame.paragraphs:
                    t = " ".join(p.text.split())
                    if t:
                        paras.append(t)
                        chars += len(t.replace(" ", ""))
                        slide_text.append(t)
            cols = _colors(sh)
            if SOFT_YELLOW in cols:
                soft_yellow = True
            if BRIGHT_STEEL in cols:
                bright_steel = True
            try:
                if sh.fill.type == 1:
                    c = str(sh.fill.fore_color.rgb).upper()
                    fill_colors[c] += 1
                    if c in YELLOW:
                        yellow_area += _area(sh)
                    if c in STEEL:
                        steel_area += _area(sh)
            except Exception:
                pass
        # slide 1 sometimes has no !!title match; use the largest-font text
        if not title_text:
            best = ("", 0.0)
            for sh in _iter(slide.shapes):
                if not sh.has_text_frame:
                    continue
                for p in sh.text_frame.paragraphs:
                    for r in p.runs:
                        if r.font.size and r.font.size.pt > best[1]:
                            best = (p.text.strip(), r.font.size.pt)
            title_text = best[0]
        is_ref = bool(refs.search(title_text))
        longest = max(paras, key=len) if paras else ""
        n_long = sum(1 for p in paras if len(p.replace(" ", "")) > max_paragraph)
        slide_chars = chars
        try:
            sxml = z.read(f"ppt/slides/slide{idx}.xml").decode("utf-8", "replace")
            anim = len(re.findall(r"<p:animEffect\b", sxml))
        except KeyError:
            anim = 0
        total_anim += anim
        rows.append({
            "idx": idx, "chars": slide_chars, "longest": len(longest.replace(" ", "")),
            "n_long": n_long, "anim": anim, "is_ref": is_ref,
            "soft": soft_yellow, "bright": bright_steel,
            "yellow_frac": yellow_area / (13.333 * 7.5) * 100,
            "steel_frac": steel_area / (13.333 * 7.5) * 100,
            "field": "yellow" if field_color in YELLOW else ("steel" if field_color in STEEL else ("paper" if field_color == "F5F5F3" else ("ink" if field_color == "171819" else (field_color.lower() or "?")))),
        })
        if soft_yellow and bright_steel:
            errors.append(
                f"slide {idx:02d}: soft yellow #E9DD3E and bright steel #79AAC3 both used as accent/signal — "
                f"pick one mode (paper+soft-yellow or paper+bright-steel); use #50798F/#6694AE if steel is structural."
            )
        if anim > max_slide_anim:
            errors.append(
                f"slide {idx:02d}: {anim} object-level fade/wipe animations (> {max_slide_anim}); "
                f"Morph is the main motion; remove the entrance cascade."
            )
        if not is_ref and longest and n_long:
            errors.append(
                f"slide {idx:02d}: {n_long} visible paragraph(s) longer than {max_paragraph} chars; "
                f"longest = {len(longest.replace(' ', ''))} chars: '{longest[:52]}…'. Move explanation to speaker notes."
            )
        if not is_ref and chars > max_slide_chars:
            warnings.append(
                f"slide {idx:02d}: {chars} visible chars on this slide (soft cap {max_slide_chars}); "
                f"check if one claim is doing too much work."
            )
        if idx > 1 and rows[-2]["is_ref"] is False and slide_chars == 0:
            warnings.append(f"slide {idx:02d}: no visible text (is this intentional?)")

    if total_anim > max_total_anim:
        errors.append(
            f"deck has {total_anim} object-level fade/wipe animations (global ceiling {max_total_anim}); "
            f"this reads as a click-through deck, not a Morph continuity deck. Remove them unless one reveal is truly essential."
        )
    # report no strong native steel area; don't fail — paper-only may be a deliberate choice.
    max_steel = max((r["steel_frac"] for r in rows), default=0)
    if max_steel < 3 and not any("steel" in (s.name.lower()) for s in prs.slides[0].shapes):
        warnings.append(
            "no large native steel fill detected (max %.1f%% of a slide). If this deck is meant to have the Field Terminal "
            "steel presence, add one designed steel field/panel (never flat, never just #79AAC3 text)." % max_steel
        )
    return errors, warnings, rows, total_anim


def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="Taste / discipline audit for a delivered PPTX (not a substitute for looking).")
    ap.add_argument("pptx", nargs="+")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--max-paragraph", type=int, default=60)
    ap.add_argument("--max-slide-chars", type=int, default=300)
    ap.add_argument("--max-object-animations", type=int, default=3)
    ap.add_argument("--max-slide-animations", type=int, default=1)
    ap.add_argument("--ref-regex", default=REF_RE)
    args = ap.parse_args(argv)
    any_fail = False
    for f in args.pptx:
        p = Path(f)
        if not p.exists():
            print(f"NOT FOUND: {p}")
            any_fail = True
            continue
        errors, warnings, rows, total_anim = audit(p, args.max_paragraph, args.max_slide_chars,
                                                   args.max_object_animations, args.max_slide_animations, args.ref_regex)
        print(f"\n=== {p.name} ===")
        for r in rows:
            print(f"  slide {r['idx']:02d}: field={r['field']:<5} chars={r['chars']:>3} longest={r['longest']:>2} "
                  f"long>limit={r['n_long']} anim={r['anim']} yellow~{r['yellow_frac']:.0f}% steel~{r['steel_frac']:.0f}%"
                  + (" [reference]" if r["is_ref"] else "")
                  + (" [yellow+brightSteel!]" if (r["soft"] and r["bright"]) else ""))
        print(f"  total object animations: {total_anim}")
        for w in warnings:
            print("  WARN: " + w)
        for e in errors:
            print("  ERROR: " + e)
        if errors:
            any_fail = True
            print("  RESULT: FAIL")
        else:
            print("  RESULT: PASS (taste checks only — look at the rendered pages too)")
    return 1 if any_fail else 0


if __name__ == "__main__":
    sys.exit(main())
