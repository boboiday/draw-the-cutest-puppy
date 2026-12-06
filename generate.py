#!/usr/bin/env python3
"""Draw the cutest puppy, entirely in code.

Renders entry.png (1024x1024) with Pillow only: no photos, no copied
artwork, every pixel comes from shapes drawn here. The drawing is done
at 2x resolution and downscaled for smooth edges. Fixed seed and no
clock input, so two runs produce byte-identical output.
"""

import math
import random
from PIL import Image, ImageDraw, ImageFilter

SEED = 20261206
SIZE = 1024
SCALE = 2
W = SIZE * SCALE

CREAM_TOP = (255, 243, 220)
CREAM_BOTTOM = (244, 214, 178)
FUR = (232, 178, 108)
FUR_DARK = (198, 138, 72)
FUR_LIGHT = (247, 214, 158)
EAR = (176, 116, 58)
EAR_INNER = (214, 158, 104)
MUZZLE = (252, 234, 200)
NOSE = (74, 48, 38)
EYE = (46, 30, 24)
PINK = (244, 158, 158)
BOW = (214, 58, 66)
BOW_DARK = (168, 36, 46)
RUG = (228, 178, 168)
RUG_DARK = (204, 146, 138)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vertical_gradient(size, top, bottom):
    img = Image.new("RGB", (size, size))
    px = img.load()
    for y in range(size):
        c = lerp(top, bottom, y / (size - 1))
        for x in range(size):
            px[x, y] = c
    return img


def soft_ellipse(draw, box, fill):
    draw.ellipse(box, fill=fill)


def heart(draw, cx, cy, s, fill):
    """A small heart centred at (cx, cy) with size s."""
    r = s * 0.32
    draw.ellipse([cx - s * 0.52, cy - s * 0.45, cx - s * 0.52 + 2 * r,
                  cy - s * 0.45 + 2 * r], fill=fill)
    draw.ellipse([cx + s * 0.52 - 2 * r, cy - s * 0.45, cx + s * 0.52,
                  cy - s * 0.45 + 2 * r], fill=fill)
    draw.polygon([(cx - s * 0.52, cy - s * 0.05), (cx + s * 0.52, cy - s * 0.05),
                  (cx, cy + s * 0.55)], fill=fill)


def rotated_layer(size, draw_fn, angle, center):
    """Draw on a transparent layer, rotate it, return the layer."""
    layer = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    draw_fn(d)
    return layer.rotate(angle, resample=Image.BICUBIC, center=center)


def main():
    rng = random.Random(SEED)

    img = vertical_gradient(W, CREAM_TOP, CREAM_BOTTOM).convert("RGBA")

    # Warm glow behind the puppy.
    glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for i in range(60, 0, -1):
        a = int(10 * (1 - i / 60.0) ** 2) + 4
        r = 700 * i / 60.0
        gd.ellipse([W / 2 - r, W / 2 - 90 - r, W / 2 + r, W / 2 - 90 + r],
                   fill=(255, 226, 170, a))
    img = Image.alpha_composite(img, glow)

    # Soft rug under the puppy.
    rug = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rug)
    rd.ellipse([W * 0.10, W * 0.78, W * 0.90, W * 0.97], fill=RUG + (255,))
    rd.ellipse([W * 0.14, W * 0.795, W * 0.86, W * 0.955], fill=RUG_DARK + (255,))
    rd.ellipse([W * 0.17, W * 0.81, W * 0.83, W * 0.94], fill=RUG + (255,))
    for k in range(9):
        x = W * (0.22 + 0.072 * k)
        rd.ellipse([x, W * 0.865, x + 26, W * 0.865 + 26], fill=(255, 240, 220, 220))
    img = Image.alpha_composite(img, rug)

    base = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    d = ImageDraw.Draw(base)
    cx = W / 2

    # --- Body: a plump sitting torso, chest forward. ---
    d.ellipse([cx - 330, 1180, cx + 330, 1780], fill=FUR + (255,))
    d.ellipse([cx - 260, 1120, cx + 260, 1560], fill=FUR_LIGHT + (255,))
    # Belly shading on the lower sides.
    d.ellipse([cx - 330, 1380, cx - 120, 1780], fill=FUR_DARK + (90,))
    d.ellipse([cx + 120, 1380, cx + 330, 1780], fill=FUR_DARK + (90,))

    # --- Back paws peeking out at the sides of the rug. ---
    d.ellipse([cx - 400, 1620, cx - 210, 1760], fill=FUR + (255,))
    d.ellipse([cx + 210, 1620, cx + 400, 1760], fill=FUR + (255,))

    # --- Head group, drawn on its own layer so it can tilt. ---
    head = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    hd = ImageDraw.Draw(head)
    hcx, hcy = cx, 760

    # Floppy ears: long, hanging past the cheeks, darker than the fur.
    hd.ellipse([hcx - 470, hcy - 260, hcx - 150, hcy + 420], fill=EAR + (255,))
    hd.ellipse([hcx + 150, hcy - 260, hcx + 470, hcy + 420], fill=EAR + (255,))
    hd.ellipse([hcx - 420, hcy - 200, hcx - 210, hcy + 300], fill=EAR_INNER + (255,))
    hd.ellipse([hcx + 210, hcy - 200, hcx + 420, hcy + 300], fill=EAR_INNER + (255,))
    # Ear shading: darker outer edge, lighter top fold.
    hd.ellipse([hcx - 470, hcy - 260, hcx - 330, hcy + 380], fill=(140, 88, 44, 110))
    hd.ellipse([hcx + 330, hcy - 260, hcx + 470, hcy + 380], fill=(140, 88, 44, 110))

    # Head: big round skull with a tuft of fur on top.
    hd.ellipse([hcx - 380, hcy - 360, hcx + 380, hcy + 360], fill=FUR + (255,))
    hd.ellipse([hcx - 380, hcy - 360, hcx + 380, hcy + 40], fill=FUR_LIGHT + (70,))
    for tx, ty, tw in ((-120, -330, 90), (-30, -355, 100), (70, -330, 90)):
        hd.polygon([(hcx + tx - tw // 2, hcy + ty + 60), (hcx + tx, hcy + ty - 70),
                    (hcx + tx + tw // 2, hcy + ty + 60)], fill=FUR + (255,))

    # Cheeks: soft cream puffs on both sides of the muzzle.
    hd.ellipse([hcx - 300, hcy + 60, hcx - 60, hcy + 280], fill=MUZZLE + (255,))
    hd.ellipse([hcx + 60, hcy + 60, hcx + 300, hcy + 280], fill=MUZZLE + (255,))

    # Muzzle + nose.
    hd.ellipse([hcx - 175, hcy + 110, hcx + 175, hcy + 330], fill=MUZZLE + (255,))
    hd.rounded_rectangle([hcx - 95, hcy + 120, hcx + 95, hcy + 205],
                         radius=45, fill=NOSE + (255,))
    hd.ellipse([hcx - 60, hcy + 128, hcx - 8, hcy + 160], fill=(255, 255, 255, 90))
    # Mouth: a tiny w curve under the nose, with a peeking pink tongue.
    hd.arc([hcx - 110, hcy + 190, hcx, hcy + 300], 10, 170, fill=NOSE + (255,), width=10)
    hd.arc([hcx, hcy + 190, hcx + 110, hcy + 300], 10, 170, fill=NOSE + (255,), width=10)
    hd.rounded_rectangle([hcx - 52, hcy + 235, hcx + 52, hcy + 330],
                         radius=48, fill=(240, 130, 130, 255))
    hd.line([hcx, hcy + 250, hcx, hcy + 320], fill=(200, 90, 90, 255), width=6)

    # Eyes: big, round, glossy — the heart of the cuteness.
    for ex in (hcx - 185, hcx + 185):
        ey = hcy - 80
        hd.ellipse([ex - 92, ey - 105, ex + 92, ey + 105], fill=EYE + (255,))
        hd.ellipse([ex - 92, ey - 105, ex + 92, ey + 30], fill=(70, 46, 36, 255))
        hd.ellipse([ex - 58, ey - 78, ex + 8, ey - 12], fill=(255, 255, 255, 255))
        hd.ellipse([ex + 28, ey + 18, ex + 62, ey + 52], fill=(255, 255, 255, 200))
        # Lower lid line keeps the eyes soft, not staring.
        hd.arc([ex - 92, ey - 105, ex + 92, ey + 105], 20, 160,
               fill=FUR_DARK + (255,), width=8)

    # Eyebrows: two small raised arcs that give a hopeful look.
    hd.arc([hcx - 275, hcy - 265, hcx - 95, hcy - 130], 200, 340,
           fill=FUR_DARK + (255,), width=14)
    hd.arc([hcx + 95, hcy - 265, hcx + 275, hcy - 130], 200, 340,
           fill=FUR_DARK + (255,), width=14)

    # Blush: warm pink circles on the cheeks.
    hd.ellipse([hcx - 335, hcy + 95, hcx - 195, hcy + 195], fill=PINK + (120,))
    hd.ellipse([hcx + 195, hcy + 95, hcx + 335, hcy + 195], fill=PINK + (120,))

    # Red bow on the left ear — the one charming detail.
    bow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    bd = ImageDraw.Draw(bow)
    bx, by = hcx - 395, hcy - 285
    bd.polygon([(bx - 150, by - 80), (bx - 30, by - 10), (bx - 30, by + 10),
                (bx - 150, by + 80)], fill=BOW + (255,))
    bd.polygon([(bx + 150, by - 80), (bx + 30, by - 10), (bx + 30, by + 10),
                (bx + 150, by + 80)], fill=BOW + (255,))
    bd.polygon([(bx - 150, by - 80), (bx - 30, by - 10), (bx - 30, by + 10),
                (bx - 150, by + 80)], outline=BOW_DARK + (255,), width=8)
    bd.polygon([(bx + 150, by - 80), (bx + 30, by - 10), (bx + 30, by + 10),
                (bx + 150, by + 80)], outline=BOW_DARK + (255,), width=8)
    bd.ellipse([bx - 42, by - 42, bx + 42, by + 42], fill=BOW_DARK + (255,))
    bd.ellipse([bx - 26, by - 30, bx + 6, by + 2], fill=(255, 255, 255, 110))
    bow = bow.rotate(-28, resample=Image.BICUBIC, center=(bx, by))
    head = Image.alpha_composite(head, bow)

    head = head.rotate(-5, resample=Image.BICUBIC, center=(hcx, hcy))
    base = Image.alpha_composite(base, head)

    # --- Front paws with toe beans, resting on the rug. ---
    for px in (cx - 165, cx + 165):
        d.ellipse([px - 130, 1560, px + 130, 1760], fill=FUR + (255,))
        d.ellipse([px - 130, 1560, px + 130, 1640], fill=FUR_LIGHT + (120,))
        # Three toe lines and a pink pad on each paw.
        for txi in (-62, 0, 62):
            d.line([px + txi, 1700, px + txi, 1752], fill=FUR_DARK + (255,), width=7)
        d.ellipse([px - 58, 1648, px + 58, 1720], fill=(240, 150, 150, 255))

    # A few freckle-like fur speckles on the chest for texture.
    for _ in range(26):
        fx = cx + rng.randint(-220, 220)
        fy = rng.randint(1180, 1520)
        d.ellipse([fx, fy, fx + 9, fy + 9], fill=FUR_DARK + (70,))

    img = Image.alpha_composite(img, base)

    # --- Floating hearts and dust motes: light, sparse, never competing. ---
    deco = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    dd = ImageDraw.Draw(deco)
    heart(dd, W * 0.13, W * 0.16, 120, (244, 150, 150, 200))
    heart(dd, W * 0.87, W * 0.22, 90, (244, 150, 150, 170))
    heart(dd, W * 0.82, W * 0.10, 64, (244, 150, 150, 150))
    for _ in range(14):
        mx = rng.randint(60, W - 60)
        my = rng.randint(60, int(W * 0.5))
        dd.ellipse([mx, my, mx + 12, my + 12], fill=(255, 220, 150, 130))
    img = Image.alpha_composite(img, deco)

    # --- Soft vignette: gentle darkening at the corners only. ---
    vig = Image.new("L", (W, W), 0)
    vd = ImageDraw.Draw(vig)
    vd.ellipse([-W * 0.25, -W * 0.25, W * 1.25, W * 1.25], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(260))
    dark = Image.new("RGBA", (W, W), (120, 70, 30, 255))
    img = Image.composite(img, Image.alpha_composite(img, dark),
                          vig.point(lambda v: 255 - int((255 - v) * 0.45)))

    img = img.convert("RGB").resize((SIZE, SIZE), Image.LANCZOS)
    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
