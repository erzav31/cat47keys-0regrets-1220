#!/usr/bin/env python3
"""Cat caught on keyboard denying everything. PIL only, 1024x1024."""
import os
from PIL import Image, ImageDraw, ImageFont

S = 2
W = 1024 * S
img = Image.new("RGB", (W, W), (24, 28, 58))
d = ImageDraw.Draw(img, "RGBA")


def font(size, bold=True):
    paths = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
    ]
    for p in paths:
        try:
            return ImageFont.truetype(p, size * S)
        except Exception:
            pass
    return ImageFont.load_default(size=size * S)


def rr(box, r, **kw):
    d.rounded_rectangle([v * S for v in box], r * S, **kw)


def ell(box, **kw):
    d.ellipse([v * S for v in box], **kw)


def line(pts, fill, width):
    d.line([(x * S, y * S) for x, y in pts], fill=fill, width=width * S, joint="curve")


def poly(pts, **kw):
    d.polygon([(x * S, y * S) for x, y in pts], **kw)


def text(xy, s, size, fill, anchor="mm"):
    d.text((xy[0] * S, xy[1] * S), s, font=font(size), fill=fill, anchor=anchor)

# wall glow
for i in range(28):
    ell([512 - 620 + i * 8, -420 + i * 8, 512 + 620 - i * 8, 620 - i * 8],
        fill=(52, 70, 130, 10))
# desk
d.rectangle([0, 820 * S, W, W], fill=(92, 58, 40))
d.rectangle([0, 820 * S, W, 842 * S], fill=(122, 80, 52))

# monitor with gibberish
rr([150, 48, 874, 448], 28, fill=(16, 18, 30), outline=(90, 110, 170), width=6 * S)
rr([178, 76, 846, 408], 16, fill=(10, 42, 48))
gib = ["asdfghjkl;;;;;;;", "qwertyuiop[[[[[", "zzzzzzzzzzzzzz", "mmmmmmmmmmmmm"]
for i, g in enumerate(gib):
    text((212, 122 + i * 62), g, 40, (110, 255, 190), anchor="lm")
rr([612, 84, 832, 146], 12, fill=(220, 52, 52))
text((722, 116), "EMAIL SENT", 30, (255, 255, 255))
d.rectangle([472 * S, 448 * S, 552 * S, 500 * S], fill=(16, 18, 30))
rr([392, 492, 632, 522], 12, fill=(16, 18, 30))

# keyboard (trapezoid desk slab)
poly([(70, 800), (954, 800), (1000, 992), (24, 992)], fill=(34, 38, 62))
for row in range(3):
    y = 822 + row * 56
    for col in range(12):
        x = 92 + col * 70 + row * 10
        pressed = (row == 1 and col in (8, 9)) or (row == 2 and col == 9)
        rr([x, y, x + 56, y + 42], 8,
           fill=(235, 80, 80) if pressed else (210, 218, 238))
text((512, 972), "47 KEYS PRESSED", 26, (255, 220, 120))

# tail curling right
line([(760, 800), (900, 780), (940, 700), (880, 640)], (238, 138, 52), 44)
line([(880, 640), (850, 610)], (255, 190, 110), 40)

# cat body sitting on keyboard
ell([300, 610, 724, 900], fill=(244, 150, 58))
ell([392, 690, 632, 900], fill=(255, 205, 140))
for x in (360, 420, 604, 664):
    line([(x, 650), (x - 14, 720)], (205, 105, 34), 16)

# ears
poly([(330, 430), (300, 250), (470, 340)], fill=(244, 150, 58))
poly([(694, 430), (724, 250), (554, 340)], fill=(244, 150, 58))
poly([(345, 400), (330, 300), (430, 350)], fill=(255, 170, 170))
poly([(679, 400), (694, 300), (594, 350)], fill=(255, 170, 170))
# head
ell([292, 330, 732, 720], fill=(250, 164, 70))
for x in (440, 512, 584):
    line([(x, 348), (x, 408)], (205, 105, 34), 18)
# muzzle
ell([408, 560, 616, 700], fill=(255, 222, 175))
# wide innocent eyes, pupils glancing away
for cx in (420, 604):
    ell([cx - 62, 452, cx + 62, 576], fill=(255, 255, 255))
    ell([cx - 52, 478, cx + 8, 562], fill=(28, 24, 24))
    ell([cx - 42, 490, cx - 18, 516], fill=(255, 255, 255))
# raised brows
line([(352, 436), (470, 414)], (120, 62, 20), 14)
line([(554, 414), (672, 436)], (120, 62, 20), 14)
# nose + small denying o mouth
poly([(488, 596), (536, 596), (512, 624)], fill=(235, 110, 130))
ell([490, 636, 534, 680], outline=(120, 62, 20), width=8 * S)
# whiskers
for dy in (-18, 8, 34):
    line([(400, 612 + dy), (250, 592 + dy * 2)], (255, 240, 220), 6)
    line([(624, 612 + dy), (774, 592 + dy * 2)], (255, 240, 220), 6)
# blush
ell([322, 580, 402, 630], fill=(255, 140, 140, 120))
ell([622, 580, 702, 630], fill=(255, 140, 140, 120))

# left paw raised: stop / not me
line([(350, 700), (238, 596)], (244, 150, 58), 64)
ell([178, 512, 300, 634], fill=(250, 164, 70))
for dx in (-34, 0, 34):
    ell([239 + dx - 20, 496, 239 + dx + 20, 552], fill=(255, 190, 190))
ell([206, 556, 272, 616], fill=(255, 190, 190))
# right paw planted on red keys
line([(674, 710), (760, 838)], (244, 150, 58), 68)
ell([700, 812, 832, 900], fill=(250, 164, 70))
for dx in (-38, 0, 38):
    line([(766 + dx, 884), (766 + dx, 852)], (205, 105, 34), 8)

# speech bubble
ell([36, 70, 300, 216], fill=(255, 255, 255))
poly([(250, 190), (330, 300), (180, 205)], fill=(255, 255, 255))
text((168, 128), "NOT ME.", 46, (24, 28, 58))
text((168, 176), "0 regrets", 28, (220, 52, 52))

out = os.environ.get("OUTPUT_PATH", "/output/entry.png")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
img.resize((1024, 1024), Image.LANCZOS).save(out, "PNG")
