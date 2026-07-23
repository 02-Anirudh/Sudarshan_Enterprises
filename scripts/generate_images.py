"""
Generates placeholder granite-texture images for the website.
Run: python scripts/generate_images.py
Replace the files in /images with real photographs whenever you have them —
just keep the same filenames so the site and price list stay linked.
"""
import random
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

random.seed(7)

ROOT = Path(__file__).resolve().parent.parent
IMG_DIR = ROOT / "images"
IMG_DIR.mkdir(exist_ok=True)

def clamp(v):
    return max(0, min(255, int(v)))

def jitter(color, amt):
    return tuple(clamp(c + random.randint(-amt, amt)) for c in color)

def make_granite(filename, size, base, speckle_colors, speckle_density=2200,
                  min_r=1, max_r=5, vein_colors=None, vein_count=3, blur=1.1):
    w, h = size
    img = Image.new("RGB", (w, h), base)
    draw = ImageDraw.Draw(img)

    # base tonal noise for depth
    for _ in range(int(w * h / 90)):
        x, y = random.randint(0, w - 1), random.randint(0, h - 1)
        r = random.randint(1, 3)
        c = jitter(base, 14)
        draw.ellipse([x - r, y - r, x + r, y + r], fill=c)

    # mineral speckles
    for _ in range(speckle_density):
        x, y = random.randint(0, w - 1), random.randint(0, h - 1)
        r = random.randint(min_r, max_r)
        c = random.choice(speckle_colors)
        c = jitter(c, 10)
        draw.ellipse([x - r, y - r, x + r, y + r], fill=c)

    # subtle veining
    if vein_colors:
        for _ in range(vein_count):
            c = random.choice(vein_colors)
            x, y = random.randint(0, w), random.randint(0, h)
            pts = [(x, y)]
            angle = random.uniform(0, math.pi * 2)
            for _ in range(14):
                angle += random.uniform(-0.5, 0.5)
                x += math.cos(angle) * random.uniform(15, 40)
                y += math.sin(angle) * random.uniform(15, 40)
                pts.append((x, y))
            width = random.randint(1, 2)
            draw.line(pts, fill=c, width=width, joint="curve")

    img = img.filter(ImageFilter.GaussianBlur(blur))
    img = ImageEnhance.Contrast(img).enhance(1.12)
    img = ImageEnhance.Color(img).enhance(1.08)

    # gentle vignette for a polished-slab look
    vign = Image.new("L", (w, h), 0)
    vd = ImageDraw.Draw(vign)
    vd.ellipse([-w * 0.25, -h * 0.25, w * 1.25, h * 1.25], fill=255)
    vign = vign.filter(ImageFilter.GaussianBlur(80))
    dark = Image.new("RGB", (w, h), (0, 0, 0))
    img = Image.composite(img, dark, vign)

    img.save(IMG_DIR / filename, quality=90)
    print("wrote", filename)


PRODUCTS = [
    dict(filename="black-galaxy.jpg", base=(14, 14, 16),
         speckle_colors=[(212, 175, 55), (170, 130, 40), (235, 210, 120), (60, 60, 65)],
         speckle_density=2600, min_r=1, max_r=3),
    dict(filename="kashmir-white.jpg", base=(232, 227, 218),
         speckle_colors=[(40, 38, 36), (120, 30, 30), (90, 90, 90), (200, 195, 185)],
         speckle_density=1800, min_r=1, max_r=4,
         vein_colors=[(150, 40, 40)], vein_count=2),
    dict(filename="tan-brown.jpg", base=(97, 66, 47),
         speckle_colors=[(150, 110, 70), (40, 25, 18), (180, 140, 90), (70, 40, 30)],
         speckle_density=2200, min_r=1, max_r=4),
    dict(filename="steel-grey.jpg", base=(96, 98, 101),
         speckle_colors=[(30, 30, 32), (200, 200, 200), (140, 140, 145), (60, 60, 63)],
         speckle_density=2400, min_r=1, max_r=3),
    dict(filename="ivory-brown.jpg", base=(214, 196, 165),
         speckle_colors=[(140, 100, 60), (90, 60, 35), (230, 218, 195), (170, 130, 80)],
         speckle_density=1900, min_r=1, max_r=4,
         vein_colors=[(120, 80, 45)], vein_count=2),
    dict(filename="colonial-gold.jpg", base=(178, 140, 74),
         speckle_colors=[(120, 85, 40), (60, 40, 20), (210, 180, 120), (90, 60, 30)],
         speckle_density=2200, min_r=1, max_r=4),
]

for p in PRODUCTS:
    make_granite(p["filename"], (900, 700), p["base"], p["speckle_colors"],
                 speckle_density=p.get("speckle_density", 2200),
                 min_r=p.get("min_r", 1), max_r=p.get("max_r", 5),
                 vein_colors=p.get("vein_colors"), vein_count=p.get("vein_count", 3))

# Hero banner - large dark polished granite
make_granite("hero-bg.jpg", (1920, 1000), (18, 18, 20),
             [(212, 175, 55), (150, 120, 40), (50, 50, 54), (90, 90, 95)],
             speckle_density=5200, min_r=1, max_r=3, blur=1.4)

# Simple square favicon-ish logo tile (dark with gold fleck) - used as og image too
make_granite("cover.jpg", (1200, 630), (16, 16, 18),
             [(212, 175, 55), (160, 130, 45), (70, 70, 74)],
             speckle_density=3000, min_r=1, max_r=3, blur=1.2)

print("done")
