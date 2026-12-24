# -*- coding: utf-8 -*-
"""Audit the *meaning* of a named Morph continuity chain.

`morph_transition.py --check` proves every slide has Morph.  It cannot tell
whether the same `!!name` was reused for unrelated little objects just to
make a checker happy.  This tool inspects the actual anchor geometry on every
slide and fails when the chain is cosmetic:

  * an anchor is missing on some slide;
  * !!field is not a full-page native shape;
  * !!disc collapses to a tiny seal/icon or comes back from it;
  * !!orbit is a straight connector line instead of an oval/orbit;
  * the same anchor changes native shape type across slides;
  * a giant hero text box larger than !!title is not part of the chain
    (reported as a warning for human review).

Default anchor set: !!field, !!title, !!disc, !!orbit.  Pass --anchors for a
different set (comma separated).  The checks keyed to disc/orbit/field/title
only apply when those words appear in the anchor names.

Usage:
    python morph_continuity.py --check deck.pptx
    python morph_continuity.py --check deck.pptx --anchors "!!field,!!title,!!disc,!!orbit"
    python morph_continuity.py --check deck.pptx --min-disc-fraction 0.06 --max-disc-ratio 3.0

Exit code: 0 only when there are no continuity errors.  Warnings are printed
but do not fail the command.  This is deliberately separate from
morph_transition.py: run BOTH checks before delivery.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

DEFAULT_ANCHORS = "!!field,!!title,!!disc,!!orbit"
MIN_DISC_FRACTION = 0.06
MAX_DISC_RATIO = 3.0


def _inches(v):
    return v / 914400.0


def _box(sh):
    return _inches(sh.width), _inches(sh.height)


def _area(sh):
    w, h = _box(sh)
    return w * h


def _fill_color(sh):
    try:
        if sh.fill.type == 1:  # MSO_FILL.SOLID
            return str(sh.fill.fore_color.rgb)
    except Exception:
        pass
    return ""


def _font_pt(sh):
    if not sh.has_text_frame:
        return 0.0
    sizes = []
    for p in sh.text_frame.paragraphs:
        for r in p.runs:
            if r.font.size is not None:
                sizes.append(r.font.size.pt)
    return max(sizes) if sizes else 0.0


def _text(sh):
    if not sh.has_text_frame:
        return ""
    return sh.text_frame.text.strip()


def _is_oval(sh):
    if sh.shape_type != MSO_SHAPE_TYPE.AUTO_SHAPE:
        return False
    try:
        return "OVAL" in str(sh.auto_shape_type)
    except Exception:
        return False


def _shape_kind(sh):
    """Stable native type label used to catch 'same name, different thing'."""
    st = str(sh.shape_type)
    if sh.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE:
        try:
            return f"AUTO_SHAPE/{sh.auto_shape_type}"
        except Exception:
            return "AUTO_SHAPE"
    return st


def _meaningful_chars(text):
    """Count visible alphabetic/CJK characters after dropping data punctuation."""
    return sum(1 for c in text if c.isalpha())


def audit(path: Path, anchors, min_disc_fraction, max_disc_ratio, title_hero_ratio):
    prs = Presentation(path)
    n = len(prs.slides)
    if n == 0:
        return False, ["empty deck"], [], [], anchors, 0
    slide_area = _inches(prs.slide_width) * _inches(prs.slide_height)
    slide_data = []
    errors = []
    warnings = []

    for idx, slide in enumerate(prs.slides, 1):
        found = {}
        others = []
        for sh in slide.shapes:
            if sh.name in anchors:
                found[sh.name] = sh
            elif sh.has_text_frame and not sh.name.startswith("chrome_"):
                others.append(sh)
        data = {"found": found, "others": others, "slide": slide, "idx": idx}
        slide_data.append(data)
        for name in anchors:
            if name not in found:
                errors.append(f"slide {idx:02d}: missing anchor {name}")

    # type + geometry rules keyed by anchor role words
    for name in anchors:
        shapes = [(d["idx"], d["found"][name]) for d in slide_data if name in d["found"]]
        if not shapes:
            continue
        lower = name.lower()
        if "field" in lower:
            for idx, sh in shapes:
                frac = _area(sh) / slide_area
                if frac < 0.90:
                    errors.append(
                        f"slide {idx:02d}: {name} covers {frac*100:.0f}% of the slide, not a full-page field"
                    )
        elif "disc" in lower:
            areas = []
            for idx, sh in shapes:
                frac = _area(sh) / slide_area
                areas.append((idx, frac))
                if not _is_oval(sh):
                    errors.append(f"slide {idx:02d}: {name} is not an oval disc ({_shape_kind(sh)})")
                if frac < min_disc_fraction:
                    errors.append(
                        f"slide {idx:02d}: {name} is only {frac*100:.1f}% of the slide "
                        f"(min {min_disc_fraction*100:.0f}%) — it is a badge/seal, not the main disc"
                    )
            if areas:
                lo = min(a for _, a in areas)
                hi = max(a for _, a in areas)
                if lo > 0 and hi / lo > max_disc_ratio:
                    i_lo = next(i for i, a in areas if a == lo)
                    i_hi = next(i for i, a in areas if a == hi)
                    errors.append(
                        f"{name} area changes {hi/lo:.0f}× across slides "
                        f"(slide {i_lo:02d} {lo*100:.1f}% → slide {i_hi:02d} {hi*100:.1f}%); "
                        f"max allowed {max_disc_ratio:g}×. It is not the same visual protagonist."
                    )
        elif "orbit" in lower:
            for idx, sh in shapes:
                w, h = _box(sh)
                if _is_oval(sh):
                    if w < 0.8 or h < 0.25:
                        errors.append(f"slide {idx:02d}: {name} is too flat for an orbit ({w:.2f}×{h:.2f} in)")
                elif sh.shape_type == MSO_SHAPE_TYPE.LINE:
                    errors.append(
                        f"slide {idx:02d}: {name} is a straight line/connector ({w:.2f}×{h:.2f} in), not an orbit oval"
                    )
                else:
                    errors.append(f"slide {idx:02d}: {name} is not a native oval orbit ({_shape_kind(sh)})")
        elif "title" in lower:
            sizes = []
            for idx, sh in shapes:
                if not _text(sh):
                    errors.append(f"slide {idx:02d}: {name} has no text")
                    continue
                sizes.append((idx, _font_pt(sh), sh))
            # other giant text boxes not in the chain
            for idx, size, sh in sizes:
                for other in slide_data[idx - 1]["others"]:
                    if other.name.startswith("!!"):
                        continue
                    text = _text(other)
                    if not text or _meaningful_chars(text) < 4:
                        continue
                    # Large all-caps Latin words are usually intentional ghost typography.
                    if text.replace(" ", "").replace("-", "").isalpha() and text.upper() == text and len(text) <= 20:
                        continue
                    other_size = _font_pt(other)
                    if size and other_size >= size * title_hero_ratio:
                        warnings.append(
                            f"slide {idx:02d}: large unanchored text {other_size:.0f}pt "
                            f"({other_size/size:.2f}× {name} {size:.0f}pt): '{text[:42]}' — "
                            f"is this really the hero title? Name it or make {name} the hero."
                        )
        else:
            # generic anchor: keep the native shape family stable
            kinds = {(idx, _shape_kind(sh)) for idx, sh in shapes}
            if len({k for _, k in kinds}) > 1:
                errors.append(f"{name}: shape type changes across slides: {sorted({k for _, k in kinds})}")

    return (len(errors) == 0), errors, warnings, slide_data, anchors, n


def report(path, ok, errors, warnings, slide_data, anchors, n, min_disc_fraction, max_disc_ratio):
    print(f"\n=== {path.name} ({n} slides) ===")
    print("anchors: " + ", ".join(anchors))
    for d in slide_data:
        parts = []
        for name in anchors:
            sh = d["found"].get(name)
            if sh is None:
                parts.append(f"{name}: MISSING")
                continue
            w, h = _box(sh)
            extra = ""
            if "title" in name:
                extra = f" {_font_pt(sh):.0f}pt"
            elif "disc" in name:
                extra = f" {_area(sh)/ (13.333*7.5) * 100:.1f}%"
            parts.append(f"{name}: {w:.2f}×{h:.2f}{extra}")
        print(f"  slide {d['idx']:02d}: " + " | ".join(parts))
    if warnings:
        print("WARNINGS:")
        for w in warnings:
            print("  - " + w)
    if errors:
        print("ERRORS:")
        for e in errors:
            print("  - " + e)
        print("RESULT: FAIL — the anchors are cosmetic; make them the same visual role on every slide.")
    else:
        print("RESULT: PASS — every named anchor stays a real, consistent protagonist.")
    print(f"(thresholds: disc ≥ {min_disc_fraction*100:.0f}% of slide area, disc area ratio ≤ {max_disc_ratio:g}×; "
          f"run morph_transition.py --check too.)")


def main(argv=None):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    ap = argparse.ArgumentParser(description="Audit named-object Morph continuity (meaning, not just existence).")
    ap.add_argument("pptx", nargs="+", help="one or more .pptx files")
    ap.add_argument("--check", action="store_true", help="audit only (default when not --apply; this tool has no apply mode)")
    ap.add_argument("--anchors", default=DEFAULT_ANCHORS,
                    help="comma-separated anchor names (default: !!field,!!title,!!disc,!!orbit)")
    ap.add_argument("--min-disc-fraction", type=float, default=MIN_DISC_FRACTION,
                    help="minimum bbox area of !!disc as a fraction of the slide (default 0.06)")
    ap.add_argument("--max-disc-ratio", type=float, default=MAX_DISC_RATIO,
                    help="maximum max/min area ratio for !!disc across slides (default 3.0)")
    ap.add_argument("--title-hero-ratio", type=float, default=1.2,
                    help="warn about other text at least this many times the !!title size (default 1.2)")
    args = ap.parse_args(argv)
    anchors = [a.strip() for a in args.anchors.split(",") if a.strip()]
    if not anchors:
        ap.error("--anchors must name at least one anchor")
    any_fail = False
    for f in args.pptx:
        p = Path(f)
        if not p.exists():
            print(f"NOT FOUND: {p}")
            any_fail = True
            continue
        res = audit(p, anchors, args.min_disc_fraction, args.max_disc_ratio, args.title_hero_ratio)
        ok, errors, warnings, slide_data, anchors_used, n = res
        report(p, ok, errors, warnings, slide_data, anchors_used, n,
               args.min_disc_fraction, args.max_disc_ratio)
        any_fail = any_fail or not ok
    return 1 if any_fail else 0


if __name__ == "__main__":
    sys.exit(main())
