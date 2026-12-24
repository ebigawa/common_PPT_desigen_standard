# -*- coding: utf-8 -*-
"""Cross-axis spatial opener: x/y quadrant layout + bullets that drop down from x.

Two slides:
  01 — flat cross at lower-left; Q1 section title tangent to x; Q3 main title
       parallel to y; no bullets.
  02 — the cross splays (x rotated, y rotated); titles move/rotate; three
       bullets appear under x, each with a staggered Wipe from top
       (the bullets hang/drop from x). The page transition is Morph on
       both slides.

`finish_space_demo.ps1` adds the 3 staggered Wipe-from-top animations and saves
assets/slide-space-demo.pptx.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from b_common import *
from morph_transition import apply_morph_all

OUT = ASSETS / "tools" / "space-demo-base.pptx"
prs = new_prs()

# axes geometry (inches) — intersection sits in the lower-left
P1 = (3.00, 4.65)   # state 01 cross
P2 = (2.80, 2.45)   # state 02 cross
ANG_X = -5.0        # x tilts up to the right
ANG_Y = -12.0       # y leans (top left, bottom right)

# title geometry
SEC = "配送定价"
MAIN = "配送时限溯源"
BULLETS = [
    "01  平台主导三组价格",
    "02  计件收入与时间压力",
    "03  规则由谁决定",
]


def axis(s, name, cx, cy, horizontal, length, thickness, rotation):
    # a long thin native rectangle; its centre is the cross intersection
    w, h = (length, thickness) if horizontal else (thickness, length)
    add_shape(s, cx - w / 2, cy - h / 2, w, h,
              fill=INK, line=None, rotation=rotation, name=name)


def center_text(s, name, text, cx, cy, w, h, size, rotation=0, color=INK,
                font="heavy", bold=True, align=PP_ALIGN.LEFT, spacing=0.95):
    tb = add_text(s, cx - w / 2, cy - h / 2, w, h, text, size=size, color=color,
                  font=font, bold=bold, spacing=spacing, align=align,
                  anchor=MSO_ANCHOR.MIDDLE, name=name)
    if rotation:
        tb.rotation = rotation
    return tb


def build(state):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = PAPER

    p = P1 if state == 1 else P2
    ang_x = 0.0 if state == 1 else ANG_X
    ang_y = 0.0 if state == 1 else ANG_Y

    # quiet frame labels (stay flat, not part of the axis system)
    add_text(s, 0.62, 0.40, 5.0, 0.20,
             "SECTION 01 / FIELD NOTES", size=8.6, color=STEEL, font="mono",
             tracking=0.12, name="label_left")
    add_text(s, 11.0, 0.40, 1.72, 0.20, "01 / 07", size=8.6, color=MUTED,
             font="mono", tracking=0.08, align=PP_ALIGN.RIGHT, name="label_right")

    # cross: two long native rectangles, centred on the intersection
    axis(s, "!!x", p[0], p[1], True, 24.0, 0.035, ang_x)
    axis(s, "!!y", p[0], p[1], False, 20.0, 0.035, ang_y)
    add_oval(s, p[0] - 0.115, p[1] - 0.115, 0.23, 0.23, fill=YELLOW, line=None,
             name="!!origin")

    # Q1: big section title, its lower edge tangent to x
    if state == 1:
        center_text(s, "!!section", SEC, 5.73, 3.93, 5.1, 1.46, 88,
                    rotation=0, align=PP_ALIGN.LEFT)
    else:
        center_text(s, "!!section", SEC, 5.25, 1.55, 5.1, 1.46, 88,
                    rotation=ang_x, align=PP_ALIGN.LEFT)

    # Q3: main title, vertical, extending parallel to y
    if state == 1:
        center_text(s, "!!main", MAIN, 2.10, 6.02, 2.70, 0.60, 28,
                    rotation=270, align=PP_ALIGN.CENTER)
    else:
        center_text(s, "!!main", MAIN, 1.34, 5.03, 3.05, 0.68, 34,
                    rotation=270 + ang_y, align=PP_ALIGN.CENTER)

    # Q4 / below x: the three bullets appear only in state 02; finish script
    # adds one Wipe-from-top per bullet (After Previous, 0.42s each).
    if state == 2:
        for i, (txt, x, y) in enumerate(zip(BULLETS,
                                             [3.12, 3.24, 3.44],
                                             [2.86, 3.74, 4.62]), 1):
            tb = add_text(s, x, y, 8.3, 0.58, txt, size=30, color=INK,
                          font="heavy", bold=True, spacing=1.0,
                          name=f"bullet_{i}")
            tb.rotation = ANG_X
        notes(s, "状态 02：x 线经过交叉点倾 5°，y 线倾 12°；节标题仍与 x 底部相切，主标题沿 y。三条要点只在本页存在，由 finish 脚本分别加上 Wipe from top（After Previous，每条 0.42s，01→02→03 依次擦出，像从 x 下拉）；初始隐藏，页面转场仍是 Morph。")
    else:
        notes(s, "状态 01：x 为水平结构线、y 为竖直结构线，交点在左下（3.00, 4.65 in）。小节标题在 Q1，下缘与 x 相切；主标题在 Q3，竖向延展、平行 y。要点在这一页不存在（初始隐藏）。下一页用 Morph 让轴线/标题变位，再由 Wipe 把要点从 x 下拉出来。")

    return s


build(1)
build(2)
apply_morph_all(prs, duration_ms=1000)

prs.core_properties.title = "Field Notes — cross-axis spatial opener"
prs.core_properties.author = "YHMX × Endfield design study"
prs.core_properties.subject = "Cross-axis quadrant layout, Morph splay, bullets drop from x"
prs.save(str(OUT))
print("Saved", OUT, "slides", len(prs.slides))
