# -*- coding: utf-8 -*-
"""Base deck for the native-3D + Morph demo (unified Field Terminal style).

Slide 1/2: clean paper stage; COM post-step inserts field-terminal.glb and
rotates slide 2. Slide 3: how it works + limits on a steel graphic field.
Every slide of the built deck carries Morph (including cover and notes slide).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from b_common import *
from morph_transition import apply_morph_all

OUT = ASSETS / "tools" / "slide-3d-model-demo-base.pptx"
prs = new_prs()
TOTAL = 3

def demo_slide(page, state):
    s = new_slide(prs, "paper")
    chrome(s, page, "NATIVE 3D / FIELD TERMINAL", total=TOTAL,
           footer_left="YHMX × ENDFIELD / STUDY ONLY · ORIGINAL GLB MODEL")
    model_stage(s, 10.38, 3.85, draw_model=False)
    add_text(s, M, 0.94, 5.0, 0.17, "3D / NATIVE MODEL", size=8.5, color=STEEL, font="mono", tracking=0.12)
    add_text(s, M, 1.14, 5.2, 1.35, "把模型\n转起来", size=46, color=INK, font="heavy", bold=True, spacing=1.02, tracking=-0.03)
    add_shape(s, M, 2.68, 1.8, 0.10, fill=YELLOW)
    add_text(s, M, 2.92, 5.25, 1.0, "同一个模型，两个视角。\n复制这一页，旋转同一个 3D 模型，\n每一页的切换都设为平滑（Morph）。", size=12.0, color=INK, font="zh", spacing=1.45)
    rows = [
        ("FILE", "field-terminal.glb / 2.4 MB"),
        ("INSERT", "3D Models → This Device"),
        ("VIEW", "Edit: drag the 3D control"),
        ("ANIMATE", "Morph / Turntable"),
        ("FALLBACK", "PNG or MP4"),
    ]
    y = 4.18
    for k, v in rows:
        add_text(s, M, y, 0.72, 0.16, k, size=6.4, color=STEEL, font="mono", tracking=0.06)
        add_text(s, M + 0.78, y - 0.015, 4.45, 0.2, v, size=8.5, color=INK, font="mono")
        y += 0.36
    add_text(s, M, 6.33, 5.0, 0.18, "EDIT: DRAG TO ROTATE   ·   SLIDE SHOW: MORPH", size=6.6, color=MUTED, font="mono", tracking=0.06)
    add_text(s, 7.15, 1.00, 2.7, 0.16, "OBJECT 01 / FIELD TERMINAL", size=6.0, color=MUTED, font="mono", tracking=0.06)
    add_text(s, 11.25, 1.00, 1.46, 0.16, state, size=6.4, color=STEEL, font="mono", align=PP_ALIGN.RIGHT, tracking=0.06)
    add_text(s, 7.15, 6.82, 4.2, 0.16, "A / USER VIEW · GLB EMBEDDED" if page == 1 else "B / ROTATED · MORPH → SAME MODEL, NEW ANGLE (0.7s)",
             size=6.4, color=MUTED, font="mono", tracking=0.05)
    notes(s, "原生 3D 演示页。COM 后处理把 field-terminal.glb 插入舞台；第一页旋转 (8,24,-4)，第二页旋转 (10,68,-4)。全 3 页逐页设置平滑 Morph（EntryEffect=3954），封面与说明页也包含在内。\n"
             "模型名在两页保持一致（!!model），以便 PowerPoint 识别为同一物体。\n"
             "舞台、黄日、墨盘与刻度均为原创几何；所有素材为原创 GLB 与系统字体。")

demo_slide(1, "A / 3/4")
demo_slide(2, "B / ROTATED")

# Slide 3: how it works + limits on steel field
s = new_slide(prs, "steel", bg_image="steel-bg-scope.jpg")
chrome(s, 3, "HOW IT WORKS / LIMITS", dark=True, total=TOTAL, steel=True,
       footer_left="YHMX × ENDFIELD / STUDY ONLY · ORIGINAL GLB MODEL")
add_text(s, M, 0.94, 5.0, 0.17, "HOW IT WORKS / LIMITS", size=8.5, color=YELLOW, font="mono", tracking=0.12)
add_text(s, M, 1.14, 11.4, 0.62, "模型能进 PPT，但不是 WebGL", size=32, color=PAPER, font="heavy", bold=True, spacing=0.95, tracking=-0.02)
add_text(s, M, 1.80, 11.7, 0.36, "原生 3D 适合“展示一个物体”：转视角、换材质感、配合版式。复杂拆解、粒子、实时交互，仍然交给预渲染或网页。", size=10.4, color=CREAM, font="zh", spacing=1.4)
steps = [
    ("01", "导出 / EXPORT", "建模完成后导出 GLB；应用 Transform。Y 轴朝上，检查单位与中心点。"),
    ("02", "插入 / INSERT", "插入 → 3D 模型 → 此设备。PowerPoint 按材质与光照渲染，不依赖链接着色器。"),
    ("03", "换角度 / VIEW", "同模型复制两页，只改 3D 旋转；每页都设平滑（Morph）。"),
    ("04", "回退 / FALLBACK", "Web / PDF / 旧版可能只显示静帧；始终放 PNG 备用，不让 3D 成为唯一信息源。"),
]
xs = [0.62, 3.65, 6.68, 9.71]
for i, (num, head, body) in enumerate(steps):
    x = xs[i]
    add_line(s, x, 2.42, x + 2.55, 2.42, rgb("C9D6DA"), 0.7)
    add_text(s, x, 2.58, 0.4, 0.2, num, size=7.4, color=YELLOW, font="mono", tracking=0.06)
    add_text(s, x, 2.86, 2.5, 0.26, head, size=11.4, color=PAPER, font="heavy", bold=True)
    add_text(s, x, 3.28, 2.45, 0.9, body, size=8.9, color=CREAM, font="zh", spacing=1.4)
# limits rows; no cards/boxes, just rules
add_line(s, M, 4.68, R, 4.68, rgb("C9D6DA"), 0.7)
add_text(s, M, 4.84, 3.0, 0.2, "LIMITS / 不要期待", size=7.4, color=YELLOW, font="mono", tracking=0.10)
limits_left = [
    "不能实时改材质 / 着色器；粒子与拆解仍靠预渲染。",
    "3D 灯光与材质以 PowerPoint 渲染为准，导出前先预览。",
]
limits_right = [
    "模型体积会显著增大；PPTX 不是模型资产库。",
    "它不是 CAD 查看器；没有测量、剖切、参数化。",
]
for i, t in enumerate(limits_left):
    add_text(s, M, 5.18 + i * 0.42, 5.7, 0.3, "· " + t, size=9.0, color=CREAM, font="zh", spacing=1.3)
for i, t in enumerate(limits_right):
    add_text(s, 6.72, 5.18 + i * 0.42, 5.9, 0.3, "· " + t, size=9.0, color=CREAM, font="zh", spacing=1.3)
add_text(s, M, 6.48, 11.9, 0.18, "DEMO FILE: slide-3d-model-demo.pptx   ·   MODEL: field-terminal.glb   ·   CONVERT FROM BLENDER / THREE.JS / ANY GLB PIPELINE", size=6.4, color=MUTED_S, font="mono", tracking=0.04)
notes(s, "能力边界页：原生 3D 适合展示单个物体，不是实时 WebGL。\n"
         "已验证（PowerPoint 16 build 20625）：Shapes.Add3DModel 插入、Model3D.RotationX/Y/Z 读写、Morph 被识别为 EntryEffect=3954、GLB 内嵌到 ppt/media/model3d1.glb。\n"
         "Web / PDF / 旧版可能只显示静帧；始终提供 PNG/MP4 回退。")

prs.core_properties.title = "Field Terminal — Native 3D + Morph demo (unified palette)"
prs.core_properties.author = "YHMX × Endfield design study"
prs.core_properties.comments = "Base deck; COM post-step inserts field-terminal.glb, rotates slide 2. All slides carry Morph."
apply_morph_all(prs)
prs.save(str(OUT))
print("Saved base", OUT, len(prs.slides), "Morph on all")
