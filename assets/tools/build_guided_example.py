# -*- coding: utf-8 -*-
"""Worked guided-design example: FIELD TERMINAL / 现场终端.

Eight-page mini-talk that demonstrates:
- guided brief (page 2),
- steel blue as a designed field (page 3, native layered recipe),
- designed reference backgrounds (pages 1/4/7),
- soft-yellow paper mode (pages 2/5/8),
- a name-stable Morph continuity chain on every page.

Every slide gets PowerPoint Morph (by object, 0.7 s).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from b_common import *
from morph_transition import apply_morph_all

OUT = ASSETS / "guided-example.pptx"
prs = new_prs()
TOTAL = 8
FULL_W, FULL_H = 13.333, 7.5


def field_slide(field):
    """Native full-page field shape + slide background; designed layers go on top."""
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg = {"paper": PAPER, "steel": STEEL, "yellow": FIELD_YELLOW}[field]
    s.background.fill.solid(); s.background.fill.fore_color.rgb = bg
    add_shape(s, -0.02, -0.02, FULL_W + 0.04, FULL_H + 0.04, fill=bg, name="!!field")
    if field == "paper":
        s.shapes.add_picture(str(ASSETS / "textures" / "dots-light.png"), 0, 0, width=prs.slide_width, height=prs.slide_height)
    return s


def star_pts(cx, cy, r):
    inner = r * 0.20
    return [(cx, cy - r), (cx + inner, cy - inner), (cx + r, cy), (cx + inner, cy + inner),
            (cx, cy + r), (cx - inner, cy + inner), (cx - r, cy), (cx - inner, cy - inner)]


def ring_ticks(cx, cy, r1, r2, n=72, color=CREAM, major_every=6):
    for i in range(n):
        a = math.radians(i * 360 / n - 90)
        rr2 = r2 + (0.1 if i % major_every == 0 else 0.055)
        add_line(s, cx + math.cos(a) * r1, cy + math.sin(a) * r1, cx + math.cos(a) * rr2, cy + math.sin(a) * rr2, color, 0.55)


def page_label(s, page, label, dark=False, steel=False, right="纸面 · 软黄 · 钢蓝"):
    chrome(s, page, label, dark=dark, steel=steel, total=TOTAL,
           footer_left="GUIDED EXAMPLE / FIELD TERMINAL", footer_right=right)


# =====================================================================
# 01 — COVER (designed steel field + ink disc + model)
# =====================================================================
s = field_slide("steel")
s.shapes.add_picture(str(ASSETS / "steel-bg-bauhaus.jpg"), 0, 0, width=prs.slide_width, height=prs.slide_height)
cx, cy = 10.38, 3.85
add_oval(s, cx - 2.4, cy - 1.15, 4.8, 2.3, line=CREAM, width=0.85, rotation=-18, name="!!orbit")
add_oval(s, cx - 2.28, cy - 2.28, 4.56, 4.56, fill=INK, name="!!disc")
add_oval(s, cx - 2.48, cy - 2.48, 4.96, 4.96, line=CREAM, width=1.0)
for i in range(72):
    a = math.radians(i * 5 - 90)
    r1 = 2.49; r2 = 2.60 if i % 6 == 0 else 2.55
    add_line(s, cx + math.cos(a) * r1, cy + math.sin(a) * r1, cx + math.cos(a) * r2, cy + math.sin(a) * r2, CREAM, 0.55)
s.shapes.add_picture(str(ASSETS / "endfield-model.png"), Inches(cx - 1.99), Inches(cy - 1.27), Inches(3.98), Inches(3.02))
page_label(s, 1, "GUIDED DESIGN / STEEL FIELD", dark=True, steel=True, right="钢蓝场 · 奶油 · 墨")
add_text(s, M, 0.98, 5.6, 0.18, "YHMX × ENDFIELD / GUIDED DESIGN", size=8.5, color=YELLOW, font="mono", tracking=0.12)
add_text(s, 0.58, 1.15, 7.4, 1.85, "FIELD\nTERMINAL", size=92, color=CREAM, font="display", bold=False, spacing=0.86, tracking=-0.04, name="!!title")
add_shape(s, 0.62, 3.22, 6.0, 0.11, fill=CREAM)
add_shape(s, 0.60, 3.40, 2.35, 0.72, fill=CREAM)
add_text(s, 0.79, 3.41, 2.05, 0.69, "现场终端", size=36, color=INK, font="heavy", bold=True, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, M, 4.40, 6.0, 0.32, "界面、加载与空间的视觉研究", size=13.0, color=CREAM, font="zh", spacing=1.3)
notes(s, "Cover. Steel field is a designed composition (Bauhaus grid/arcs/slices + a named ink disc + cream orbit + model), not a flat fill. Anchors for the Morph chain: !!field, !!title, !!disc, !!orbit. Next page: the title shrinks, the ink disc becomes a soft-yellow 04 disc, the orbit turns ink.")

# =====================================================================
# 02 — GUIDED DESIGN / FOUR QUESTIONS
# =====================================================================
s = field_slide("paper")
cx, cy = 10.25, 3.85
add_oval(s, cx - 2.6, cy - 1.2, 5.2, 2.4, line=INK, width=0.85, rotation=-15, name="!!orbit")
add_oval(s, cx - 2.35, cy - 2.35, 4.7, 4.7, fill=YELLOW, name="!!disc")
add_text(s, cx - 1.6, cy - 1.15, 3.2, 1.5, "04", size=126, color=INK, font="display", bold=False, align=PP_ALIGN.CENTER, spacing=0.8)
add_text(s, cx - 1.1, cy + 0.45, 2.2, 0.18, "QUESTIONS / ONE BRIEF", size=7.0, color=INK, font="mono", align=PP_ALIGN.CENTER, tracking=0.08)
page_label(s, 2, "GUIDED DESIGN / G1–G3")
add_text(s, M, 0.94, 6.4, 0.17, "ASK FIRST / THEN DESIGN", size=8.5, color=STEEL, font="mono", tracking=0.12)
add_text(s, 0.58, 1.12, 7.0, 0.72, "先问，再做", size=44, color=INK, font="heavy", bold=True, spacing=0.95, tracking=-0.02, name="!!title")
add_text(s, M, 1.88, 6.0, 0.32, "把不确定，变成四个可回答的问题", size=13.5, color=INK, font="zh", spacing=1.3)
qs = [
    ("01", "场合与目标", "设计团队内部分享：让人理解系统，也敢用模板"),
    ("02", "听众与改变", "设计 / 产品 / 市场：从看风格，转向会取舍"),
    ("03", "内容基础", "已有研究、模板与模式例图；案例数据待补"),
    ("04", "硬约束", "8 页、中文、全篇平滑、钢蓝必须有设计"),
]
y = 2.48
for num, head, body in qs:
    add_text(s, M, y, 0.38, 0.2, num, size=8.0, color=STEEL, font="mono", tracking=0.06)
    add_text(s, M + 0.48, y - 0.03, 5.6, 0.25, head, size=12.0, color=INK, font="heavy", bold=True)
    add_text(s, M + 0.48, y + 0.27, 5.8, 0.28, body, size=9.6, color=INK, font="zh", spacing=1.3)
    add_line(s, M, y + 0.66, 6.5, y + 0.66, RULE_L, 0.4)
    y += 0.79
add_text(s, M, 6.35, 6.1, 0.2, "G1 探索  →  G2 方向  →  G3 故事板", size=7.4, color=INK, font="mono", tracking=0.07)
notes(s, "Guided page. The four questions the agent asks before building: occasion/goal, audience/change, content/materials, hard constraints. The answers become the brief: internal design share; design/product/marketing audience; existing research/templates; 8 pages, Chinese, all-slide Morph, designed steel. The soft-yellow 04 disc is the same !!disc object that was the ink disc on the cover.")

# =====================================================================
# 03 — STEEL IS A COMPOSITION (native designed steel field)
# =====================================================================
s = field_slide("steel")
s.shapes.add_picture(str(ASSETS / "textures" / "dots-light.png"), 0, 0, width=prs.slide_width, height=prs.slide_height)
# layered native steel field
add_shape(s, 0, 0, 3.4, 7.5, fill=STEEL_DK, alpha=0.32, name="Steel dark panel")
add_shape(s, 9.8, 0, 3.6, 7.5, fill=STEEL_LT, alpha=0.20, name="Steel light panel")
add_poly(s, [(9.0, 0), (10.8, 0), (9.2, 2.3), (7.5, 2.3)], fill=INK, alpha=0.32, name="Deep slice")
for x in [0.9, 1.8, 2.7, 3.6, 4.5, 5.4, 6.3, 7.2, 8.1, 9.0, 9.9, 10.8, 11.7, 12.6]:
    add_line(s, x, 0, x, 7.5, rgb("6E96AB"), 0.35)
for yy in [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0]:
    add_line(s, 0, yy, FULL_W, yy, rgb("6E96AB"), 0.35)
add_text(s, -0.3, 3.55, 9.0, 2.7, "STEEL", size=224, color=rgb("6B94A8"), font="display", bold=False, spacing=0.82)
add_oval(s, 5.6, -2.2, 10.6, 8.4, line=CREAM, width=1.8, rotation=-15)
add_oval(s, 7.0, -0.9, 7.8, 6.4, line=STEEL_LT, width=4.0, rotation=-15)
add_poly(s, star_pts(11.92, 1.28, 0.16), fill=CREAM)
# disc / orbit anchor
cx, cy = 10.35, 3.82
add_oval(s, cx - 2.75, cy - 1.35, 5.5, 2.7, line=CREAM, width=0.85, rotation=-18, name="!!orbit")
add_oval(s, cx - 2.22, cy - 2.22, 4.44, 4.44, fill=CREAM, line=INK, width=1.2, name="!!disc")
add_poly(s, [(cx + 1.0, cy - 2.25), (cx + 2.1, cy - 2.25), (cx + 0.35, cy + 2.25), (cx - 0.75, cy + 2.25)], fill=STEEL_LT, alpha=0.45)
add_poly(s, star_pts(cx + 1.15, cy - 1.0, 0.14), fill=INK)
page_label(s, 3, "STEEL DESIGN / BUILT, NOT FILLED", dark=True, steel=True, right="钢蓝场 · 幽灵字 · 奶油弧")
add_text(s, M, 0.94, 6.4, 0.17, "STEEL / DESIGNED FIELD", size=8.5, color=YELLOW, font="mono", tracking=0.12)
add_text(s, 0.58, 1.12, 8.0, 0.72, "钢蓝不是底色", size=44, color=CREAM, font="heavy", bold=True, spacing=0.95, tracking=-0.02, name="!!title")
add_text(s, M, 1.92, 5.9, 0.75, "它是一张构图：场色、幽灵字、奶油轨道、网格/半调、深蓝切片，至少叠三层。", size=13.5, color=CREAM, font="zh", spacing=1.45)
items = [
    ("01", "底层场色", "主钢蓝 + 浅层 + 深层的块面与切片"),
    ("02", "幽灵字与网格", "低对比大字和细网格托住版面"),
    ("03", "弧线、星与切片", "奶油轨道把视线带向主体"),
]
y = 3.25
for num, head, body in items:
    add_text(s, M, y, 0.4, 0.2, num, size=8.0, color=YELLOW, font="mono", tracking=0.06)
    add_text(s, M + 0.5, y - 0.02, 5.3, 0.22, head, size=11.5, color=CREAM, font="heavy", bold=True)
    add_text(s, M + 0.5, y + 0.26, 5.2, 0.22, body, size=9.2, color=CREAM, font="zh", spacing=1.3)
    y += 0.74
notes(s, "Steel field built natively: !!field + dark/light steel panels + deep ink slice + ghost 'STEEL' + fine grid + cream orbit + star + a cream !!disc with steel-light slice. The rule: large steel fields must be designed, not a flat solid fill. This page is the proof; the raster steel-bg options on other pages are prebuilt designed fields. Morph: !!disc cream; !!orbit cream; !!title; !!field steel.")

# =====================================================================
# 04 — THE SYMBOLS (designed steel field + 24-icon dial)
# =====================================================================
s = field_slide("steel")
s.shapes.add_picture(str(ASSETS / "steel-bg-icons.jpg"), 0, 0, width=prs.slide_width, height=prs.slide_height)
cx, cy = 9.95, 4.05
add_oval(s, cx - 2.45, cy - 1.15, 4.9, 2.3, line=CREAM, width=0.8, rotation=-18, name="!!orbit")
add_oval(s, cx - 2.25, cy - 2.25, 4.5, 4.5, fill=INK, name="!!disc")
add_oval(s, cx - 2.48, cy - 2.48, 4.96, 4.96, line=CREAM, width=0.8)
for i in range(72):
    a = math.radians(i * 5 - 90)
    r1 = 2.49; r2 = 2.60 if i % 6 == 0 else 2.55
    add_line(s, cx + math.cos(a) * r1, cy + math.sin(a) * r1, cx + math.cos(a) * r2, cy + math.sin(a) * r2, rgb("DCE5E6"), 0.5)
outer = ["signal", "orbit", "layers", "lens", "map", "cube", "compass", "book", "shield", "terminal", "waveform", "battery", "tool", "download", "lock"]
inner = ["chevrons", "plus", "warning", "message", "sun", "flag", "node", "bolt"]
for i, name in enumerate(outer):
    a = math.radians(-90 + i * 360 / len(outer))
    add_icon(s, name, cx + math.cos(a) * 1.98 - 0.22, cy + math.sin(a) * 1.98 - 0.22, 0.44, "")
for i, name in enumerate(inner):
    a = math.radians(-90 + 22.5 + i * 360 / len(inner))
    add_icon(s, name, cx + math.cos(a) * 1.10 - 0.21, cy + math.sin(a) * 1.10 - 0.21, 0.42, "")
add_oval(s, cx - 0.52, cy - 0.52, 1.04, 1.04, fill=YELLOW)
add_icon(s, "target", cx - 0.33, cy - 0.33, 0.66, "-ink")
page_label(s, 4, "ICON SYSTEM / 24 GLYPHS", dark=True, steel=True, right="钢蓝场 · 白 / 软黄")
add_text(s, M, 0.94, 6.4, 0.17, "FIELD TERMINAL / ICON DIAL", size=8.5, color=YELLOW, font="mono", tracking=0.12)
add_text(s, 0.58, 1.12, 7.0, 0.72, "一套符号", size=44, color=CREAM, font="heavy", bold=True, spacing=0.95, tracking=-0.02, name="!!title")
add_text(s, M, 1.95, 4.6, 0.62, "24 枚原创符号；白是默认，软黄标记当前。", size=12.5, color=CREAM, font="zh", spacing=1.4)
rules = [
    ("01", "网格与线宽", "48 grid / 2.4 stroke"),
    ("02", "显示尺寸", "44 / 32 / 24 px"),
    ("03", "状态", "白 = 默认；软黄 = 当前"),
]
y = 2.85
for num, head, body in rules:
    add_text(s, M, y, 0.4, 0.2, num, size=8.0, color=YELLOW, font="mono", tracking=0.06)
    add_text(s, M + 0.5, y - 0.02, 4.2, 0.22, head, size=11.2, color=CREAM, font="heavy", bold=True)
    add_text(s, M + 0.5, y + 0.26, 4.2, 0.22, body, size=9.0, color=CREAM, font="mono")
    y += 0.72
add_text(s, 7.25, 6.72, 2.2, 0.16, "WHITE / DEFAULT", size=6.6, color=CREAM, font="mono", tracking=0.06)
add_text(s, 9.45, 6.72, 2.2, 0.16, "SOFT YELLOW / CURRENT", size=6.6, color=YELLOW, font="mono", tracking=0.06)
notes(s, "Icon page on a prebuilt designed steel field (steel-bg-icons). The ink dial is the same !!disc anchor; the outer orbit is !!orbit. 24 original glyphs: 15 outer + 8 inner + 1 active. Active state is the soft-yellow signal, not the steel field. Next page: the dial becomes the cream sun behind the transition frames; page field becomes soft yellow.")

# =====================================================================
# 05 — FOUR FRAMES / SOFT YELLOW
# =====================================================================
s = field_slide("yellow")
cx, cy = 10.85, 3.3
add_oval(s, 7.6, 1.1, 6.2, 3.9, line=INK, width=0.8, rotation=-14, name="!!orbit")
add_oval(s, cx - 2.35, cy - 2.35, 4.7, 4.7, fill=CREAM, name="!!disc")
page_label(s, 5, "TRANSITION / FOUR FRAMES", right="软黄场 · 墨 · 奶油")
add_text(s, M, 0.94, 6.4, 0.17, "TRANSITION / MOTION GRAMMAR", size=8.5, color=INK, font="mono", tracking=0.12)
add_text(s, 0.58, 1.12, 7.0, 0.72, "换场", size=44, color=INK, font="heavy", bold=True, spacing=0.95, tracking=-0.02, name="!!title")
add_text(s, 10.55, 0.98, 2.1, 0.18, "TIMING / 300–800 ms", size=7.0, color=INK, font="mono", align=PP_ALIGN.RIGHT, tracking=0.06)
cy_circles = 3.05
add_line(s, 1.1, cy_circles, 12.15, cy_circles, INK, 0.7)
for x in (3.58, 6.58, 9.58):
    add_poly(s, [(x, cy_circles - 0.10), (x, cy_circles + 0.10), (x + 0.18, cy_circles)], fill=INK)
frames = [
    ("scene-circle-a.png", "01 / SCENE A", "KEY ART", "加载屏 / 主视觉"),
    ("scene-circle-b.png", "02 / MASK", "REVEAL", "遮罩开合"),
    ("scene-circle-c.png", "03 / GLITCH", "CAPTURE", "抓屏 + 块状故障"),
    ("scene-circle-d.png", "04 / HUD B", "READY", "下一场景 / 落点"),
]
for i, ((fn, en, sub, zh), x) in enumerate(zip(frames, [2.25, 5.15, 8.05, 10.95])):
    add_text(s, x - 1.4, 1.74, 2.8, 0.2, en + " / " + sub, size=7.2, color=INK, font="mono", align=PP_ALIGN.CENTER, tracking=0.08)
    s.shapes.add_picture(str(ASSETS / fn), Inches(x - 1.12), Inches(cy_circles - 1.12), Inches(2.24), Inches(2.24))
    add_text(s, x - 1.35, 4.28, 2.7, 0.24, zh, size=9.2, color=INK, font="heavy", bold=True, align=PP_ALIGN.CENTER, spacing=1.0)
add_line(s, M, 6.40, R, 6.40, INK, 0.45)
add_text(s, M, 6.52, 11.9, 0.24, "先给结果，再给细节；静态帧也要成立", size=9.0, color=INK, font="zh", spacing=1.2)
notes(s, "Soft-yellow transition page. Four circular frames (scene / mask / glitch / HUD B) come from original assets. The cream !!disc and ink !!orbit continue from the icon dial; the page field morphs to soft yellow. Titles and caption remain unpunctuated; no detailed subtitle. Next page: the cream sun becomes the ink 3D stage; field becomes the paper page.")

# =====================================================================
# 06 — MODEL IS THE EVIDENCE
# =====================================================================
s = field_slide("paper")
cx, cy = 4.05, 3.85
add_oval(s, cx - 2.4, cy - 1.15, 4.8, 2.3, line=STEEL, width=0.85, rotation=-18, name="!!orbit")
add_oval(s, cx - 2.28, cy - 2.28, 4.56, 4.56, fill=INK, name="!!disc")
add_oval(s, cx - 2.48, cy - 2.48, 4.96, 4.96, line=INK, width=1.0)
for i in range(72):
    a = math.radians(i * 5 - 90)
    r1 = 2.49; r2 = 2.60 if i % 6 == 0 else 2.55
    add_line(s, cx + math.cos(a) * r1, cy + math.sin(a) * r1, cx + math.cos(a) * r2, cy + math.sin(a) * r2, INK, 0.55)
s.shapes.add_picture(str(ASSETS / "endfield-model.png"), Inches(cx - 1.99), Inches(cy - 1.27), Inches(3.98), Inches(3.02))
page_label(s, 6, "3D MODEL / NATIVE GLB")
add_text(s, 6.95, 0.94, 5.0, 0.17, "MODEL / NATIVE IN PPT", size=8.5, color=STEEL, font="mono", tracking=0.12)
add_text(s, 6.95, 1.12, 5.8, 1.15, "模型是证据", size=44, color=INK, font="heavy", bold=True, spacing=0.95, tracking=-0.02, name="!!title")
add_shape(s, 6.97, 2.0, 1.8, 0.10, fill=YELLOW)
add_text(s, 6.95, 2.25, 5.45, 0.62, "原生 3D，不是截图；两页同名模型 + 不同旋转 + 平滑。", size=11.0, color=INK, font="zh", spacing=1.4)
items = [
    ("01", "插入 / INSERT", "GLB 直接嵌入；也支持 FBX / OBJ / PLY 等格式。"),
    ("02", "视角 / VIEW", "编辑时旋转；放映时用 Morph 或 3D 动画。"),
    ("03", "回退 / FALLBACK", "Web / PDF 旧版可能只显示静帧；保留 PNG。"),
]
y = 3.12
for num, head, body in items:
    add_text(s, 6.95, y, 0.36, 0.2, num, size=7.8, color=STEEL, font="mono", tracking=0.06)
    add_text(s, 7.38, y - 0.02, 4.8, 0.22, head, size=11.0, color=INK, font="heavy", bold=True)
    add_text(s, 7.38, y + 0.27, 5.0, 0.32, body, size=9.1, color=INK, font="zh", spacing=1.35)
    y += 0.84
add_line(s, 6.97, 6.36, 12.45, 6.36, INK, 0.45)
add_text(s, 6.97, 6.46, 5.6, 0.32, "ORIGINAL MODEL / field-terminal.glb\nDEMO: slide-3d-model-demo.pptx", size=6.8, color=MUTED, font="mono", spacing=1.35, tracking=0.04)
notes(s, "Paper 3D page. The same !!disc is the ink stage; !!orbit turns steel; !!title moves to the right column. Native GLB + Morph is verified in slide-3d-model-demo.pptx; here the PNG fallback is used. Only one 3D object; no fake interactions; fallback always stated.")

# =====================================================================
# 07 — BOUNDARY / DESIGNED STEEL
# =====================================================================
s = field_slide("steel")
s.shapes.add_picture(str(ASSETS / "steel-bg-scope.jpg"), 0, 0, width=prs.slide_width, height=prs.slide_height)
cx, cy, rr = 10.05, 4.15, 2.25
add_oval(s, cx - 2.7, cy - 1.45, 5.4, 2.9, line=CREAM, width=0.8, rotation=-13, name="!!orbit")
add_oval(s, cx - rr, cy - rr, rr * 2, rr * 2, fill=CREAM, name="!!disc")
page_label(s, 7, "STUDY SCOPE / BOUNDARY", dark=True, steel=True, right="钢蓝场 · 奶油 · 墨")
add_text(s, M, 0.94, 4.2, 0.17, "STUDY SCOPE / WHAT LEAVES", size=8.5, color=YELLOW, font="mono", tracking=0.12)
add_text(s, 0.58, 1.12, 8.0, 0.72, "只带走方法", size=44, color=CREAM, font="heavy", bold=True, spacing=0.95, tracking=-0.02, name="!!title")
metrics = [
    ("23,260", "UI IMAGES / 界面图", "来自 17,819 个 UI 图像包；4,237 图标、69 加载主视觉。", 0.62, 2.35, CREAM),
    ("4,237", "ICONS / 图标", "白色 + 软黄 + 墨色三套状态；48 网格、2.4 描边。", 3.55, 2.35, CREAM),
    ("69", "LOADING KEY ART / 加载主视觉", "68 张 2640×1920 + 1 张 2340×1440；仅研究构图与色彩角色。", 0.62, 4.5, CREAM),
    ("0", "GAME ASSETS / 交付包内游戏素材", "不打包原图、Logo、角色、字体、模型与界面。", 3.55, 4.5, YELLOW),
]
for num, label, body, x, y, col in metrics:
    add_text(s, x, y - 0.12, 2.8, 0.14, "—", size=8, color=rgb("8FB1BF"), font="mono")
    add_text(s, x, y + 0.08, 2.85, 0.78, num, size=44, color=col, font="display", bold=False, spacing=0.8, tracking=-0.02)
    add_text(s, x, y + 0.80, 2.85, 0.24, label, size=8.0, color=CREAM, font="heavy", bold=True, tracking=0.01)
    add_text(s, x, y + 1.08, 2.8, 0.5, body, size=7.8, color=MUTED_S, font="zh", spacing=1.35)
add_text(s, cx - 1.45, cy - 1.68, 2.9, 0.18, "BOUNDARY / 边界", size=7.2, color=STEEL, font="mono", align=PP_ALIGN.CENTER, tracking=0.10)
add_text(s, cx - 1.32, cy - 1.30, 2.64, 0.42, "解包只用于学习", size=19, color=INK, font="heavy", bold=True, align=PP_ALIGN.CENTER, spacing=0.95)
add_text(s, cx - 1.42, cy - 0.75, 2.84, 0.9, "读取本机客户端，观察界面、图标、加载与过渡；\n不提取游戏资产进入任何交付物", size=9.0, color=INK, font="zh", align=PP_ALIGN.CENTER, spacing=1.4)
add_text(s, cx - 1.32, cy + 0.36, 2.64, 0.9, "0 张原图\n0 个官方 Logo / 字体 / 模型\n0 段游戏动画", size=9.0, color=INK, font="heavy", bold=True, align=PP_ALIGN.CENTER, spacing=1.42)
add_text(s, cx - 1.2, cy + 1.65, 2.4, 0.16, "STUDY ONLY / NO GAME ASSETS", size=6.4, color=INK, font="mono", align=PP_ALIGN.CENTER, tracking=0.08)
add_text(s, M, 6.60, 7.0, 0.3, "STUDY ARTIFACTS / 本机研究，不随 skill 打包 · EndfieldStudio · codeVersion 5", size=6.6, color=MUTED_S, font="mono", spacing=1.2, tracking=0.04)
notes(s, "Designed steel scope page (steel-bg-scope). The cream boundary disc is the !!disc anchor; !!orbit cream; !!title; !!field. Counts are from the Endfield client study; no game assets enter the deliverable. The boundary is intentionally a real rule, not a footer disclaimer.")

# =====================================================================
# 08 — READY / SOFT YELLOW CLOSING
# =====================================================================
s = field_slide("yellow")
cx, cy = 10.35, 3.80
add_oval(s, cx - 2.0, cy - 2.0, 4.0, 4.0, line=INK, width=16, name="!!orbit")
add_oval(s, cx - 2.24, cy - 2.24, 4.48, 4.48, fill=CREAM, name="!!disc")
add_oval(s, cx - 2.42, cy - 2.42, 4.84, 4.84, line=INK, width=1.1)
for i in range(72):
    a = math.radians(i * 5 - 90)
    r1 = 2.42; r2 = 2.63 if i % 6 == 0 else 2.53
    add_line(s, cx + math.cos(a) * r1, cy + math.sin(a) * r1, cx + math.cos(a) * r2, cy + math.sin(a) * r2, INK, 0.55)
add_text(s, cx - 1.4, cy - 0.98, 2.8, 1.15, "100%", size=66, color=INK, font="display", bold=False, align=PP_ALIGN.CENTER, spacing=0.8)
add_text(s, cx - 0.9, cy + 0.20, 1.8, 0.18, "READY / 08", size=7.0, color=INK, font="mono", align=PP_ALIGN.CENTER, tracking=0.12)
page_label(s, 8, "READY / CLOSING", right="软黄场 · 墨 · 奶油")
add_text(s, M, 0.94, 4.2, 0.17, "08 / READY", size=8.5, color=INK, font="mono", tracking=0.12)
add_text(s, 0.58, 1.12, 6.4, 0.98, "准备就绪", size=64, color=INK, font="heavy", bold=True, spacing=0.95, tracking=-0.02, name="!!title")
add_shape(s, 0.62, 2.46, 5.6, 0.11, fill=INK)
add_text(s, M, 2.72, 5.2, 0.5, "加载完成，下一页继续", size=14.5, color=INK, font="zh", spacing=1.45)
add_line(s, M, 4.25, 6.22, 4.25, INK, 0.55)
add_text(s, M, 4.40, 1.0, 0.18, "COMPLETE", size=6.8, color=INK, font="mono", tracking=0.08)
add_text(s, 1.52, 4.42, 0.55, 0.16, "/ 100", size=6.8, color=INK, font="mono", tracking=0.06)
add_text(s, M, 4.70, 2.6, 0.22, "LOADING COMPLETE", size=10, color=INK, font="display", tracking=0.06)
add_text(s, 4.95, 4.66, 0.8, 0.22, "100%", size=10.5, color=INK, font="display", align=PP_ALIGN.RIGHT)
add_shape(s, M, 5.02, 5.1, 0.045, fill=INK)
add_shape(s, 0.62, 5.42, 2.35, 0.68, fill=INK)
add_text(s, 0.86, 5.44, 1.95, 0.64, "使用这套模板 →", size=12.5, color=CREAM, font="heavy", bold=True, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "Soft-yellow closing. The !!disc becomes the 100% dial; the thick ink ring is !!orbit; title takes its largest size; field turns soft yellow. The CTA is an ink block. No extra subtitle: the title stands alone. Morph chain ends here; all slides are set to Morph by object, 0.7 s.")

# all-slide Morph
apply_morph_all(prs)

prs.core_properties.title = "FIELD TERMINAL — guided design example"
prs.core_properties.author = "YHMX × Endfield design study"
prs.core_properties.subject = "Guided design, designed steel fields, soft yellow, Morph continuity chain"
prs.core_properties.comments = "Worked example for the skill. All slides Morph; designed steel fields are native or prebuilt; no game assets."
prs.save(str(OUT))
print("Saved", OUT, len(prs.slides))
