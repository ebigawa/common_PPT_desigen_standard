# -*- coding: utf-8 -*-
"""Clean 16:9 loading / ready screen stills used by the B-template anatomy and transition pages."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from b_common import *

OUT = ASSETS / "scene-source.pptx"
prs = new_prs()

# ---------------- Scene A: loading screen (paper, ink dial, model) ----------------
s = new_slide(prs, "paper")
# top utility labels (part of the loading screen, not the deck chrome)
add_text(s, M, 0.36, 4.6, 0.18, "FIELD TERMINAL / LOADING SCREEN", size=8.5, color=INK, font="mono", tracking=0.10)
add_text(s, R - 1.2, 0.36, 1.2, 0.18, "ESC / SKIP", size=8.5, color=INK, font="mono", align=PP_ALIGN.RIGHT, tracking=0.10)
add_poly(s, [(R - 1.46, 0.39), (R - 1.46, 0.51), (R - 1.33, 0.45)], fill=COBALT)
add_text(s, M, 0.97, 5.2, 0.18, "YHMX × ENDFIELD / VISUAL STUDY", size=8.5, color=INK, font="mono", tracking=0.12)
add_text(s, 0.58, 1.15, 7.4, 0.9, "FIELD", size=92, color=INK, font="display", bold=False, spacing=0.86, tracking=-0.04)
add_text(s, 0.58, 2.11, 7.4, 0.9, "TERMINAL", size=92, color=INK, font="display", bold=False, spacing=0.86, tracking=-0.04)
add_shape(s, 0.62, 3.28, 6.0, 0.11, fill=YELLOW)
add_shape(s, 0.60, 3.46, 2.35, 0.72, fill=YELLOW)
add_text(s, 0.79, 3.47, 2.05, 0.69, "现场终端", size=36, color=INK, font="heavy", bold=True, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, M, 4.43, 5.45, 0.4, "界面、加载与空间的视觉研究", size=13.0, color=INK, font="zh", spacing=1.3)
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

# ---------------- Scene B: ready screen (signal yellow, 100% dial) ----------------
s = new_slide(prs, "yellow", texture=False)
add_text(s, M, 0.36, 4.6, 0.18, "FIELD TERMINAL / READY SCREEN", size=8.5, color=INK, font="mono", tracking=0.10)
add_text(s, R - 1.2, 0.36, 1.2, 0.18, "ENTER / 08", size=8.5, color=INK, font="mono", align=PP_ALIGN.RIGHT, tracking=0.10)
add_text(s, M, 0.98, 5.2, 0.18, "TERMINAL / LOADING COMPLETE", size=8.5, color=INK, font="mono", tracking=0.12)
add_text(s, 0.58, 1.12, 6.8, 1.0, "READY", size=104, color=INK, font="display", bold=False, spacing=0.86, tracking=-0.04)
add_text(s, 0.62, 2.42, 4.4, 0.55, "准备就绪", size=44, color=INK, font="heavy", bold=True, tracking=-0.01)
add_shape(s, 0.62, 3.18, 5.6, 0.11, fill=INK)
add_shape(s, 0.60, 3.38, 2.35, 0.72, fill=COBALT)
add_text(s, 0.79, 3.39, 2.05, 0.69, "现场终端", size=36, color=PAPER, font="heavy", bold=True, anchor=MSO_ANCHOR.MIDDLE)
add_text(s, M, 4.38, 5.3, 0.7, "场景已经准备好。\n进入下一段时，保留一个明确的落点。", size=13.0, color=INK, font="zh", spacing=1.45)
add_line(s, M, 5.48, 6.22, 5.48, INK, 0.55)
add_text(s, M, 5.62, 1.0, 0.18, "COMPLETE", size=6.8, color=INK, font="mono", tracking=0.08)
add_text(s, 1.50, 5.64, 0.55, 0.16, "/ 100", size=6.8, color=INK, font="mono", tracking=0.06)
add_text(s, M, 5.92, 2.4, 0.22, "LOADING COMPLETE", size=10, color=INK, font="display", tracking=0.06)
add_text(s, 4.95, 5.88, 0.8, 0.22, "100%", size=10.5, color=INK, font="display", align=PP_ALIGN.RIGHT)
add_shape(s, M, 6.24, 5.1, 0.045, fill=COBALT)
# dial
cx, cy = 10.38, 3.88
add_oval(s, cx - 2.2, cy - 2.2, 4.4, 4.4, fill=CREAM)
add_oval(s, cx - 2.38, cy - 2.38, 4.76, 4.76, line=INK, width=1.1)
for i in range(72):
    a = math.radians(i * 5 - 90)
    r1 = 2.38; r2 = 2.59 if i % 6 == 0 else 2.49
    add_line(s, cx + math.cos(a) * r1, cy + math.sin(a) * r1, cx + math.cos(a) * r2, cy + math.sin(a) * r2, INK, 0.55)
add_loading_arc(s, cx, cy, 4.4, "100")
add_text(s, cx - 1.4, cy - 0.98, 2.8, 1.2, "100%", size=64, color=INK, font="display", bold=False, align=PP_ALIGN.CENTER, spacing=0.8)
add_text(s, cx - 0.9, cy + 0.23, 1.8, 0.18, "READY / 08", size=7.0, color=INK, font="mono", align=PP_ALIGN.CENTER, tracking=0.12)
add_poly(s, [(cx - 0.17, 1.03), (cx + 0.17, 1.03), (cx, 1.33)], fill=COBALT)

prs.core_properties.title = "Field Terminal — loading / ready screen stills"
prs.core_properties.comments = "Original procedural UI and own 3D model; no game assets."
prs.save(str(OUT))
print("saved", OUT, len(prs.slides))
