# -*- coding: utf-8 -*-
"""Enforce and audit PowerPoint Morph ("平滑") transitions on every slide.

The skill's delivery rule is that *every* slide carries Morph by object.  This
module writes the same Microsoft extension XML that was verified in
``slide-animation-demo.pptx`` with desktop PowerPoint 16 (build 20625):

    mc:AlternateContent
      mc:Choice Requires="p159"
        p:transition spd="med" p14:dur="700"
          p159:morph option="byObject"
      mc:Fallback
        p:transition spd="med" <p:fade/>

The MC fallback fade only serves old readers; the active Choice is Morph.
Nothing in the base python-pptx API creates transitions, so scripts can call
``apply_morph_all(prs)`` before saving.  For already-built files use the CLI:

    python morph_transition.py --apply deck.pptx [more.pptx ...]
    python morph_transition.py --check deck.pptx [more.pptx ...]
    python morph_transition.py --apply --duration 800 deck.pptx

--apply is idempotent: an existing direct transition or a previous Morph/
fallback AlternateContent block on each slide is replaced.  --check exits
non-zero unless every slide has a genuine p159:morph in the active branch.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
import tempfile
import zipfile
from pathlib import Path

from lxml import etree

P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
P14_NS = "http://schemas.microsoft.com/office/powerpoint/2010/main"
P159_NS = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"
MC_NS = "http://schemas.openxmlformats.org/markup-compatibility/2006"

P = "{%s}" % P_NS
P14 = "{%s}" % P14_NS
P159 = "{%s}" % P159_NS
MC = "{%s}" % MC_NS

DEFAULT_DURATION_MS = 700
VALID_OPTIONS = ("byObject", "byWord", "byChar")
_SLIDE_PART = re.compile(r"^ppt/slides/slide(\d+)\.xml$")


def _validate(duration_ms, option):
    if not isinstance(duration_ms, int) or isinstance(duration_ms, bool) or duration_ms <= 0:
        raise ValueError("duration_ms must be a positive integer (milliseconds)")
    if option not in VALID_OPTIONS:
        raise ValueError("option must be one of: %s" % ", ".join(VALID_OPTIONS))


def morph_alternate_content(duration_ms=DEFAULT_DURATION_MS, option="byObject"):
    """Return the verified *mc:AlternateContent* element for one slide."""
    _validate(duration_ms, option)
    # Declare the namespaces on mc:AlternateContent so that the fragment stays
    # valid both when parsed by python-pptx and by PowerPoint's extension reader.
    nsdecl = (
        'xmlns:mc="%s" xmlns:p="%s" xmlns:p14="%s" xmlns:p159="%s"'
        % (MC_NS, P_NS, P14_NS, P159_NS)
    )
    xml = (
        "<mc:AlternateContent %s>"
        '<mc:Choice Requires="p159">'
        '<p:transition spd="med" p14:dur="%d">'
        '<p159:morph option="%s"/>'
        "</p:transition>"
        "</mc:Choice>"
        '<mc:Fallback><p:transition spd="med"><p:fade/></p:transition></mc:Fallback>'
        "</mc:AlternateContent>" % (nsdecl, duration_ms, option)
    )
    return etree.fromstring(xml)


def _has_transition(ac):
    return ac.find(".//" + P + "transition") is not None


def set_morph_element(sld, duration_ms=DEFAULT_DURATION_MS, option="byObject"):
    """Set Morph on a ``p:sld`` element (in place). Returns the inserted node."""
    _validate(duration_ms, option)
    # Remove an existing transition or a previous Morph/fallback wrapper; keep
    # unrelated AlternateContent blocks (other extension content) untouched.
    for child in list(sld):
        if child.tag == P + "transition":
            sld.remove(child)
        elif child.tag == MC + "AlternateContent" and _has_transition(child):
            sld.remove(child)
    node = morph_alternate_content(duration_ms, option)
    # CT_Slide order: cSld, clrMapOvr, transition, timing, extLst.  Put the
    # MC wrapper immediately after clrMapOvr (or after cSld if no override).
    anchor = sld.find(P + "clrMapOvr")
    if anchor is None:
        anchor = sld.find(P + "cSld")
    if anchor is None:
        raise ValueError("Slide XML has neither p:cSld nor p:clrMapOvr")
    anchor.addnext(node)
    return node


def transition_info(sld):
    """Read slide transition metadata from a slide element without mutating it."""
    # Active PowerPoint-compatible branch first.
    for child in sld:
        if child.tag == MC + "AlternateContent":
            for choice in child.findall(MC + "Choice"):
                requires = (choice.get("Requires") or "").split()
                trans = choice.find(P + "transition")
                if trans is None:
                    continue
                morph = trans.find(P159 + "morph")
                if morph is not None and ("p159" in requires or not requires):
                    dur = trans.get(P14 + "dur")
                    try:
                        dur_ms = int(dur) if dur is not None else None
                    except ValueError:
                        dur_ms = None
                    return {
                        "is_morph": True,
                        "duration_ms": dur_ms,
                        "option": morph.get("option"),
                        "via": "mc:Choice/p159",
                    }
    # Also accept a direct p159:morph on a plain p:transition if PowerPoint has
    # written it that way in another version.  A direct fade/wipe is not Morph.
    for trans in sld.findall(P + "transition"):
        morph = trans.find(P159 + "morph")
        if morph is not None:
            dur = trans.get(P14 + "dur")
            try:
                dur_ms = int(dur) if dur is not None else None
            except ValueError:
                dur_ms = None
            return {
                "is_morph": True,
                "duration_ms": dur_ms,
                "option": morph.get("option"),
                "via": "p:transition/p159:morph",
            }
    # Report what else is there so --check output is actionable.
    effects = []
    for child in sld:
        if child.tag == MC + "AlternateContent":
            for choice in child.findall(MC + "Choice"):
                effects.extend(etree.QName(c).localname for c in choice if c.tag != P + "transition")
        if child.tag == P + "transition":
            effects.extend(etree.QName(c).localname for c in child)
    for child in sld.findall(MC + "AlternateContent"):
        # A Morph wrapper always also has a fade fallback; mention it only when
        # the active branch did not contain Morph.
        pass
    return {"is_morph": False, "duration_ms": None, "option": None,
            "via": None, "found": effects or ["none"]}


def set_morph(slide, duration_ms=DEFAULT_DURATION_MS, option="byObject"):
    """Set Morph on a python-pptx Slide object."""
    return set_morph_element(slide._element, duration_ms=duration_ms, option=option)


def apply_morph_all(prs, duration_ms=DEFAULT_DURATION_MS, option="byObject"):
    """Set Morph on every slide of a python-pptx Presentation (in place)."""
    _validate(duration_ms, option)
    for slide in prs.slides:
        set_morph(slide, duration_ms=duration_ms, option=option)
    return len(prs.slides)


def _slide_parts(names):
    found = []
    for name in names:
        m = _SLIDE_PART.match(name)
        if m:
            found.append((int(m.group(1)), name))
    return [name for _, name in sorted(found)]


def check_package(path):
    """Return a list of per-slide result dicts from a .pptx ZIP package."""
    results = []
    with zipfile.ZipFile(str(path), "r") as z:
        for part in _slide_parts(z.namelist()):
            root = etree.fromstring(z.read(part))
            info = transition_info(root)
            info["part"] = part
            info["slide"] = int(_SLIDE_PART.match(part).group(1))
            results.append(info)
    return results


def apply_to_package(path, duration_ms=DEFAULT_DURATION_MS, option="byObject"):
    """Patch slide XML in place inside a .pptx, preserving every other part."""
    _validate(duration_ms, option)
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(path)
    with zipfile.ZipFile(str(path), "r") as zin:
        names = zin.namelist()
        slide_parts = set(_slide_parts(names))
        if not slide_parts:
            raise ValueError("No ppt/slides/slideN.xml parts found in %s" % path)
        payloads = []
        for info in zin.infolist():
            data = zin.read(info.filename)
            if info.filename in slide_parts:
                root = etree.fromstring(data)
                set_morph_element(root, duration_ms=duration_ms, option=option)
                data = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
            payloads.append((info, data))
    # Atomic replace, preserving the archive's compression and timestamps.
    fd, tmp_name = tempfile.mkstemp(prefix=".morph_", suffix=".pptx", dir=str(path.parent))
    os.close(fd)
    try:
        with zipfile.ZipFile(tmp_name, "w") as zout:
            for info, data in payloads:
                zout.writestr(info, data)
        os.replace(tmp_name, str(path))
    finally:
        if os.path.exists(tmp_name):
            os.remove(tmp_name)
    return len(slide_parts)


def _print_report(path, results):
    ok_count = sum(1 for r in results if r["is_morph"])
    total = len(results)
    verdict = "PASS" if ok_count == total and total > 0 else "FAIL"
    print("%s  %s  (%d/%d slides Morph)" % (verdict, path, ok_count, total))
    for r in results:
        if r["is_morph"]:
            detail = "%s, %s ms" % (r.get("option") or "option?", r.get("duration_ms") if r.get("duration_ms") is not None else "?")
            print("  slide %02d: OK  morph  [%s]" % (r["slide"], detail))
        else:
            print("  slide %02d: NOT MORPH  found=%s" % (r["slide"], r.get("found")))


def main(argv=None):
    ap = argparse.ArgumentParser(description="Apply/check PowerPoint Morph on EVERY slide of a .pptx")
    ap.add_argument("pptx", nargs="+", help="one or more .pptx files")
    mode = ap.add_mutually_exclusive_group(required=True)
    mode.add_argument("--apply", action="store_true", help="write Morph into every slide (idempotent)")
    mode.add_argument("--check", action="store_true", help="audit only; non-zero exit if any slide is not Morph")
    ap.add_argument("--duration", type=int, default=DEFAULT_DURATION_MS, help="Morph duration in ms (default: 700)")
    ap.add_argument("--option", choices=VALID_OPTIONS, default="byObject", help="Morph matching mode (default: byObject)")
    args = ap.parse_args(argv)

    all_ok = True
    for raw in args.pptx:
        path = Path(raw)
        if args.apply:
            try:
                n = apply_to_package(path, args.duration, args.option)
                print("APPLIED  %s  (%d slides)" % (path, n))
            except Exception as exc:
                print("ERROR  %s  %s" % (path, exc), file=sys.stderr)
                all_ok = False
                continue
        try:
            results = check_package(path)
        except Exception as exc:
            print("ERROR  %s  %s" % (path, exc), file=sys.stderr)
            all_ok = False
            continue
        _print_report(path, results)
        if not results or any(not r["is_morph"] for r in results):
            all_ok = False
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
