#!/usr/bin/env python3
"""Render the one-page world-news atlas for Sunday 29 November 2026.

Fresh design for this edition ("REGION ATLAS"): a navy masthead spelling
the date out in full, a UTC timeline strip marking six moments of the day,
a stylised world map dotted with the places the news came from, and below
it six sections in a 3 x 2 grid carrying 40 stories from 20+
regions. Every story happened on 29 November 2026 (UTC day) or was first
reported that day; election results announced that day count as the day's
news. No story whose event predates 29 November is included.

Output: a 1024x1024 PNG, well under the 1 MiB limit.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

W = 1024
H = 1024
OUT = os.path.join(HERE, "entry.png")

# ---- palette ---------------------------------------------------------
PAPER = (247, 243, 236)      # warm newsprint
CARD = (255, 255, 255)       # cards and panels
INK = (24, 24, 24)           # body text
MUTED = (98, 94, 86)         # secondary text
RULE = (198, 190, 174)       # hairlines
NAVY = (18, 30, 58)          # masthead
GOLD = (233, 186, 76)        # masthead accent
SKY = (214, 226, 233)        # map sea
LAND = (176, 196, 178)       # map land
DOT = (178, 34, 34)          # map story dots
WHITE = (255, 255, 255)

# ---- the day's news --------------------------------------------------
# Each story: (region tag, short label). Labels stay under ~72 chars so
# they wrap to at most two lines inside a section panel.
SECTIONS = [
    ("WORLD", (155, 34, 38), [
        ("MYANMAR", "Air-raid toll rises past 70"),
        ("PAKISTAN", "Troops sent to Saudi Arabia after Houthi attacks"),
        ("YEMEN", "Houthis say they hit Saudi gas sites and Jeddah port"),
        ("GULF", "Iran: two tankers hit mines, catch fire in Hormuz"),
        ("GREECE", "About 2,000 migrants reach Crete by boat since Friday"),
        ("UKRAINE", "Russian strikes kill 3; Moscow says 1,000+ drones downed"),
        ("USA", "Aftershocks continue after Saturday's M5.0 LA quake"),
        ("ALBANIA", "Clashes in Tirana as protesters demand PM Rama resign"),
    ]),
    ("POLITICS", (29, 53, 87), [
        ("SPAIN", "PP wins 132 seats, Vox 52; Sánchez concedes defeat"),
        ("ISRAEL", "Netanyahu–Eisenkot unity talks end with no agreement"),
        ("TAIWAN", "Ruling DPP wins 10 of 22 in local polls; KMT keeps Taipei"),
        ("TAIWAN", "Voters scrap nuclear-free policy, reopen nuclear door"),
        ("SWITZERLAND", "Voters ease strict arms export rules"),
        ("THE HAGUE", "Duterte's ICC trial set to open over drug-war killings"),
        ("RUSSIA", "Kremlin says Europe is hindering Ukraine peace efforts"),
        ("PHILIPPINES", "Philippines challenges Chinese survey ship in EEZ"),
        ("ECUADOR", "Local elections draw 80%+ turnout despite floods"),
    ]),
    ("ECONOMY", (45, 106, 79), [
        ("OPEC+", "Meeting ends with no 2027 output targets disclosed"),
        ("IRAN", "Rial hits record low, past 3 million to the dollar"),
        ("COSTA RICA", "Tourism sheds 18,816 jobs in a year as dollar sinks"),
        ("SOUTH KOREA", "SK sets 100-firm, 100tn-won K-AI goal"),
        ("USA", "SpaceX–Tesla merger nearing, Wall Street Journal reports"),
        ("BRAZIL", "Lula seeks investment above 20% of GDP"),
    ]),
    ("TECHNOLOGY", (90, 60, 140), [
        ("IRAN", "‘Used Starlink’ in attacks on US forces, report says; SpaceX denies"),
        ("BRAZIL", "Innospace Sebit rocket aces test flight from Brazil"),
        ("USA", "Amazon to sell Trainium AI chips direct, Bloomberg says"),
        ("USA", "Nvidia chief Huang heads to Congress; White House plays down risk"),
        ("INDIA", "Cars24 unveils 32 AI systems at Delhi summit"),
        ("USA", "Qure.ai launches agentic qTrack at RSNA"),
    ]),
    ("CULTURE", (176, 92, 8), [
        ("USA", "Beach Boys co-founder Mike Love dies aged 85"),
        ("SOUTH KOREA", "Lim Young-woong’s ‘IM HERO 2’ passes 1.7B Melon streams"),
        ("AUSTRALIA", "Bondi Beach shooting hero wins top bravery honour"),
        ("CHILE", "14 French athletes arrested over Atacama site damage"),
        ("USA", "‘Hunger Games’ tops Thanksgiving box office; Disney's ‘Hexed’ slow"),
    ]),
    ("SPORT", (14, 116, 144), [
        ("RUGBY", "France beat South Africa 40–34 to win first Nations Championship"),
        ("F1", "Antonelli wins Qatar GP; Russell 2nd after debris drama"),
        ("ENGLAND", "Arsenal held by Man City in title showdown"),
        ("NFL", "Texans edge Ravens 26–23 in OT on 57-yard field goal"),
        ("USA", "Indiana, UCLA secure Big Ten title-game bids"),
        ("NBA", "Wizards fire coach, citing lack of effort"),
    ]),
]

# Six moments of the day, times in UTC as the wire services stamped them.
# level 0/1 staggers the captions over two rows so none collide.
TIMELINE = [
    ("05:50", "Mike Love dies, aged 85", 1),
    ("14:09", "Swiss ease arms exports", 1),
    ("17:36", "Migrants reach Crete", 0),
    ("18:55", "France win title", 1),
    ("21:25", "Houthis hit Jeddah port", 0),
    ("22:00", "Ecuador polls close", 1),
]

# Places the news came from: (longitude, latitude).
PLACES = [
    (-3, 40), (-1, 52), (8, 47), (2, 47), (32, 49),
    (37, 55), (24, 38), (20, 41), (35, 31), (45, 25), (53, 32),
    (70, 30), (96, 21), (78, 21), (121, 23.5), (127, 37), (122, 13),
    (145, -38), (-70, -30), (-100, 38), (51, 25),
    (-44, -2), (-78, -1), (-84, 10), (5, 52),
]

REGIONS_LINE = ("SPAIN · UK · FRANCE · SWITZERLAND · GREECE · ALBANIA · "
                "UKRAINE · RUSSIA · ISRAEL · SAUDI ARABIA · IRAN · PAKISTAN · INDIA · "
                "MYANMAR · TAIWAN · SOUTH KOREA · PHILIPPINES · AUSTRALIA · CHILE · ECUADOR · "
                "BRAZIL · COSTA RICA · USA · QATAR · THE GULF · NETHERLANDS")

FOOTER = ("Sources: Reuters  •  AP  •  BBC  •  Al Jazeera  •  The Guardian  —  "
          "40 stories from Sunday 29 November 2026")

# Simplified continent outlines, as (longitude, latitude) points.
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 80),
     (-80, 73), (-75, 62), (-70, 45), (-75, 35), (-80, 26), (-85, 30),
     (-90, 21), (-95, 19), (-105, 20), (-115, 28), (-125, 40), (-125, 49),
     (-140, 60), (-155, 58), (-165, 60)],
    # Greenland
    [(-55, 60), (-45, 60), (-40, 65), (-30, 68), (-20, 70), (-25, 76),
     (-40, 80), (-55, 76), (-60, 70)],
    # South America
    [(-80, 10), (-75, 10), (-65, 10), (-55, 5), (-50, 0), (-40, -5),
     (-35, -10), (-40, -20), (-50, -30), (-60, -35), (-65, -45), (-70, -50),
     (-75, -40), (-75, -25), (-80, -15), (-80, -5)],
    # Africa
    [(-10, 35), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (40, 20),
     (45, 11), (50, 10), (45, 0), (40, -10), (35, -20), (30, -30),
     (20, -35), (15, -30), (12, -18), (10, -5), (5, 5), (-5, 5),
     (-15, 10), (-17, 15), (-15, 25), (-10, 30)],
    # Europe
    [(-10, 36), (-5, 36), (0, 38), (5, 40), (10, 38), (15, 40), (20, 40),
     (25, 36), (30, 36), (28, 41), (23, 40), (20, 45), (15, 45), (10, 44),
     (5, 43), (0, 44), (-2, 48), (-5, 50), (-2, 55), (0, 58), (5, 60),
     (10, 62), (15, 65), (20, 70), (30, 70), (40, 68), (35, 65), (30, 60),
     (25, 55), (20, 55), (15, 54), (10, 57), (5, 58)],
    # Asia
    [(30, 36), (35, 36), (40, 36), (45, 38), (50, 40), (55, 45), (60, 50),
     (65, 55), (70, 60), (75, 65), (80, 70), (90, 75), (100, 76),
     (110, 74), (120, 73), (130, 72), (140, 72), (150, 70), (160, 66),
     (170, 66), (175, 65), (170, 60), (160, 55), (155, 50), (145, 45),
     (140, 40), (135, 35), (130, 32), (125, 30), (120, 25), (115, 20),
     (110, 15), (105, 10), (100, 8), (95, 10), (90, 15), (85, 20),
     (80, 15), (75, 10), (70, 15), (65, 20), (60, 25), (55, 26),
     (50, 28), (45, 30), (40, 32), (35, 35)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
     (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (150, -25),
     (146, -20), (142, -15), (140, -12), (135, -12), (130, -13), (125, -15),
     (120, -20), (115, -21)],
]


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_DATE = font("DejaVuSerif-Bold.ttf", 44)
F_KICKER = font("DejaVuSans-Bold.ttf", 14)
F_SUB = font("DejaVuSans.ttf", 14)
F_BADGE = font("DejaVuSans-Bold.ttf", 15)
F_STRIP = font("DejaVuSans-Bold.ttf", 13)
F_TIME = font("DejaVuSans-Bold.ttf", 12)
F_TLABEL = font("DejaVuSans.ttf", 11)
F_MAP_TITLE = font("DejaVuSans-Bold.ttf", 13)
F_REGIONS = font("DejaVuSans.ttf", 11)
F_SEC = font("DejaVuSans-Bold.ttf", 15)
F_COUNT = font("DejaVuSans-Bold.ttf", 11)
F_TAG = font("DejaVuSans-Bold.ttf", 11)
F_ITEM = font("DejaVuSans.ttf", 13)
F_FOOT = font("DejaVuSans.ttf", 11)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns lines that fit `width`."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_masthead(draw):
    draw.rectangle([0, 0, W, 104], fill=NAVY)
    draw.rectangle([0, 104, W, 108], fill=GOLD)
    draw.text((24, 12), "THE WORLD IN ONE PAGE  •  WORLD NEWS ATLAS",
              font=F_KICKER, fill=GOLD)
    draw.text((24, 34), "Sunday 29 November 2026", font=F_DATE, fill=WHITE)
    badge = "40 STORIES  •  20+ REGIONS"
    bw = draw.textlength(badge, font=F_BADGE) + 28
    draw.rounded_rectangle([W - 24 - bw, 42, W - 24, 78], radius=6,
                           outline=GOLD, width=2)
    draw.text((W - 24 - bw + 14, 52), badge, font=F_BADGE, fill=GOLD)
    draw.text((24, 82), "40 stories  •  6 sections  •  news of "
              "Sunday 29 November 2026", font=F_SUB, fill=(205, 210, 222))


def draw_timeline(draw):
    y0, y1 = 116, 190
    draw.rounded_rectangle([24, y0, W - 24, y1], radius=8, fill=CARD,
                           outline=RULE, width=1)
    draw.text((36, y0 + 5), "THE DAY IN UTC  —  00:00 TO 24:00",
              font=F_STRIP, fill=INK)
    line_y = y0 + 38
    x0, x1 = 60, W - 60
    draw.line([x0, line_y, x1, line_y], fill=RULE, width=2)
    for time_s, caption, level in TIMELINE:
        hh, mm = int(time_s[:2]), int(time_s[3:])
        x = x0 + (x1 - x0) * (hh + mm / 60) / 24
        draw.ellipse([x - 5, line_y - 5, x + 5, line_y + 5], fill=DOT,
                     outline=WHITE, width=1)
        tw = draw.textlength(time_s, font=F_TIME)
        # stagger time labels by level too, so close-together moments
        # (21:25 and 22:00) do not print on top of each other
        ty = line_y - 17 if level == 1 else line_y - 30
        draw.text((x - tw / 2, ty), time_s, font=F_TIME, fill=DOT)
        cw = draw.textlength(caption, font=F_TLABEL)
        cy = line_y + 8 + level * 14
        draw.text((x - cw / 2, cy), caption, font=F_TLABEL, fill=INK)


def draw_map(draw):
    y0, y1 = 198, 302
    draw.rounded_rectangle([24, y0, W - 24, y1], radius=8, fill=SKY,
                           outline=RULE, width=1)
    draw.text((36, y0 + 6), "WHERE IT HAPPENED — 20+ REGIONS, ONE DAY",
              font=F_MAP_TITLE, fill=NAVY)
    mx0, mx1 = 24, W - 24
    my0, my1 = y0 + 26, y1 - 36
    def proj(lon, lat):
        x = mx0 + (lon + 180) / 360 * (mx1 - mx0)
        y = my0 + (78 - lat) / 136 * (my1 - my0)
        return (x, y)
    for poly in CONTINENTS:
        draw.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND,
                     outline=(140, 160, 145))
    for lon, lat in PLACES:
        x, y = proj(lon, lat)
        draw.ellipse([x - 4, y - 4, x + 4, y + 4], fill=DOT,
                     outline=WHITE, width=1)
    lines = wrap(draw, REGIONS_LINE, F_REGIONS, W - 72)
    for i, line in enumerate(lines[:2]):
        rw = draw.textlength(line, font=F_REGIONS)
        draw.text(((W - rw) / 2, y1 - 30 + i * 14), line, font=F_REGIONS,
                  fill=(60, 70, 80))


def draw_sections(draw, y0):
    gap = 12
    panel_w = (W - 48 - 2 * gap) // 3
    panel_h = 330
    for idx, (name, accent, items) in enumerate(SECTIONS):
        col, row = idx % 3, idx // 3
        x = 24 + col * (panel_w + gap)
        y = y0 + row * (panel_h + gap)
        draw.rounded_rectangle([x, y, x + panel_w, y + panel_h], radius=8,
                               fill=CARD, outline=RULE, width=1)
        draw.rounded_rectangle([x, y, x + panel_w, y + 34], radius=8,
                               fill=accent)
        draw.rectangle([x, y + 22, x + panel_w, y + 34], fill=accent)
        draw.text((x + 12, y + 9), name, font=F_SEC, fill=WHITE)
        count = f"{len(items)} STORIES"
        cw = draw.textlength(count, font=F_COUNT)
        draw.text((x + panel_w - 12 - cw, y + 11), count, font=F_COUNT,
                  fill=(255, 255, 255))
        # items: distribute evenly so 6- and 8-story panels both fill
        inner = panel_h - 34 - 12
        slot = inner / len(items)
        for i, (tag, label) in enumerate(items):
            iy = y + 34 + 6 + i * slot
            draw.rectangle([x + 12, iy + 5, x + 19, iy + 12], fill=accent)
            head = f"{tag} — {label}"
            lines = wrap(draw, head, F_ITEM, panel_w - 40)
            ly = iy
            for line in lines[:2]:
                # bold the tag on the first line only
                if line is lines[0] and line.startswith(tag):
                    draw.text((x + 26, ly), tag, font=F_TAG, fill=accent)
                    rest = line[len(tag):]
                    draw.text((x + 26 + draw.textlength(tag, font=F_TAG), ly),
                              rest, font=F_ITEM, fill=INK)
                else:
                    draw.text((x + 26, ly), line, font=F_ITEM, fill=INK)
                ly += 17
    return y0 + 2 * panel_h + gap


def draw_footer(draw, y):
    draw.line([24, y, W - 24, y], fill=RULE, width=1)
    fw = draw.textlength(FOOTER, font=F_FOOT)
    draw.text(((W - fw) / 2, y + 8), FOOTER, font=F_FOOT, fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    draw_timeline(draw)
    draw_map(draw)
    grid_bottom = draw_sections(draw, 310)
    draw_footer(draw, grid_bottom + 4)
    img.save(OUT, "PNG", optimize=True)
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")


if __name__ == "__main__":
    main()
