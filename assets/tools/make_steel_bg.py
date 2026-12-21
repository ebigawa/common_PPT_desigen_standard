# -*- coding: utf-8 -*-
"""Reference-inspired flat graphic backgrounds in the two steel blues:
#50798F (field) and #6694AE (light layer), with cream orbits, grid/halftone,
# oversized ghost typography and angular panels. Original compositions.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, math

ASSETS = Path(__file__).resolve().parents[1]
STEEL = (80, 121, 143)       # #50798F
STEEL_LT = (102, 148, 174)   # #6694AE
STEEL_DK = (38, 65, 82)      # derived shadow blue
DEEP = (26, 43, 53)
CREAM = (243, 242, 233)
PAPER = (245, 245, 243)
YELLOW = (255, 239, 0)
W, H = 2560, 1440

def font(size, bold=True):
    try:
        return ImageFont.truetype(r"C:\Windows\Fonts\ariblk.ttf", size)
    except Exception:
        return ImageFont.truetype(r"C:\Windows\Fonts\arialbd.ttf", size)

def base_field(seed=3):
    yy = np.linspace(0, 1, H)[:, None]; xx = np.linspace(0, 1, W)[None, :]
    rng = np.random.default_rng(seed)
    # base field with diagonal light/shadow wash
    base = np.zeros((H, W, 3), np.float32) + np.array(STEEL)
    # lighter upper-left, deeper lower-right
    grad = np.clip((xx * 0.55 + yy * 0.45), 0, 1)
    base = base * (1 - grad[:, :, None] * 0.30) + np.array(STEEL_DK) * (grad[:, :, None] * 0.30)
    # broad light-blue diagonal panel
    band = np.exp(-(((xx * 0.55 + yy * 0.45) - 0.42) / 0.19) ** 2)
    base = base * (1 - band[:, :, None] * 0.45) + np.array(STEEL_LT) * (band[:, :, None] * 0.45)
    base += rng.normal(0, 2.2, (H, W, 1))
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB").convert("RGBA")

def add_grid(im, alpha=32, step_x=64, step_y=64):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    for x in range(0, W, step_x):
        d.line([(x, 0), (x, H)], fill=DEEP + (alpha,), width=2)
    for y in range(0, H, step_y):
        d.line([(0, y), (W, y)], fill=DEEP + (alpha,), width=2)
    im.alpha_composite(layer)

def add_halftone(im, center, radius, n=45, alpha=80, color=DEEP):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    cx, cy = center
    for yy in range(int(cy - radius), int(cy + radius), 14):
        for xx in range(int(cx - radius), int(cx + radius), 14):
            dist = math.hypot(xx - cx, yy - cy)
            if dist < radius:
                t = 1 - dist / radius
                r = 1.0 + 4.6 * t
                d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=color + (int(alpha * (0.25 + 0.75 * t)),))
    im.alpha_composite(layer)

def add_scanbands(im, alpha=26):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    for i, (y, h, a) in enumerate([(90, 24, 1.0), (140, 8, .7), (245, 42, .8), (330, 10, .6), (610, 20, .7), (760, 6, .5), (980, 36, .8), (1130, 10, .5), (1260, 18, .7)]):
        d.rectangle([0, y, W, y + h], fill=STEEL_DK + (int(alpha * a),))
    im.alpha_composite(layer)

def add_ghost_type(im, word, x, y, size, alpha=55, color=STEEL_LT, blur=0):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    f = font(size)
    d.text((x, y), word, font=f, fill=color + (alpha,))
    if blur:
        layer = layer.filter(ImageFilter.GaussianBlur(blur))
    im.alpha_composite(layer)

def add_arc(im, bbox, start, end, color=CREAM, width=4, alpha=170):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    d.arc(bbox, start=start, end=end, fill=color + (alpha,), width=width)
    im.alpha_composite(layer)

def add_star(im, cx, cy, r, color=CREAM, alpha=220):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    pts = [(cx, cy - r), (cx + r * 0.20, cy - r * 0.20), (cx + r, cy), (cx + r * 0.20, cy + r * 0.20),
           (cx, cy + r), (cx - r * 0.20, cy + r * 0.20), (cx - r, cy), (cx - r * 0.20, cy - r * 0.20)]
    d.polygon(pts, fill=color + (alpha,))
    im.alpha_composite(layer)

def add_diagonal(im, x0, y0, x1, y1, width, color, alpha=80):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy)
    nx, ny = -dy / L * width / 2, dx / L * width / 2
    d.polygon([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)], fill=color + (alpha,))
    im.alpha_composite(layer)

def finish(im, name):
    arr = np.asarray(im.convert("RGB")).astype(np.float32)
    yy = np.linspace(0, 1, H)[:, None]; xx = np.linspace(0, 1, W)[None, :]
    arr *= np.clip(1.04 - 0.12 * ((xx * 2 - 1) ** 2 + (yy * 2 - 1) ** 2), 0, 1.1)[:, :, None]
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").save(ASSETS / name, optimize=True)
    print("wrote", name)

# ---------------- ICONS background ----------------
im = base_field(3)
add_scanbands(im, 24)
add_grid(im, 26, 96, 96)
add_halftone(im, (2030, 390), 600, alpha=90)
add_halftone(im, (520, 1150), 360, alpha=55)
# large angular panels / chevrons referencing the flat layered graphic
pan = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pan)
pd.polygon([(0, 0), (640, 0), (330, 330), (0, 520)], fill=STEEL_LT + (54,))
pd.polygon([(W, 0), (W, 300), (2010, 0)], fill=STEEL_LT + (40,))
pd.polygon([(0, H), (0, 1010), (520, H)], fill=STEEL_DK + (90,))
pd.polygon([(W, H), (W, 970), (2080, H)], fill=DEEP + (100,))
pd.polygon([(0, 540), (250, 540), (0, 860)], fill=STEEL_LT + (30,))
im.alpha_composite(pan)
# ghost type
add_ghost_type(im, "FIELD", -70, 500, 620, alpha=52, color=STEEL_LT)
add_ghost_type(im, "TERMINAL", 480, 960, 330, alpha=36, color=STEEL_LT)
# orbit arcs (cream)
add_arc(im, [-380, 330, 2030, 1340], 205, 345, CREAM, 5, 110)
add_arc(im, [760, 60, 3020, 1230], 160, 300, CREAM, 4, 120)
add_arc(im, [1250, 280, 2840, 1110], 195, 340, STEEL_LT, 24, 90)
add_diagonal(im, 2050, 0, 1750, 410, 60, DEEP, 100)
add_star(im, 2270, 220, 72, CREAM, 180)
add_star(im, 1650, 150, 28, CREAM, 150)
finish(im, "steel-bg-icons.png")

# ---------------- SCOPE background ----------------
im = base_field(7)
add_scanbands(im, 20)
add_grid(im, 24, 104, 104)
add_halftone(im, (2090, 1080), 520, alpha=85)
add_halftone(im, (500, 500), 340, alpha=45)
pan = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pan)
pd.polygon([(0, 0), (520, 0), (0, 440)], fill=STEEL_LT + (42,))
pd.polygon([(W, 0), (W, 360), (2050, 0)], fill=STEEL_LT + (36,))
pd.polygon([(0, H), (0, 1020), (560, H)], fill=DEEP + (95,))
pd.polygon([(W, H), (W, 950), (2020, H)], fill=STEEL_DK + (100,))
im.alpha_composite(pan)
add_ghost_type(im, "SCOPE", -30, 610, 560, alpha=48, color=STEEL_LT)
add_ghost_type(im, "FIELD", 940, 180, 430, alpha=30, color=STEEL_LT)
add_arc(im, [-460, 180, 2170, 1450], 190, 335, CREAM, 5, 115)
add_arc(im, [900, -40, 3200, 1160], 160, 300, CREAM, 4, 110)
add_arc(im, [1450, 300, 3050, 1190], 195, 340, STEEL_LT, 22, 80)
add_diagonal(im, 2140, 0, 1880, 380, 54, DEEP, 90)
add_star(im, 2250, 210, 66, CREAM, 170)
add_star(im, 1720, 1020, 30, CREAM, 140)
finish(im, "steel-bg-scope.png")
