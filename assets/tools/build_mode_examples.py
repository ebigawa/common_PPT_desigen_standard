# -*- coding: utf-8 -*-
"""Mode examples for review: steel field / steel-as-yellow-replacement /
paper+soft-yellow, plus palette & title-rule guides. Not final templates."""
import sys
from pathlib import Path
sys.path.insert(0, r"C:\Users\ebiga\.dsh\skills\common_PPT_desigen_standard\assets\tools")
from b_common import *
from morph_transition import apply_morph_all

SOFT = rgb("E9DD3E")
STEEL_SIGNAL = rgb("79AAC3")
OUT = ASSETS / "mode-examples.pptx"
prs = new_prs()
TOTAL = 6

def chrome_mode(s, page, label, dark=False, steel=False, footer_left="MODE SAMPLES / FIELD TERMINAL", footer_right=""):
    chrome(s, page, label, dark=dark, steel=steel, total=TOTAL, footer_left=footer_left, footer_right=footer_right)

def stage(s, cx, cy, sun_color=None, line=INK, orbit_color=INK, pointer_color=INK, disc=INK, ring=INK):
    if orbit_color is not None:
        add_oval(s, cx - 2.4, cy - 1.15, 4.8, 2.3, line=orbit_color, width=0.85, rotation=-18)
    add_oval(s, cx - 2.28, cy - 2.28, 4.56, 4.56, fill=disc)
    add_oval(s, cx - 2.48, cy - 2.48, 4.96, 4.96, line=line, width=1.1)
    for i in range(72):
        a = math.radians(i * 5 - 90)
        r1 = 2.49; r2 = 2.60 if i % 6 == 0 else 2.55
        add_line(s, cx + math.cos(a) * r1, cy + math.sin(a) * r1, cx + math.cos(a) * r2, cy + math.sin(a) * r2, line, 0.55)
    if sun_color is not None:
        add_oval(s, cx - 1.575, cy - 1.9, 3.15, 3.15, fill=sun_color)
    s.shapes.add_picture(str(ASSETS / "endfield-model.png"), Inches(cx - 1.99), Inches(cy - 1.27), Inches(3.98), Inches(3.02))
    add_poly(s, [(cx - 0.25, 1.03), (cx + 0.25, 1.03), (cx, 1.35)], fill=pointer_color)

def cover_text(s, page, label, dark=False, steel=False, accent=YELLOW, title_color=INK,
               bar_color=None, block_color=None, block_text=INK, subtitle_color=INK,
               footer_right="", kicker_color=INK, hud_style="line", hud_fill=None, hud_arrow=None,
               hud_track=None, hud_tips=None):
    chrome_mode(s, page, label, dark=dark, steel=steel,
                footer_left="MODE SAMPLE / FIELD TERMINAL", footer_right=footer_right)
    add_text(s, M, 0.98, 5.6, 0.18, "YHMX × ENDFIELD / VISUAL STUDY", size=8.5, color=kicker_color, font="mono", tracking=0.12)
    add_text(s, 0.58, 1.15, 7.4, 0.9, "FIELD", size=92, color=title_color, font="display", bold=False, spacing=0.86, tracking=-0.04)
    add_text(s, 0.58, 2.11, 7.4, 0.9, "TERMINAL", size=92, color=title_color, font="display", bold=False, spacing=0.86, tracking=-0.04)
    bar_color = bar_color or accent
    block_color = block_color or accent
    add_shape(s, 0.62, 3.28, 6.0, 0.11, fill=bar_color)
    add_shape(s, 0.60, 3.46, 2.35, 0.72, fill=block_color)
    add_text(s, 0.79, 3.47, 2.05, 0.69, "现场终端", size=36, color=block_text, font="heavy", bold=True, anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, M, 4.42, 6.0, 0.32, "界面、加载与空间的视觉研究", size=13.0, color=subtitle_color, font="zh", spacing=1.3)
    if hud_style == "line":
        add_line(s, M, 5.48, 6.22, 5.48, INK if not dark else CREAM, 0.55)
        hud_fg = INK if not dark else CREAM
        add_text(s, M, 5.62, 0.85, 0.18, "LOADING", size=6.8, color=hud_fg, font="mono", tracking=0.08)
        add_text(s, 1.35, 5.64, 0.55, 0.16, "/ 01", size=6.8, color=(MUTED if not dark else MUTED_D), font="mono", tracking=0.06)
        add_text(s, M, 5.92, 2.2, 0.22, "NOW LOADING", size=10, color=hud_fg, font="display", tracking=0.07)
        add_text(s, 4.95, 5.88, 0.8, 0.22, "68%", size=10.5, color=hud_fg, font="display", align=PP_ALIGN.RIGHT)
        fill = hud_fill or accent
        add_shape(s, M, 6.24, 5.1, 0.045, fill=hud_track or rgb("E0DDD2"))
        add_shape(s, M, 6.24, 5.1 * 0.68, 0.045, fill=fill)
        add_poly(s, [(M + 5.1 * 0.68, 6.175), (M + 5.1 * 0.68 + 0.14, 6.2625), (M + 5.1 * 0.68, 6.35)], fill=hud_arrow or fill)
        add_text(s, M, 6.56, 0.55, 0.16, "TIPS", size=6.8, color=hud_tips or hud_fg, font="mono", tracking=0.08)
        add_text(s, M + 0.58, 6.53, 5.2, 0.3, "背景负责气氛，UI 只回答：现在在哪、下一步去哪。", size=9.2, color=hud_fg, font="zh", spacing=1.3)
    else:
        # steel-mode: ink HUD block, cream labels; Bauhaus rectangle
        bx, by, bw, bh = 0.48, 5.22, 4.95, 1.25
        add_shape(s, bx, by, bw, bh, fill=INK, line=CREAM, width=0.6)
        add_text(s, bx + 0.24, by + 0.15, 2.2, 0.22, "NOW LOADING", size=10.5, color=CREAM, font="display", tracking=0.08)
        add_text(s, bx + bw - 1.0, by + 0.13, 0.75, 0.22, "68%", size=11.5, color=CREAM, font="display", align=PP_ALIGN.RIGHT)
        add_shape(s, bx + 0.24, by + 0.56, bw - 0.48, 0.045, fill=rgb("44565E"))
        add_shape(s, bx + 0.24, by + 0.56, (bw - 0.48) * 0.68, 0.045, fill=CREAM)
        add_shape(s, bx + 0.24 + (bw - 0.48) * 0.68, by + 0.515, 0.11, 0.13, fill=CREAM)
        add_text(s, bx + 0.24, by + 0.78, 0.55, 0.16, "TIPS", size=7.0, color=STEEL_SIGNAL, font="mono", tracking=0.08)
        add_text(s, bx + 0.76, by + 0.765, bw - 1.0, 0.35, "背景负责气氛，UI 只回答：现在在哪、下一步去哪。", size=8.7, color=CREAM, font="zh", spacing=1.3)

# =====================================================================
# 01 — STEEL FIELD / BAUHAUS
# =====================================================================
s = new_slide(prs, "steel", bg_image="steel-bg-bauhaus.jpg")
cover_text(s, 1, "MODE 01 / STEEL · BAUHAUS", dark=True, steel=True,
           accent=CREAM, title_color=CREAM, bar_color=CREAM, block_color=CREAM, block_text=INK,
           subtitle_color=CREAM, footer_right="钢蓝场 · 奶油 · 墨", kicker_color=CREAM,
           hud_style="block")
stage(s, 10.38, 3.85, sun_color=None, line=CREAM, orbit_color=CREAM, pointer_color=CREAM)
notes(s, "MODE 01 / steel field / Bauhaus. Steel as background, no signal yellow; cream/ink only. Serious, flat, modular. Use for system/data/architecture pages.")
# =====================================================================
# 02 — PAPER + STEEL SIGNAL (steel replaces yellow, brightened)
# =====================================================================
s = new_slide(prs, "paper")
cover_text(s, 2, "MODE 02 / PAPER + STEEL SIGNAL", dark=False,
           accent=STEEL_SIGNAL, title_color=INK, bar_color=STEEL_SIGNAL, block_color=STEEL_SIGNAL,
           block_text=INK, subtitle_color=INK, footer_right="纸白 · 墨 · 亮钢 #79AAC3", kicker_color=INK,
           hud_fill=STEEL_SIGNAL, hud_arrow=STEEL_SIGNAL, hud_track=rgb("DCE3E5"), hud_tips=STEEL)
stage(s, 10.38, 3.85, sun_color=STEEL_SIGNAL, line=INK, orbit_color=STEEL, pointer_color=STEEL_SIGNAL)
notes(s, "MODE 02 / paper + steel signal. Steel replaces signal yellow; use the brighter steel signal #79AAC3 for accent roles; no yellow. Technical but light.")
# =====================================================================
# 03 — PAPER + SOFT YELLOW
# =====================================================================
s = new_slide(prs, "paper")
cover_text(s, 3, "MODE 03 / PAPER + SOFT YELLOW", dark=False,
           accent=SOFT, title_color=INK, bar_color=SOFT, block_color=SOFT, block_text=INK,
           subtitle_color=INK, footer_right="纸白 · 墨 · 软黄 #E9DD3E", kicker_color=INK,
           hud_fill=SOFT, hud_arrow=INK, hud_track=rgb("E6E1C8"), hud_tips=INK)
stage(s, 10.38, 3.85, sun_color=SOFT, line=INK, orbit_color=INK, pointer_color=INK)
notes(s, "MODE 03 / paper + soft yellow. Playful/editorial; signal yellow softened from #FFEF00 to #E9DD3E (S80 L58); no steel field and no steel signal.")

# =====================================================================
# 04 — SOFT YELLOW FIELD / CLOSING
# =====================================================================
s = new_slide(prs, "yellow", texture=False)
s.background.fill.fore_color.rgb = SOFT
chrome_mode(s, 4, "MODE 04 / SOFT YELLOW FIELD", footer_left="MODE SAMPLE / YELLOW FIELD", footer_right="软黄场 · 墨 · 奶油")
add_text(s, M, 0.94, 4.2, 0.17, "08 / READY", size=8.5, color=INK, font="mono", tracking=0.12)
add_text(s, 0.58, 1.12, 6.4, 0.98, "准备就绪", size=64, color=INK, font="heavy", bold=True, spacing=0.95, tracking=-0.02)
add_shape(s, 0.62, 2.46, 5.6, 0.11, fill=INK)
add_text(s, M, 2.72, 5.2, 0.5, "加载完成，下一页继续。", size=14.5, color=INK, font="zh", spacing=1.45)
add_line(s, M, 4.25, 6.22, 4.25, INK, 0.55)
add_text(s, M, 4.40, 1.0, 0.18, "COMPLETE", size=6.8, color=INK, font="mono", tracking=0.08)
add_text(s, 1.52, 4.42, 0.55, 0.16, "/ 100", size=6.8, color=INK, font="mono", tracking=0.06)
add_text(s, M, 4.70, 2.6, 0.22, "LOADING COMPLETE", size=10, color=INK, font="display", tracking=0.06)
add_text(s, 4.95, 4.66, 0.8, 0.22, "100%", size=10.5, color=INK, font="display", align=PP_ALIGN.RIGHT)
add_shape(s, M, 5.02, 5.1, 0.045, fill=INK)
add_shape(s, 0.62, 5.42, 2.35, 0.68, fill=INK)
add_text(s, 0.86, 5.44, 1.95, 0.64, "使用这套模板 →", size=12.5, color=CREAM, font="heavy", bold=True, anchor=MSO_ANCHOR.MIDDLE)
# 100% dial in ink / cream, no steel
cx, cy = 10.38, 3.82
add_oval(s, cx - 2.24, cy - 2.24, 4.48, 4.48, fill=CREAM)
add_oval(s, cx - 2.42, cy - 2.42, 4.84, 4.84, line=INK, width=1.1)
for i in range(72):
    a = math.radians(i * 5 - 90)
    r1 = 2.42; r2 = 2.63 if i % 6 == 0 else 2.53
    add_line(s, cx + math.cos(a) * r1, cy + math.sin(a) * r1, cx + math.cos(a) * r2, cy + math.sin(a) * r2, INK, 0.55)
add_oval(s, cx - 2.00, cy - 2.00, 4.00, 4.00, line=INK, width=16)
add_text(s, cx - 1.4, cy - 0.98, 2.8, 1.15, "100%", size=66, color=INK, font="display", bold=False, align=PP_ALIGN.CENTER, spacing=0.8)
add_text(s, cx - 0.9, cy + 0.20, 1.8, 0.18, "READY / 08", size=7.0, color=INK, font="mono", align=PP_ALIGN.CENTER, tracking=0.12)
add_poly(s, [(cx - 0.25, 1.00), (cx + 0.25, 1.00), (cx, 1.32)], fill=INK)
notes(s, "MODE 04 / full soft-yellow field. Playful poster page; yellow from #FFEB00 to #E9DD3E; ink/cream only; no steel. Use for cover/transition/closing, not as a whole-deck field.")

# =====================================================================
# 05 — GUIDE: palette & trade-offs
# =====================================================================
s = new_slide(prs, "paper")
chrome_mode(s, 5, "MODE GUIDE / PALETTE & TRADE-OFFS", footer_left="MODE GUIDE / FIELD TERMINAL", footer_right="纸白 · 钢蓝 · 软黄")
add_text(s, M, 0.94, 4.2, 0.17, "GUIDE 01 / 配色与取舍", size=8.5, color=INK, font="mono", tracking=0.12)
add_text(s, M, 1.12, 8.0, 0.62, "配色与取舍", size=34, color=INK, font="heavy", bold=True, spacing=0.95, tracking=-0.02)
# yellow swatches
add_text(s, M, 1.95, 6.0, 0.2, "PAPER + SIGNAL YELLOW / 纸黄体系：稍微降饱和（纸白 #F5F5F3 · 墨 #171819 保留）", size=7.4, color=INK, font="mono", tracking=0.05)
ys = [("#FFEF00", "CURRENT", "S100 · L50"), ("#EDE026", "SOFT A", "S85 · L54"), ("#E9DD3E", "SOFT B · 默认", "S80 · L58"), ("#E4DA44", "SOFT C", "S75 · L58")]
for i, (hx, name, meta) in enumerate(ys):
    x = M + i * 1.65
    add_shape(s, x, 2.28, 1.35, 0.72, fill=rgb(hx.lstrip("#")), line=INK, width=0.5)
    add_text(s, x, 3.10, 1.45, 0.16, name, size=6.8, color=INK, font="mono", tracking=0.04)
    add_text(s, x, 3.28, 1.45, 0.16, hx + " · " + meta, size=6.4, color=MUTED, font="mono")
# steel swatches
add_text(s, M, 3.78, 6.0, 0.2, "STEEL / 钢蓝：场色 / 浅层 / 替代信号黄时提亮", size=7.4, color=INK, font="mono", tracking=0.05)
ss = [("#50798F", "FIELD / 场"), ("#6694AE", "LIGHT / 浅层"), ("#79AAC3", "SIGNAL / 替代黄")]
for i, (hx, name) in enumerate(ss):
    x = M + i * 2.15
    add_shape(s, x, 4.10, 1.85, 0.7, fill=rgb(hx.lstrip("#")), line=INK, width=0.5)
    add_text(s, x, 4.88, 1.9, 0.16, name, size=6.8, color=INK, font="mono", tracking=0.04)
    add_text(s, x, 5.06, 1.9, 0.16, hx, size=6.4, color=MUTED, font="mono")
add_text(s, M, 5.48, 6.35, 0.52, "钢蓝不是纯色块：大面积钢蓝必须有设计——场色 + 幽灵字 + 奶油弧 + 网格/半调 + 深蓝切片，至少叠三层。\n预置设计场：steel-bg-icons / scope / bauhaus；原生分层见 guided-example 第 3 页。", size=6.9, color=INK, font="zh", spacing=1.35)
# trade-offs right
add_text(s, 7.35, 1.95, 5.2, 0.2, "HOW TO CHOOSE / 使用取舍", size=7.4, color=INK, font="mono", tracking=0.06)
rows = [
    ("钢蓝场 / STEEL FIELD", "严肃、包豪斯；系统 / 数据 / 机制；奶油 + 墨。示例不铺黄。"),
    ("纸白 + 亮钢", "用钢蓝替代信号黄；提亮到 #79AAC3；技术但轻。"),
    ("纸白 + 软黄", "跳脱、编辑、封面 / 转场；不用钢蓝场。"),
    ("软黄场 / YELLOW FIELD", "海报式高潮；短页使用；不与钢蓝场并置。"),
]
y = 2.34
for head, body in rows:
    add_text(s, 7.35, y, 5.1, 0.22, head, size=10.8, color=INK, font="heavy", bold=True)
    add_text(s, 7.35, y + 0.27, 5.05, 0.36, body, size=9.0, color=INK, font="zh", spacing=1.35)
    y += 0.82
add_text(s, 7.35, 5.74, 5.2, 0.4, "一页一个主色场；亮钢与软黄不同时当信号；钢蓝场 ↔ 全黄场不并置。", size=8.2, color=INK, font="zh", spacing=1.35)
notes(s, "Guide 01. Yellow softening options; used in examples B #E9DD3E. Steel roles: field #50798F, light #6694AE, signal replacement #79AAC3. Steel is never a flat full-field fill: layer ghost type + cream arcs + grid/halftone + deep slices; prebuilt steel-bg backgrounds and a native recipe in guided-example page 3. Trade-offs: steel field serious/Bauhaus; paper+steel signal serious-light; paper+soft yellow playful; soft yellow field for short poster moments; choose one dominant field.")

# =====================================================================
# 06 — GUIDE: title rule
# =====================================================================
s = new_slide(prs, "paper")
chrome_mode(s, 6, "MODE GUIDE / TITLE RULE", footer_left="MODE GUIDE / FIELD TERMINAL", footer_right="标题规则")
add_text(s, M, 0.94, 4.2, 0.17, "GUIDE 02 / 标题规则", size=8.5, color=INK, font="mono", tracking=0.12)
add_text(s, M, 1.12, 8.0, 0.62, "标题", size=34, color=INK, font="heavy", bold=True, spacing=0.95, tracking=-0.02)
add_text(s, 6.7, 1.98, 5.7, 0.2, "标题末尾不加句号；不写解释型副标题。需要时只留一句概括（≤20 字），不展开步骤。", size=8.6, color=INK, font="zh", spacing=1.3)
pairs = [
    ("加载：先给气氛，再给位置。", "加载，先给气氛", "一句主标题；或只留：加载。"),
    ("图标：先画对，再画多。", "先画对，再画多", "把原则直接作为主标题。"),
    ("切换：让观众感到空间变了。", "换场", "短标题，不再解释。"),
    ("模型：把物体放进幻灯片。", "把模型放进幻灯片", "一步动作，不再加冒号解释。"),
    ("全屏场景 + 标题 + 进度 + TIPS + 五条说明……", "界面、加载与空间的视觉研究", "封面如需要副标题，只留一句范围。"),
]
y = 2.28
for old, new, note in pairs:
    add_text(s, M, y, 5.7, 0.24, old, size=11.2, color=MUTED, font="zh", spacing=1.2)
    add_text(s, M, y + 0.29, 0.3, 0.18, "→", size=11, color=INK, font="mono")
    add_text(s, M + 0.38, y + 0.25, 5.5, 0.38, new, size=20, color=INK, font="heavy", bold=True, spacing=0.95)
    add_text(s, M + 0.38, y + 0.68, 5.3, 0.18, note, size=7.2, color=MUTED, font="zh")
    add_line(s, M, y + 0.86, 6.25, y + 0.86, RULE_L, 0.4)
    y += 0.90
add_text(s, 7.2, 2.40, 5.2, 1.5, "标题独立成立。\n副标题只交代范围、对象或语气；\n不要把主标题拆成步骤清单。", size=12.0, color=INK, font="zh", spacing=1.6)
notes(s, "Guide 02 / title rule. No explanatory subtitles; if a subtitle is needed, use one short general phrase (<=20 chars), not a step-by-step expansion or list. Apply to all slides and annotations/captions; keep functional labels (NOW LOADING / COMPLETE / 01) as labels, not subtitles.")

prs.core_properties.title = "Field Terminal — color mode examples (for review)"
prs.core_properties.author = "YHMX × Endfield design study"
prs.core_properties.comments = "Review examples: steel field, steel signal replacement, soft yellow, title rule. Not final templates."
apply_morph_all(prs)
prs.save(str(OUT))
print("saved", OUT, len(prs.slides), "Morph on all")
