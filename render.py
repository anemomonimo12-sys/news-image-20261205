#!/usr/bin/env python3
"""Render the front page for Saturday 5 December 2026.

A broadsheet-style summary of the day's world news, drawn with PIL
from flat shapes and DejaVu fonts only. No network, no external
images: every pixel is drawn here.

Layout (1024x1024): masthead, one full-width lead story, then two
rows of two stories. Each panel has a kicker + headline, a small
flat illustration, and a short body line.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 30

PAPER = (250, 246, 236)
INK = (24, 24, 22)
RED = (178, 34, 28)
BLUE = (28, 64, 120)
TEAL = (14, 110, 110)
GOLD = (176, 124, 24)
GREY = (96, 94, 88)
PANEL = (255, 253, 247)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_wrapped(draw, text, fnt, x, y, max_w, fill, leading=None):
    """Draw text wrapped to max_w; returns y after the last line."""
    if leading is None:
        leading = int(fnt.size * 1.18)
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def panel(draw, x0, y0, x1, y1, accent):
    draw.rounded_rectangle([x0, y0, x1, y1], radius=10,
                           fill=PANEL, outline=INK, width=2)
    draw.rectangle([x0, y0, x1, y0 + 8], fill=accent)


def kicker(draw, x, y, label, color=RED):
    draw.text((x, y), label, font=font(SANS_B, 24), fill=color)
    return y + 34


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- Masthead -------------------------------------------------------
d.rectangle([MARGIN, 26, W - MARGIN, 28], fill=INK)
d.text((W // 2, 40), "T H E   W O R L D   I N   O N E   D A Y",
       font=font(SANS_B, 26), fill=GREY, anchor="ma")
date_size = 60
while (date_size > 40 and d.textlength(
        "SATURDAY 5 DECEMBER 2026",
        font=font(SERIF_B, date_size)) > W - 2 * MARGIN - 10):
    date_size -= 2
d.text((W // 2, 76), "SATURDAY 5 DECEMBER 2026",
       font=font(SERIF_B, date_size), fill=INK, anchor="ma")
d.rectangle([MARGIN, 152, W - MARGIN, 158], fill=RED)
d.rectangle([MARGIN, 162, W - MARGIN, 164], fill=INK)

# ---- Lead story: F-16 down near Hormuz ------------------------------
LX0, LY0, LX1, LY1 = MARGIN, 178, W - MARGIN, 448
panel(d, LX0, LY0, LX1, LY1, RED)
# Illustration, left column: a jet diving over waves, a drone boat below.
ix, iy = LX0 + 40, LY0 + 52
d.polygon([(ix, iy + 30), (ix + 130, iy + 8), (ix + 170, iy + 26),
           (ix + 130, iy + 44), (ix + 40, iy + 48)], fill=(90, 100, 110),
          outline=INK)
d.polygon([(ix + 120, iy + 8), (ix + 128, iy - 14), (ix + 142, iy + 10)],
          fill=(90, 100, 110), outline=INK)
d.polygon([(ix + 40, iy + 48), (ix + 70, iy + 62), (ix + 96, iy + 46)],
          fill=(90, 100, 110), outline=INK)
for wy in (iy + 96, iy + 116, iy + 136):
    d.arc([ix - 10, wy - 12, ix + 60, wy + 12], start=200, end=340,
          fill=BLUE, width=4)
    d.arc([ix + 70, wy - 12, ix + 140, wy + 12], start=200, end=340,
          fill=BLUE, width=4)
    d.arc([ix + 150, wy - 12, ix + 220, wy + 12], start=200, end=340,
          fill=BLUE, width=4)
# Drone boat: small hull with a mast.
d.rectangle([ix + 60, iy + 168, ix + 170, iy + 188], fill=TEAL,
            outline=INK, width=2)
d.line([ix + 115, iy + 168, ix + 115, iy + 138], fill=INK, width=3)
d.ellipse([ix + 108, iy + 130, ix + 122, iy + 144], fill=RED)
d.text((ix + 115, iy + 190), "DRONE BOAT RESCUE", font=font(SANS_B, 20),
       fill=TEAL, anchor="ma")
# Text, right column.
tx = LX0 + 320
y = kicker(d, tx, LY0 + 24, "THE GULF  •  WAR")
d.text((tx, y), "F-16 DOWN IN", font=font(SERIF_B, 54), fill=INK)
d.text((tx, y + 58), "THE GULF", font=font(SERIF_B, 54), fill=INK)
text_wrapped(d, "US jet crashes near the Strait of Hormuz; pilot "
             "rescued by a drone boat. Cause unclear.",
             font(SANS, 26), tx, y + 130, LX1 - tx - 28, INK)

# ---- Small panels ----------------------------------------------------
half_w = (W - 2 * MARGIN - 20) // 2
AX0, AX1 = MARGIN, MARGIN + half_w
BX0, BX1 = MARGIN + half_w + 20, W - MARGIN


def small_panel(x0, y0, x1, y1, accent, kick, kick_color, head_lines,
                body, art):
    panel(d, x0, y0, x1, y1, accent)
    y = kicker(d, x0 + 24, y0 + 18, kick, kick_color)
    for line in head_lines:
        d.text((x0 + 24, y), line, font=font(SERIF_B, 38), fill=INK)
        y += 42
    band_y = y + 6
    art(x0 + 24, band_y)
    text_wrapped(d, body, font(SANS, 24), x0 + 150, band_y,
                 x1 - x0 - 174, INK)


def art_coin(x, y):
    d.ellipse([x + 8, y + 6, x + 72, y + 70], fill=GOLD, outline=INK,
              width=2)
    d.text((x + 40, y + 12), "B", font=font(SANS_B, 42), fill=INK,
           anchor="ma")
    d.line([(x + 84, y + 14), (x + 102, y + 40), (x + 118, y + 64)],
           fill=RED, width=5)
    d.polygon([(x + 118, y + 64), (x + 102, y + 64), (x + 118, y + 50)],
              fill=RED)


def art_plane(x, y):
    # Small propeller plane trailing leaflets.
    d.polygon([(x + 6, y + 34), (x + 96, y + 18), (x + 112, y + 30),
               (x + 96, y + 44), (x + 30, y + 50)], fill=(200, 200, 190),
              outline=INK)
    d.polygon([(x + 56, y + 18), (x + 66, y - 6), (x + 78, y + 20)],
              fill=(200, 200, 190), outline=INK)
    d.line([x + 108, y + 18, x + 108, y + 44], fill=INK, width=3)
    for i, (lx, ly) in enumerate([(x + 22, y + 62), (x + 48, y + 72),
                                  (x + 76, y + 62)]):
        d.rectangle([lx, ly, lx + 14, ly + 18], fill=(255, 255, 255),
                    outline=GREY, width=1)
        d.line([lx + 3, ly + 6, lx + 11, ly + 6], fill=GREY, width=2)
        d.line([lx + 3, ly + 11, lx + 11, ly + 11], fill=GREY, width=2)


def art_mine(x, y):
    # Mine headframe over a shaft, with a barrier.
    d.line([x + 20, y + 4, x + 44, y + 58], fill=INK, width=5)
    d.line([x + 78, y + 4, x + 54, y + 58], fill=INK, width=5)
    d.line([x + 14, y + 18, x + 84, y + 18], fill=INK, width=4)
    d.line([x + 10, y + 36, x + 88, y + 36], fill=INK, width=4)
    d.rectangle([x + 8, y + 58, x + 90, y + 68], fill=(60, 50, 40))
    for bx in (x + 6, x + 30, x + 54, x + 78):
        d.rectangle([bx, y + 72, bx + 12, y + 84], fill=RED, outline=INK,
                    width=1)


def art_chip(x, y):
    # A chip on a stamped document.
    d.rectangle([x + 6, y + 4, x + 82, y + 74], fill=(255, 255, 255),
                outline=INK, width=2)
    for j in range(3):
        d.line([x + 16, y + 18 + j * 14, x + 72, y + 18 + j * 14],
               fill=(150, 148, 140), width=3)
    d.rectangle([x + 86, y + 32, x + 114, y + 60], fill=INK)
    d.rectangle([x + 92, y + 38, x + 108, y + 54], fill=TEAL)


# Middle row.
small_panel(AX0, 456, AX1, 696, GOLD, "MARKETS  •  CRYPTO", GOLD,
            ["BITCOIN BELOW", "$50,000"],
            "Slides to about $43,000 on AI encryption fears.",
            art_coin)
small_panel(BX0, 456, BX1, 696, BLUE, "THE AMERICAS  •  CUBA", BLUE,
            ["LEAFLETS OVER", "HAVANA"],
            "Small plane drops flyers over Havana; Cuba calls "
            "it an airspace violation.",
            art_plane)

# Bottom row.
small_panel(AX0, 712, AX1, 952, RED, "ASIA  •  PAKISTAN", RED,
            ["HOSTAGES AT", "REKO DIQ"],
            "Militants storm Barrick's mine in Balochistan, "
            "seize foreign workers.",
            art_mine)
small_panel(BX0, 712, BX1, 952, TEAL, "TECH  •  BUSINESS", TEAL,
            ["NVIDIA MISSES", "ITS 10-Q"],
            "Delays quarterly filing, admits 'material "
            "weaknesses' in controls.",
            art_chip)

# ---- Footer -----------------------------------------------------------
d.rectangle([MARGIN, 966, W - MARGIN, 968], fill=INK)
d.text((W // 2, 976), "SATURDAY 5 DECEMBER 2026  •  THE WORLD IN ONE DAY",
       font=font(SANS_B, 20), fill=GREY, anchor="ma")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")
