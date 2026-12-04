#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024 PNG).

Renders entry.png at build time with Pillow only. No network, no
timestamps, no randomness: the same run always writes the same bytes.
Stories below were written in this session from 4 December reports.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (178, 34, 34)
DARK = (24, 24, 24)
GREY = (90, 86, 78)
RULE = (180, 174, 162)
MAPSEA = (214, 228, 232)
MAPLAND = (232, 222, 196)
MAPEDGE = (120, 110, 88)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


F_TITLE = font("DejaVuSerif-Bold.ttf", 44)
F_DATE = font("DejaVuSans-Bold.ttf", 20)
F_SUB = font("DejaVuSans-Bold.ttf", 15)
F_KICK = font("DejaVuSans-Bold.ttf", 11)
F_LEAD_H = font("DejaVuSans-Bold.ttf", 17)
F_LEAD_S = font("DejaVuSans.ttf", 12)
F_CELL_H = font("DejaVuSans-Bold.ttf", 12)
F_CELL_S = font("DejaVuSans.ttf", 10)
F_TICK = font("DejaVuSans.ttf", 11)
F_TICK_B = font("DejaVuSans-Bold.ttf", 11)
F_FOOT = font("DejaVuSans.ttf", 10)
F_MAPN = font("DejaVuSans-Bold.ttf", 11)
F_LEG = font("DejaVuSans.ttf", 12)
F_LEG_B = font("DejaVuSans-Bold.ttf", 12)

LEADS = [
    ("BITCOIN CRASHES",
     "Bitcoin plunges to a two-year low",
     "The coin fell about 12% to near $52,500 after US security agencies "
     "warned that AI advances threaten today's encryption. Crypto stocks "
     "slumped, gold rose, and over $1bn of bullish bets were wiped out."),
    ("UKRAINE HITS BACK",
     "Kyiv answers with a huge drone wave",
     "Ukraine sent hundreds of drones at Russia overnight after three days "
     "of Russian strikes killed at least 33 people. Kyiv marks 4 December "
     "a day of mourning for 13 killed in the capital."),
    ("NVIDIA IN THE DOCK",
     "Chip chief grilled over China smuggling",
     "Nvidia boss Jensen Huang faced a public US Senate hearing on how its "
     "AI chips reached China, as the Justice Dept. subpoenaed the firm in "
     "a chip-smuggling inquiry."),
]

GRID = [
    ("India clears women's quota bills",
     "Parliament passes reservation and delimitation bills; 177 vote yes in the upper house."),
    ("UAE quits Sudan peace group",
     "Abu Dhabi leaves the Quad on Sudan, citing splits over how to end the war."),
    ("UN seeks $2.8bn to fight hunger",
     "Appeal targets famine risk in the Horn of Africa as needs keep rising."),
    ("Quake shakes Turkey's Corum",
     "A magnitude 5.5 tremor strikes the central province; no deaths reported."),
    ("Gukesh draws game seven",
     "The world chess champion holds Sindarov in Geneva; the title match stays level."),
    ("Kim ends his China visit",
     "North Korea's leader wraps up talks with Xi Jinping in Beijing."),
    ("Norway ousts Nobel prize chief",
     "Lawmakers remove the head of the Nobel Peace Prize committee."),
    ("Gaza rains flood tent camps",
     "Winter storms swamp shelters for displaced families; a child is killed."),
    ("Berlin summons Russian envoy",
     "Germany protests after a strike damaged its embassy in Kyiv."),
    ("Ex-Syria officer sent to France",
     "A former commander faces trial over chemical weapons attacks."),
    ("Fort Hood gunman appeals",
     "The condemned shooter asks the Supreme Court to halt Friday's execution."),
    ("Four tigers found dead in India",
     "A tigress and two cubs are among the dead at a Maharashtra sanctuary."),
    ("Flipkart names a new chief",
     "Walmart picks ex-BlackRock executive Rohit Bhagat to run the retailer."),
    ("Narang to lead India's Olympics",
     "Shooter Gagan Narang is confirmed as Indian Olympic Association president."),
    ("Wilson names Victorian cabinet",
     "Victoria's new premier sets her team; the Greens become the opposition."),
    ("Sri Lanka holds 17 fishermen",
     "Navy seizes an Indian boat and detains its crew off the island."),
    ("Strongest El Nino on record",
     "The UN says the climate pattern will peak in December and January."),
    ("Nepal flood toll hits 5,366",
     "Disaster officials revise up the August flood death toll."),
    ("ADB gives Bangladesh $350m",
     "The bank funds a package for modern, inclusive schooling."),
    ("Nepal unveils valley vision",
     "Kathmandu Valley Vision 2040 aims for a cleaner, safer capital region."),
]

TICKER = [
    "Rockefeller tree lit in New York",
    "JFK's $4.2bn Terminal 6 opens",
    "Sweden backs deeper India ties",
    "Denmark signs nuclear pact with France",
    "China drafts robot rules",
    "Poland vows to honour NATO duties",
    "Hasina plans return to Bangladesh",
    "Macron urges firms to keep hiring youth",
    "Women's hockey league grows to 12 teams",
    "Robot solves Rubik's Cube in 0.081s",
]

# (number, place, lon, lat, dx, dy) — dx/dy are small legibility nudges (px)
MARKERS = [
    (1, "Kyiv: drones, day of mourning", 30.5, 50.5, -8, -6),
    (2, "Gaza: rains flood camps", 34.5, 31.5, 0, 12),
    (3, "Corum: magnitude 5.5 quake", 35.0, 40.5, 8, -8),
    (4, "New Delhi: quota bills pass", 77.2, 28.6, 0, 0),
    (5, "Beijing: Kim ends visit", 116.4, 39.9, 0, 0),
    (6, "Washington: Nvidia hearing", -77.0, 38.9, 0, 0),
    (7, "Melbourne: new cabinet", 145.0, -37.8, 0, 0),
    (8, "Horn of Africa: $2.8bn appeal", 45.3, 2.0, 0, 0),
]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
     (-75, 72), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-75, 35),
     (-80, 26), (-84, 30), (-90, 21), (-97, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
    [(-58, 64), (-45, 60), (-40, 64), (-32, 68), (-22, 70), (-30, 76),
     (-45, 76), (-58, 74)],
    [(-80, 9), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-40, -20), (-48, -28), (-58, -38), (-65, -45), (-70, -52),
     (-73, -44), (-73, -37), (-70, -30), (-70, -18), (-77, -12), (-80, -5),
     (-81, 0)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (43, 12), (51, 11), (48, 2), (40, -5), (40, -15), (35, -25), (28, -33),
     (20, -35), (15, -27), (12, -18), (9, -1), (9, 4), (-8, 5), (-15, 12)],
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (5, 53), (8, 57),
     (10, 59), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (25, 65),
     (20, 70), (15, 70), (10, 64), (5, 60), (5, 58), (-2, 55), (-5, 50),
     (-9, 43)],
    [(30, 62), (40, 68), (55, 70), (70, 72), (90, 75), (110, 76), (130, 72),
     (150, 70), (170, 68), (178, 65), (170, 60), (162, 56), (158, 52),
     (142, 50), (140, 40), (130, 35), (127, 33), (122, 30), (120, 22),
     (110, 20), (105, 10), (100, 8), (98, 12), (95, 16), (90, 22), (86, 20),
     (80, 13), (76, 8), (72, 20), (66, 25), (60, 25), (55, 26), (50, 29),
     (48, 30), (44, 29), (40, 32), (36, 36), (32, 38), (28, 40), (30, 45),
     (30, 55)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (132, -32),
     (137, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
     (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
]


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines that fit `width`."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill, max_lines=None,
                 line_h=None):
    lines = wrap(draw, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    lh = line_h or int(fnt.size * 1.25)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------
    d.rectangle([0, 0, W, 6], fill=RED)
    d.text((16, 14), "THE WORLD IN ONE PAGE", font=F_TITLE, fill=INK)
    d.text((16, 66), "FRIDAY 4 DECEMBER 2026", font=F_DATE, fill=RED)
    right = "33 STORIES  •  6 CONTINENTS  •  ONE MAP"
    d.text((W - 16 - d.textlength(right, font=F_DATE), 66), right,
           font=F_DATE, fill=INK)
    d.line([16, 96, W - 16, 96], fill=INK, width=2)
    sub = "The day's news, at a glance: markets, war, politics, sport and science."
    d.text((16, 104), sub, font=F_SUB, fill=GREY)
    d.line([16, 128, W - 16, 128], fill=RULE, width=1)

    # ---- Three leads ----------------------------------------------
    col_w = 320
    x0 = 16
    y = 140
    for i, (kick, head, summ) in enumerate(LEADS):
        x = x0 + i * (col_w + 16)
        if i:
            d.line([x - 8, y, x - 8, y + 128], fill=RULE, width=1)
        d.text((x, y), kick, font=F_KICK, fill=RED)
        y2 = draw_wrapped(d, x, y + 16, head, F_LEAD_H, col_w, INK,
                          max_lines=2, line_h=21)
        draw_wrapped(d, x, y2 + 4, summ, F_LEAD_S, col_w, INK,
                     max_lines=4, line_h=15)
    d.line([16, 276, W - 16, 276], fill=INK, width=2)

    # ---- Map band --------------------------------------------------
    mx0, my0, mx1, my1 = 16, 288, 640, 452
    d.rectangle([mx0, my0, mx1, my1], fill=MAPSEA, outline=INK, width=1)
    d.text((mx0 + 8, my0 + 6), "WHERE IT HAPPENED", font=F_KICK, fill=INK)

    def proj(lon, lat):
        px = mx0 + 10 + (lon + 180) / 360.0 * (mx1 - mx0 - 20)
        py = my0 + 26 + (90 - lat) / 150.0 * (my1 - my0 - 36)
        return (px, py)

    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly],
                  fill=MAPLAND, outline=MAPEDGE)
    for num, _place, lon, lat, dx, dy in MARKERS:
        px, py = proj(lon, lat)
        px, py = px + dx, py + dy
        r = 8
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED,
                  outline=(255, 255, 255), width=2)
        t = str(num)
        tw = d.textlength(t, font=F_MAPN)
        d.text((px - tw / 2, py - 7), t, font=F_MAPN, fill=(255, 255, 255))

    # Legend
    lx = 660
    d.text((lx, 288), "ON THE MAP", font=F_KICK, fill=RED)
    ly = 310
    for num, place, _lon, _lat, _dx, _dy in MARKERS:
        d.ellipse([lx, ly, lx + 16, ly + 16], fill=RED)
        t = str(num)
        tw = d.textlength(t, font=F_MAPN)
        d.text((lx + 8 - tw / 2, ly + 2), t, font=F_MAPN,
               fill=(255, 255, 255))
        draw_wrapped(d, lx + 24, ly + 1, place, F_LEG, W - 16 - lx - 24,
                     INK, max_lines=1, line_h=15)
        ly += 18
    d.line([16, 462, W - 16, 462], fill=INK, width=2)

    # ---- Grid: 20 stories, 4 cols x 5 rows -----------------------
    gx, gy = 16, 474
    cw, ch = 242, 82
    for idx, (head, summ) in enumerate(GRID):
        col, row = idx % 4, idx // 4
        x = gx + col * (cw + 8)
        yy = gy + row * (ch + 6)
        if col:
            d.line([x - 4, yy + 2, x - 4, yy + ch - 6], fill=RULE, width=1)
        d.text((x, yy), "%d." % (idx + 1), font=F_KICK, fill=RED)
        y2 = draw_wrapped(d, x + 20, yy, head, F_CELL_H, cw - 20, INK,
                          max_lines=2, line_h=15)
        draw_wrapped(d, x + 20, y2 + 2, summ, F_CELL_S, cw - 20, GREY,
                     max_lines=2, line_h=13)
    d.line([16, 900, W - 16, 900], fill=INK, width=2)

    # ---- Ticker ----------------------------------------------------
    ty = 912
    d.rectangle([16, ty, W - 16, ty + 62], fill=DARK)
    d.text((28, ty + 8), "THE WIRE", font=F_TICK_B, fill=(255, 200, 60))
    avail = W - 16 - 28
    for row_i, row in enumerate(["  •  ".join(TICKER[:5]),
                                 "  •  ".join(TICKER[5:])]):
        size = 11
        while size > 8 and d.textlength(row, font=font("DejaVuSans.ttf", size)) > avail:
            size -= 1
        d.text((28, ty + 26 + row_i * 17), row,
               font=font("DejaVuSans.ttf", size), fill=(240, 240, 240))

    # ---- Footer ----------------------------------------------------
    foot = ("All 33 stories happened or were first reported on Friday 4 December 2026. "
            "Headlines written for this page from that day's reports.")
    d.text((16, 986), foot, font=F_FOOT, fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out)


if __name__ == "__main__":
    main()
