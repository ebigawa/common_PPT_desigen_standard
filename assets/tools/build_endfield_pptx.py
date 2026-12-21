# -*- coding: utf-8 -*-
"""Unified Field Terminal (B direction) template — clean A-palette poster system.

Paper / ink / signal yellow + steel blues (#50798F / #6694AE); giant type, dials, ticks, orbits,
triangles and arcs. No rotated/cut-corner card collage, no neon terminal palette.
Original graphics, icons, key art and 3D model only.
"""
import sys
from pathlib import Path
import math
sys.path.insert(0, str(Path(__file__).resolve().parent))
from b_common import *
from morph_transition import apply_morph_all

OUT = ASSETS / "slide-template-endfield.pptx"
prs = new_prs()
TOTAL = 8

# =====================================================================
# 01 — LOADING / COVER
# =====================================================================
s = new_slide(prs, "paper")
chrome(s, 1, "LOADING / FIELD TERMINAL")
add_text(s, M, 0.98, 5.2, 0.18, "YHMX × ENDFIELD / VISUAL STUDY", size=8.5, color=INK, font="mono", tracking=0.12)
add_text(s, 0.58, 1.15, 7.4, 0.9, "FIELD", size=92, color=INK, font="display", bold=False, spacing=0.86, tracking=-0.04)
add_text(s, 0.58, 2.11, 7.4, 0.9, "TERMINAL", size=92, color=INK, font="display", bold=False, spacing=0.86, tracking=-0.04)
add_shape(s, 0.62, 3.28, 6.0, 0.11, fill=YELLOW)
add_shape(s, 0.60, 3.46, 2.35, 0.72, fill=YELLOW)
add_text(s, 0.79, 3.47, 2.05, 0.69, "现场终端", size=36, color=INK, font="heavy", bold=True, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, M, 4.42, 6.0, 0.35, "界面、加载与空间的视觉研究", size=13.0, color=INK, font="zh", spacing=1.3)
add_line(s, M, 5.48, 6.22, 5.48, INK, 0.55)
add_text(s, M, 5.62, 0.85, 0.18, "LOADING", size=6.8, color=INK, font="mono", tracking=0.08)
add_text(s, 1.35, 5.64, 0.55, 0.16, "/ 01", size=6.8, color=MUTED, font="mono", tracking=0.06)
add_text(s, M, 5.92, 2.2, 0.22, "NOW LOADING", size=10, color=INK, font="display", tracking=0.07)
add_text(s, 4.95, 5.88, 0.8, 0.22, "68%", size=10.5, color=INK, font="display", align=PP_ALIGN.RIGHT)
add_shape(s, M, 6.24, 5.1, 0.045, fill=rgb("E0DDD2"))
add_shape(s, M, 6.24, 5.1 * 0.68, 0.045, fill=YELLOW)
add_poly(s, [(M + 5.1 * 0.68, 6.175), (M + 5.1 * 0.68 + 0.14, 6.2625), (M + 5.1 * 0.68, 6.35)], fill=COBALT)
add_text(s, M, 6.56, 0.55, 0.16, "TIPS", size=6.8, color=COBALT, font="mono", tracking=0.08)
add_text(s, M + 0.58, 6.53, 5.2, 0.3, "背景负责气氛，UI 只回答：现在在哪、下一步去哪。", size=9.2, color=INK, font="zh", spacing=1.3)
model_stage(s, 10.38, 3.85)
notes(s, "封面 = 加载屏，沿用选定样张 01（PAPER TERMINAL）。纸白 + 墨字 + 信号黄，钢蓝只出现在轨道线、指针与进度端点。\n"
         "版式：巨型 FIELD / TERMINAL + 信号黄中文块 + 底部加载 HUD；右侧墨色圆盘、黄日、自建 3D 模型、刻度环。\n"
         "几何只保留有功能的圆、刻度、椭圆轨道与三角指针；不再使用旋转卡片堆叠、切角票券和多色撞色。\n"
         "研究依据：LoadingCtrl.lua 的全屏场景 + 极简 HUD、真实 levelLoader.progress、LoadingTipsTable；所有图像与模型为原创。")

# =====================================================================
# 02 — OBSERVATIONS / FOUR MOVES
# =====================================================================
s = new_slide(prs, "paper")
# quiet geometric backdrop: one signal-yellow sun
add_oval(s, 8.45, 1.95, 4.75, 4.75, fill=YELLOW, name="Yellow sun backdrop")
chrome(s, 2, "OBSERVATIONS / FIELD TERMINAL")
add_text(s, M, 0.93, 4.2, 0.17, "02 / OBSERVATIONS", size=8.5, color=COBALT, font="mono", tracking=0.12)
add_text(s, M, 1.13, 9.4, 0.64, "从游戏 UI 借来的四个动作", size=35, color=INK, font="heavy", bold=True, spacing=0.95, tracking=-0.02)
add_text(s, 10.1, 1.16, 2.55, 0.44, "NOT A STYLE COPY.\nA METHOD STUDY.", size=7.0, color=INK, font="mono", align=PP_ALIGN.RIGHT, spacing=1.4, tracking=0.05)
add_line(s, M, 1.83, R, 1.83, INK, 0.6)

moves = [
    dict(num="01", title="加载", en="LOADING", icon="orbit", badge=YELLOW, iv="-ink",
         body="用全屏场景先建立气氛；标题、提示与进度退到边缘。"),
    dict(num="02", title="图标", en="ICONS", icon="lens", badge=INK, iv="",
         body="深底上的白色符号最清晰；黄色只标记当前项与主操作。"),
    dict(num="03", title="切换", en="TRANSITIONS", icon="chevrons", badge=YELLOW, iv="-ink",
         body="遮罩、截屏、故障块、序列帧；切换在说明：空间变了。"),
    dict(num="04", title="模型", en="3D OBJECTS", icon="cube", badge=INK, iv="",
         body="原生 3D 或预渲染静帧；靠形体、材质与光说服人。"),
]
xs = [0.62, 3.64, 6.66, 9.68]
for i, mv in enumerate(moves):
    x = xs[i]
    add_line(s, x, 1.98, x + 2.55, 1.98, INK, 0.7)
    add_oval(s, x, 2.18, 0.82, 0.82, fill=mv["badge"])
    add_icon(s, mv["icon"], x + 0.16, 2.34, 0.50, mv["iv"])
    add_text(s, x + 0.98, 2.18, 1.5, 0.58, mv["num"], size=38, color=INK, font="display", bold=False, spacing=0.8, tracking=-0.02)
    add_text(s, x + 0.98, 2.76, 1.5, 0.16, mv["en"], size=6.8, color=INK, font="mono", tracking=0.10)
    add_text(s, x, 3.40, 2.5, 0.38, mv["title"], size=21, color=INK, font="heavy", bold=True, spacing=0.95)
    add_text(s, x, 3.94, 2.42, 1.3, mv["body"], size=9.8, color=INK, font="zh", spacing=1.45)
# bottom ink strip: the single declarative takeaway
add_shape(s, M, 5.66, R - M, 1.18, fill=INK, name="Takeaway strip")
add_text(s, M + 0.32, 5.84, 0.36, 0.24, "→", size=18, color=YELLOW, font="mono")
add_text(s, M + 0.78, 5.82, 9.2, 0.5, "先让界面回答“我在哪、能做什么”，再决定它长什么样。", size=20, color=PAPER, font="heavy", bold=True, spacing=1.0, tracking=-0.01)
add_text(s, R - 2.25, 5.88, 1.9, 0.2, "FOUR MOVES / 04", size=7.0, color=YELLOW, font="mono", align=PP_ALIGN.RIGHT, tracking=0.08)
notes(s, "页面 2：四张“动作”不做成卡片或旋转堆叠，而是四列编辑式条目：圆形图标、巨大编号、标题与短说明。\n"
         "几何：右侧一个信号黄太阳；每条目用细线标记，底部是一条墨色总结带，给页面一个稳定落点。\n"
         "内容来自对本地客户端 UI 的解包观察：加载、图标、切换、3D 四类；所有图形与图标为原创。")

# =====================================================================
# 03 — ICON SYSTEM / DIAL
# =====================================================================
s = new_slide(prs, "steel", bg_image="steel-bg-icons.jpg")
chrome(s, 3, "ICON SYSTEM / FIELD TERMINAL", dark=True, steel=True)
add_text(s, M, 0.94, 4.2, 0.17, "03 / ICON SYSTEM", size=8.5, color=YELLOW, font="mono", tracking=0.12)
add_text(s, 0.58, 1.12, 4.6, 1.55, "先画对，\n再画多", size=34, color=PAPER, font="heavy", bold=True, spacing=1.02, tracking=-0.02)
add_text(s, M, 2.88, 4.35, 0.62, "把图标当作按键符号：统一网格、线宽与状态。", size=11.2, color=CREAM, font="zh", spacing=1.45)
rules = [
    ("01", "网格与线宽", "48 网格、2.4 描边；显示只用 44 / 32 / 24 px。先保证 24px 可读。"),
    ("02", "颜色角色", "白色是默认；黄色只标记当前项。不要把整屏都点亮。"),
    ("03", "形状语法", "圆、六边形、三角、切角；一套里只混用 2–3 种。"),
    ("04", "图文关系", "图标负责动作，文字负责含义；别让图标独自承担信息。"),
]
y = 3.66
for num, head, body in rules:
    add_text(s, M, y, 0.34, 0.2, num, size=7.5, color=YELLOW, font="mono", tracking=0.06)
    add_text(s, M + 0.42, y - 0.01, 3.95, 0.22, head, size=10.4, color=PAPER, font="heavy", bold=True)
    add_text(s, M + 0.42, y + 0.24, 3.95, 0.32, body, size=8.6, color=CREAM, font="zh", spacing=1.35)
    y += 0.70
# sample sizes
add_text(s, M, 6.57, 1.0, 0.16, "SIZES", size=6.6, color=YELLOW, font="mono", tracking=0.08)
sx = M + 0.85
for sz, val in [(0.44, "44"), (0.32, "32"), (0.24, "24")]:
    add_icon(s, "target", sx, 6.50 + (0.44 - sz) / 2, sz, "")
    add_text(s, sx + sz + 0.08, 6.57, 0.4, 0.15, val, size=6.0, color=CREAM, font="mono")
    sx += sz + 0.46
# dial
cx, cy = 10.0, 3.95
add_oval(s, cx - 2.48, cy - 2.48, 4.96, 4.96, line=CREAM, width=0.75, name="Icon dial outer")
add_oval(s, cx - 2.62, cy - 2.62, 5.24, 5.24, line=RULE_S, width=0.5, dash=DASH.DASH)
ticks(s, cx, cy, 2.49, 2.55, 72, rgb("DCE5E6"), 0.5, major_every=6, major_len=0.10, minor_len=0.045)
# dashed inner guide; a small cobalt pointer above the dial
add_oval(s, cx - 1.55, cy - 1.55, 3.1, 3.1, line=RULE_S, width=0.55, dash=DASH.ROUND_DOT)
# icon constellation
outer = ["signal", "orbit", "layers", "lens", "map", "cube", "compass", "book", "shield", "terminal", "waveform", "battery", "tool", "download", "lock"]
inner = ["chevrons", "plus", "warning", "message", "sun", "flag", "node", "bolt"]
for i, name in enumerate(outer):
    a = math.radians(-90 + i * 360 / len(outer))
    add_icon(s, name, cx + math.cos(a) * 2.0 - 0.22, cy + math.sin(a) * 2.0 - 0.22, 0.44, "")
for i, name in enumerate(inner):
    a = math.radians(-90 + 22.5 + i * 360 / len(inner))
    add_icon(s, name, cx + math.cos(a) * 1.12 - 0.21, cy + math.sin(a) * 1.12 - 0.21, 0.42, "")
# active center
add_oval(s, cx - 0.52, cy - 0.52, 1.04, 1.04, fill=YELLOW)
add_icon(s, "target", cx - 0.33, cy - 0.33, 0.66, "-ink")
add_poly(s, [(cx - 0.25, 1.08), (cx + 0.25, 1.08), (cx, 1.38)], fill=YELLOW)
# legend below dial
add_text(s, 7.35, 6.54, 2.3, 0.16, "WHITE / DEFAULT", size=6.6, color=CREAM, font="mono", tracking=0.06)
add_text(s, 9.45, 6.54, 2.3, 0.16, "YELLOW / ACTIVE", size=6.6, color=YELLOW, font="mono", tracking=0.06)
add_text(s, 7.35, 6.76, 5.25, 0.16, "24 ORIGINAL GLYPHS / 48 GRID / 2.4 STROKE", size=6.6, color=MUTED_S, font="mono", tracking=0.05)
notes(s, "页面 3：图标系统以“仪表/星座”方式排布：外圈 15 个 + 内圈 8 个 + 中心 1 个选中态，共 24 枚原创图标。\n"
         "白 = 默认，黄 = 当前项。底图参考用户提供的 Endfield 主视觉：钢蓝 #50798F / #6694AE 场、奶油轨道弧、网格/半调与超大幽灵字；不使用任何官方角色、Logo 或图形。\n"
         "图标由本 skill 的 build_endfield_icons.mjs 重新绘制并导出 white / yellow / ink 三套状态。")

# =====================================================================
# 04 — LOADING ANATOMY
# =====================================================================
s = new_slide(prs, "paper")
chrome(s, 4, "LOADING ANATOMY / FIELD TERMINAL")
add_text(s, M, 0.94, 4.2, 0.17, "04 / LOADING ANATOMY", size=8.5, color=INK, font="mono", tracking=0.12)
add_text(s, M, 1.13, 11.8, 0.55, "加载，先给气氛", size=34, color=INK, font="heavy", bold=True, spacing=0.95, tracking=-0.02)
add_shape(s, 0.62, 1.77, 2.0, 0.10, fill=YELLOW)
# framed loading screen still
ix, iy, iw, ih = 5.55, 1.98, 7.14, 4.016
add_shape(s, ix - 0.07, iy - 0.07, iw + 0.14, ih + 0.14, fill=CREAM, line=INK, width=0.7)
s.shapes.add_picture(str(ASSETS / "loading-scene-a.png"), Inches(ix), Inches(iy), Inches(iw), Inches(ih))
add_text(s, ix + 0.02, iy + ih + 0.14, 5.0, 0.16, "SCENE A / 原创加载屏", size=6.8, color=MUTED, font="mono", tracking=0.05)
# callout badges pinned on the still
calls = [
    ("01", 5.22, 1.73), ("02", 10.98, 2.38), ("03", 8.58, 4.86), ("04", 5.68, 5.74), ("05", 12.36, 1.73),
]
for num, x, y in calls:
    add_badge(s, x, y, 0.30, num, fill=CREAM, color=INK, size=7.0)
# left annotation list
items = [
    ("01", "标识 / MARK", "左上角只留品牌与当前节点；不要和加载信息抢注意力。"),
    ("02", "主视觉 / KEY ART", "全屏场景先建立世界；颜色、构图与一个明确的视觉中心。"),
    ("03", "进度 / PROGRESS", "真实进度映射到一个明确数值；68% 比“马上就好”更可信。"),
    ("04", "提示 / TIPS", "底部只允许一句可读的提示；换行不超过两行。"),
    ("05", "进退 / IN-OUT", "进入快，退出慢半拍；用遮罩或淡出承接下一场景。"),
]
y = 2.00
for num, head, body in items:
    add_text(s, M, y, 0.35, 0.2, num, size=7.5, color=COBALT, font="mono", tracking=0.06)
    add_text(s, M + 0.42, y - 0.02, 3.95, 0.24, head, size=10.6, color=INK, font="heavy", bold=True)
    add_text(s, M + 0.42, y + 0.25, 4.2, 0.42, body, size=9.0, color=INK, font="zh", spacing=1.38)
    y += 0.80
add_text(s, M, 6.55, 4.7, 0.34,
         "研究依据：LoadingCtrl.lua / SweetPieLoadingMask.lua\n背景、TIPS、进度与遮罩序列；详见 references/endfield-study.md",
         size=6.8, color=MUTED, font="mono", spacing=1.35, tracking=0.04)
notes(s, "页面 4：加载解剖。右侧是本 skill 生成的原创加载屏（Scene A），左侧 5 条拆解对应画面：标识、主视觉、进度、TIPS、进退场。\n"
         "研究依据：LoadingCtrl.lua 的 LoadingTipsTable / 真实加载进度、PlayAnimationOutWithCallback；SweetPieLoadingMask.lua 的帧序列与随机遮罩；BlockGlitchTransitionCtrl.lua 的抓屏→RenderTexture→块状故障。\n"
         "页面不上游戏原图；加载屏由原创几何、系统/OFL 字体与自建 3D 模型构成。")

# =====================================================================
# 05 — TRANSITION / SIGNAL YELLOW
# =====================================================================
s = new_slide(prs, "yellow")
chrome(s, 5, "TRANSITION / FIELD TERMINAL")
add_text(s, M, 0.94, 4.2, 0.17, "05 / TRANSITION", size=8.5, color=INK, font="mono", tracking=0.12)
add_text(s, M, 1.13, 10.8, 0.55, "换场", size=34, color=INK, font="heavy", bold=True, spacing=0.95, tracking=-0.02)
add_text(s, 10.65, 0.98, 2.0, 0.18, "TIMING / 300–800 ms", size=7.0, color=INK, font="mono", align=PP_ALIGN.RIGHT, tracking=0.06)
# connector line with small arrow triangles
cy_circles = 3.05
add_line(s, 1.1, cy_circles, 12.15, cy_circles, INK, 0.7)
for x in (3.58, 6.58, 9.58):
    add_poly(s, [(x, cy_circles - 0.10), (x, cy_circles + 0.10), (x + 0.18, cy_circles)], fill=INK)
# four circular frames
frames = [
    ("scene-circle-a.png", "01 / SCENE A", "KEY ART", "加载屏 / 主视觉"),
    ("scene-circle-b.png", "02 / MASK", "REVEAL", "遮罩开合"),
    ("scene-circle-c.png", "03 / GLITCH", "CAPTURE", "抓屏 + 块状故障"),
    ("scene-circle-d.png", "04 / HUD B", "READY", "下一场景 / 落点"),
]
centers_x = [2.25, 5.15, 8.05, 10.95]
for (fn, en, sub, zh), x in zip(frames, centers_x):
    add_text(s, x - 1.4, 1.74, 2.8, 0.2, en + " / " + sub, size=7.2, color=INK, font="mono", align=PP_ALIGN.CENTER, tracking=0.08)
    s.shapes.add_picture(str(ASSETS / fn), Inches(x - 1.12), Inches(cy_circles - 1.12), Inches(2.24), Inches(2.24))
    add_text(s, x - 1.35, 4.28, 2.7, 0.24, zh, size=9.2, color=INK, font="heavy", bold=True, align=PP_ALIGN.CENTER, spacing=1.0)
# methods
cols = [
    ("遮罩 / MASK", "PPT 用同名全屏色块/圆形在相邻页接力；对象级擦除只做辅助，页间一律平滑 Morph。"),
    ("截屏故障 / CAPTURE + GLITCH", "抓当前画面到 RT，叠块状故障材质 + 音效；PPT 用截图 + 方块/错位，或直接 MP4。"),
    ("序列帧 / SEQUENCE", "SweetPie 用帧图列表 + 帧时长 + 随机/续播；PPT 用 4–8 帧或 GIF。"),
]
col_x = [0.62, 4.60, 8.58]
for i, (head, body) in enumerate(cols):
    x = col_x[i]
    add_line(s, x, 4.88, x + 3.5, 4.88, INK, 0.8)
    add_text(s, x, 5.02, 3.6, 0.28, head, size=12.2, color=INK, font="heavy", bold=True)
    add_text(s, x, 5.42, 3.55, 0.7, body, size=9.3, color=INK, font="zh", spacing=1.4)
add_line(s, M, 6.42, R, 6.42, INK, 0.45)
add_text(s, M, 6.53, 11.9, 0.24, "PPT 里怎么近似：每页平滑 Morph · 同名色块做遮罩接力 · 截屏 + 方块做故障 · 序列帧/GIF；静态帧也要能读。", size=8.6, color=INK, font="zh", spacing=1.2)
notes(s, "页面 5：整版信号黄，呼应选定样张 02。四个圆形帧把切换拆成 Scene A → 遮罩 → 故障 → 场景 B；下方是三种植入方式。\n"
         "研究依据：BlockGlitchTransitionCtrl.lua（ScreenCapture → RenderTexture → RawImage → 块状/glitch shader + 音效，输入锁定）、CommonMaskCtrl.lua / UIManager.lua 的遮罩与 animationWrapper、SweetPieLoadingMask.lua 的帧序列/随机/续播。\n"
         "页面切换全部使用平滑 Morph；Wipe 只可作为同页对象级辅助，不能设定为页间转场。所有帧由本 skill 原创加载/就绪屏生成；未使用游戏原图。")

# =====================================================================
# 06 — 3D MODEL
# =====================================================================
s = new_slide(prs, "paper")
chrome(s, 6, "3D MODEL / FIELD TERMINAL")
model_stage(s, 4.15, 3.88, orbit=True)
add_text(s, 6.95, 0.94, 4.0, 0.17, "06 / 3D MODEL", size=8.5, color=INK, font="mono", tracking=0.12)
add_text(s, 6.95, 1.12, 5.8, 1.15, "把模型\n放进幻灯片", size=34, color=INK, font="heavy", bold=True, spacing=1.02, tracking=-0.02)
add_shape(s, 6.97, 2.34, 1.8, 0.10, fill=YELLOW)
add_text(s, 6.95, 2.55, 5.55, 0.62, "原生 3D 模型，不是截图。GLB 直接嵌入；\n编辑时旋转，放映时用 Morph 或 3D 动画换视角。", size=10.8, color=INK, font="zh", spacing=1.42)
items = [
    ("01", "插入 / INSERT", "插入 → 3D 模型 → 此设备。优先 GLB；也可用 FBX / OBJ / PLY / STL / 3MF（以本机为准）。"),
    ("02", "旋转 / VIEW", "编辑模式拖动 3D 控件；两页同名模型 + 不同旋转；每页都设平滑（Morph）。"),
    ("03", "动画 / TURNTABLE", "较新桌面版可用 3D 模型动画（Turntable / Swing 等）；复杂运动录成 MP4。"),
    ("04", "回退 / FALLBACK", "Web / PDF / 旧版可能只显示静帧；始终放 PNG 备用。"),
]
y = 3.36
for num, head, body in items:
    add_text(s, 6.95, y, 0.36, 0.2, num, size=7.5, color=COBALT, font="mono", tracking=0.06)
    add_text(s, 7.40, y - 0.02, 4.95, 0.22, head, size=10.5, color=INK, font="heavy", bold=True)
    add_text(s, 7.40, y + 0.25, 4.95, 0.4, body, size=8.9, color=INK, font="zh", spacing=1.35)
    y += 0.80
add_line(s, 6.97, 6.64, 12.45, 6.64, INK, 0.45)
add_text(s, 6.97, 6.73, 5.6, 0.3, "ORIGINAL MODEL / field-terminal.glb · 2.4 MB\nDEMO: slide-3d-model-demo.pptx", size=6.8, color=MUTED, font="mono", spacing=1.35, tracking=0.04)
notes(s, "页面 6：3D 模型。沿用封面圆盘/黄日/模型舞台，但移到左侧，右侧留给方法与边界。\n"
         "原生 3D 能力已在 PowerPoint 16（build 20625）验证：Shapes.Add3DModel 插入、Model3D.RotationX/Y/Z 可读写、Morph 被识别为 EntryEffect=3954、GLB 内嵌于 ppt/media/model3d1.glb。\n"
         "Web / PDF / 旧版可能只显示静帧，故保留 PNG 回退；复杂 3D 动画（如 Turntable）依赖较新桌面版，PPT 的稳妥路线是“同名模型两页不同旋转 + 每页平滑 Morph”。")

# =====================================================================
# 07 — STUDY SCOPE / BOUNDARY
# =====================================================================
s = new_slide(prs, "steel", bg_image="steel-bg-scope.jpg")
chrome(s, 7, "STUDY SCOPE / FIELD TERMINAL", dark=True, steel=True)
add_text(s, M, 0.94, 4.2, 0.17, "07 / STUDY SCOPE", size=8.5, color=YELLOW, font="mono", tracking=0.12)
add_text(s, M, 1.13, 11.6, 0.55, "拆开看完，然后只带走方法", size=34, color=PAPER, font="heavy", bold=True, spacing=0.95, tracking=-0.02)
add_text(s, M, 1.76, 8.5, 0.18, "STUDY SAMPLE / LOCAL CLIENT · codeVersion 5 · STUDY ONLY", size=7.0, color=MUTED_S, font="mono", tracking=0.06)
metrics = [
    ("23,260", "UI IMAGES / 界面图", "来自 17,819 个 UI 图像包；4,237 个图标、69 张加载主视觉、4,099 个物品图。", 0.62, 2.42, CREAM),
    ("4,237", "ICONS / 图标", "白色 + 黄色 + 墨色三套状态，统一 48 网格与 2.4 描边。", 3.55, 2.42, CREAM),
    ("69", "LOADING KEY ART / 加载主视觉", "68 张 2640×1920 + 1 张 2340×1440；仅用于学习构图与色彩角色。", 0.62, 4.58, CREAM),
    ("0", "GAME ASSETS / 交付包内游戏素材", "不打包原图、Logo、角色、字体、模型与界面。", 3.55, 4.58, YELLOW),
]
for num, label, body, x, y, col in metrics:
    add_text(s, x, y - 0.12, 2.8, 0.14, "—", size=8, color=rgb("5A5E58"), font="mono")
    add_text(s, x, y + 0.08, 2.85, 0.78, num, size=46, color=col, font="display", bold=False, spacing=0.8, tracking=-0.02)
    add_text(s, x, y + 0.82, 2.85, 0.24, label, size=8.2, color=CREAM, font="heavy", bold=True, tracking=0.01)
    add_text(s, x, y + 1.10, 2.8, 0.55, body, size=8.0, color=MUTED_S, font="zh", spacing=1.35)
# boundary disc
cx, cy, rr = 10.05, 4.22, 2.40
add_oval(s, cx - rr, cy - rr, rr * 2, rr * 2, fill=CREAM, line=PAPER, width=1.2)
add_text(s, cx - 1.45, cy - 1.78, 2.9, 0.18, "BOUNDARY / 边界", size=7.2, color=COBALT, font="mono", align=PP_ALIGN.CENTER, tracking=0.10)
add_text(s, cx - 1.32, cy - 1.40, 2.64, 0.42, "解包只用于学习", size=19, color=INK, font="heavy", bold=True, align=PP_ALIGN.CENTER, spacing=0.95)
add_text(s, cx - 1.42, cy - 0.83, 2.84, 1.0,
         "读取本机客户端，观察界面、图标、加载与过渡；\n不提取游戏资产进入任何交付物。",
         size=9.0, color=INK, font="zh", align=PP_ALIGN.CENTER, spacing=1.40)
add_text(s, cx - 1.32, cy + 0.35, 2.64, 0.9,
         "0 张原图\n0 个官方 Logo / 字体 / 模型\n0 段游戏动画",
         size=9.0, color=INK, font="heavy", bold=True, align=PP_ALIGN.CENTER, spacing=1.42)
add_text(s, cx - 1.2, cy + 1.75, 2.4, 0.16, "STUDY ONLY / NO GAME ASSETS", size=6.4, color=INK, font="mono", align=PP_ALIGN.CENTER, tracking=0.08)
add_text(s, M, 6.66, 7.0, 0.3, "STUDY ARTIFACTS / _endfield（本机保留，不随 skill 打包） · EndfieldStudio · VFS codeVersion 5 · version 28793826", size=6.6, color=MUTED_S, font="mono", spacing=1.2, tracking=0.04)
notes(s, "页面 7：研究样本与边界。数字来自本机客户端解包统计：23,260 张 UI 图（4,237 图标、69 加载主视觉、4,099 物品、351 武器、4,253 装饰）、1,567 个 Lua、799 个 Table JSON。\n"
         "边界：解包仅用于学习与观察；交付物不含任何游戏原图、Logo、角色、字体、模型或界面。研究工件保留在本机 _endfield，不随 skill/zip 分发。\n"
         "奶油纸圆作为“边界”章，替代任何卡片；0 用信号黄强调。底图延续用户参考的钢蓝平图：幽灵字、奶油弧、网格/半调与深蓝切片。")

# =====================================================================
# 08 — READY / CLOSING
# =====================================================================
s = new_slide(prs, "yellow")
chrome(s, 8, "READY / FIELD TERMINAL")
add_text(s, M, 0.94, 4.2, 0.17, "08 / READY", size=8.5, color=INK, font="mono", tracking=0.12)
add_text(s, 0.58, 1.12, 6.4, 0.98, "准备就绪", size=64, color=INK, font="heavy", bold=True, spacing=0.95, tracking=-0.02)
add_text(s, 0.62, 2.12, 5.4, 0.5, "READY TO SHIP", size=22, color=INK, font="display", bold=False, spacing=0.9, tracking=0.04)
add_shape(s, 0.62, 2.72, 5.6, 0.11, fill=INK)
add_text(s, M, 2.94, 5.0, 0.8, "加载完成。把方法带走，把素材留下。\n下一页，继续讲你的内容。", size=14.5, color=INK, font="zh", spacing=1.45)
add_line(s, M, 4.25, 6.22, 4.25, INK, 0.55)
add_text(s, M, 4.40, 1.0, 0.18, "COMPLETE", size=6.8, color=INK, font="mono", tracking=0.08)
add_text(s, 1.52, 4.42, 0.55, 0.16, "/ 100", size=6.8, color=INK, font="mono", tracking=0.06)
add_text(s, M, 4.70, 2.6, 0.22, "LOADING COMPLETE", size=10, color=INK, font="display", tracking=0.06)
add_text(s, 4.95, 4.66, 0.8, 0.22, "100%", size=10.5, color=INK, font="display", align=PP_ALIGN.RIGHT)
add_shape(s, M, 5.02, 5.1, 0.045, fill=COBALT)
# CTA ink block
add_shape(s, 0.62, 5.42, 2.35, 0.68, fill=INK)
add_text(s, 0.86, 5.44, 1.95, 0.64, "使用这套模板 →", size=12.5, color=PAPER, font="heavy", bold=True, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, 0.62, 6.28, 5.6, 0.35, "FIELD TERMINAL / YHMX × ENDFIELD VISUAL STUDY\n08 SHEETS · PAPER / INK / SIGNAL YELLOW / STEEL", size=6.8, color=INK, font="mono", spacing=1.35, tracking=0.05)
# right dial 100%
cx, cy = 10.38, 3.82
add_oval(s, cx - 2.24, cy - 2.24, 4.48, 4.48, fill=CREAM)
add_oval(s, cx - 2.42, cy - 2.42, 4.84, 4.84, line=INK, width=1.1)
for i in range(72):
    a = math.radians(i * 5 - 90)
    r1 = 2.42; r2 = 2.63 if i % 6 == 0 else 2.53
    add_line(s, cx + math.cos(a) * r1, cy + math.sin(a) * r1, cx + math.cos(a) * r2, cy + math.sin(a) * r2, INK, 0.55)
add_loading_arc(s, cx, cy, 4.48, "100")
add_text(s, cx - 1.4, cy - 0.98, 2.8, 1.15, "100%", size=66, color=INK, font="display", bold=False, align=PP_ALIGN.CENTER, spacing=0.8)
add_text(s, cx - 0.9, cy + 0.20, 1.8, 0.18, "READY / 08", size=7.0, color=INK, font="mono", align=PP_ALIGN.CENTER, tracking=0.12)
add_poly(s, [(cx - 0.25, 1.00), (cx + 0.25, 1.00), (cx, 1.32)], fill=COBALT)
notes(s, "页面 8：结尾，整版信号黄，呼应样张 02。左侧是“准备就绪”的完成状态与 CTA；右侧 100% 表盘用钢蓝完整圆环收束。\n"
         "整套 B 方向的节奏：纸白封面 → 纸白观察 → 墨色图标 → 纸白加载解剖 → 信号黄切换 → 纸白 3D → 墨色边界 → 信号黄结尾。\n"
         "所有图形与模型为原创；无游戏素材。")

prs.core_properties.title = "Field Terminal — Unified B direction (A palette)"
prs.core_properties.author = "YHMX × Endfield design study"
prs.core_properties.subject = "Paper / ink / signal-yellow / steel-blue slide system with clean poster geometry"
prs.core_properties.comments = "Original graphics, icons, loading screens and 3D model. No game assets. Study only."
# Skill hard rule: every slide, including cover/instruction/closing, uses Morph.
apply_morph_all(prs)
prs.save(str(OUT))
print("Saved", OUT, "slides", len(prs.slides), "Morph on all")
