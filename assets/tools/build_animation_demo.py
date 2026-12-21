# -*- coding: utf-8 -*-
"""Build a small two-state Morph demo deck (plus a how-to slide).

Every slide (cover state A, state B and the how-to page) gets a Morph
transition via morph_transition.py, written as PowerPoint's extension XML
(p159:morph) with a p14 duration and an mc:Fallback fade for older readers.
"""
from pathlib import Path
import math
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE as DASH
from pptx.oxml.ns import qn
from lxml import etree
from morph_transition import apply_morph_all

ASSETS = Path(__file__).resolve().parents[1]
OUT = ASSETS / "slide-animation-demo.pptx"
TEX = ASSETS / "textures"

def rgb(h):
    h = h.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))

PAPER = rgb("F5F5F3"); INK = rgb("171819"); WHITE = rgb("FFFFFF")
YELLOW = rgb("E9DD3E"); MUTED = rgb("777A7D")
CREAM = rgb("F3F2E9"); CREAM_INK = rgb("14181A")
NIGHT = rgb("181A1D"); NIGHT_INK = rgb("F3F1E9")
RED = rgb("FF5337"); BLUE = rgb("50798F"); BLUE_INK = rgb("EEF1E9"); LIME = rgb("EFFF40")
BAND1 = rgb("E9DD3E"); BAND2 = rgb("7DDEEE"); BAND3 = rgb("FF6947")
RULE = rgb("C8C8C4"); RULE_STRONG = rgb("A9AAA6")
MUTED_D = rgb("BEC8CE"); RULE_D = rgb("454A4E")
FONTS = {"display": ("Arial Black", "Microsoft YaHei"), "heavy": ("Arial Black", "Microsoft YaHei"),
         "zh": ("Arial", "Microsoft YaHei"), "mono": ("Consolas", "Microsoft YaHei")}

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
L, R = 0.62, 12.71

def set_ea(run, ea):
    rPr = run._r.get_or_add_rPr()
    ea_el = rPr.find(qn("a:ea"))
    if ea_el is None:
        ea_el = etree.SubElement(rPr, qn("a:ea"))
        latin = rPr.find(qn("a:latin"))
        if latin is not None:
            latin.addnext(ea_el)
    ea_el.set("typeface", ea)

def add_text(parent, x, y, w, h, text, size=18, color=INK, font="zh", bold=False,
             align=PP_ALIGN.LEFT, spacing=1.0, tracking=0.0, anchor=MSO_ANCHOR.TOP, name=None):
    tb = parent.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    for i, line in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = spacing
        p.space_before = Pt(0)
        p.space_after = Pt(0)
        r = p.add_run()
        r.text = line
        latin, ea = FONTS[font]
        r.font.name = latin
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = color
        set_ea(r, ea)
        if tracking:
            r._r.get_or_add_rPr().set("spc", str(int(round(tracking * size * 100))))
    return tb

def add_line(parent, x1, y1, x2, y2, color=INK, width=0.75, dash=None):
    s = parent.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    s.line.color.rgb = color
    s.line.width = Pt(width)
    if dash is not None:
        s.line.dash_style = dash
    s.shadow.inherit = False
    return s

def add_shape(parent, x, y, w, h, shape=MSO_SHAPE.RECTANGLE, fill=None, line=None, width=0.75,
              dash=None, rotation=0, name=None):
    s = parent.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        s.name = name
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(width)
        if dash is not None:
            s.line.dash_style = dash
    if rotation:
        s.rotation = rotation
    s.shadow.inherit = False
    return s

def add_ellipse(parent, x, y, w, h, fill=None, line=None, width=0.75, dash=None, rotation=0, name=None):
    return add_shape(parent, x, y, w, h, shape=MSO_SHAPE.OVAL, fill=fill, line=line, width=width,
                     dash=dash, rotation=rotation, name=name)

def add_poly(parent, pts, fill=None, line=None, width=0.75, close=True, dash=None):
    b = parent.shapes.build_freeform(Inches(pts[0][0]), Inches(pts[0][1]))
    b.add_line_segments([(Inches(x), Inches(y)) for x, y in pts[1:]], close=close)
    s = b.convert_to_shape()
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(width)
        if dash is not None:
            s.line.dash_style = dash
    s.shadow.inherit = False
    return s

def add_slide(bg, dark=False):
    slide = prs.slides.add_slide(BLANK)
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = bg
    tex = TEX / ("dots-dark.png" if dark else "dots-light.png")
    slide.shapes.add_picture(str(tex), 0, 0, width=prs.slide_width, height=prs.slide_height)
    return slide

def chrome(slide, label, dark=False):
    fg = PAPER if dark else INK
    muted = MUTED_D if dark else MUTED
    rule = RULE_D if dark else RULE
    add_text(slide, L, 0.34, 7.5, 0.2, label, size=9, color=fg, font="mono", tracking=0.08)
    add_text(slide, R - 4.0, 0.34, 4.0, 0.2, "MORPH DEMO", size=9, color=fg, font="mono",
             align=PP_ALIGN.RIGHT, tracking=0.08)
    add_line(slide, L, 0.69, R, 0.69, rule, 0.7)
    add_line(slide, L, 7.14, R, 7.14, rule, 0.5)
    add_text(slide, L, 7.2, 7.0, 0.17, "YHMX-INSPIRED VISUAL SYSTEM / POWERPOINT ANIMATION DEMO", size=7,
             color=muted, font="mono", tracking=0.06)

def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text

def barcode(parent, x, y, w, color, n=24):
    gap = 0.018
    widths = [0.028, 0.052, 0.02, 0.04]
    cx = x
    for i in range(n):
        bw = widths[i % len(widths)]
        if cx + bw > x + w:
            break
        if i % 3 != 2:
            bh = 0.2 if i % 5 == 0 else 0.14
            add_shape(parent, cx, y + (0.2 - bh), bw, bh, fill=color)
        cx += bw + gap
    add_line(parent, x, y + 0.23, x + w, y + 0.23, color, 0.5)

def wave_pts(x, y, w, amp, cycles, phase=0.0, n=32):
    return [(x + w * i / n, y + amp * math.sin((i / n) * math.tau * cycles + phase)) for i in range(n + 1)]

def card(slide, idx, x, y, rotation):
    """Create one poster card group. Same structure and group names on both slides for Morph."""
    bg, fg, accent, letter = [
        (CREAM, CREAM_INK, BAND1, "A"),
        (NIGHT, NIGHT_INK, RED, "B"),
        (BLUE, BLUE_INK, LIME, "C"),
    ][idx]
    w, h = 2.6, 3.64
    g = slide.shapes.add_group_shape()
    g.name = "!!card-" + "ABC"[idx]
    add_shape(g, x + 0.07, y + 0.09, w, h, fill=rgb("DDDBD4"))
    add_shape(g, x, y, w, h, fill=bg, line=RULE_STRONG, width=0.5)
    add_text(g, x + 0.16, y + 0.16, 1.7, 0.18, "FIELD NOTES / 0" + str(idx + 1), size=6.5, color=fg,
             font="mono", tracking=0.04)
    add_text(g, x + w - 0.62, y + 0.16, 0.46, 0.18, letter, size=6.5, color=fg, font="mono",
             align=PP_ALIGN.RIGHT, tracking=0.05)
    add_line(g, x + 0.16, y + 0.34, x + w - 0.16, y + 0.34, fg, 0.4)
    if idx == 0:
        add_ellipse(g, x + w - 1.05, y + 0.6, 0.92, 0.92, fill=accent)
        add_ellipse(g, x + 0.14, y + 0.64, 2.28, 1.48, line=fg, width=0.6, dash=DASH.DASH, rotation=-22)
        add_text(g, x + 0.1, y + 0.78, 2.2, 1.5, letter, size=150, color=fg, font="display", bold=False,
                 spacing=0.8, tracking=-0.03)
    elif idx == 1:
        add_ellipse(g, x + 1.5, y + 0.56, 0.82, 0.82, fill=accent)
        for yy, ph, col in [(1.15, 0.3, RED), (1.4, 1.2, RED), (1.65, 2.0, fg)]:
            add_poly(g, wave_pts(x + 0.16, y + yy, w - 0.32, 0.1, 2.0, ph), line=col, width=0.7, close=False)
        add_text(g, x + 0.1, y + 0.78, 2.2, 1.5, letter, size=150, color=fg, font="display", bold=False,
                 spacing=0.8, tracking=-0.03)
    else:
        for gx in (x + 0.66, x + 1.24, x + 1.82):
            add_line(g, gx, y + 0.55, gx, y + 2.0, rgb("6E8FE0"), 0.45)
        for gy in (y + 0.86, y + 1.34, y + 1.82):
            add_line(g, x + 0.16, gy, x + w - 0.16, gy, rgb("6E8FE0"), 0.45)
        add_ellipse(g, x + 0.38, y + 0.62, 1.75, 1.36, line=fg, width=0.7, dash=DASH.DASH, rotation=-24)
        add_shape(g, x + w - 0.88, y + 0.58, 0.16, 0.16, fill=accent, rotation=-25)
        add_text(g, x + 0.1, y + 0.78, 2.2, 1.5, letter, size=150, color=fg, font="display", bold=False,
                 spacing=0.8, tracking=-0.03)
    titles = ["01 / 纸面", "02 / 图版", "03 / 字版"]
    subs = ["PAPER / GRID", "CONTOUR / INK", "ORBIT / SIGNAL"]
    add_shape(g, x + 0.18, y + 2.45, 0.55, 0.07, fill=accent)
    add_text(g, x + 0.18, y + 2.6, 2.15, 0.26, titles[idx], size=13, color=fg, font="heavy", bold=True)
    add_text(g, x + 0.18, y + 2.9, 2.15, 0.2, subs[idx], size=6.5, color=fg, font="mono", tracking=0.06)
    barcode(g, x + 0.18, y + 3.22, w - 0.36, fg)
    add_text(g, x + 0.18, y + 3.48, 1.8, 0.14, "SET 0" + str(idx + 1) + " / 03", size=5.5, color=fg,
             font="mono", tracking=0.04)
    g.rotation = rotation
    return g

def demo_slide(slide_index, stacked):
    s = add_slide(PAPER)
    chrome(s, "MOTION / MORPH / TWO STATES")
    add_text(s, L, 1.05, 4.0, 0.22, "STATE A / STACKED" if stacked else "STATE B / FANNED", size=9,
             color=MUTED, font="mono", tracking=0.07)
    add_text(s, L, 1.38, 4.25, 1.45, "把卡片\n扇开", size=42, color=INK, font="heavy", bold=True,
             spacing=1.0, tracking=-0.035)
    add_text(s, L, 2.98, 3.75, 1.05, "同一组对象，只改变位置与角度。PowerPoint 的 Morph 会补间它们，像网页里的 transform 动画。",
             size=13.5, color=INK, font="zh", spacing=1.5)
    add_text(s, L, 4.4, 3.6, 0.22, "CLICK → MORPH 0.7S", size=9, color=INK, font="mono", tracking=0.06)
    add_text(s, L, 4.72, 3.7, 0.75, "静态时也是一张完整版式。PDF 里仍成立。",
             size=11.5, color=MUTED, font="zh", spacing=1.4)
    # large sun disc: same name in both slides so Morph moves/scales it
    if stacked:
        add_ellipse(s, 8.55, 2.05, 2.3, 2.3, fill=BAND1, name="!!sun")
        positions = [(5.65, 2.35, -7), (5.95, 2.05, 2.5), (6.25, 2.25, 7)]
    else:
        add_ellipse(s, 9.35, 0.75, 3.3, 3.3, fill=BAND1, name="!!sun")
        positions = [(4.7, 1.95, -7), (6.75, 1.45, 2.5), (8.8, 1.8, 7)]
    # thin orbit ring behind the cards; same name/geometry in both states (optional)
    add_ellipse(s, 4.35, 1.25, 8.0, 3.5, line=RULE_STRONG, width=0.6, dash=DASH.DASH, rotation=-18, name="!!orbit")
    for idx, (x, y, rot) in enumerate(positions):
        card(s, idx, x, y, rot)
    add_text(s, 4.7, 6.5, 7.8, 0.22, "PAPER / INK / STEEL — ONE GROUP, TWO POSITIONS", size=8, color=MUTED,
             font="mono", tracking=0.04)
    notes(s, ("状态 A：三张海报卡片叠在左侧，黄色太阳在右侧。\n"
              "本页与下一页有同名对象（选择窗格中的 !!card-A / !!card-B / !!card-C / !!sun），全稿每页都设为平滑 Morph。放映时从本页前进到下一页即可看到卡片扇开、太阳放大移动。\n"
              "静态导出时它仍然是一张成立的海报式版面。") if stacked else
          ("状态 B：同一组卡片散开成扇形，太阳更大并移到右上；Morph 补间位置、角度和尺寸。下一页让同一 !!sun 缩为右上角的小黄圆，接到做法说明。\n"
           "全稿每页都设平滑；在 PowerPoint 2019/365 中效果最完整；旧版本或导出的 PDF 只看到静态页。"))
    return s

demo_slide(1, True)
demo_slide(2, False)

# Slide 3 - how it works
s = add_slide(PAPER)
chrome(s, "HOW IT WORKS")
add_text(s, L, 1.05, 6.8, 0.7, "这不是一张动图，\n是两张幻灯片", size=34, color=INK, font="heavy", bold=True,
         spacing=1.1, tracking=-0.03)
add_text(s, L, 2.55, 6.1, 0.7, "复制第 1 张到第 2 张，保持对象同名，只改变位置/角度/颜色。\n给每一页都设“切换 → 平滑（Morph）”，封面与说明页也不漏。",
         size=15, color=INK, font="zh", spacing=1.45)
steps = [
    ("01", "复制", "共享对象与分组；\n在选择窗格里起同名\n（如 !!card-A）"),
    ("02", "移动", "第 2 张里移动/旋转/改大小；\n不要删除再重建，\n否则 Morph 无法配对。"),
    ("03", "Morph", "每页都设平滑 Morph：\nbyObject，默认 0.7s；\n点击或空格播放。"),
    ("04", "交付", "确认静态页成立；\n旧版 PowerPoint / PDF\n只能用静态版本。"),
]
for i, (num, title, body) in enumerate(steps):
    x = L + i * 2.95
    add_text(s, x, 3.72, 1.1, 0.8, num, size=44, color=INK, font="display", bold=False,
             spacing=0.85, tracking=-0.03)
    add_line(s, x, 4.58, x + 2.55, 4.58, INK, 1.0)
    add_text(s, x, 4.7, 2.5, 0.3, title, size=17, color=INK, font="heavy", bold=True)
    add_text(s, x, 5.08, 2.45, 1.2, body, size=11.5, color=INK, font="zh", spacing=1.4)
# Continue the same named sun from state B into this how-to page: it shrinks
# into a quiet signal-yellow dot in the otherwise empty upper-right area.
add_ellipse(s, 11.60, 1.24, 0.86, 0.86, fill=BAND1, name="!!sun")
add_text(s, L, 6.55, 9.0, 0.22, "POWERPOINT 2019 / 365 · NO MACROS · NO VIDEO · NO WEBGL", size=8, color=MUTED,
         font="mono", tracking=0.05)
notes(s, "播放方式：在 PowerPoint 2019/365 中按 F5 逐页前进。全 3 页都设平滑（Morph）：第 1→2 页由同名卡片和太阳补间；第 2→3 页 !!sun 从右上大圆缩成右上角小圆标，接到做法说明。\n"
        "本演示只用了原生平滑切换，不含宏、视频或网页加载项。导出 PDF 或旧版 PowerPoint 时，只会看到静态页面，这是预期行为。")

prs.core_properties.title = "YHMX-inspired Morph demo"
prs.core_properties.author = "YHMX-inspired design system"
prs.core_properties.comments = "Two-state Morph demo. Every slide carries Morph by object; shared !!sun links state B to the how-to page."
apply_morph_all(prs)
OUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(str(OUT))
print("Saved", OUT, "slides:", len(prs.slides), "Morph on all")
