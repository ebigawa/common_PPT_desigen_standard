# -*- coding: utf-8 -*-
"""Spatial perspective demo: a flat section-opener group that tilts into 3D via Morph.

Build stage (this script):
  - two slides with an identical flat "section sheet" board (all board shapes named plane_*);
  - captions outside the board (demo_*);
  - slide background: ink + dots-light texture (demo_bg).
Finish stage (finish_space_demo.ps1, desktop PowerPoint COM):
  - group every plane_* shape on each slide into one group named "!!plane";
  - give BOTH groups a 3D camera (flat on slide 1, tilted/perspective on slide 2);
  - set Morph on every slide (1.2s for this spatial moment);
  - save slide-space-demo.pptx.

The geometry: Morph interpolates the group's 3D rotation (scene3d camera) between
the two slides, so the same native group — text, rules, numbers, band — turns as
one plane. This is NOT a Cube/Flip page transition; every page stays Morph.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from b_common import *
from morph_transition import apply_morph_all

OUT = ASSETS / "tools" / "space-demo-base.pptx"
prs = new_prs()

BOARD_X, BOARD_Y, BOARD_W, BOARD_H = 0.92, 0.78, 11.50, 6.10
BAND_H = 1.25


def build_slide(caption_left, caption_right):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = INK
    # dots texture stays flat and outside the rotating group
    pic = s.shapes.add_picture(str(ASSETS / "textures" / "dots-dark.png"), 0, 0,
                               width=prs.slide_width, height=prs.slide_height)
    pic.name = "demo_bg"

    # captions outside the board (never grouped)
    add_text(s, 0.42, 0.30, 8.2, 0.22, caption_left, size=8.6, color=CREAM,
             font="mono", tracking=0.12, name="demo_caption_left")
    add_text(s, 8.7, 0.30, 4.2, 0.22, caption_right, size=7.0, color=MUTED_S,
             font="mono", align=PP_ALIGN.RIGHT, tracking=0.06, name="demo_caption_right")

    # ---------- board: every shape below starts with plane_ (grouped later) ----------
    add_shape(s, BOARD_X, BOARD_Y, BOARD_W, BOARD_H, fill=PAPER, line=INK, width=1.0,
              name="plane_board")
    add_shape(s, BOARD_X, BOARD_Y, BOARD_W, BAND_H, fill=INK, line=None,
              name="plane_band")
    add_shape(s, BOARD_X + 0.13, BOARD_Y + 0.20, 0.10, 0.62, fill=YELLOW, line=None,
              name="plane_band_mark")
    add_text(s, BOARD_X + 0.50, BOARD_Y + 0.12, 7.4, 0.18,
             "SECTION 01 / FIELD NOTES", size=8.2, color=YELLOW, font="mono",
             tracking=0.12, name="plane_kicker")
    add_text(s, BOARD_X + 0.48, BOARD_Y + 0.27, 9.2, 0.78,
             "配送时限溯源", size=40, color=CREAM, font="heavy", bold=True,
             spacing=0.95, tracking=-0.02, anchor=MSO_ANCHOR.MIDDLE, name="plane_title")
    add_text(s, BOARD_X + 9.75, BOARD_Y + 0.43, 1.35, 0.20, "01 / 07", size=7.4,
             color=CREAM, font="mono", align=PP_ALIGN.RIGHT, tracking=0.06,
             name="plane_band_no")

    # left vertical section label (horizontal box rotated 270°, centre stays on the rail)
    vl = add_text(s, 1.30 - 1.25, 4.32 - 0.22, 2.50, 0.44,
                  "定价 · 单量 · 责任", size=13.2, color=INK, font="heavy",
                  bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
                  name="plane_vlabel")
    vl.rotation = 270
    add_line(s, 1.74, 2.28, 1.74, 6.36, INK, 0.9, name="plane_vrule")

    rows = [
        ("01", "定价", "平台主导三组价格"),
        ("02", "单量", "计件收入与时间压力"),
        ("03", "责任", "规则由谁决定"),
    ]
    y = 2.32
    for num, head, lead in rows:
        add_text(s, 2.10, y + 0.02, 0.58, 0.38, num, size=22, color=STEEL, font="display",
                 bold=False, tracking=-0.01, name=f"plane_num_{num}")
        add_text(s, 2.82, y - 0.08, 4.6, 0.60, head, size=30, color=INK, font="heavy",
                 bold=True, spacing=0.95, tracking=-0.01, name=f"plane_head_{num}")
        add_text(s, 2.86, y + 0.52, 8.2, 0.28, lead, size=13.0, color=INK, font="zh",
                 spacing=1.2, name=f"plane_lead_{num}")
        add_line(s, 2.10, y + 0.94, 11.62, y + 0.94, RULE_L, 0.5, name=f"plane_rule_{num}")
        y += 1.12

    add_text(s, 2.10, 6.32, 8.4, 0.24,
             "一节只问一个问题：时限由谁定价", size=9.2, color=MUTED, font="zh",
             spacing=1.2, name="plane_foot")
    notes(s, "空间/透视演示的平铺页：整块纸面都装在 !!plane 组里（含顶栏、左侧竖题、三条内容与全部分隔线）。标题和正文都在组内，Morph 时作为同一个平面一起转；背景纸点与顶部 demo 标签不在组内。")
    return s


build_slide("MORPH SPACE STUDY / 01 — FLAT",
            "same native group · two slides · only 3D rotation changes")
build_slide("MORPH SPACE STUDY / 02 — 3D PERSPECTIVE",
            "X −21°  ·  Y 18°  ·  Z −6°  ·  FOV 45°  ·  Morph 1.2s")

# placeholders for editing; finish_space_demo.ps1 replaces with 1.2s
apply_morph_all(prs, duration_ms=1200)
prs.core_properties.title = "Field Notes — spatial perspective Morph study"
prs.core_properties.author = "YHMX × Endfield design study"
prs.core_properties.subject = "Flat section sheet -> tilted 3D plane; Morph + group 3D rotation"
prs.save(str(OUT))
print("Saved", OUT, "slides", len(prs.slides))
