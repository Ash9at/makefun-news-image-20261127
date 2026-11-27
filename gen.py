#!/usr/bin/env python3
"""Render the 27 November 2026 world-news front page as a single PNG.

All thirty stories below were first reported on Friday 27 November 2026
(UTC, or Friday in the local time zone). The picture is drawn entirely
with Pillow vector shapes and DejaVu text: no photographic or AI imagery.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 227)
INK = (25, 25, 25)
SOFT = (90, 84, 70)
RED = (166, 30, 30)
NAVY = (22, 50, 79)
GOLD = (201, 162, 39)
RULE = (180, 172, 150)
PANEL = (255, 253, 245)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

# (headline, detail, icon-key or None) -- every headline/detail pair is
# written to fit on one line each at 11px in a 434px column.
SECTIONS = [
    ("EUROPE", (31, 78, 121), [
        ("Russia fires 155 drones at Ukraine",
         "110 shot down; 1 killed in Zaporizhzhia", "drone"),
        ("Spain votes on Sunday",
         "Conservatives lead as snap-election campaign ends", "ballot"),
        ("Russian flotilla turns back from Libya",
         "Convoy U-turns after warship sunk off Benghazi", "ship"),
        ("Hernández de Cos to lead the ECB",
         "Spain's pick wins race for central-bank chief", None),
        ("Estonia scrambles NATO jets",
         "Air-threat warning over possible drone activity", None),
    ]),
    ("AFRICA", (46, 107, 52), [
        ("Congo Ebola outbreak passes 12,000 cases",
         "5,900+ dead in second-largest outbreak", "virus"),
        ("Uganda trials mRNA Ebola vaccine",
         "Africa's first trial against Bundibugyo strain", None),
        ("Johannesburg elects Mashaba mayor",
         "ANC-backed deal keeps its influence", None),
        ("8 dead on migrant boat off Canaries",
         "About 100 rescued as arrivals surge", None),
        ("Kenya cult leader guilty over 123 deaths",
         "Mackenzie convicted of manslaughter in Mombasa", None),
    ]),
    ("LATIN AMERICA", (128, 84, 40), [
        ("Venezuela mulls easing opposition bans",
         "Restrictions on opposition politicians may lift", None),
        ("Ecuador accuses Colombia of bombing",
         "Bogota blamed for blast inside Ecuador", None),
    ]),
]

RIGHT_SECTIONS = [
    ("MIDDLE EAST", (138, 90, 0), [
        ("Iran denies Kuwait drone strike",
         "Tehran offers joint probe; Italy to complain", "radar"),
        ("Coalition hits 50 Houthi targets",
         "Strikes in Sanaa, Hodeidah, Saada after refinery hit", "flame"),
        ("Two more tankers hit mines near Hormuz",
         "Vessels catch fire off Oman's Khasab", "tanker"),
        ("Israel says it killed Iran's intel chief",
         "Claim adds to Gulf escalation", None),
        ("Trump backs Iraq's crackdown",
         "Baghdad moves against militias, closes crossings", None),
    ]),
    ("NORTH AMERICA", (166, 30, 30), [
        ("Thanksgiving storm cuts power to 800,000+",
         "600,000 still dark Friday; Macy's parade delayed", "storm"),
        ("Hackers breach USAF Cloud One",
         "Sensitive tactical and logistics data at risk", "cloudlock"),
        ("Trump: I asked Putin to pull back",
         "US president pressed Moscow on Europe aggression", None),
        ("OpenAI countersues Apple",
         "Trade-secrets fight, FT reports", "chip"),
        ("Judge blocks birthright-citizenship order",
         "Second federal judge halts Trump rule", None),
        ("Black Friday shoppers return to malls",
         "Retailers chase inflation-hit spending", "bag"),
        ("Strobe Talbott dies at 80",
         "Former deputy secretary of state", None),
    ]),
    ("ASIA-PACIFIC", (107, 46, 122), [
        ("China stocks surge on stimulus pledge",
         "Shanghai jumps 3.7%; state investors to step in", "chart"),
        ("Nvidia halts AI server shipments",
         "Stop affects Malaysia, Singapore, Indonesia", None),
        ("Fashion brands shift orders from Bangladesh",
         "Zara, H&M move $254m to India amid unrest", None),
        ("South Korea repatriates North Koreans",
         "Rare return across the border", None),
    ]),
    ("OCEANIA", (0, 110, 130), [
        ("NZ coalition one seat short of majority",
         "65 of 130; kingmaker party holds balance", "ballot"),
    ]),
]

TIMELINE = [
    ("OVERNIGHT", "155 drones fired at Ukraine"),
    ("MORNING", "Shanghai stocks jump 3.7%"),
    ("AFTERNOON", "EU summit ends with no deal"),
    ("EVENING", "Black Friday shopping begins"),
]

NUMBERS = [
    ("155", "drones fired at Ukraine"),
    ("110", "shot down by air defences"),
    ("12,000+", "Ebola cases in Congo"),
    ("16", "UN hunger hotspots"),
    ("$97.71", "Brent crude a barrel"),
    ("$3,565", "gold an ounce"),
    ("800,000+", "US homes lost power"),
    ("65 / 130", "NZ coalition seats"),
]

LEAD_SUMMARY = [
    "After 12+ hours of talks, EU leaders left Brussels without",
    "agreeing the bloc's 2028-2034 budget - or a 45bn euro loan",
    "to fund Ukraine in 2027. 24 states backed the loan; a final",
    "decision waits until December.",
]


def star_points(cx, cy, r_out, r_in, rotation=-90):
    pts = []
    for i in range(10):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rotation + i * 36)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_star(d, cx, cy, r, fill):
    d.polygon(star_points(cx, cy, r, r * 0.45), fill=fill)


def draw_icon(d, key, x, y, s, color):
    """A 26px pictogram drawn with plain shapes. (x, y) is the top-left."""
    if key == "drone":
        d.rectangle([x + 8, y + 11, x + 18, y + 16], fill=color)
        for cx in (x + 4, x + 22):
            d.ellipse([cx - 4, y + 2, cx + 4, y + 10], outline=color, width=2)
            d.line([cx, y + 10, cx, y + 13], fill=color, width=2)
        d.line([x + 2, y + 20, x + 24, y + 20], fill=color, width=2)
        d.ellipse([x + 10, y + 20, x + 16, y + 26], outline=color, width=2)
    elif key == "ballot":
        d.rectangle([x + 4, y + 12, x + 22, y + 24], outline=color, width=2)
        d.rectangle([x + 10, y + 12, x + 16, y + 16], fill=color)
        d.polygon([(x + 8, y + 10), (x + 14, y + 2), (x + 18, y + 10)], fill=color)
    elif key == "ship":
        d.polygon([(x + 2, y + 14), (x + 24, y + 14), (x + 20, y + 22),
                   (x + 6, y + 22)], fill=color)
        d.line([x + 13, y + 14, x + 13, y + 4], fill=color, width=2)
        d.polygon([(x + 13, y + 4), (x + 21, y + 7), (x + 13, y + 10)], fill=color)
    elif key == "radar":
        d.arc([x + 2, y + 4, x + 24, y + 26], 200, 340, fill=color, width=2)
        d.arc([x + 7, y + 9, x + 19, y + 21], 200, 340, fill=color, width=2)
        d.line([x + 13, y + 15, x + 22, y + 6], fill=color, width=2)
        d.ellipse([x + 11, y + 13, x + 15, y + 17], fill=color)
    elif key == "flame":
        d.polygon([(x + 13, y + 1), (x + 19, y + 10), (x + 22, y + 16),
                   (x + 18, y + 24), (x + 8, y + 24), (x + 4, y + 16),
                   (x + 8, y + 10)], fill=color)
        d.polygon([(x + 13, y + 12), (x + 17, y + 17), (x + 15, y + 22),
                   (x + 11, y + 22), (x + 9, y + 17)], fill=(246, 241, 227))
    elif key == "tanker":
        d.rectangle([x + 2, y + 12, x + 24, y + 20], fill=color)
        d.rectangle([x + 17, y + 6, x + 23, y + 12], fill=color)
        d.line([x + 2, y + 23, x + 8, y + 23], fill=color, width=2)
        d.line([x + 11, y + 23, x + 17, y + 23], fill=color, width=2)
    elif key == "storm":
        d.ellipse([x + 2, y + 6, x + 14, y + 16], fill=color)
        d.ellipse([x + 10, y + 2, x + 24, y + 16], fill=color)
        d.rectangle([x + 2, y + 11, x + 24, y + 16], fill=color)
        d.polygon([(x + 14, y + 15), (x + 9, y + 22), (x + 13, y + 22),
                   (x + 10, y + 26), (x + 17, y + 17), (x + 13, y + 17)],
                  fill=GOLD)
    elif key == "cloudlock":
        d.ellipse([x + 2, y + 8, x + 12, y + 16], fill=color)
        d.ellipse([x + 9, y + 4, x + 21, y + 16], fill=color)
        d.rectangle([x + 2, y + 11, x + 21, y + 16], fill=color)
        d.rectangle([x + 9, y + 15, x + 16, y + 23], outline=color, width=2)
        d.arc([x + 10, y + 11, x + 15, y + 17], 180, 360, fill=color, width=2)
    elif key == "virus":
        d.ellipse([x + 7, y + 7, x + 19, y + 19], fill=color)
        for ang in range(0, 360, 45):
            a = math.radians(ang)
            d.line([x + 13 + 9 * math.cos(a), y + 13 + 9 * math.sin(a),
                    x + 13 + 13 * math.cos(a), y + 13 + 13 * math.sin(a)],
                   fill=color, width=2)
        d.ellipse([x + 10, y + 10, x + 13, y + 13], fill=PAPER)
        d.ellipse([x + 15, y + 14, x + 17, y + 16], fill=PAPER)
    elif key == "chart":
        d.line([x + 3, y + 23, x + 23, y + 23], fill=color, width=2)
        d.line([x + 3, y + 23, x + 3, y + 3], fill=color, width=2)
        d.line([x + 4, y + 20, x + 10, y + 14, x + 15, y + 16, x + 22, y + 6],
               fill=color, width=2)
        d.polygon([(x + 22, y + 6), (x + 17, y + 6), (x + 22, y + 11)], fill=color)
    elif key == "chip":
        d.rectangle([x + 6, y + 6, x + 20, y + 20], outline=color, width=2)
        d.rectangle([x + 10, y + 10, x + 16, y + 16], fill=color)
        for px in (x + 9, x + 13, x + 17):
            d.line([px, y + 2, px, y + 6], fill=color, width=2)
            d.line([px, y + 20, px, y + 24], fill=color, width=2)
        for py in (y + 9, y + 13, y + 17):
            d.line([x + 2, py, x + 6, py], fill=color, width=2)
            d.line([x + 20, py, x + 24, py], fill=color, width=2)
    elif key == "bag":
        d.polygon([(x + 5, y + 9), (x + 21, y + 9), (x + 19, y + 24),
                   (x + 7, y + 24)], outline=color, width=2)
        d.arc([x + 9, y + 2, x + 17, y + 12], 180, 360, fill=color, width=2)


def draw_hemicycle(d, cx, cy, r):
    """Rows of seats fanning out above a podium, with an EU star ring."""
    for row, rad in enumerate((r, r - 13, r - 26)):
        n = 11 - row
        for i in range(n):
            ang = math.radians(205 + i * (130 / max(n - 1, 1)))
            sx = cx + rad * math.cos(ang)
            sy = cy + rad * math.sin(ang) * 0.62
            d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=INK)
    d.polygon([(cx - 12, cy + 2), (cx + 12, cy + 2), (cx + 8, cy + 16),
               (cx - 8, cy + 16)], fill=NAVY)
    d.ellipse([cx - 3, cy - 8, cx + 3, cy - 2], fill=RED)


def draw_eu_ring(d, cx, cy, r):
    d.ellipse([cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8], fill=NAVY)
    for i in range(12):
        a = math.radians(-90 + i * 30)
        draw_star(d, cx + r * math.cos(a), cy + r * math.sin(a), 5, GOLD)


def text_w(d, s, f):
    return d.textlength(s, font=f)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ------------------------------------------------------
    d.text((W // 2, 26), "THE WORLD IN ONE DAY", font=SERIF_B(46),
           fill=INK, anchor="ma")
    d.text((28, 82), "FRIDAY 27 NOVEMBER 2026", font=SANS_B(25), fill=INK)
    d.text((996, 88), "ALL STORIES DATED 27 NOV 2026  •  UTC",
           font=SANS_B(13), fill=RED, anchor="ra")
    d.line([28, 112, 996, 112], fill=INK, width=3)
    d.line([28, 117, 996, 117], fill=RULE, width=1)

    # --- lead panel ----------------------------------------------------
    d.rectangle([28, 126, 996, 272], fill=PANEL, outline=INK, width=2)
    d.text((44, 136), "LEAD  •  EUROPE", font=SANS_B(13), fill=RED)
    d.text((44, 156), "EU SUMMIT FAILS", font=SANS_B(36), fill=INK)
    d.text((44, 194), "ON UKRAINE LOAN", font=SANS_B(36), fill=INK)
    summary = ("After 12+ hours of talks, EU leaders left Brussels with no "
               "2028-2034 budget deal - and no 45bn euro loan for Ukraine in "
               "2027. 24 states backed it; a decision waits until December.")
    words, lines, cur = summary.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_w(d, trial, SANS(13)) <= 640:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    if len(lines) > 2:
        print("WARNING: lead summary wrapped to", len(lines), "lines")
    yy = 236
    for ln in lines[:2]:
        d.text((44, yy), ln, font=SANS(13), fill=INK)
        yy += 16
    draw_hemicycle(d, 800, 250, 62)
    draw_eu_ring(d, 920, 168, 30)

    # --- UTC timeline --------------------------------------------------
    d.rectangle([28, 282, 996, 326], fill=NAVY)
    d.text((44, 292), "UTC TIMELINE", font=SANS_B(13), fill=GOLD)
    cell_w = (996 - 28 - 170) // 4
    for i, (part, event) in enumerate(TIMELINE):
        x0 = 28 + 170 + i * cell_w
        if i:
            d.line([x0, 288, x0, 320], fill=(90, 120, 150), width=1)
        d.text((x0 + 10, 288), part, font=SANS_B(11), fill=GOLD)
        d.text((x0 + 10, 304), event, font=SANS(11), fill=(235, 240, 245))

    # --- story grid ----------------------------------------------------
    grid_top, grid_bottom = 340, 956
    col_w = 468
    row_h, head_h = 30, 22
    warnings = []

    def draw_column(x0, sections):
        y = grid_top
        for name, color, stories in sections:
            d.text((x0, y), name, font=SANS_B(14), fill=INK)
            d.line([x0, y + 18, x0 + col_w, y + 18], fill=color, width=3)
            y += head_h
            for head, detail, icon in stories:
                if icon:
                    draw_icon(d, icon, x0, y + 2, 26, color)
                    tx = x0 + 34
                    tw = col_w - 34
                else:
                    tx = x0
                    tw = col_w
                for s in (head, detail):
                    if text_w(d, s, SANS_B(11)) > tw and s == head:
                        warnings.append("wide headline: " + s)
                    if text_w(d, s, SANS(11)) > tw and s == detail:
                        warnings.append("wide detail: " + s)
                d.text((tx, y), head, font=SANS_B(11), fill=INK)
                d.text((tx, y + 14), detail, font=SANS(11), fill=SOFT)
                y += row_h
            y += 4
        return y

    left_end = draw_column(28, SECTIONS)
    right_end = draw_column(528, RIGHT_SECTIONS)

    # --- by the numbers (fills the left column) ------------------------
    nb_top = left_end + 6
    d.rectangle([28, nb_top, 496, grid_bottom], fill=PANEL, outline=INK, width=1)
    d.text((44, nb_top + 8), "BY THE NUMBERS  •  27 NOV 2026",
           font=SANS_B(13), fill=RED)
    yy = nb_top + 32
    for value, label in NUMBERS:
        d.text((44, yy), value, font=SANS_B(13), fill=NAVY)
        d.text((150, yy), label, font=SANS(12), fill=INK)
        yy += 17

    # --- footer --------------------------------------------------------
    d.line([28, 966, 996, 966], fill=INK, width=2)
    d.text((W // 2, 974),
           "Sources: Reuters  •  Associated Press  •  BBC  •  Financial Times",
           font=SANS(11), fill=SOFT, anchor="ma")
    d.text((W // 2, 990),
           "Every story first reported Friday 27 November 2026 (UTC).  "
           "30 stories  •  7 regions  •  13 drawn scenes.",
           font=SANS_B(11), fill=INK, anchor="ma")

    if warnings:
        print("WARNINGS:")
        for w in warnings:
            print(" -", w)
    total = 1 + sum(len(s[2]) for s in SECTIONS + RIGHT_SECTIONS)
    regions = len(SECTIONS) + len(RIGHT_SECTIONS)
    print("stories:", total, "| regions:", regions, "| right_end:", right_end,
          "| left_end:", left_end)
    return img


if __name__ == "__main__":
    out = render()
    out.save("entry.png", optimize=True)
    print("saved entry.png", os.path.getsize("entry.png"), "bytes")
