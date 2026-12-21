# -*- coding: utf-8 -*-
"""Build the circular transition frames from the rendered loading / ready scenes."""
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np

ASSETS = Path(__file__).resolve().parents[1]
A = Image.open(ASSETS / "loading-scene-a.png").convert("RGB")
B = Image.open(ASSETS / "loading-scene-b.png").convert("RGB")
INK = (23, 24, 25); CREAM = (243, 242, 233); YELLOW = (233, 221, 62); COBALT = (80, 121, 143)

# Scene A crop: stage/model only (no title fragment); Scene B crop: 100% dial
a_crop = A.crop((900, 90, 1600, 790)).resize((1000, 1000), Image.Resampling.LANCZOS)
d_crop = B.crop((840, 56, 1600, 816)).resize((1000, 1000), Image.Resampling.LANCZOS)

def circular(img, size=1120):
    img = img.resize((size, size), Image.Resampling.LANCZOS)
    out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    mask = Image.new("L", (size, size), 0); md = ImageDraw.Draw(mask)
    c = size // 2; r = int(size * 0.47)
    md.ellipse([c - r, c - r, c + r, c + r], fill=255)
    out.paste(img, (0, 0), mask)
    d = ImageDraw.Draw(out)
    d.ellipse([c - r, c - r, c + r, c + r], outline=CREAM + (255,), width=18)
    d.ellipse([c - r - 18, c - r - 18, c + r + 18, c + r + 18], outline=INK + (255,), width=5)
    return out

# A — key art/stage
circular(a_crop).save(ASSETS / "scene-circle-a.png", optimize=True)

# B — mask: ink field with iris window, thick cream ring and yellow arc
size = 1120; c = size // 2
mask_im = Image.new("RGB", (size, size), INK)
win = a_crop.resize((size, size), Image.Resampling.LANCZOS)
r = 350
m = Image.new("L", (size, size), 0); md = ImageDraw.Draw(m)
md.ellipse([c - r + 60, c - r - 20, c + r + 60, c + r - 20], fill=255)
mask_im.paste(win, (0, 0), m)
d = ImageDraw.Draw(mask_im)
d.ellipse([c - r + 60, c - r - 20, c + r + 60, c + r - 20], outline=CREAM, width=14)
d.arc([c - r - 30, c - r - 110, c + r + 150, c + r + 70], start=205, end=345, fill=YELLOW, width=10)
for (x, y, w, h, col) in [(890, 120, 140, 170, CREAM), (930, 320, 150, 90, INK), (80, 800, 280, 120, INK), (770, 840, 240, 100, CREAM)]:
    d.rectangle([x, y, x + w, y + h], fill=col)
circular(mask_im).save(ASSETS / "scene-circle-b.png", optimize=True)

# C — block glitch: pixelate, slices and a few palette blocks
small = a_crop.resize((68, 68), Image.Resampling.BILINEAR)
g = small.resize((1000, 1000), Image.Resampling.NEAREST).convert("RGB")
arr = np.asarray(g).astype(np.float32).copy()
rng = np.random.default_rng(42)
for _ in range(5):
    y0 = int(rng.integers(0, 120)) * 8; h = 8 * int(rng.integers(2, 8)); dx = int(rng.integers(-36, 37))
    if y0 + h <= 1000: arr[y0:y0 + h] = np.roll(arr[y0:y0 + h], dx, axis=1)
arr = np.dstack([np.roll(arr[:, :, 0], 5, axis=1), arr[:, :, 1], np.roll(arr[:, :, 2], -5, axis=1)])
cols = [INK, CREAM, YELLOW, COBALT]
for _ in range(11):
    x0 = int(rng.integers(0, 890)); y0 = int(rng.integers(0, 930)); w = int(rng.integers(30, 170)); h = int(rng.integers(10, 54))
    arr[y0:y0 + h, x0:x0 + w] = cols[int(rng.integers(0, len(cols)))]
for y in range(0, 1000, 6): arr[y:y + 1] *= 0.92
g = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")
circular(g).save(ASSETS / "scene-circle-c.png", optimize=True)

# D — ready dial
circular(d_crop).save(ASSETS / "scene-circle-d.png", optimize=True)

# preview
sheet = Image.new("RGB", (1800, 620), YELLOW); d = ImageDraw.Draw(sheet)
for i in range(4):
    im = Image.open(ASSETS / f"scene-circle-{chr(97 + i)}.png").convert("RGBA").resize((450, 450), Image.Resampling.LANCZOS)
    sheet.paste(im, (60 + i * 435, 60), im)
sheet.save(ASSETS / "transition-frames-preview.png", optimize=True)
print("circular frames written")


