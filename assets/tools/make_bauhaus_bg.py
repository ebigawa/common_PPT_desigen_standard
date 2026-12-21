# -*- coding: utf-8 -*-
"""Generic steel-blue Bauhaus / flat-geometric field (no text, no model).
A reusable background option alongside the reference-inspired steel fields.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, math

ASSETS = Path(__file__).resolve().parents[1]
STEEL = (80, 121, 143); STEEL_LT = (102, 148, 174); STEEL_DK = (38, 65, 82)
DEEP = (26, 43, 53); CREAM = (243, 242, 233); INK = (23, 24, 25)
W, H = 2560, 1440

yy = np.linspace(0, 1, H)[:, None]; xx = np.linspace(0, 1, W)[None, :]
rng = np.random.default_rng(11)
base = np.zeros((H, W, 3), np.float32) + np.array(STEEL)
# broad tonal washes, kept flat
base += (1 - np.clip(np.abs(xx - 0.28) * 1.6, 0, 1))[:, :, None] * np.array([10, 12, 8])
base += (1 - np.clip(np.abs(yy - 0.68) * 1.4, 0, 1))[:, :, None] * np.array([-8, -12, -14])
base += rng.normal(0, 2.0, (H, W, 1))
im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8), "RGB").convert("RGBA")

def layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))

# flat modular panels
pan = layer(); d = ImageDraw.Draw(pan)
d.rectangle([0, 0, 520, H], fill=STEEL_DK + (60,))
d.rectangle([W - 540, 0, W, H], fill=STEEL_LT + (40,))
d.rectangle([0, H - 250, W, H], fill=DEEP + (55,))
d.rectangle([0, 0, W, 90], fill=CREAM + (20,))
im.alpha_composite(pan)

# modular grid (thin cream / dark lines)
grid = layer(); gd = ImageDraw.Draw(grid)
for x in range(0, W + 1, 160):
    gd.line([(x, 0), (x, H)], fill=CREAM + (42,), width=2)
for y in range(0, H + 1, 160):
    gd.line([(0, y), (W, y)], fill=CREAM + (34,), width=2)
im.alpha_composite(grid)

# big cream orbital arc + a dark diagonal wedge (flat, low contrast)
arc = layer(); ad = ImageDraw.Draw(arc)
ad.arc([1180, -260, 2960, 1520], 190, 320, fill=CREAM + (105,), width=7)
ad.arc([1440, 140, 2860, 1440], 190, 305, fill=STEEL_LT + (95,), width=36)
ad.polygon([(1930, 0), (2080, 0), (1770, 440), (1620, 440)], fill=INK + (78,))
ad.polygon([(0, 720), (0, 880), (520, 880), (520, 720)], fill=CREAM + (60,))
ad.ellipse([1990, 860, 2350, 1220], outline=CREAM + (75,), width=5)
im.alpha_composite(arc)

# subtle vignette + grain
arr = np.asarray(im.convert("RGB")).astype(np.float32)
arr += rng.normal(0, 1.3, (H, W, 1))
arr *= np.clip(1.04 - 0.10 * ((xx * 2 - 1) ** 2 + (yy * 2 - 1) ** 2), 0, 1.12)[:, :, None]
Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").save(ASSETS / "steel-bg-bauhaus.jpg", quality=90, optimize=True, subsampling=1)
print("wrote steel-bg-bauhaus.jpg", (ASSETS / "steel-bg-bauhaus.jpg").stat().st_size)
