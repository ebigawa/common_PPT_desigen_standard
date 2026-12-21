# -*- coding: utf-8 -*-
"""Shared helpers for the unified A-palette 'Field Terminal' B direction.

Palette: paper / ink / signal yellow + restrained cobalt. Geometry: dials,
ticks, orbits, rules, triangles, arcs. No rotated/cut-corner card collage.
All graphics are original; no game assets.
"""
from pathlib import Path
import math
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE as DASH
from pptx.oxml.ns import qn
from lxml import etree

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent
ICONS = ASSETS / "endfield-icons"

def rgb(h):
    h = h.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))

PAPER = rgb("F5F5F3"); INK = rgb("171819"); YELLOW = rgb("E9DD3E"); MUTED = rgb("777A7D")
WHITE = rgb("FFFFFF"); CREAM = rgb("F3F2E9")
# Preferred steel blues (from the supplied reference): #50798F / #6694AE.
STEEL = rgb("50798F"); STEEL_LT = rgb("6694AE"); STEEL_SIGNAL = rgb("79AAC3"); STEEL_DK = rgb("2E4C5E")
YELLOW_BRIGHT = rgb("FFEF00")
COBALT = STEEL  # backward-compatible alias for the old accent token
RULE_L = rgb("C9CAC6"); RULE_D = rgb("666B66"); MUTED_D = rgb("BCC1BA")
RULE_S = rgb("AFC3CC"); MUTED_S = rgb("D8E2E4")
FIELD_YELLOW = rgb("E9DD3E")
FONTS = {
    "display": ("Arial Black", "Microsoft YaHei"),
    "heavy": ("Arial Black", "Microsoft YaHei"),
    "zh": ("Arial", "Microsoft YaHei"),
    "mono": ("Consolas", "Microsoft YaHei"),
}
M = 0.62
R = 13.333 - 0.62
TOP = 0.34

def new_prs():
    from pptx import Presentation
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs

def set_ea(run, ea):
    rPr = run._r.get_or_add_rPr()
    ea_el = rPr.find(qn("a:ea"))
    if ea_el is None:
        ea_el = etree.SubElement(rPr, qn("a:ea"))
        latin = rPr.find(qn("a:latin"))
        if latin is not None:
            latin.addnext(ea_el)
    ea_el.set("typeface", ea)

def add_text(parent, x, y, w, h, text, size=14, color=INK, font="zh", bold=False,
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

def add_line(parent, x1, y1, x2, y2, color=INK, width=0.75, dash=None, name=None):
    s = parent.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    if name:
        s.name = name
    s.line.color.rgb = color
    s.line.width = Pt(width)
    if dash is not None:
        s.line.dash_style = dash
    s.shadow.inherit = False
    return s

def set_fill_alpha(shape, alpha):
    solid = shape.fill._xPr.find(qn("a:solidFill"))
    if solid is None:
        return
    srgb = solid.find(qn("a:srgbClr"))
    if srgb is None:
        return
    for a in srgb.findall(qn("a:alpha")):
        srgb.remove(a)
    el = etree.SubElement(srgb, qn("a:alpha"))
    el.set("val", str(int(max(0, min(1, alpha)) * 100000)))

def add_shape(parent, x, y, w, h, shape=MSO_SHAPE.RECTANGLE, fill=None, line=None, width=0.75,
              dash=None, rotation=0, name=None, alpha=None):
    s = parent.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        s.name = name
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
        if alpha is not None:
            set_fill_alpha(s, alpha)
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

def add_oval(parent, x, y, w, h, fill=None, line=None, width=0.75, dash=None, name=None, alpha=None, rotation=0):
    return add_shape(parent, x, y, w, h, shape=MSO_SHAPE.OVAL, fill=fill, line=line, width=width,
                     dash=dash, name=name, alpha=alpha, rotation=rotation)

def add_poly(parent, pts, fill=None, line=None, width=0.75, close=True, dash=None, name=None, alpha=None):
    pts = [(float(x), float(y)) for x, y in pts]
    b = parent.shapes.build_freeform(Inches(pts[0][0]), Inches(pts[0][1]))
    b.add_line_segments([(Inches(x), Inches(y)) for x, y in pts[1:]], close=close)
    s = b.convert_to_shape()
    if name:
        s.name = name
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
        if alpha is not None:
            set_fill_alpha(s, alpha)
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(width)
        if dash is not None:
            s.line.dash_style = dash
    s.shadow.inherit = False
    return s

def add_icon(parent, name, x, y, size, variant=""):
    return parent.shapes.add_picture(str(ICONS / f"{name}{variant}.png"), Inches(x), Inches(y), Inches(size), Inches(size))

def new_slide(prs, field="paper", texture=True, bg_image=None):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    if bg_image:
        s.shapes.add_picture(str(ASSETS / bg_image), 0, 0, width=prs.slide_width, height=prs.slide_height)
        return s
    bg = {"paper": PAPER, "ink": INK, "yellow": FIELD_YELLOW, "cream": CREAM, "cobalt": COBALT, "steel": STEEL}.get(field, PAPER)
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = bg
    if texture:
        tex = {"paper": "dots-light.png", "ink": "dots-dark.png"}.get(field)
        if tex:
            s.shapes.add_picture(str(ASSETS / "textures" / tex), 0, 0, width=prs.slide_width, height=prs.slide_height)
    return s

def chrome(slide, page, label, dark=False, total=8, footer_left="FIELD TERMINAL / STUDY ONLY · NO GAME ASSETS",
           footer_right="纸面 · 信号黄 · 钢蓝", steel=False):
    fg = PAPER if dark else INK
    muted = MUTED_S if steel else (MUTED_D if dark else MUTED)
    rule = RULE_S if steel else (RULE_D if dark else RULE_L)
    add_text(slide, M, TOP, 8.2, 0.2, label, size=9, color=fg, font="mono", tracking=0.08)
    add_text(slide, R - 4.0, TOP, 4.0, 0.2, f"SHEET {page:02d} / {total:02d}", size=9, color=fg, font="mono",
             align=PP_ALIGN.RIGHT, tracking=0.08)
    add_line(slide, M, 0.69, R, 0.69, rule, 0.7)
    add_line(slide, M, 7.14, R, 7.14, rule, 0.5)
    add_text(slide, M, 7.2, 7.0, 0.17, footer_left, size=7, color=muted, font="mono", tracking=0.06)
    add_text(slide, R - 3.0, 7.2, 3.0, 0.17, footer_right, size=7.5, color=muted, font="zh", align=PP_ALIGN.RIGHT)

def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text

def ticks(slide, cx, cy, r1, r2, n=72, color=INK, width=0.55, major_every=6, major_len=0.10, minor_len=0.055):
    for i in range(n):
        a = math.radians(i * 360 / n - 90)
        rr2 = r2 + (major_len if i % major_every == 0 else minor_len)
        add_line(slide, cx + math.cos(a) * r1, cy + math.sin(a) * r1, cx + math.cos(a) * rr2, cy + math.sin(a) * rr2,
                 color, width)

def model_stage(slide, cx, cy, disc_r=2.28, ring_r=2.48, tick_r1=2.49, tick_r2=2.55, sun_r=1.575,
                model_w=3.98, palette="paper", orbit=True, pointer=True, sun=True, draw_model=True):
    """A clean circular stage: orbit, ink disc, tick ring, signal-yellow sun and 3D model."""
    if orbit:
        add_oval(slide, cx - 2.4, cy - 1.15, 4.8, 2.3, line=COBALT, width=0.85, rotation=-18)
    add_oval(slide, cx - disc_r, cy - disc_r, disc_r * 2, disc_r * 2, fill=INK)
    add_oval(slide, cx - ring_r, cy - ring_r, ring_r * 2, ring_r * 2, line=INK, width=1.1)
    ticks(slide, cx, cy, tick_r1, tick_r2, 72, INK, 0.55)
    if sun:
        add_oval(slide, cx - sun_r, cy - 1.9, sun_r * 2, sun_r * 2, fill=YELLOW)
    if draw_model:
        mh = model_w * 1167 / 1538
        slide.shapes.add_picture(str(ASSETS / "endfield-model.png"), Inches(cx - model_w / 2), Inches(cy + 0.24 - mh / 2),
                                 Inches(model_w), Inches(mh))
    if pointer:
        add_poly(slide, [(cx - 0.25, cy - 2.82), (cx + 0.25, cy - 2.82), (cx, cy - 2.50)], fill=COBALT)

def add_loading_arc(slide, cx, cy, size=4.4, kind="68"):
    path = ASSETS / ("loading-arc.png" if kind == "68" else "loading-ring.png")
    slide.shapes.add_picture(str(path), Inches(cx - size / 2), Inches(cy - size / 2), Inches(size), Inches(size))

def add_badge(slide, x, y, d, text, fill=CREAM, color=INK, size=8.5, line=INK):
    add_oval(slide, x, y, d, d, fill=fill, line=line, width=0.7)
    add_text(slide, x, y + 0.01, d, d - 0.02, text, size=size, color=color, font="mono", align=PP_ALIGN.CENTER,
             anchor=MSO_ANCHOR.MIDDLE, tracking=0.02)
