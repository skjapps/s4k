"""Generate the prototype's placeholder art: sky backgrounds, screen borders, window icon.

Everything this script makes is original and dedicated to the public domain (CC0).
Run from the pygame-prototype folder:  python tools/make_art.py   (needs Pillow)
"""
import os
import random

from PIL import Image, ImageDraw

OUT = "assets/game"
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def banded_gradient(size, top, bottom, bands):
    """Vertical gradient quantised to a few colour bands, ordered-dithered at the joins."""
    w, h = size
    img = Image.new("RGBA", size)
    px = img.load()
    colours = [lerp(top, bottom, i / (bands - 1)) for i in range(bands)]
    for y in range(h):
        pos = y / (h - 1) * (bands - 1)
        lo = int(pos)
        frac = pos - lo
        for x in range(w):
            pick = lo + (1 if frac * 16 > BAYER[y % 4][x % 4] and lo + 1 < bands else 0)
            px[x, y] = colours[pick] + (255,)
    return img


def cloud(draw, cx, cy, scale, body, shade):
    """A chunky pixel cloud made of overlapping rectangles."""
    parts = [(-3, 0, 3, 2), (-2, -1, 2, 0), (-1, -2, 1, -1), (-4, 1, 4, 2)]
    for x0, y0, x1, y1 in parts:
        draw.rectangle([cx + x0 * scale, cy + y0 * scale, cx + x1 * scale - 1, cy + y1 * scale - 1], fill=body)
    draw.rectangle([cx - 4 * scale, cy + 2 * scale - 2, cx + 4 * scale - 1, cy + 2 * scale - 1], fill=shade)


def hills(img, base_y, colour, seed, amplitude, step):
    rnd = random.Random(seed)
    draw = ImageDraw.Draw(img)
    w, h = img.size
    y = base_y
    for x in range(0, w, step):
        y = max(base_y - amplitude, min(base_y + amplitude, y + rnd.choice((-step, 0, 0, step))))
        draw.rectangle([x, y, x + step - 1, h], fill=colour)


def sky(path, top, bottom, cloud_body, cloud_shade, far, near, seed):
    img = banded_gradient((320, 224), top, bottom, bands=6)
    draw = ImageDraw.Draw(img)
    rnd = random.Random(seed)
    for _ in range(6):
        cloud(draw, rnd.randrange(20, 300), rnd.randrange(16, 110), rnd.choice((4, 5, 6)), cloud_body, cloud_shade)
    hills(img, 165, far, seed + 1, 12, 4)
    hills(img, 185, near, seed + 2, 10, 4)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)


def border(path, base, mortar, trim, seed):
    """1920x1080 frame with a transparent 1280x960 window, drawn at 1/4 scale then upscaled."""
    w, h = 480, 270
    img = Image.new("RGBA", (w, h), base + (255,))
    draw = ImageDraw.Draw(img)
    rnd = random.Random(seed)
    bw, bh = 16, 8
    for row, y in enumerate(range(0, h, bh)):
        offset = (bw // 2) * (row % 2)
        for x in range(-offset, w, bw):
            shade = lerp(base, (0, 0, 0), rnd.uniform(0.0, 0.25))
            draw.rectangle([x + 1, y + 1, x + bw - 1, y + bh - 1], fill=shade + (255,))
        draw.line([0, y, w, y], fill=mortar + (255,))
    x0, y0, x1, y1 = 80, 15, 400, 255
    draw.rectangle([x0 - 4, y0 - 4, x1 + 3, y1 + 3], fill=trim + (255,))
    draw.rectangle([x0 - 2, y0 - 2, x1 + 1, y1 + 1], fill=lerp(trim, (0, 0, 0), 0.4) + (255,))
    draw.rectangle([x0, y0, x1 - 1, y1 - 1], fill=(0, 0, 0, 0))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.resize((1920, 1080), Image.NEAREST).save(path)


def icon(path):
    """A big red arcade/switch button, the S4K controller's main input."""
    s = 16
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse([1, 4, 14, 14], fill=(70, 70, 80, 255))        # base
    d.ellipse([3, 2, 12, 11], fill=(150, 20, 30, 255))       # button side
    d.ellipse([3, 1, 12, 9], fill=(220, 40, 50, 255))        # button top
    d.rectangle([5, 3, 6, 4], fill=(255, 170, 170, 255))     # highlight
    img.resize((64, 64), Image.NEAREST).save(path)


if __name__ == "__main__":
    sky(f"{OUT}/sprites/Sky/blue/sky_blue.png",
        top=(70, 130, 230), bottom=(185, 225, 255),
        cloud_body=(250, 250, 255, 255), cloud_shade=(205, 220, 245, 255),
        far=(120, 175, 200, 255), near=(80, 145, 150, 255), seed=4)
    sky(f"{OUT}/sprites/Sky/red/sky_red.png",
        top=(35, 10, 25), bottom=(130, 40, 45),
        cloud_body=(80, 55, 70, 255), cloud_shade=(55, 35, 50, 255),
        far=(70, 30, 45, 255), near=(45, 20, 35, 255), seed=9)
    border(f"{OUT}/img/Borders/border_stone.png", base=(95, 100, 110), mortar=(55, 58, 66), trim=(160, 165, 175), seed=1)
    border(f"{OUT}/img/Borders/border_teal.png", base=(40, 85, 90), mortar=(20, 45, 50), trim=(90, 150, 150), seed=2)
    border(f"{OUT}/img/Borders/border_brick.png", base=(140, 70, 55), mortar=(80, 45, 40), trim=(200, 160, 110), seed=3)
    icon(f"{OUT}/img/icon.png")
    print("Art generated.")
