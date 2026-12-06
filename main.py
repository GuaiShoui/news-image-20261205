#!/usr/bin/env python3
"""Sum up Saturday 5 December 2026's world news in one image.

Writes a 1024x1024 PNG newspaper front page to /output/entry.png
(or $ENTRY_OUTPUT for local testing). No network access, no clock,
no randomness: the news text is embedded below and the output is
byte-identical on every run.

Run:  python3 main.py
Needs: Pillow (PIL). Fonts are bundled in ./fonts (DejaVu, free licence).
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")

INK = (26, 26, 26)
PAPER = (247, 243, 234)
RED = (178, 34, 34)
MUTED = (90, 86, 78)
RULE = (26, 26, 26)
CARD = (255, 252, 245)
TAG_BG = (178, 34, 34)
TAG_FG = (255, 255, 255)
BLUE = (31, 58, 95)

BASE = os.path.dirname(os.path.abspath(__file__))


def font(name, size):
    return ImageFont.truetype(os.path.join(BASE, "fonts", name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)  # noqa: E731
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731
F_REG = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, fill=INK, leading=None):
    """Draw wrapped paragraph, return y after the last line."""
    lh = leading or int(fnt.size * 1.32)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def headline(draw, x, y, text, fnt, max_w, fill=INK, leading=None):
    return para(draw, x, y, text, fnt, max_w, fill=fill, leading=leading)


def tag(draw, x, y, text, fnt):
    w = int(draw.textlength(text, font=fnt)) + 18
    h = fnt.size + 12
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=TAG_BG)
    draw.text((x + 9, y + 6), text, font=fnt, fill=TAG_FG)
    return w


LEAD_HEAD = "F-16 DOWN IN THE STRAIT OF HORMUZ \u2014 PILOT RESCUED"
LEAD_DECK = (
    "A US F-16 fighter jet went down near the Strait of Hormuz on Friday. "
    "The pilot ejected off the coast of Oman and was picked up by an "
    "American drone boat. President Trump said the pilot was \u201cin great "
    "shape\u201d; what brought the jet down is still unclear."
)

STORIES = [
    (
        "UKRAINE",
        "Russian missile hits Kyiv shopping centre",
        "At least four killed and twelve wounded as a missile struck the "
        "Oasis mall in Kyiv.",
    ),
    (
        "RED SEA",
        "Saudis blame Houthis; tanker hit off Fujairah",
        "Riyadh vowed a military response after a tanker was attacked "
        "near Fujairah.",
    ),
    (
        "PAKISTAN",
        "Gunmen storm Reko Diq mine, take hostages",
        "Militants hit the copper-gold mine in Balochistan and seized "
        "20+ workers.",
    ),
    (
        "RUSSIA",
        "Five dead in blast at nuclear research centre",
        "Five killed in an explosion at the nuclear research centre "
        "in Sarov.",
    ),
]

PAPUA_LINE = "INDONESIA  \u2014  At least 62 killed in a week of unrest in Papua, police say"

ALSO = [
    "OECD: world growth at 3.2% in 2026",
    "Lagarde elected chair of World Economic Forum",
    "Trump names Mike Waltz as press secretary",
    "Ebola outbreak tops 12,500 cases, 6,166 dead",
    "22+ killed in tunnel fire in Fujian, China",
    "23 migrants die as a boat sinks off Tunisia",
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # margin
    right = W - mx

    # ---- Masthead ----
    d.line([(mx, 30), (right, 30)], fill=RULE, width=4)
    d.text((mx, 44), "THE WORLD TODAY", font=F_SERIF(74), fill=INK)
    d.text((mx, 128), "SATURDAY, 5 DECEMBER 2026", font=F_BOLD(26), fill=RED)
    sub = "The day's world news \u2014 in one image"
    sw = d.textlength(sub, font=F_REG(24))
    d.text((right - sw, 132), sub, font=F_REG(24), fill=MUTED)
    d.line([(mx, 172), (right, 172)], fill=RULE, width=4)
    d.line([(mx, 178), (right, 178)], fill=RULE, width=1)

    # ---- Lead story ----
    y = 198
    tag(d, mx, y, "LEAD  \u00b7  STRAIT OF HORMUZ", F_BOLD(20))
    y += 46
    y = headline(d, mx, y, LEAD_HEAD, F_BOLD(38), right - mx, leading=46)
    y += 6
    y = para(d, mx, y, LEAD_DECK, F_REG(22), right - mx, fill=(52, 52, 52))
    y += 12
    d.line([(mx, y), (right, y)], fill=RULE, width=2)
    y += 14

    # ---- Story grid: 2 columns x 2 rows ----
    col_w = (right - mx - 24) // 2
    row_h = 168
    for i, (region, head, deck) in enumerate(STORIES):
        cx = mx + (i % 2) * (col_w + 24)
        cy = y + (i // 2) * row_h
        d.rounded_rectangle([cx, cy, cx + col_w, cy + row_h - 14],
                            radius=6, fill=CARD, outline=(214, 208, 194))
        tx, ty = cx + 16, cy + 12
        tag(d, tx, ty, region, F_BOLD(16))
        ty += 38
        ty = headline(d, tx, ty, head, F_BOLD(23), col_w - 32, leading=28)
        para(d, tx, ty + 4, deck, F_REG(18), col_w - 32, fill=(52, 52, 52),
             leading=23)
    y += 2 * row_h + 2

    # ---- Papua banner line ----
    d.text((mx, y), PAPUA_LINE, font=F_BOLD(21), fill=BLUE)
    y += 34
    d.line([(mx, y), (right, y)], fill=RULE, width=2)
    y += 12

    # ---- Also today ----
    d.text((mx, y), "ALSO TODAY", font=F_BOLD(22), fill=RED)
    y += 32
    half = (right - mx - 24) // 2
    for i, item in enumerate(ALSO):
        cx = mx + (i % 2) * (half + 24)
        cy = y + (i // 2) * 28
        d.text((cx, cy), "\u2022  " + item, font=F_REG(18), fill=INK)
    y += 3 * 28 + 10

    # ---- Footer ----
    d.line([(mx, y), (right, y)], fill=RULE, width=1)
    foot = ("Headlines as reported on 5 December 2026  \u00b7  Sources: AP, Reuters, "
            "Xinhua, WION  \u00b7  Drawn by program \u2014 no photograph")
    d.text((mx, y + 8), foot, font=F_REG(16), fill=MUTED)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG")
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
