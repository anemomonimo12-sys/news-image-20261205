#!/usr/bin/env python3
"""Front-page style summary of the world news of 5 December 2026.

Draws a single 1024x1024 newspaper page with PIL only: flat shapes,
DejaVu fonts, no network access and no external image assets.
Running the script writes entry.png next to this file, byte for byte
the same on every run.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_PATH = os.path.join(HERE, "entry.png")

W = 1024
H = 1024

PAPER = (247, 243, 233)
CARD = (255, 254, 249)
INK = (26, 26, 30)
FAINT = (96, 94, 88)
RULE = (52, 50, 46)
CARD_EDGE = (203, 196, 178)
RED = (176, 32, 30)
SKY = (197, 220, 240)
SEA = (64, 106, 158)
GOLD = (206, 152, 32)
COPPER = (178, 108, 48)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


def serif_bold(size):
    return font("DejaVuSerif-Bold.ttf", size)


def sans_bold(size):
    return font("DejaVuSans-Bold.ttf", size)


def sans(size):
    return font("DejaVuSans.ttf", size)


def wrap(draw, text, fnt, max_width):
    """Split text into lines that each fit within max_width pixels."""
    lines = []
    current = ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def centered(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


def paragraph(draw, x, y, text, fnt, fill, max_width, leading):
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- icons

def icon_coin(draw, box):
    """Gold coin with a B, for the markets story."""
    x0, y0, x1, y1 = box
    draw.ellipse(box, fill=GOLD, outline=(150, 108, 20), width=3)
    inner = (x0 + 9, y0 + 9, x1 - 9, y1 - 9)
    draw.ellipse(inner, outline=(150, 108, 20), width=2)
    centered(draw, (x0 + x1) / 2, y0 + 15, "B", sans_bold(44), (122, 84, 10))


def icon_plane_leaflets(draw, box):
    """Little aeroplane scattering paper sheets, for the Cuba story."""
    x0, y0, x1, y1 = box
    draw.polygon([(x0 + 8, y0 + 28), (x0 + 58, y0 + 20), (x0 + 76, y0 + 31),
                  (x0 + 56, y0 + 35), (x0 + 12, y0 + 36)], fill=INK)
    draw.polygon([(x0 + 34, y0 + 25), (x0 + 48, y0 + 8), (x0 + 56, y0 + 8),
                  (x0 + 49, y0 + 26)], fill=INK)
    draw.polygon([(x0 + 12, y0 + 31), (x0 + 4, y0 + 16), (x0 + 14, y0 + 14),
                  (x0 + 22, y0 + 29)], fill=INK)
    for dx, dy, tilt in ((16, 52, 3), (42, 62, -3), (64, 50, 2)):
        pts = [(x0 + dx, y0 + dy + tilt), (x0 + dx + 15, y0 + dy),
               (x0 + dx + 17, y0 + dy + 11), (x0 + dx + 2, y0 + dy + 14)]
        draw.polygon(pts, fill=(255, 255, 255), outline=INK)


def icon_mine_headframe(draw, box):
    """Copper-mine headframe tower, for the Balochistan story."""
    x0, y0, x1, y1 = box
    base_y = y1 - 6
    draw.line([(x0 + 14, base_y), (x0 + 34, y0 + 10)], fill=COPPER, width=5)
    draw.line([(x0 + 70, base_y), (x0 + 50, y0 + 10)], fill=COPPER, width=5)
    draw.line([(x0 + 22, base_y - 26), (x0 + 62, base_y - 26)],
              fill=COPPER, width=4)
    draw.line([(x0 + 28, base_y - 48), (x0 + 56, base_y - 48)],
              fill=COPPER, width=4)
    draw.line([(x0 + 34, y0 + 10), (x0 + 50, y0 + 10)], fill=COPPER, width=4)
    draw.ellipse((x0 + 36, y0 + 2, x0 + 48, y0 + 14), outline=INK, width=3)
    draw.line([(x0 + 8, base_y), (x1 - 8, base_y)], fill=INK, width=3)
    draw.polygon([(x0 + 52, base_y), (x0 + 66, base_y - 14),
                  (x0 + 80, base_y)], fill=(150, 128, 96))


def icon_filing(draw, box):
    """A report sheet stamped late, for the Nvidia story."""
    x0, y0, x1, y1 = box
    draw.rectangle((x0 + 8, y0 + 2, x1 - 8, y1 - 2), fill=(255, 255, 255),
                   outline=INK, width=3)
    for i in range(3):
        ly = y0 + 17 + i * 12
        draw.line([(x0 + 17, ly), (x1 - 17 - (i % 2) * 10, ly)],
                  fill=FAINT, width=3)
    draw.rounded_rectangle((x0 + 19, y1 - 31, x1 - 19, y1 - 11),
                           radius=4, outline=RED, width=3)
    centered(draw, (x0 + x1) / 2, y1 - 28, "LATE", sans_bold(14), RED)


# ------------------------------------------------------- lead picture

def lead_picture(draw, box):
    """Jet going down over the sea; a crewless boat hurries to the pilot."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=SKY)
    # sun, top right
    draw.ellipse((x1 - 78, y0 + 18, x1 - 30, y0 + 66), fill=(244, 200, 84))
    # distant headland on the horizon
    horizon = y0 + 148
    draw.polygon([(x0, horizon), (x0 + 90, horizon - 26), (x0 + 190, horizon),
                  (x0, horizon)], fill=(140, 160, 150))
    # sea
    draw.rectangle((x0, horizon, x1, y1), fill=SEA)
    for wy in range(horizon + 22, y1 - 8, 26):
        for wx in range(x0 + 14, x1 - 40, 74):
            draw.arc((wx, wy, wx + 34, wy + 12), 180, 360,
                     fill=(214, 232, 246), width=2)
    # stricken jet seen from above, nose tipping down to the right,
    # drawn as a flat silhouette and rotated into its dive
    plan = [(60, 0), (67, 26), (110, 72), (110, 83), (69, 68), (84, 100),
            (84, 109), (63, 98), (57, 98), (36, 109), (36, 100), (51, 68),
            (10, 83), (10, 72), (53, 26)]
    cx = sum(p[0] for p in plan) / len(plan)
    cy = sum(p[1] for p in plan) / len(plan)
    ang = math.radians(38)
    cos_a, sin_a = math.cos(ang), math.sin(ang)
    jet = []
    for px_, py_ in plan:
        dx, dy = px_ - cx, py_ - cy
        jet.append((x0 + 118 + dx * cos_a - dy * sin_a,
                    y0 + 66 + dx * sin_a + dy * cos_a))
    draw.polygon(jet, fill=(58, 62, 70))
    for sx, sy, r in ((52, 30, 8), (36, 20, 11), (18, 10, 14)):
        draw.ellipse((x0 + sx - r, y0 + sy - r, x0 + sx + r, y0 + sy + r),
                     fill=(168, 168, 172))
    # parachute with the pilot under it, right of the jet
    px, py = x0 + 268, y0 + 52
    draw.pieslice((px - 34, py - 20, px + 34, py + 26), 180, 360, fill=RED)
    draw.line([(px - 30, py + 4), (px, py + 42)], fill=INK, width=2)
    draw.line([(px + 30, py + 4), (px, py + 42)], fill=INK, width=2)
    draw.ellipse((px - 5, py + 40, px + 5, py + 50), fill=INK)
    draw.line([(px, py + 50), (px, py + 64)], fill=INK, width=3)
    # unmanned rescue boat: hull, mast and antenna, nobody aboard
    bx, by = x0 + 196, y1 - 58
    draw.polygon([(bx, by), (bx + 118, by), (bx + 100, by + 24),
                  (bx + 16, by + 24)], fill=(38, 44, 54))
    draw.rectangle((bx + 44, by - 20, bx + 78, by), fill=(238, 240, 244),
                   outline=INK, width=2)
    draw.line([(bx + 92, by), (bx + 92, by - 30)], fill=INK, width=3)
    draw.ellipse((bx + 88, by - 36, bx + 96, by - 28), outline=RED, width=2)
    # wake behind the boat
    draw.line([(bx - 34, by + 16), (bx + 2, by + 12)], fill=(214, 232, 246),
              width=3)
    draw.line([(bx - 26, by + 24), (bx + 4, by + 22)], fill=(214, 232, 246),
              width=3)
    draw.rectangle(box, outline=RULE, width=2)


# ------------------------------------------------------------- layout

def masthead(draw):
    draw.line([(36, 30), (988, 30)], fill=RULE, width=2)
    centered(draw, 512, 44, "THE WORLD IN ONE PAGE", serif_bold(58), INK)
    draw.line([(36, 122), (988, 122)], fill=RULE, width=5)
    draw.line([(36, 132), (988, 132)], fill=RULE, width=2)
    f = sans_bold(19)
    draw.text((36, 142), "5 DECEMBER 2026", font=f, fill=RED)
    right = "FIVE STORIES FROM AROUND THE GLOBE"
    draw.text((988 - draw.textlength(right, font=f), 142), right,
              font=f, fill=INK)
    draw.line([(36, 172), (988, 172)], fill=RULE, width=2)


def story_card(draw, box, kicker, headline, body, icon=None):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=CARD, outline=CARD_EDGE, width=2)
    draw.rectangle((x0, y0, x0 + 8, y1), fill=RED)
    tx = x0 + 26
    draw.text((tx, y0 + 16), kicker, font=sans_bold(16), fill=RED)
    text_right = x1 - 18
    if icon is not None:
        icon(draw, (x1 - 108, y0 + 44, x1 - 24, y0 + 128))
        text_right = x1 - 122
    y = paragraph(draw, tx, y0 + 44, headline, sans_bold(27), INK,
                  text_right - tx, 34)
    paragraph(draw, tx, y + 8, body, sans(19), (58, 58, 62),
              x1 - 18 - tx, 26)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    masthead(draw)

    # Lead story: the Hormuz rescue, picture on the left, words on the right.
    draw.rectangle((36, 188, 988, 452), fill=CARD, outline=CARD_EDGE, width=2)
    lead_picture(draw, (52, 204, 372, 436))
    lx = 396
    draw.text((lx, 208), "MIDDLE EAST  -  STRAIT OF HORMUZ",
              font=sans_bold(17), fill=RED)
    y = paragraph(draw, lx, 238,
                  "F-16 Down at Hormuz - Drone Boat Saves the Pilot",
                  serif_bold(37), INK, 988 - 18 - lx, 45)
    paragraph(draw, lx, y + 10,
              "A U.S. Air Force F-16 went down near the Strait of Hormuz. "
              "The pilot ejected safely and was picked up from the water "
              "by an unmanned rescue boat - a drone vessel with no crew "
              "aboard reached him first.",
              sans(20), (58, 58, 62), 988 - 18 - lx, 28)

    # Four more stories in a two-by-two grid.
    story_card(
        draw, (36, 468, 500, 716), "MARKETS  -  CRYPTOCURRENCY",
        "Bitcoin Slumps Under $50,000, Near $43,000",
        "The slide deepened as investors feared new AI tools could one "
        "day crack the encryption that secures the currency.",
        icon=icon_coin)
    story_card(
        draw, (524, 468, 988, 716), "CUBA  -  HAVANA",
        "Leaflets for Democracy Rain Over Havana",
        "A small plane crossed the capital dropping pro-democracy "
        "leaflets, which fluttered down over the streets of Havana.",
        icon=icon_plane_leaflets)
    story_card(
        draw, (36, 732, 500, 972), "PAKISTAN  -  BALOCHISTAN",
        "Hostages Seized at Reko Diq Copper Mine",
        "Militants stormed Barrick's Reko Diq copper mine in "
        "Balochistan and took foreign workers hostage.",
        icon=icon_mine_headframe)
    story_card(
        draw, (524, 732, 988, 972), "TECHNOLOGY  -  NVIDIA",
        "Nvidia Misses 10-Q Deadline, Admits Weak Controls",
        "The chip maker failed to file its quarterly 10-Q report on "
        "time and admitted material weaknesses in its financial "
        "controls.",
        icon=icon_filing)

    draw.line([(36, 986), (988, 986)], fill=RULE, width=2)
    centered(draw, 512, 994,
             "All five stories were first reported on 5 December 2026.",
             sans(16), FAINT)

    img.save(OUT_PATH, format="PNG")
    return OUT_PATH


if __name__ == "__main__":
    print(build())
