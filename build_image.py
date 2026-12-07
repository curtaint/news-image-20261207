#!/usr/bin/env python3
"""Draw the news-image-20261207 front page from scratch.

One-page newspaper front page, "THE WORLD TODAY", summing up Monday
7 December 2026: tankers ablaze in the Strait of Hormuz (headline),
the F-16 friendly-fire finding, a Houthi drone hitting Riyadh's
Faisaliah Tower, the killing of Hamas military chief Nafez Sabih, and
Schumer stepping down; plus an ALSO TODAY strip.

Everything is drawn with PIL shapes and real rendered text: no
AI-generated imagery, no network, no randomness, no clock. Running
this script twice produces byte-identical output.

Sources (checked 7 December 2026):
- Hormuz tankers: AFP via Manila Times, IANS, Mehr News, Jordan News
- F-16 friendly fire: U.S. Central Command, via Business Recorder /
  SimpleLife daily digest
- Riyadh drone: Business Recorder, iqmia daily summary
- Hamas chief Nafez Sabih: AP, Times of Israel, Jerusalem Post,
  Japan Times
- Schumer: New York Times, Dawn, NHK, CBS/BBC
- ALSO TODAY: Premier League ruling (SimpleLife), Arkansas tornado
  (iqmia), Tianwen-2 (iqmia), Meta teen accounts (SimpleLife),
  Bolsonaro sentence (SimpleLife), DOJ/Nvidia (iqmia)
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (179, 38, 30)
GRAY = (90, 90, 90)
SEA = (22, 50, 74)
SKY = (216, 228, 236)
SUN = (232, 196, 106)
HULL = (31, 41, 55)
FLAME = (232, 106, 28)
FLAME_DARK = (200, 60, 20)
SMOKE = (120, 120, 118)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    path = os.path.join(FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


SERIF_BOLD = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def center(draw, y, text, fnt, fill=INK, x0=0, x1=W):
    w = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size + 4


def draw_illustration(draw, x0, y0, x1, y1):
    """Hand-drawn Strait of Hormuz scene: tanker on fire, mines, jet."""
    draw.rectangle([x0, y0, x1, y1], fill=SKY, outline=INK, width=2)
    # sun
    draw.ellipse([x1 - 110, y0 + 14, x1 - 66, y0 + 58], fill=SUN, outline=INK, width=1)
    # small jet silhouette, top left
    jx, jy = x0 + 30, y0 + 22
    draw.polygon([(jx, jy + 6), (jx + 46, jy), (jx + 52, jy + 4),
                  (jx + 30, jy + 8), (jx + 34, jy + 14), (jx + 18, jy + 12),
                  (jx + 6, jy + 16), (jx, jy + 10)], fill=INK)
    # sea
    sea_y = y0 + 78
    draw.rectangle([x0, sea_y, x1, y1], fill=SEA)
    for wx in range(x0 + 12, x1 - 10, 46):
        draw.arc([wx, sea_y + 26, wx + 34, sea_y + 38], 0, 180,
                 fill=(255, 255, 255), width=2)
    # naval mines (spiked circles) in the water
    for mx, my in ((x0 + 96, y1 - 22), (x1 - 150, y1 - 16)):
        for k in range(8):
            import math
            ang = math.pi * k / 4
            draw.line([mx + 10 * math.cos(ang), my + 10 * math.sin(ang),
                       mx + 20 * math.cos(ang), my + 20 * math.sin(ang)],
                      fill=INK, width=3)
        draw.ellipse([mx - 11, my - 11, mx + 11, my + 11], fill=INK)
    # tanker hull
    hx0, hx1 = x0 + 210, x1 - 240
    deck_y = sea_y + 16
    draw.polygon([(hx0, deck_y), (hx1, deck_y), (hx1 - 26, sea_y + 44),
                  (hx0 + 34, sea_y + 44)], fill=HULL)
    draw.rectangle([hx0, deck_y - 6, hx1, deck_y], fill=(200, 60, 20))
    # containers on deck
    conts = [(RED, 0), ((196, 148, 44), 1), ((44, 120, 110), 2),
             ((120, 120, 118), 3), (RED, 4)]
    cw = (hx1 - hx0 - 120) // 5
    for color, i in conts:
        cx = hx0 + 14 + i * (cw + 4)
        draw.rectangle([cx, deck_y - 34, cx + cw, deck_y - 6],
                       fill=color, outline=INK, width=1)
    # bridge tower
    bx = hx1 - 96
    draw.rectangle([bx, deck_y - 52, bx + 66, deck_y - 6], fill=(235, 235, 235),
                   outline=INK, width=1)
    for wy in (deck_y - 46, deck_y - 32, deck_y - 18):
        draw.rectangle([bx + 8, wy, bx + 58, wy + 8], fill=SEA)
    # flames mid-ship
    fx = hx0 + 190
    for dx, fh, col in ((-34, 52, FLAME_DARK), (0, 66, FLAME),
                        (34, 46, (240, 170, 40))):
        draw.polygon([(fx + dx - 16, deck_y - 6), (fx + dx, deck_y - 6 - fh),
                      (fx + dx + 16, deck_y - 6)], fill=col)
    # smoke
    for sx, sy, r in ((fx - 8, y0 + 26, 12), (fx + 14, y0 + 12, 15),
                      (fx + 34, y0 + 26, 10)):
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=SMOKE)


def draw_story(draw, x, y, w, h, kicker, headline, summary):
    draw.text((x, y), kicker, font=SANS_BOLD(15), fill=RED)
    y += 22
    draw.line([x, y, x + 64, y], fill=RED, width=3)
    y += 10
    hl = wrap(draw, headline, SERIF_BOLD(24), w)
    for line in hl[:2]:
        draw.text((x, y), line, font=SERIF_BOLD(24), fill=INK)
        y += 30
    y += 4
    for line in wrap(draw, summary, SANS(16), w)[:3]:
        draw.text((x, y), line, font=SANS(16), fill=INK)
        y += 21
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([20, 20, W - 21, H - 21], outline=INK, width=3)

    # masthead
    y = 42
    y = center(d, y, "THE WORLD TODAY", SERIF_BOLD(64))
    d.line([36, 122, W - 36, 122], fill=INK, width=2)
    d.line([36, 127, W - 36, 127], fill=INK, width=1)
    y = 138
    y = center(d, y, "MONDAY  ·  7 DECEMBER 2026", SANS_BOLD(20))

    # headline block
    y = 172
    y = center(d, y, "STRAIT OF HORMUZ  ·  MINES AT SEA", SANS_BOLD(21), fill=RED)
    y = 202
    y = center(d, y, "TANKERS ABLAZE", SERIF_BOLD(76))
    y = center(d, y, "IN HORMUZ", SERIF_BOLD(76))
    deck = ("Iran says two tankers struck mines and caught fire on Sunday, "
            "one under U.S. fighter-jet escort. Tehran also claims it "
            "seized two U.S. drones.")
    y = 352
    for line in wrap(d, deck, SANS(20), 860):
        y = center(d, y, line, SANS(20))
    draw_illustration(d, 36, 404, W - 36, 522)
    d.line([36, 538, W - 36, 538], fill=INK, width=2)

    # 2x2 story grid
    gx, gw, gap = 36, 466, 20
    gy = 556
    row_h = 156
    stories = [
        ("U.S. MILITARY", "F-16 DOWNED BY FRIENDLY FIRE",
         "CENTCOM says another American aircraft mistakenly shot down "
         "the jet near the strait. Its pilot was rescued by an "
         "uncrewed drone boat."),
        ("SAUDI ARABIA", "DRONE HITS RIYADH TOWER",
         "A Houthi drone struck the Faisaliah Tower skyscraper in the "
         "Saudi capital as regional tensions keep rising."),
        ("GAZA", "HAMAS MILITARY CHIEF KILLED",
         "Israel says its Gaza City strike killed Nafez Sabih, the fifth "
         "head of the armed wing since Oct. 7, 2023. Three commanders "
         "also died."),
        ("U.S. SENATE", "SCHUMER TO STEP DOWN",
         "Democratic leader, 76, will not seek re-election in 2028, "
         "ending a near 50-year career in Congress."),
    ]
    for i, (kicker, headline, summary) in enumerate(stories):
        cx = gx + (i % 2) * (gw + gap)
        cy = gy + (i // 2) * (row_h + 20)
        draw_story(d, cx, cy, gw, row_h, kicker, headline, summary)
    d.line([512, 556, 512, 888], fill=GRAY, width=1)
    d.line([36, 732, W - 36, 732], fill=GRAY, width=1)

    # ALSO TODAY strip
    d.rectangle([36, 908, W - 36, 962], fill=INK)
    also = ("ALSO TODAY   ·   Man City chiefs knew of a "
            "revenue-inflation plan  ·  Arkansas tornado injures dozens  ·  "
            "China's Tianwen-2 grabs an asteroid sample  ·  Meta removes "
            "1.5M teen accounts after Australia's ban  ·  Brazil eases "
            "Bolsonaro sentence")
    y = 914
    for line in wrap(d, also, SANS_BOLD(15), 936):
        d.text((52, y), line, font=SANS_BOLD(15), fill=(255, 255, 255))
        y += 20

    # footer
    center(d, 972, "MONDAY  ·  7 DECEMBER 2026   —   Sources: AP · Reuters · "
                   "AFP · Al Jazeera", SANS(14), fill=GRAY)

    img.save(OUT, format="PNG")
    print("wrote %s (%d bytes)" % (OUT, os.path.getsize(OUT)))


if __name__ == "__main__":
    main()
