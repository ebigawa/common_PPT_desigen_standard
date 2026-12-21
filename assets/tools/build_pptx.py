# -*- coding: utf-8 -*-
"""Build the YHMX-inspired 8-slide PowerPoint template (original geometric artwork)."""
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
OUT = ASSETS / "slide-template.pptx"
TEX = ASSETS / "textures"

def rgb(h):
    h = h.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))

PAPER = rgb("F5F5F3"); INK = rgb("171819"); WHITE = rgb("FFFFFF")
YELLOW = rgb("E9DD3E"); MUTED = rgb("777A7D")
BAND1 = rgb("E9DD3E"); BAND2 = rgb("7DDEEE"); BAND3 = rgb("FF6947")
CREAM = rgb("F3F2E9"); CREAM_INK = rgb("14181A")
NIGHT = rgb("181A1D"); NIGHT_INK = rgb("F3F1E9")
RED = rgb("FF5337"); BLUE = rgb("50798F"); BLUE_INK = rgb("EEF1E9"); LIME = rgb("EFFF40")
RULE = rgb("C8C8C4"); RULE_STRONG = rgb("A9AAA6")
MUTED_D = rgb("BEC8CE"); RULE_D = rgb("454A4E"); DIM_D = rgb("8B9094")

FONTS = {
    "display": ("Arial Black", "Microsoft YaHei"),
    "heavy": ("Arial Black", "Microsoft YaHei"),
    "zh": ("Arial", "Microsoft YaHei"),
    "mono": ("Consolas", "Microsoft YaHei"),
}

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
L, R = 0.62, 12.71
TOTAL = 8

def set_ea(run, ea):
    rPr = run._r.get_or_add_rPr()
    ea_el = rPr.find(qn("a:ea"))
    if ea_el is None:
        ea_el = etree.SubElement(rPr, qn("a:ea"))
        latin = rPr.find(qn("a:latin"))
        if latin is not None:
            latin.addnext(ea_el)
    ea_el.set("typeface", ea)

def add_text(slide, x, y, w, h, text, size=18, color=INK, font="zh", bold=False,
             align=PP_ALIGN.LEFT, spacing=1.0, tracking=0.0, anchor=MSO_ANCHOR.TOP,
             name=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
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

def add_line(slide, x1, y1, x2, y2, color=INK, width=0.75, dash=None, name=None):
    s = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    if name:
        s.name = name
    s.line.color.rgb = color
    s.line.width = Pt(width)
    if dash is not None:
        s.line.dash_style = dash
    s.shadow.inherit = False
    return s

def add_shape(slide, x, y, w, h, shape=MSO_SHAPE.RECTANGLE, fill=None, line=None,
              width=0.75, dash=None, rotation=0, name=None):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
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

def add_ellipse(slide, x, y, w, h, fill=None, line=None, width=0.75, dash=None, rotation=0, name=None):
    return add_shape(slide, x, y, w, h, shape=MSO_SHAPE.OVAL, fill=fill, line=line,
                     width=width, dash=dash, rotation=rotation, name=name)

def add_poly(slide, pts, fill=None, line=None, width=0.75, close=True, dash=None, name=None):
    pts = [(float(x), float(y)) for x, y in pts]
    b = slide.shapes.build_freeform(Inches(pts[0][0]), Inches(pts[0][1]))
    b.add_line_segments([(Inches(x), Inches(y)) for x, y in pts[1:]], close=close)
    s = b.convert_to_shape()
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
    s.shadow.inherit = False
    return s

def add_button(slide, x, y, w, h, label, fill=YELLOW, color=INK, line=None, size=12, font="heavy"):
    pts = [(x, y), (x + w, y), (x + w, y + h * 0.72), (x + w * 0.92, y + h), (x, y + h)]
    add_poly(slide, pts, fill=fill, line=line, width=0.75)
    add_text(slide, x + 0.12, y + 0.02, w - 0.24, h - 0.04, label, size=size, color=color,
             font=font, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

def add_slide(bg, dark=False):
    slide = prs.slides.add_slide(BLANK)
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = bg
    tex = TEX / ("dots-dark.png" if dark else "dots-light.png")
    slide.shapes.add_picture(str(tex), 0, 0, width=prs.slide_width, height=prs.slide_height)
    return slide

def chrome(slide, idx, label, dark=False):
    fg = PAPER if dark else INK
    muted = MUTED_D if dark else MUTED
    rule = RULE_D if dark else RULE
    add_text(slide, L, 0.34, 7.5, 0.2, label, size=9, color=fg, font="mono", tracking=0.08)
    add_text(slide, R - 4.0, 0.34, 4.0, 0.2, f"SHEET {idx:02d} / {TOTAL:02d}", size=9, color=fg,
             font="mono", align=PP_ALIGN.RIGHT, tracking=0.08)
    add_line(slide, L, 0.69, R, 0.69, rule, 0.7)
    add_line(slide, L, 7.14, R, 7.14, rule, 0.5)
    add_text(slide, L, 7.2, 7.0, 0.17, "FIELD NOTES / YHMX-INSPIRED VISUAL SYSTEM", size=7, color=muted,
             font="mono", tracking=0.06)
    add_text(slide, R - 3.0, 7.2, 3.0, 0.17, "纸面 · 线稿 · 信号黄", size=7.5, color=muted, font="zh",
             align=PP_ALIGN.RIGHT)

def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text

def tick_ring(slide, cx, cy, r, color, count=72, major=6, major_len=0.14, minor_len=0.075,
              major_width=1.2, minor_width=0.6, major_color=None):
    for i in range(count):
        a = i / count * math.tau - math.pi / 2
        is_major = i % major == 0
        ln = major_len if is_major else minor_len
        add_line(slide,
                 cx + math.cos(a) * r, cy + math.sin(a) * r,
                 cx + math.cos(a) * (r + ln), cy + math.sin(a) * (r + ln),
                 major_color if (is_major and major_color) else color,
                 major_width if is_major else minor_width)

def wave_pts(x, y, w, amp, cycles, phase=0.0, n=40):
    return [(x + w * i / n, y + amp * math.sin((i / n) * math.tau * cycles + phase)) for i in range(n + 1)]

def barcode(slide, x, y, w, color, n=28):
    gap = 0.018
    widths = [0.028, 0.052, 0.02, 0.04]
    cx = x
    for i in range(n):
        bw = widths[i % len(widths)]
        if cx + bw > x + w:
            break
        if i % 3 != 2:
            bh = 0.22 if i % 5 == 0 else 0.16
            add_shape(slide, cx, y + (0.22 - bh), bw, bh, fill=color)
        cx += bw + gap
    add_line(slide, x, y + 0.25, x + w, y + 0.25, color, 0.5)

# ---------------------------------------------------------------------------
# Slide 1 - Cover
# ---------------------------------------------------------------------------
s = add_slide(PAPER, dark=False)
chrome(s, 1, "COVER / DESIGN SYSTEM", dark=False)

add_text(s, L, 1.04, 6.0, 0.24, "FIELD NOTES / PAPER · LINE · SIGNAL", size=9.5, color=INK,
         font="mono", tracking=0.08)
add_text(s, 0.56, 1.18, 7.4, 1.55, "FIELD", size=112, color=INK, font="display", bold=False,
         spacing=0.9, tracking=-0.045, name="Title FIELD")
add_text(s, 0.56, 2.38, 7.4, 1.55, "NOTES", size=112, color=INK, font="display", bold=False,
         spacing=0.9, tracking=-0.045, name="Title NOTES")
add_shape(s, 0.62, 3.88, 5.95, 0.1, fill=YELLOW)
add_shape(s, 0.6, 4.12, 2.42, 0.68, fill=YELLOW)
add_text(s, 0.78, 4.13, 2.2, 0.65, "现场手册", size=36, color=INK, font="heavy", bold=True,
         align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, L, 5.0, 6.4, 0.55, "一套用于项目汇报、作品集与网页的视觉系统", size=18, color=INK, font="zh")
add_text(s, L, 5.45, 6.5, 0.35, "VER 01 / PPT TEMPLATE", size=9, color=MUTED, font="mono", tracking=0.06)
add_button(s, L, 5.95, 1.95, 0.56, "开始制作 →", size=12)
add_button(s, 2.73, 5.95, 1.8, 0.56, "拆开结构 ↓", fill=WHITE, color=INK, line=RULE, size=12)
add_line(s, L, 6.72, 6.95, 6.72, RULE, 0.6)
for x, swatch, label in [(L, PAPER, "PAPER #F5F5F3"), (2.4, INK, "INK #171819"), (4.25, YELLOW, "SIGNAL #E9DD3E")]:
    add_shape(s, x, 6.86, 0.12, 0.12, fill=swatch, line=RULE_STRONG, width=0.4)
    add_text(s, x + 0.2, 6.8, 1.6, 0.2, label, size=7.5, color=MUTED, font="mono", tracking=0.04)

# cover dial
cx, cy = 10.2, 3.55
add_ellipse(s, cx - 2.55, cy - 2.55, 5.1, 5.1, line=RULE, width=0.6, dash=DASH.DASH, name="Dial outer")
add_ellipse(s, cx - 2.2, cy - 2.2, 4.4, 4.4, line=INK, width=0.75)
add_ellipse(s, cx - 1.55, cy - 1.55, 3.1, 3.1, line=RULE, width=0.5, dash=DASH.DASH)
add_ellipse(s, cx - 1.2, cy - 1.2, 2.4, 2.4, line=RULE, width=0.5)
add_ellipse(s, cx - 0.65, cy - 0.65, 1.3, 1.3, line=RULE, width=0.5)
add_line(s, cx - 2.55, cy, cx + 2.55, cy, RULE, 0.5, DASH.DASH)
add_line(s, cx, cy - 2.55, cx, cy + 2.55, RULE, 0.5, DASH.DASH)
tick_ring(s, cx, cy, 2.2, rgb("6E7175"), major_color=INK)
add_ellipse(s, cx - 2.7, cy - 1.0, 5.4, 2.0, line=INK, width=0.8, dash=DASH.DASH, rotation=-28)
add_ellipse(s, cx - 2.54, cy - 0.9, 5.08, 1.8, line=RULE, width=0.5, dash=DASH.DASH, rotation=-28)
add_ellipse(s, cx, cy - 1.94, 1.24, 1.24, fill=YELLOW, name="Sun")
add_line(s, cx, cy, cx, cy - 2.0, YELLOW, 1.75)
add_ellipse(s, cx - 0.045, cy - 2.045, 0.09, 0.09, fill=YELLOW)
add_line(s, cx, cy, cx - 1.25, cy - 1.25, RULE_STRONG, 0.75)
add_ellipse(s, cx - 1.3, cy - 1.3, 0.1, 0.1, fill=PAPER, line=INK, width=0.75)
# satellite
add_shape(s, cx + 1.55, cy - 0.78, 0.18, 0.12, fill=INK, rotation=-28)
add_line(s, cx + 1.42, cy - 0.83, cx + 1.58, cy - 0.72, INK, 0.9)
add_line(s, cx + 1.74, cy - 0.82, cx + 1.58, cy - 0.72, INK, 0.9)
add_ellipse(s, cx + 1.59, cy - 0.76, 0.07, 0.07, fill=YELLOW)
# label patch
add_shape(s, cx - 1.05, cy + 1.52, 2.1, 0.46, fill=PAPER)
add_text(s, cx - 1.05, cy + 1.54, 2.1, 0.4, "现场读数", size=20, color=INK, font="heavy", bold=True,
         align=PP_ALIGN.CENTER)
add_text(s, cx - 1.05, cy + 1.99, 2.1, 0.22, "STATION / 01", size=8.5, color=INK, font="mono",
         align=PP_ALIGN.CENTER, tracking=0.06)
add_text(s, 7.85, 0.94, 1.5, 0.2, "AZ 000°", size=8.5, color=MUTED, font="mono", tracking=0.06)
add_text(s, 10.75, 0.94, 1.8, 0.2, "EL 027°", size=8.5, color=MUTED, font="mono", align=PP_ALIGN.RIGHT,
         tracking=0.06)
add_text(s, 7.85, 6.55, 4.8, 0.2, "GRID 12 / GUTTER 14", size=8.5, color=MUTED, font="mono", tracking=0.06)
add_text(s, 10.35, 6.55, 2.2, 0.2, "SHEET 01 / 03", size=8.5, color=MUTED, font="mono",
         align=PP_ALIGN.RIGHT, tracking=0.06)
notes(s, "封面。保留左侧 FIELD NOTES 大字与右侧观测转盘；替换成你的项目名、一句副题与主操作。字体默认用 Arial Black / Consolas / 微软雅黑；安装 assets/fonts 内的 Anybody / Martian Mono / FieldSC 后可整体替换为原版字体。右侧图形全部为原创几何，可替换为你的白模渲染或示意图。")

# ---------------------------------------------------------------------------
# Slide 2 - Premise
# ---------------------------------------------------------------------------
s = add_slide(PAPER)
chrome(s, 2, "01 / THE PREMISE")
add_text(s, L, 1.1, 7.6, 1.95, "把页面当作一件\n现场工具", size=50, color=INK, font="heavy",
         bold=True, spacing=1.02, tracking=-0.035)
add_text(s, L, 2.95, 7.25, 1.0, "先有纸面与结构，再有信号。所有装饰都要解释一个动作：\n查看、测量、拆开或付印。",
         size=17, color=INK, font="zh", spacing=1.4)
add_line(s, L, 3.95, R, 3.95, INK, 1.0)
add_text(s, 9.35, 1.12, 3.2, 0.2, "PALETTE / 05", size=9, color=MUTED, font="mono", tracking=0.08)
rows = [("纸白", "F5F5F3", PAPER), ("石墨", "171819", INK), ("信号黄", "E9DD3E", YELLOW),
        ("次级灰", "777A7D", MUTED), ("图层白", "FFFFFF", WHITE)]
for i, (name_zh, hx, col) in enumerate(rows):
    yy = 1.45 + i * 0.44
    add_shape(s, 9.35, yy, 0.26, 0.26, fill=col, line=RULE_STRONG, width=0.5)
    add_text(s, 9.72, yy - 0.02, 1.2, 0.28, name_zh, size=11, color=INK, font="zh")
    add_text(s, 11.0, yy - 0.02, 1.65, 0.28, "#" + hx, size=8.5, color=MUTED, font="mono",
             align=PP_ALIGN.RIGHT, tracking=0.04)
add_line(s, 9.35, 3.78, 12.65, 3.78, RULE, 0.6)

cols = [
    ("01", BAND1, "PAPER / 纸白", "先让纸面说话", "用纸白承托内容，让大片留白承担秩序。\n阴影只留在材料交界处，\n不要把每个段落都装进卡片。", "F5F5F3"),
    ("02", BAND2, "LINE / 线稿", "让线负责秩序", "细线、刻度、编号与等高线负责测量。\n每一条线都要有功能理由，\n线条越少，结构越清楚。", "171819"),
    ("03", BAND3, "SIGNAL / 信号黄", "黄只指向一件事", "黄只标记当前项、关键动作与定位点。\n黄底配墨字，不在纸白上放小黄字，\n也不要把黄色铺满全页。", "E9DD3E"),
]
xs = [0.62, 4.75, 8.88]
for i, (num, band, kick, head, body, hx) in enumerate(cols):
    x = xs[i]
    add_shape(s, x, 4.12, 0.95, 0.78, fill=band)
    add_text(s, x, 4.12, 0.95, 0.78, num, size=48, color=INK, font="display", bold=False,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, x + 1.12, 4.14, 2.45, 0.22, kick, size=9, color=INK, font="mono", tracking=0.05)
    add_text(s, x + 1.12, 4.44, 2.45, 0.22, "#" + hx, size=8, color=MUTED, font="mono", tracking=0.04)
    add_text(s, x, 5.08, 3.4, 0.4, head, size=21, color=INK, font="heavy", bold=True, tracking=-0.02)
    add_text(s, x, 5.5, 3.5, 1.25, body, size=13.5, color=INK, font="zh", spacing=1.45)
for sep in (4.58, 8.71):
    add_line(s, sep, 4.05, sep, 6.88, RULE, 0.6)
notes(s, "主张页。左侧一句判断，右侧是色板清单，下方三条原则。保持三条原则等宽、等量；如果内容只有两条，换成两栏而不是把第三栏留空。")

# ---------------------------------------------------------------------------
# Slide 3 - Three studies
# ---------------------------------------------------------------------------
s = add_slide(PAPER)
chrome(s, 3, "02 / THREE-UP")
add_text(s, L, 1.0, 7.4, 0.7, "三种底色，三种读法", size=40, color=INK, font="heavy", bold=True,
         tracking=-0.03)
add_text(s, 8.55, 1.1, 4.1, 0.8, "同一套编号、标签与网格，落在纸白、深墨、钢蓝三种底上；颜色变化，结构不变。",
         size=13, color=INK, font="zh", spacing=1.45)
panels = [
    (0.62, CREAM, "FORM / 01", "A", "PAPER STUDY", "纸面研究",
     "暖纸、细网格与一个信号黄圆。适合封面、目录与安静的信息页。", BAND1),
    (4.75, NIGHT, "FORM / 02", "B", "CONTOUR STUDY", "等高线研究",
     "深墨底、细等高线与暖色日轮。适合机制、剖面与拆解页。", BAND2),
    (8.88, BLUE, "FORM / 03", "C", "ORBIT STUDY", "轨道研究",
     "钢蓝底、轨道与定位点。适合系统、流程与计划页。", BAND3),
]
for i, (x, bg, code, letter, kick, head, body, band) in enumerate(panels):
    y = 1.9
    w, h = 3.83, 2.55
    add_shape(s, x, y, w, h, fill=bg, line=RULE_STRONG, width=0.5)
    dark = i == 1
    fg = NIGHT_INK if dark else (CREAM_INK if i == 0 else BLUE_INK)
    add_text(s, x + 0.16, y + 0.14, 2.2, 0.2, code, size=8, color=fg, font="mono", tracking=0.06)
    add_text(s, x + w - 0.52, y + 0.14, 0.36, 0.2, letter, size=8, color=fg, font="mono",
             align=PP_ALIGN.RIGHT, tracking=0.06)
    add_line(s, x + 0.16, y + 0.36, x + w - 0.16, y + 0.36, fg, 0.5)
    if i == 0:
        add_ellipse(s, x + w - 1.28, y + 0.42, 1.24, 1.24, fill=BAND1)
        add_ellipse(s, x + 0.2, y + 0.66, 3.0, 1.5, line=MUTED, width=0.7, dash=DASH.DASH, rotation=-24)
        add_ellipse(s, x + 0.2, y + 0.84, 3.0, 1.1, line=RULE_STRONG, width=0.5, dash=DASH.DASH, rotation=-24)
        add_text(s, x + 0.16, y + 1.6, 2.6, 0.72, "01", size=54, color=CREAM_INK, font="display",
                 bold=False)
    elif i == 1:
        add_ellipse(s, x + 2.0, y + 0.45, 0.92, 0.92, fill=RED)
        for k, (yy, ph, col) in enumerate([(1.2, 0.4, RED), (1.45, 1.1, RED), (1.7, 1.8, NIGHT_INK)]):
            add_poly(s, wave_pts(x + 0.15, y + yy, w - 0.3, 0.11, 2.1, ph), line=col, width=0.8,
                     close=False)
        add_text(s, x + 0.16, y + 1.6, 2.6, 0.72, "02", size=54, color=NIGHT_INK, font="display",
                 bold=False)
    else:
        for gx in (x + 0.6, x + 1.45, x + 2.3, x + 3.15):
            add_line(s, gx, y + 0.5, gx, y + 1.8, rgb("6E8FE0"), 0.5)
        for gy in (y + 0.76, y + 1.2, y + 1.62):
            add_line(s, x + 0.16, gy, x + w - 0.16, gy, rgb("6E8FE0"), 0.5)
        add_ellipse(s, x + 0.95, y + 0.48, 1.9, 1.5, line=BLUE_INK, width=0.9, dash=DASH.DASH, rotation=-22)
        add_shape(s, x + w - 0.95, y + 0.52, 0.17, 0.17, fill=LIME, rotation=-25)
        add_text(s, x + 0.16, y + 1.6, 2.6, 0.72, "03", size=54, color=BLUE_INK, font="display",
                 bold=False)
    # captions
    add_shape(s, x, 4.62, 1.3, 0.08, fill=band)
    add_text(s, x, 4.78, 3.2, 0.2, kick, size=9, color=INK, font="mono", tracking=0.05)
    add_text(s, x, 5.04, 3.5, 0.38, head, size=20, color=INK, font="heavy", bold=True, tracking=-0.02)
    add_text(s, x, 5.46, 3.45, 1.1, body, size=12.5, color=INK, font="zh", spacing=1.4)
notes(s, "三栏对照。三个等权方案共用编号、标签、边线与网格；只有底色与视觉母题变化。把示例中的三组标题与说明换成你要比较的三个方案、阶段或案例即可。")

# ---------------------------------------------------------------------------
# Slide 4 - Exploded (dark)
# ---------------------------------------------------------------------------
s = add_slide(NIGHT, dark=True)
chrome(s, 4, "03 / EXPLODED VIEW", dark=True)
add_text(s, L, 1.08, 3.9, 0.22, "THREE LAYERS / ONE BASE GRID", size=9, color=YELLOW, font="mono",
         tracking=0.06)
add_text(s, L, 1.45, 4.1, 0.85, "拆开来看", size=48, color=PAPER, font="heavy", bold=True,
         tracking=-0.03)
add_text(s, L, 2.38, 3.95, 1.7, "同一套视觉可以分解为底图、切片与信号层。先读整体，再拆开检查每一层的职责——像查看一件建筑白模，而不是翻一张装饰海报。",
         size=15, color=MUTED_D, font="zh", spacing=1.5)
add_shape(s, L, 4.32, 0.55, 0.06, fill=YELLOW)
add_text(s, L, 4.46, 3.6, 0.3, "先有结构，再有信号。", size=16, color=PAPER, font="zh", bold=True)
add_text(s, L, 5.0, 3.8, 0.6, "01 底图   /   02 切片   /   03 信号", size=9, color=MUTED_D, font="mono",
         tracking=0.04)
add_text(s, L, 6.55, 3.9, 0.2, "EXPLODED VIEW / 03 LAYERS", size=8, color=DIM_D, font="mono",
         tracking=0.06)

ox, oy, sc = 5.05, 0.95, 0.0092
def P(x, y):
    return (ox + x * sc, oy + y * sc)
def PP(points):
    return [P(x, y) for x, y in points]
# axis
add_line(s, *P(360, 20), *P(360, 624), color=rgb("5B6065"), width=0.6, dash=DASH.DASH)
add_text(s, P(36, 612)[0], P(36, 612)[1], 1.6, 0.2, "AXIS / 01—03", size=8, color=MUTED_D, font="mono", tracking=0.06)
# base layer
add_poly(s, PP([(90, 460), (360, 590), (360, 624), (90, 494)]), fill=rgb("D8D5CE"))
add_poly(s, PP([(360, 590), (630, 460), (630, 494), (360, 624)]), fill=rgb("B9B6AE"))
add_poly(s, PP([(90, 460), (360, 590), (360, 624), (90, 494)]), line=rgb("6F7275"), width=0.4)
add_poly(s, PP([(360, 590), (630, 460), (630, 494), (360, 624)]), line=rgb("6F7275"), width=0.4)
add_poly(s, PP([(360, 330), (630, 460), (360, 590), (90, 460)]), fill=rgb("20242A"),
         line=rgb("8B9094"), width=0.8)
loops = [
    [(360, 350), (440, 382), (500, 420), (560, 452), (530, 490), (470, 514), (420, 530), (360, 560),
     (300, 530), (250, 514), (190, 490), (160, 452), (220, 420), (280, 382)],
    [(360, 382), (430, 406), (480, 432), (510, 458), (490, 482), (440, 500), (405, 512), (360, 534),
     (315, 512), (280, 500), (230, 482), (210, 458), (240, 432), (290, 406)],
    [(360, 412), (410, 428), (450, 445), (470, 460), (450, 478), (410, 492), (380, 502), (360, 512),
     (340, 502), (310, 492), (270, 478), (250, 460), (270, 445), (310, 428)],
]
for loop in loops:
    add_poly(s, PP(loop), line=rgb("8D959C"), width=0.6, close=True)
# small white maquette objects
add_poly(s, PP([(328, 432), (360, 448), (360, 488), (328, 472)]), fill=rgb("D6D3CC"))
add_poly(s, PP([(360, 448), (392, 432), (392, 472), (360, 488)]), fill=rgb("B9B6AE"))
add_poly(s, PP([(360, 416), (392, 432), (360, 448), (328, 432)]), fill=PAPER)
add_line(s, *P(360, 416), *P(360, 364), color=PAPER, width=1.3)
add_ellipse(s, *P(356, 358), 8 * sc, 8 * sc, fill=YELLOW)
add_poly(s, PP([(238, 478), (258, 488), (258, 516), (238, 506)]), fill=rgb("D6D3CC"))
add_poly(s, PP([(258, 488), (278, 478), (278, 506), (258, 516)]), fill=rgb("B9B6AE"))
add_poly(s, PP([(258, 468), (278, 478), (258, 488), (238, 478)]), fill=PAPER)
add_line(s, *P(258, 468), *P(258, 444), color=PAPER, width=1.1)
add_ellipse(s, *P(454, 475), 52 * sc, 22 * sc, line=PAPER, width=0.9, rotation=-20)
add_line(s, *P(480, 497), *P(480, 520), color=PAPER, width=1.1)
# middle slice
add_poly(s, PP([(130, 300), (360, 430), (360, 454), (130, 324)]), fill=rgb("C7B900"))
add_poly(s, PP([(360, 430), (590, 300), (590, 324), (360, 454)]), fill=rgb("A99D00"))
add_poly(s, PP([(360, 170), (590, 300), (360, 430), (130, 300)]), fill=YELLOW,
         line=INK, width=0.7)
for yy in (220, 270, 320, 370):
    x1 = 360 - (yy - 170) * 0.885
    x2 = 360 + (yy - 170) * 0.885
    add_line(s, *P(x1, yy), *P(x2, yy), color=INK, width=0.4)
add_line(s, *P(360, 170), *P(360, 430), color=INK, width=0.4, dash=DASH.DASH)
# top signal layer
add_poly(s, PP([(170, 130), (360, 40), (550, 130), (360, 220)]), line=PAPER, width=0.7, dash=DASH.DASH)
add_ellipse(s, *P(210, 64), 300 * sc, 132 * sc, line=YELLOW, width=1.6)
add_ellipse(s, *P(244, 81), 232 * sc, 98 * sc, line=PAPER, width=0.6, dash=DASH.DASH)
add_line(s, *P(210, 130), *P(510, 130), color=PAPER, width=0.5)
add_line(s, *P(360, 55), *P(360, 205), color=PAPER, width=0.5)
add_ellipse(s, *P(356, 126), 8 * sc, 8 * sc, fill=YELLOW)
add_poly(s, PP([(498, 118), (516, 118), (524, 130), (516, 142), (498, 142), (506, 130)]), fill=YELLOW)
# callouts
for (num, name, ly, line_y, lx_from, lx_to) in [
    ("03", "信号", P(130, 130)[1] - 0.1, P(130, 130)[1], P(550, 130)[0] + 0.06, 10.95),
    ("02", "切片", P(300, 300)[1] - 0.1, P(300, 300)[1], P(590, 300)[0] + 0.06, 10.95),
    ("01", "底图", P(480, 460)[1] - 0.1, P(480, 460)[1], P(630, 460)[0] + 0.04, 10.95),
]:
    add_line(s, lx_from, line_y, lx_to, line_y, color=DIM_D, width=0.6)
    add_text(s, 11.05, ly, 1.2, 0.24, num + "  " + name, size=10, color=PAPER, font="zh", bold=True)
notes(s, "深色拆解页，是整个模板的视觉高点。右侧三层轴测图为原创几何：底图（纸色/地形）、黄色切片、虚线信号层。可替换为你的真实白模渲染或系统分层图，并保留 01/02/03 编号与细引线。")

# ---------------------------------------------------------------------------
# Slide 5 - Readout
# ---------------------------------------------------------------------------
s = add_slide(PAPER)
chrome(s, 5, "04 / READOUT")
add_text(s, L, 1.0, 7.6, 0.65, "读数是版式的一部分", size=44, color=INK, font="heavy", bold=True,
         tracking=-0.03)
add_text(s, 8.35, 1.12, 4.3, 0.85, "大数字与小单位并置，标签交代含义，刻度给出尺度。把示例数字替换成你的真实数据。",
         size=14, color=INK, font="zh", spacing=1.45)
add_line(s, L, 2.7, R, 2.7, INK, 1.0)
metrics = [("08", "PAGES", "模板页数。\n8 个版式，一页一个主动作。"),
           ("03", "CORE COLORS", "纸白、石墨、信号黄。\n其他颜色只作专色补充。"),
           ("528", "MS / TRANSITION", "主转场约半秒。\n足够看见，不拖慢阅读。")]
for i, (num, unit, desc) in enumerate(metrics):
    x = xs[i]
    add_text(s, x, 2.82, 3.6, 1.45, num, size=100, color=INK, font="display", bold=False,
             spacing=0.85, tracking=-0.04)
    add_text(s, x, 4.35, 3.1, 0.22, unit, size=8.5, color=MUTED, font="mono", tracking=0.07)
    add_text(s, x, 4.64, 3.2, 0.8, desc, size=12.5, color=INK, font="zh", spacing=1.4)
    if i:
        add_line(s, x - 0.28, 2.86, x - 0.28, 5.5, RULE, 0.6)
# ruler
ry = 6.16
add_line(s, L, ry, R, ry, RULE_STRONG, 0.75)
for i in range(49):
    xx = L + i * (R - L) / 48
    ln = 0.17 if i % 4 == 0 else 0.09
    add_line(s, xx, ry, xx, ry + ln, RULE_STRONG if i % 4 else MUTED, 0.5)
mx = L + 0.615 * (R - L)
add_shape(s, mx - 0.035, ry - 0.08, 0.07, 0.33, fill=YELLOW)
add_text(s, R - 4.0, 5.9, 4.0, 0.2, "SCALE 00 — 100 / 01.0", size=8, color=MUTED, font="mono",
         align=PP_ALIGN.RIGHT, tracking=0.05)
add_text(s, L, 6.72, 8.0, 0.22, "SOURCE / 示例数字来自本模板；替换时保留单位与来源。", size=9,
         color=MUTED, font="zh")
notes(s, "读数页。保持数字的尺度与单位的小字号对比；示例 08 / 03 / 528 是模板事实，替换为你的数据后不要忘记单位与来源。刻度尺可保留作为装饰，也可换成真实指标。")

# ---------------------------------------------------------------------------
# Slide 6 - Three poster cards
# ---------------------------------------------------------------------------
s = add_slide(PAPER)
chrome(s, 6, "05 / THREE PASSES")
add_text(s, L, 1.05, 3.7, 0.6, "三块版", size=46, color=INK, font="heavy", bold=True, tracking=-0.03)
add_text(s, L, 1.82, 3.45, 1.7, "纸面、图形、字版三版分离。先确立纸色与网格，再让大字和色块进入，最后用编号、条码与说明收口。",
         size=14.5, color=INK, font="zh", spacing=1.5)
add_text(s, L, 3.9, 3.4, 0.25, "PAPER / PLATE / TYPE", size=9, color=MUTED, font="mono", tracking=0.06)
add_text(s, L, 4.35, 3.3, 0.9, "500 × 700\nDESIGN GRID", size=22, color=INK, font="display", bold=False,
         spacing=1.05, tracking=-0.02)
add_text(s, L, 5.55, 3.4, 0.7, "把卡片换到自己的案例上；保留纸色、字体层级与信号色的使用规则。", size=11.5,
         color=MUTED, font="zh", spacing=1.45)

cards = [
    (4.75, CREAM, CREAM_INK, BAND1, "A", "01 / SURVEY", "纸面研究", "PAPER STUDY"),
    (7.555, NIGHT, NIGHT_INK, RED, "B", "02 / FIELD", "等高线研究", "CONTOUR STUDY"),
    (10.36, BLUE, BLUE_INK, LIME, "C", "03 / SYSTEM", "轨道研究", "ORBIT STUDY"),
]
for idx, (x, bg, fg, accent, letter, code, zh, en) in enumerate(cards):
    y, w, h = 1.36, 2.35, 4.62
    g = s.shapes.add_group_shape()
    g.name = "Poster card " + str(idx + 1)
    add_shape(g, x + 0.06, y + 0.08, w, h, fill=rgb("DDDBD4"))
    add_shape(g, x, y, w, h, fill=bg, line=RULE_STRONG, width=0.5)
    add_text(g, x + 0.16, y + 0.16, 1.6, 0.18, "FIELD NOTES / " + str(idx + 1).zfill(2), size=6.5, color=fg,
             font="mono", tracking=0.04)
    add_text(g, x + w - 0.72, y + 0.16, 0.56, 0.18, letter, size=6.5, color=fg, font="mono",
             align=PP_ALIGN.RIGHT, tracking=0.05)
    add_line(g, x + 0.16, y + 0.34, x + w - 0.16, y + 0.34, fg, 0.4)
    if idx == 0:
        add_ellipse(g, x + w - 1.06, y + 0.58, 0.92, 0.92, fill=accent)
        add_ellipse(g, x + 0.14, y + 0.62, 2.06, 1.42, line=fg, width=0.6, dash=DASH.DASH, rotation=-22)
        add_ellipse(g, x + 0.28, y + 0.86, 1.78, 0.96, line=fg, width=0.4, dash=DASH.DASH, rotation=-22)
        add_text(g, x + 0.12, y + 0.72, 1.9, 2.0, letter, size=150, color=fg, font="display",
                 bold=False, spacing=0.8, tracking=-0.03)
        add_shape(g, x + 0.18, y + 2.95, 0.55, 0.07, fill=accent)
        add_text(g, x + 0.18, y + 3.1, 1.95, 0.25, "01 / 纸面", size=13, color=fg, font="heavy", bold=True)
        add_text(g, x + 0.18, y + 3.38, 1.95, 0.2, "留白 / 网格 / 纸色", size=7.5, color=fg, font="zh")
        add_text(g, x + 0.18, y + 3.6, 1.95, 0.2, "PAPER / GRID", size=6.5, color=fg, font="mono",
                 tracking=0.06)
    elif idx == 1:
        add_ellipse(g, x + 1.48, y + 0.55, 0.82, 0.82, fill=accent)
        for k, (yy, ph, col) in enumerate([(1.15, 0.3, RED), (1.4, 1.2, RED), (1.65, 2.0, fg)]):
            add_poly(g, wave_pts(x + 0.16, y + yy, w - 0.32, 0.1, 2.0, ph), line=col, width=0.7,
                     close=False)
        add_text(g, x + 0.12, y + 0.72, 1.9, 2.0, letter, size=150, color=fg, font="display",
                 bold=False, spacing=0.8, tracking=-0.03)
        add_shape(g, x + 0.18, y + 2.95, 0.55, 0.07, fill=accent)
        add_text(g, x + 0.18, y + 3.1, 1.95, 0.25, "02 / 图版", size=13, color=fg, font="heavy", bold=True)
        add_text(g, x + 0.18, y + 3.38, 1.95, 0.2, "深底 / 等高线 / 日轮", size=7.5, color=fg, font="zh")
        add_text(g, x + 0.18, y + 3.6, 1.95, 0.2, "CONTOUR / INK", size=6.5, color=fg, font="mono",
                 tracking=0.06)
    else:
        for gx in (x + 0.62, x + 1.18, x + 1.74):
            add_line(g, gx, y + 0.55, gx, y + 2.2, rgb("6E8FE0"), 0.45)
        for gy in (y + 0.9, y + 1.4, y + 1.9):
            add_line(g, x + 0.16, gy, x + w - 0.16, gy, rgb("6E8FE0"), 0.45)
        add_ellipse(g, x + 0.38, y + 0.62, 1.6, 1.35, line=fg, width=0.7, dash=DASH.DASH, rotation=-24)
        add_shape(g, x + w - 0.86, y + 0.6, 0.16, 0.16, fill=accent, rotation=-25)
        add_text(g, x + 0.12, y + 0.78, 1.9, 2.0, letter, size=150, color=fg, font="display",
                 bold=False, spacing=0.8, tracking=-0.03)
        add_shape(g, x + 0.18, y + 2.95, 0.55, 0.07, fill=accent)
        add_text(g, x + 0.18, y + 3.1, 1.95, 0.25, "03 / 字版", size=13, color=fg, font="heavy", bold=True)
        add_text(g, x + 0.18, y + 3.38, 1.95, 0.2, "轨道 / 定位 / 信号", size=7.5, color=fg, font="zh")
        add_text(g, x + 0.18, y + 3.6, 1.95, 0.2, "ORBIT / SIGNAL", size=6.5, color=fg, font="mono",
                 tracking=0.06)
    barcode(g, x + 0.18, y + 4.0, w - 0.36, fg)
    add_text(g, x + 0.18, y + 4.32, 1.8, 0.18, "SET 0" + str(idx + 1) + " / 03", size=6, color=fg,
             font="mono", tracking=0.05)
    g.rotation = (-2.4, 0.9, 2.2)[idx]
add_text(s, 4.75, 6.15, 7.96, 0.22, "PAPER + PLATE + TYPE / 500 × 700 DESIGN COORDINATES", size=8,
         color=MUTED, font="mono", tracking=0.04)
notes(s, "三张海报式卡片。每张用不同纸/墨/强调组合，但共享顶部标签、粗体大字、底部说明与条码的版式。三张卡片先各自组合（Group），再整体旋转 −2.4° / +0.9° / +2.2°；编辑时也先组合再旋转，否则元素会散开。卡片是原创几何和排版（没有使用 YHMX 的海报成图）；替换成自己的案例时也请保持这一结构。")

# ---------------------------------------------------------------------------
# Slide 7 - Process rail
# ---------------------------------------------------------------------------
s = add_slide(PAPER)
chrome(s, 7, "06 / PROCESS RAIL")
add_text(s, L, 1.0, 7.4, 0.65, "从纸面到发布", size=44, color=INK, font="heavy", bold=True, tracking=-0.03)
add_text(s, 8.4, 1.08, 4.3, 0.85, "把过程放到一条轨道上。每个节点只有一个动作、一个产出和一个检查点。",
         size=14, color=INK, font="zh", spacing=1.45)
rail_y = 3.35
add_line(s, L, rail_y, R, rail_y, INK, 1.0)
for i in range(49):
    xx = L + i * (R - L) / 48
    add_line(s, xx, rail_y, xx, rail_y + (0.1 if i % 4 == 0 else 0.05), RULE_STRONG, 0.5)
stages = [
    ("01", "PAPER", "纸面", "铺纸白、网格与留白，\n先让版心有呼吸。"),
    ("02", "STRUCTURE", "结构", "用细线、编号与刻度，\n搭出信息骨架。"),
    ("03", "SIGNAL", "信号", "把信号黄留给当前操作\n与关键读数。"),
    ("04", "PLATE", "印版", "拆成纸、图、字三版，\n逐版检查。"),
    ("05", "SHIP", "发布", "导出、补齐许可与署名，\n再发布。"),
]
centers = [L + (R - L) * (i + 0.5) / 5 for i in range(5)]
for i, (num, en, zh, body) in enumerate(stages):
    cx = centers[i]
    active = i == 2
    add_line(s, cx, 2.25, cx, 6.5, RULE, 0.5, DASH.DASH)
    add_text(s, cx - 0.95, 2.45, 1.9, 0.2, num + " / " + en, size=8.5,
             color=INK if active else MUTED, font="mono", align=PP_ALIGN.CENTER, tracking=0.05)
    if active:
        add_shape(s, cx - 0.28, 2.2, 0.56, 0.2, fill=YELLOW)
        add_text(s, cx - 0.28, 2.21, 0.56, 0.18, "NOW", size=7, color=INK, font="mono",
                 align=PP_ALIGN.CENTER, tracking=0.06)
    add_shape(s, cx - 0.07, rail_y - 0.07, 0.14, 0.14, fill=YELLOW if active else PAPER,
              line=INK, width=0.6)
    add_text(s, cx - 0.95, 3.56, 1.9, 0.2, "STEP " + num, size=8, color=MUTED, font="mono",
             align=PP_ALIGN.CENTER, tracking=0.05)
    add_text(s, cx - 1.0, 3.88, 2.0, 0.4, zh, size=24, color=INK, font="heavy", bold=True,
             align=PP_ALIGN.CENTER, tracking=-0.02)
    if active:
        add_shape(s, cx - 0.5, 4.38, 1.0, 0.05, fill=YELLOW)
    add_text(s, cx - 1.02, 4.62, 2.04, 0.9, body, size=12, color=INK, font="zh", spacing=1.4,
             align=PP_ALIGN.CENTER)
add_text(s, L, 6.55, 7.8, 0.22, "ONE VERB / ONE OUTPUT / ONE CHECK", size=8.5, color=MUTED, font="mono",
         tracking=0.05)
notes(s, "过程页。五个节点沿一条轨道分布，当前阶段用信号黄标记。可改成 4 或 6 个节点；保持节点等距、每个节点只有一个动作词和一句说明。")

# ---------------------------------------------------------------------------
# Slide 8 - Closing (dark)
# ---------------------------------------------------------------------------
s = add_slide(NIGHT, dark=True)
chrome(s, 8, "CLOSING / FIELD NOTES", dark=True)
add_text(s, L, 1.2, 5.2, 1.55, "谢谢", size=92, color=PAPER, font="heavy", bold=True, tracking=-0.04)
add_text(s, L, 2.85, 5.0, 0.25, "THANK YOU / END OF SHEET", size=10, color=YELLOW, font="mono",
         tracking=0.08)
add_text(s, L, 3.35, 4.35, 1.05, "把内容放回纸面。保留网格、留白与信号黄的方向性，其他都可以替换。",
         size=16, color=MUTED_D, font="zh", spacing=1.55)
add_shape(s, L, 4.75, 0.6, 0.06, fill=YELLOW)
add_text(s, L, 4.95, 4.0, 0.22, "NEXT STEP / CONTACT", size=8.5, color=MUTED_D, font="mono",
         tracking=0.06)
add_text(s, L, 5.28, 4.2, 0.6, "在这里放联系方式、二维码或下一步行动。", size=14, color=PAPER,
         font="zh")
add_button(s, L, 5.95, 1.9, 0.56, "回到开头 ↑", size=12)
# closing dial
cx, cy = 10.2, 3.55
add_ellipse(s, cx - 2.55, cy - 2.55, 5.1, 5.1, line=RULE_D, width=0.6, dash=DASH.DASH)
add_ellipse(s, cx - 2.2, cy - 2.2, 4.4, 4.4, line=rgb("8B9094"), width=0.75)
add_ellipse(s, cx - 1.55, cy - 1.55, 3.1, 3.1, line=RULE_D, width=0.5, dash=DASH.DASH)
add_ellipse(s, cx - 1.2, cy - 1.2, 2.4, 2.4, line=RULE_D, width=0.5)
add_ellipse(s, cx - 0.65, cy - 0.65, 1.3, 1.3, line=RULE_D, width=0.5)
add_line(s, cx - 2.55, cy, cx + 2.55, cy, RULE_D, 0.5, DASH.DASH)
add_line(s, cx, cy - 2.55, cx, cy + 2.55, RULE_D, 0.5, DASH.DASH)
tick_ring(s, cx, cy, 2.2, rgb("6E7377"), major_color=DIM_D)
add_ellipse(s, cx - 2.7, cy - 1.0, 5.4, 2.0, line=DIM_D, width=0.8, dash=DASH.DASH, rotation=-28)
add_ellipse(s, cx - 2.54, cy - 0.9, 5.08, 1.8, line=RULE_D, width=0.5, dash=DASH.DASH, rotation=-28)
add_ellipse(s, cx, cy - 1.94, 1.24, 1.24, fill=YELLOW)
add_line(s, cx, cy, cx, cy - 2.0, YELLOW, 1.75)
add_ellipse(s, cx - 0.045, cy - 2.045, 0.09, 0.09, fill=YELLOW)
add_line(s, cx, cy, cx - 1.25, cy - 1.25, DIM_D, 0.75)
add_ellipse(s, cx - 1.3, cy - 1.3, 0.1, 0.1, fill=NIGHT, line=PAPER, width=0.75)
add_shape(s, cx - 1.05, cy + 1.52, 2.1, 0.46, fill=NIGHT)
add_text(s, cx - 1.05, cy + 1.54, 2.1, 0.4, "继续记录", size=20, color=PAPER, font="heavy", bold=True,
         align=PP_ALIGN.CENTER)
add_text(s, cx - 1.05, cy + 1.99, 2.1, 0.22, "KEEP NOTES / 08", size=8.5, color=MUTED_D, font="mono",
         align=PP_ALIGN.CENTER, tracking=0.06)
add_text(s, 7.85, 0.94, 1.5, 0.2, "AZ 000°", size=8.5, color=MUTED_D, font="mono", tracking=0.06)
add_text(s, 10.75, 0.94, 1.8, 0.2, "EL 027°", size=8.5, color=MUTED_D, font="mono", align=PP_ALIGN.RIGHT,
         tracking=0.06)
add_text(s, 7.85, 6.55, 4.8, 0.2, "GRID 12 / GUTTER 14", size=8.5, color=MUTED_D, font="mono",
         tracking=0.06)
add_text(s, 10.35, 6.55, 2.2, 0.2, "SHEET 08 / 08", size=8.5, color=MUTED_D, font="mono",
         align=PP_ALIGN.RIGHT, tracking=0.06)
notes(s, "收尾页。保留大字、黄色标记与右侧观测转盘；替换为你的结论、致谢与联系方式。整套模板的图片来源仅为原创几何与排版；如接入你的图片，请确认你有权使用并标注来源。")

# core properties
prs.core_properties.title = "YHMX-inspired Field Notes — PPT template"
prs.core_properties.author = "YHMX-inspired design system"
prs.core_properties.subject = "A paper / ink / signal-yellow editorial slide system"
prs.core_properties.keywords = "YHMX, PPT, presentation, design system, editorial, industrial cartography"
prs.core_properties.comments = "Original geometry and layout inspired by the YHMX visual language. No YHMX artwork or branding is included."

# Skill hard rule: every slide, including the cover and closing, uses Morph.
apply_morph_all(prs)
OUT.parent.mkdir(parents=True, exist_ok=True)
prs.save(str(OUT))
print(f"Saved {OUT} ({OUT.stat().st_size:,} bytes, {len(prs.slides)} slides, Morph on all)")
