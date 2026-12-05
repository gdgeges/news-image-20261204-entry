#!/usr/bin/env python3
"""Compose the 4 December 2026 world-news front page (1024x1024, JPEG in entry.png).

Refreshed 2026-12-05: the lead is the genuine 4 December ballistic strike on
Kyiv (Reuters, 4 Dec: two killed, at least 11 wounded); the fourth grid panel
is the Sarov nuclear centre blast (five killed, no radiation leaked, first
reported 4 Dec); the second brief is the Papua riot toll announced 4 Dec
(62 killed, 69 injured, more than 11,000 evacuated); the US panel is John
Bolton's six-month sentence, handed down 4 Dec.
"""
import os
from PIL import Image, ImageDraw, ImageFont, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "assets")
W = H = 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (158, 24, 24)
NAVY = (24, 48, 84)
GREY = (90, 88, 82)
RULE = (120, 115, 100)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_image(path, w, h):
    im = Image.open(path).convert("RGB")
    return ImageOps.fit(im, (w, h), Image.LANCZOS)


def draw_trefoil(d, x, y, w, h):
    """Flat radiation-trefoil panel for the Sarov nuclear centre story."""
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    cx, cy = x + w // 2, y + h // 2
    r = 42
    box = [cx - r, cy - r, cx + r, cy + r]
    # three 60-degree blades: up, lower right, lower left
    for start in (240, 0, 120):
        d.pieslice(box, start, start + 60, fill=(240, 220, 130))
    # gap ring, then the centre disk
    d.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=NAVY)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(240, 220, 130))
    d.ellipse([cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6],
              outline=(52, 78, 118), width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 28  # margin
    x0, x1 = m, W - m

    # ---- Masthead ----
    d.text((W // 2, 34), "THE WORLD IN ONE DAY", font=font(SERIF_B, 56),
           fill=INK, anchor="ma")
    d.line([(x0, 96), (x1, 96)], fill=INK, width=3)
    d.line([(x0, 101), (x1, 101)], fill=INK, width=1)
    d.text((W // 2, 116), "FRIDAY 4 DECEMBER 2026", font=font(SANS_B, 30),
           fill=RED, anchor="ma")
    d.text((W // 2, 152), "The day's world news, in one page", font=font(SERIF, 20),
           fill=GREY, anchor="ma")
    d.line([(x0, 184), (x1, 184)], fill=RULE, width=2)

    # ---- Lead story: Ukraine ----
    ly = 196
    img.paste(fit_image(os.path.join(ASSETS, "media-generation-kyiv-third-night-0-1e48b846-abb8-49a0-a7d1-abb40a3df87d.webp"), 470, 220), (x0, ly))
    tx = x0 + 470 + 22
    tw = x1 - tx
    d.text((tx, ly + 2), "WAR IN UKRAINE", font=font(SANS_B, 20), fill=RED)
    hl = wrap(d, "Ballistic missiles strike Kyiv", font(SERIF_B, 38), tw)
    y = ly + 32
    for line in hl:
        d.text((tx, y), line, font=font(SERIF_B, 38), fill=INK)
        y += 46
    deck = wrap(d, "Two killed and at least 11 wounded as Russian missiles hit homes across the capital.",
                font(SANS, 19), tw)
    for line in deck:
        d.text((tx, y), line, font=font(SANS, 19), fill=INK)
        y += 25
    d.line([(x0, ly + 236), (x1, ly + 236)], fill=RULE, width=2)

    # ---- Grid: 2 x 2 ----
    gy = ly + 250
    cw = (x1 - x0 - 20) // 2
    ch_img = 100
    row_h = 235
    cells = [
        ("india", "ASIA", "India passes women's reservation bills",
         "Parliament approves the delimitation package reserving a third of seats for women."),
        ("elnino", "CLIMATE", "Super El Nino to peak this winter, UN warns",
         "WMO says the event could rank among the strongest since 1950 as it peaks."),
        ("capitol", "UNITED STATES", "Bolton sentenced to six months in prison",
         "Trump's ex-national security adviser is jailed over classified information."),
        (None, "RUSSIA", "Blast at Sarov nuclear centre kills five",
         "Explosion and fire at Russia's main nuclear weapons research centre; no radiation leaked."),
    ]
    files = {
        "india": "media-generation-india-parliament-bills-0-417bcf58-1039-4d6d-8aa3-d8b5a220f357.webp",
        "elnino": "media-generation-el-nino-pacific-storm-0-f81c2e2c-b36c-4575-9aea-7cc82549ccf9.webp",
        "capitol": "media-generation-us-capitol-senate-0-d76cfa7c-9cd0-412d-a69b-6b96da98ebb4.webp",
    }
    for i, (key, kicker, head, deck) in enumerate(cells):
        cx = x0 + (i % 2) * (cw + 20)
        cy = gy + (i // 2) * row_h
        if key is None:
            draw_trefoil(d, cx, cy, cw, ch_img)
        else:
            img.paste(fit_image(os.path.join(ASSETS, files[key]), cw, ch_img), (cx, cy))
        yy = cy + ch_img + 6
        d.text((cx, yy), kicker, font=font(SANS_B, 15), fill=RED)
        yy += 19
        for line in wrap(d, head, font(SERIF_B, 21), cw):
            d.text((cx, yy), line, font=font(SERIF_B, 21), fill=INK)
            yy += 26
        for line in wrap(d, deck, font(SANS, 15), cw):
            d.text((cx, yy), line, font=font(SANS, 15), fill=GREY)
            yy += 20
    d.line([(x0, gy + row_h - 6), (x1, gy + row_h - 6)], fill=RULE, width=1)
    d.line([(x0, gy + 2 * row_h - 6), (x1, gy + 2 * row_h - 6)], fill=RULE, width=2)

    # ---- Briefs strip ----
    by = gy + 2 * row_h + 8
    bw = cw
    briefs = [
        ("SUDAN", "UAE quits Sudan Quad as UN seeks $2.8bn",
         "Guterres appeals for aid against growing famine risk in the Horn of Africa."),
        ("INDONESIA", "Papua riot toll reaches 62 dead",
         "Police say 69 injured and more than 11,000 evacuated as the unrest grips the region."),
    ]
    for i, (kicker, head, deck) in enumerate(briefs):
        bx = x0 + i * (bw + 20)
        d.text((bx, by), kicker + "  |  ", font=font(SANS_B, 15), fill=RED)
        d.text((bx + d.textlength(kicker + "  |  ", font=SANS_B, 15)), by),
               head, font=font(SANS_B, 15), fill=INK)
        yy = by + 22
        for line in wrap(d, deck, font(SANS, 15), bw):
            d.text((bx, yy), line, font=font(SANS, 15), fill=GREY)
            yy += 20

    # ---- Footer ----
    fy = by + 68
    d.line([(x0, fy), (x1, fy)], fill=RULE, width=1)
    d.text((W // 2, fy + 8), "Sources: Reuters, AP, Al Jazeera, Economic Times, Jagran Josh, UN / WMO  |  All events reported on 4 December 2026",
           font=font(SANS, 14), fill=GREY, anchor="ma")

    out = os.path.join(HERE, "entry.png")
    img.save(out, "JPEG", quality=88, optimize=True)
    print("saved", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
