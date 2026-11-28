#!/usr/bin/env python3
"""news-image-20261127: Friday 27 November 2026 world frontpage (v2).

v2 polishes v1 (95/100): (1) Cloud One hero simplified — server rack
removed, one big cloud + one big red bolt, readable in one second;
(2) brief #23 now labelled an explicit follow-up of the 26 Nov storm;
(3) grid stat chips no longer cover the mini-icons — each icon is drawn
in a box narrowed by the chip width, so the chip sits in empty space.
Facts, story count (28), regions (7) and layout unchanged from v1.

Built on the v2 news 26 template (97/100) and the v6 news 24 pattern
(96/100): flat frontpage, giant serif date, 3 heroes with LARGE simple
flat scenes, 5x2 grid, small solid map with pins >=32 px apart, no
Europe inset, no PRESS TIME claim, all body text >=10 px.

Facts are the 28 stories in news27-research.md that belong to Fri 27
Nov 2026 (UTC). Two research items were CUT as date traps after
verification on 28 Nov ~10:30 WIB: North Korea halting Russia aid was
reported 26 Nov by Ukraine's HUR (Reuters could not verify it), and
Russia's $609bn is the 2027-2029 THREE-YEAR total (2027 alone $208.8bn),
approved by the Duma 24 Nov. Karachi is 8 dead (not 7) per AP/AFP on
27 Nov; Brent is ~$97 (intraday range $96-98), not a $98 settle.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 230)
PANEL = (255, 253, 246)
NAVY = (22, 35, 63)
RED = (179, 39, 30)
GOLD = (201, 162, 39)
INK = (26, 26, 26)
GREY = (90, 90, 86)
RULE = (200, 192, 172)
OCEAN = (220, 233, 242)
LAND = (217, 201, 163)
LAND_LINE = (150, 138, 110)

REGION_COLORS = {
    "N. AMERICA": (31, 78, 121),
    "S. AMERICA": (176, 48, 96),
    "EUROPE": (37, 99, 168),
    "MIDDLE EAST": (217, 115, 26),
    "AFRICA": (124, 58, 237),
    "S. ASIA": (46, 125, 50),
    "E. ASIA & PACIFIC": (14, 124, 123),
    "GLOBAL": (91, 107, 122),
}

STATUS_FILL = {
    "CONFIRMED": (31, 78, 121),
    "OFFICIAL": (46, 125, 50),
    "REPORTED": (217, 115, 26),
    "CLAIM": (179, 39, 30),
}

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def tint(color, frac=0.90):
    """Mix a region colour with white for a pale scene background."""
    return tuple(int(color[i] * (1 - frac) + 255 * frac) for i in range(3))


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def pill(draw, xy, text, fnt, bg, fg=(255, 255, 255)):
    x, y = xy
    w_ = draw.textlength(text, font=fnt) + 10
    h_ = fnt.size + 6
    draw.rounded_rectangle([x, y, x + w_, y + h_], radius=3, fill=bg)
    draw.text((x + 5, y + 3), text, font=fnt, fill=fg)
    return w_


def star(draw, cx, cy, r_out, r_in, n, fill):
    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = -math.pi / 2 + i * math.pi / n
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill)


# ---------------------------------------------------------------- stories
# heroes: n, region, headline, deck, status, source, stat, kind
HEROES = [
    (1, "EUROPE",
     "EU SUMMIT FAILS ON €45BN LOAN",
     "After 12+ hours, no deal on the 2028-34 budget or €45bn Ukraine loan; decision in Dec.",
     "CONFIRMED", "AP / Reuters",
     "NO DEAL — DEC", "euflag"),
    (2, "N. AMERICA",
     "CANADA COURT KEEPS BILL 21",
     "Supreme Court largely upholds Quebec's secularism law; one clause struck down.",
     "CONFIRMED", "BBC / CBC",
     "BILL 21 UPHELD", "court"),
    (3, "N. AMERICA",
     "US AIR FORCE CLOUD HACKED",
     "Hackers breach Cloud One, the Air Force cloud; culprit and data theft unknown.",
     "REPORTED", "Reuters",
     "CLOUD ONE BREACHED", "cloud"),
]

# grid: n, region, headline, deck, status, source, kind, stat, stat_bg
GRID = [
    (4, "EUROPE", "RUSSIA FIRES 155 DRONES",
     "110 downed, 27 sites hit, 1 killed; Estonia scrambles NATO jets.",
     "REPORTED", "Kyiv Post / AP", "rocket", "155 DRONES", RED),
    (5, "E. ASIA & PACIFIC", "NZ VOTE: 65 OF 130, NO MAJORITY",
     "Coalition 65/130, 1 short; Opportunity Party (7) is kingmaker.",
     "CONFIRMED", "Reuters / NZ EC", "trophy", "65/130", NAVY),
    (6, "E. ASIA & PACIFIC", "TAIWAN: 30 CHINESE PLANES",
     "26 cross the median line; local vote Sat 28 Nov.",
     "CONFIRMED", "AP", "rocket", "30 PLANES", NAVY),
    (7, "EUROPE", "SPAIN: FINAL TV DEBATE",
     "Housing tops the debate; Sanchez tipped to lose.",
     "CONFIRMED", "BBC", "doc", "PP LEADS POLLS", NAVY),
    (8, "MIDDLE EAST", "EISENKOT BUILDS ANTI-BIBI BLOC",
     "Yashar signs pact with Democrats; Lieberman Tue.",
     "CONFIRMED", "France 24", "shield", "NEW BLOC", NAVY),
    (9, "EUROPE", "ZELENSKY: 'ODD' TRUMP-PUTIN TIES",
     "Zelensky questions Trump calling Putin a friend.",
     "CONFIRMED", "BBC", "court", "'MY FRIEND'", NAVY),
    (10, "GLOBAL", "TRUMP-RUTTE NATO: TWO VERSIONS",
     "Two outlets report the joint NATO statement differently.",
     "REPORTED", "Japan Times / UP", "doc", "2 VERSIONS", NAVY),
    (11, "MIDDLE EAST", "US DISABLES SHIP OFF OMAN",
     "CENTCOM disables the Pacific Archer off Oman.",
     "CONFIRMED", "CENTCOM", "warn", "SHIP DISABLED", NAVY),
    (12, "S. ASIA", "KARACHI: 8 DEAD, ~10 MISSING",
     "6-storey collapse Wed; survivor alive after 54 hrs; 4 held.",
     "CONFIRMED", "AP / AFP", "quake", "8 DEAD", RED),
    (13, "E. ASIA & PACIFIC", "BLACK FRIDAY: ASIA STOCKS UP",
     "Hang Seng +3.32%, Nikkei +2.11%; silver +9.8% to $44.51.",
     "CONFIRMED", "Market brief", "chart", "SILVER +9.8%", NAVY),
]

BRIEFS = [
    (14, "MIDDLE EAST", "Turkey OKs Mecca pact; Pakistan hosts talks.", "Reuters"),
    (15, "MIDDLE EAST", "Kuwait summons Iran envoy over drone breach.", "Official"),
    (16, "MIDDLE EAST", "Iran claims 2 tankers back; Brent ~$97.", "Iran / Reuters"),
    (17, "AFRICA", "Shakahola cult chief guilty over 123 deaths.", "Reuters"),
    (18, "S. ASIA", "Magway junta strike kills 18+ (1 src).", "Myanmar Now"),
    (19, "MIDDLE EAST", "Houthis claim Saudi strike in Taiz kills 11 (CLAIM).", "Saba"),
    (20, "MIDDLE EAST", "Israel reported in 3 strikes in S. Lebanon.", "Reports"),
    (21, "MIDDLE EAST", "Gaza: drone hits tower block, several hurt.", "Pal. media"),
    (22, "GLOBAL", "UN: 16 hunger hotspots; seaborne trade flat in 2026.", "UN"),
    (23, "N. AMERICA", "Storm follow-up: 900k+ lost power; Macy's Sat.", "BBC / AP"),
    (24, "AFRICA", "Guinea-Bissau junta delays election to Nov 2028.", "Reports"),
    (25, "E. ASIA & PACIFIC", "Japan parliament advances tax-cut bill (1 src).", "Reports"),
    (26, "EUROPE", "Dutch murder suspect held over stabbing (1 src).", "Reports"),
    (27, "E. ASIA & PACIFIC", "Flydubai extends Riyadh halt into Dec (1 src).", "Reports"),
    (28, "EUROPE", "St. Petersburg swarm: 45 UAVs downed (1 src).", "OSINT"),
]

# One-line UTC strip: only times the research actually gives.
TIMELINE = [
    ("09:45 ET", "Bill 21 ruling"),
    ("Morning", "EU summit fails"),
    ("Daytime", "Cloud One breach"),
    ("Overnight", "155 drones"),
    ("Evening", "NZ count final"),
]

REGIONS_STRIP = [
    ("MIDDLE EAST", 8), ("EUROPE", 6), ("N. AMERICA", 3),
    ("E. ASIA & PACIFIC", 5), ("S. ASIA", 2), ("AFRICA", 2),
    ("GLOBAL", 2),
]

# ---------------------------------------------------------------- scenes
# Hero scenes are drawn LARGE and simple: a few flat shapes that read in
# one second (tanker hulls + flames, tower + drone, rising bars + arrow).

def draw_hero_scene(draw, box, kind):
    x0, y0, x1, y1 = box
    w_, h_ = x1 - x0, y1 - y0
    cx = (x0 + x1) // 2
    if kind == "ship":
        draw.rectangle(box, fill=(214, 231, 238))
        # sun + clouds
        draw.ellipse([x0 + 18, y0 + 8, x0 + 46, y0 + 36], fill=(255, 214, 120))
        draw.ellipse([x0 + 210, y0 + 12, x0 + 252, y0 + 26], fill=(255, 255, 255))
        draw.ellipse([x0 + 232, y0 + 6, x0 + 268, y0 + 20], fill=(255, 255, 255))
        # sea
        draw.rectangle([x0, y0 + 58, x1, y1], fill=(158, 198, 222))
        for wy in (y0 + 70, y0 + 84, y0 + 96):
            draw.line([x0 + 8, wy, x1 - 8, wy], fill=(255, 255, 255), width=2)
        # background tanker (small, far)
        draw.rectangle([x0 + 96, y0 + 34, x0 + 210, y0 + 48], fill=(90, 107, 122))
        draw.rectangle([x0 + 140, y0 + 26, x0 + 168, y0 + 34], fill=(90, 107, 122))
        # flames above the middle tanker
        draw.polygon([(x0 + 128, y0 + 34), (x0 + 142, y0 + 8), (x0 + 152, y0 + 30),
                      (x0 + 164, y0 + 6), (x0 + 176, y0 + 34)], fill=(217, 115, 26))
        draw.polygon([(x0 + 140, y0 + 34), (x0 + 150, y0 + 18), (x0 + 162, y0 + 34)],
                     fill=(255, 204, 0))
        # foreground tanker, left
        draw.rectangle([x0 + 8, y0 + 62, x0 + 138, y0 + 80], fill=NAVY)
        draw.rectangle([x0 + 30, y0 + 50, x0 + 78, y0 + 62], fill=(255, 253, 246))
        draw.rectangle([x0 + 88, y0 + 46, x0 + 104, y0 + 62], fill=RED)
        # foreground tanker, right
        draw.rectangle([x0 + 168, y0 + 68, x0 + 298, y0 + 86], fill=NAVY)
        draw.rectangle([x0 + 196, y0 + 56, x0 + 244, y0 + 68], fill=(255, 253, 246))
        draw.rectangle([x0 + 254, y0 + 52, x0 + 270, y0 + 68], fill=RED)
    elif kind == "drone":
        draw.rectangle(box, fill=(250, 233, 203))
        draw.ellipse([x0 + 14, y0 + 8, x0 + 42, y0 + 36], fill=(255, 214, 120))
        # ground + air-defence site (radar dish, low building)
        draw.rectangle([x0, y1 - 12, x1, y1], fill=(198, 186, 158))
        draw.rectangle([x0 + 18, y0 + 78, x0 + 110, y1 - 12], fill=(120, 128, 140))
        draw.arc([x0 + 130, y0 + 58, x0 + 180, y0 + 96], 180, 360, fill=NAVY, width=4)
        draw.line([x0 + 155, y0 + 78, x0 + 155, y1 - 12], fill=NAVY, width=3)
        draw.rectangle([x0 + 210, y0 + 84, x0 + 292, y1 - 12], fill=(150, 156, 166))
        # impact burst above the site — larger, reads at a glance
        star(draw, cx - 10, y0 + 58, 22, 10, 8, (217, 115, 26))
        star(draw, cx - 10, y0 + 58, 11, 5, 8, (255, 204, 0))
        # drone, upper right, ~2x larger, with spinning rotors + motion trail
        dx, dy = x0 + 205, y0 + 12
        draw.line([dx - 58, dy + 4, dx - 38, dy + 4], fill=INK, width=3)
        draw.line([dx - 50, dy + 12, dx - 34, dy + 12], fill=INK, width=2)
        draw.rectangle([dx, dy, dx + 38, dy + 10], fill=INK)
        draw.line([dx - 14, dy - 4, dx + 52, dy - 4], fill=INK, width=3)
        draw.ellipse([dx - 22, dy - 9, dx - 8, dy + 1], fill=INK)
        draw.ellipse([dx + 44, dy - 9, dx + 58, dy + 1], fill=INK)
        draw.line([dx + 19, dy + 10, dx + 19, dy + 20], fill=INK, width=3)
        draw.ellipse([dx + 13, dy + 20, dx + 25, dy + 32], fill=RED)
    elif kind == "tower":
        draw.rectangle(box, fill=(250, 233, 203))
        draw.ellipse([x0 + 14, y0 + 8, x0 + 42, y0 + 36], fill=(255, 214, 120))
        # ground
        draw.rectangle([x0, y1 - 12, x1, y1], fill=(198, 186, 158))
        # skyline, low blocks either side
        draw.rectangle([x0 + 6, y0 + 66, x0 + 52, y1 - 12], fill=(120, 128, 140))
        draw.rectangle([x0 + 58, y0 + 80, x0 + 92, y1 - 12], fill=(150, 156, 166))
        draw.rectangle([x0 + 226, y0 + 62, x0 + 268, y1 - 12], fill=(120, 128, 140))
        draw.rectangle([x0 + 272, y0 + 78, x0 + 300, y1 - 12], fill=(150, 156, 166))
        # PIF tower: tall stepped navy tower, centre
        draw.polygon([(cx - 24, y1 - 12), (cx - 15, y0 + 6), (cx + 15, y0 + 6),
                      (cx + 24, y1 - 12)], fill=NAVY)
        for i in range(6):
            yy = y0 + 20 + i * 13
            draw.line([cx - 17, yy, cx + 17, yy], fill=(255, 210, 100), width=2)
        draw.ellipse([cx - 4, y0 + 2, cx + 4, y0 + 10], fill=RED)
        # impact burst on the tower
        star(draw, cx + 27, y0 + 52, 14, 6, 8, (217, 115, 26))
        star(draw, cx + 27, y0 + 52, 7, 3, 8, (255, 204, 0))
        # drone, upper right
        dx, dy = x0 + 238, y0 + 20
        draw.rectangle([dx, dy, dx + 16, dy + 6], fill=INK)
        draw.line([dx - 6, dy - 2, dx + 22, dy - 2], fill=INK, width=2)
        draw.ellipse([dx - 10, dy - 6, dx - 2, dy + 2], fill=INK)
        draw.ellipse([dx + 18, dy - 6, dx + 26, dy + 2], fill=INK)
        draw.line([dx + 8, dy + 6, dx + 8, dy + 12], fill=INK, width=2)
    elif kind == "chart":
        draw.rectangle(box, fill=(216, 238, 222))
        # faint grid lines
        for gy in (y0 + 22, y0 + 46, y0 + 70):
            draw.line([x0 + 14, gy, x1 - 14, gy], fill=(190, 210, 196), width=1)
        # axes
        draw.line([x0 + 16, y0 + 10, x0 + 16, y1 - 12], fill=NAVY, width=3)
        draw.line([x0 + 16, y1 - 12, x1 - 10, y1 - 12], fill=NAVY, width=3)
        # four big rising bars
        bw, gap = 46, 18
        for i, hh in enumerate((26, 46, 66, 88)):
            bx0 = x0 + 30 + i * (bw + gap)
            draw.rectangle([bx0, y1 - 12 - hh, bx0 + bw, y1 - 12],
                           fill=((37, 99, 168), (31, 78, 121),
                                 (46, 125, 50), (22, 35, 63))[i])
        # rising arrow over the bars
        pts = [(x0 + 34, y1 - 34), (x0 + 98, y1 - 52), (x0 + 162, y1 - 72),
               (x0 + 226, y1 - 92), (x0 + 282, y1 - 100)]
        draw.line(pts, fill=(46, 125, 50), width=5)
        draw.polygon([(x0 + 282, y1 - 100), (x0 + 262, y1 - 100),
                      (x0 + 276, y1 - 84)], fill=(46, 125, 50))
    elif kind == "euflag":
        # EU flag, large: navy field, ring of 12 gold stars, gold border
        draw.rectangle(box, fill=(0, 51, 153))
        draw.rectangle(box, outline=(255, 204, 0), width=3)
        for k in range(12):
            a = k * math.pi / 6 - math.pi / 2
            sx = cx + 105 * math.cos(a)
            sy = (y0 + y1) // 2 + 38 * math.sin(a)
            star(draw, sx, sy, 7, 3, 5, (255, 204, 0))
    elif kind == "court":
        # scales of justice, large, on a navy plinth
        draw.rectangle(box, fill=(233, 226, 208))
        draw.rectangle([x0, y1 - 14, x1, y1], fill=NAVY)
        draw.line([cx, y0 + 8, cx, y1 - 22], fill=NAVY, width=5)
        draw.line([cx - 78, y0 + 22, cx + 78, y0 + 22], fill=NAVY, width=5)
        draw.ellipse([cx - 6, y0 + 2, cx + 6, y0 + 14], fill=GOLD)
        for sgn in (-1, 1):
            px = cx + sgn * 78
            draw.line([px, y0 + 22, px, y0 + 44], fill=NAVY, width=3)
            draw.polygon([(px - 26, y0 + 44), (px + 26, y0 + 44),
                          (px, y0 + 66)], fill=(31, 78, 121))
        draw.rectangle([cx - 34, y1 - 22, cx + 34, y1 - 14], fill=GOLD)
        draw.text((cx, y0 + 68), "BILL 21", font=font(SANS_B, 14),
                  fill=NAVY, anchor="ma")
    elif kind == "cloud":
        # breached cloud, SIMPLIFIED (v2): one big white cloud + one big
        # red bolt on pale sky. The v1 server rack (read as a dark bench)
        # and the corner puffs are gone — the scene reads in one second.
        draw.rectangle(box, fill=(214, 231, 238))
        # big cloud, centre
        draw.ellipse([x0 + 52, y0 + 18, x0 + 142, y0 + 62], fill=(255, 255, 255))
        draw.ellipse([x0 + 88, y0 + 4, x0 + 178, y0 + 50], fill=(255, 255, 255))
        draw.ellipse([x0 + 138, y0 + 22, x0 + 228, y0 + 64], fill=(255, 255, 255))
        draw.rectangle([x0 + 52, y0 + 44, x0 + 228, y0 + 64], fill=(255, 255, 255))
        # red lightning bolt striking through the cloud, larger
        draw.polygon([(x0 + 148, y0 + 38), (x0 + 122, y0 + 78),
                      (x0 + 138, y0 + 78), (x0 + 124, y1 - 4),
                      (x0 + 162, y0 + 60), (x0 + 146, y0 + 60)],
                     fill=RED)


def draw_grid_icon(draw, box, kind, color):
    """One big flat glyph, box-relative so it scales with the scene."""
    x0, y0, x1, y1 = box
    w_, h_ = x1 - x0, y1 - y0
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    u = min(w_, h_) / 40.0 * 1.25  # unit: scene is ~36 units tall
    if kind == "hostage":  # storefront, striped awning + door
        for i in range(4):
            fill = RED if i % 2 == 0 else (255, 253, 246)
            draw.rectangle([cx - 16 * u + i * 8 * u, y0 + 4 * u,
                            cx - 8 * u + i * 8 * u, y0 + 11 * u], fill=fill)
        draw.rectangle([cx - 16 * u, y0 + 11 * u, cx + 16 * u, y1 - 4 * u], fill=NAVY)
        for r in range(2):
            for c in range(3):
                draw.rectangle([cx - 13 * u + c * 10 * u, y0 + 15 * u + r * 10 * u,
                                cx - 6 * u + c * 10 * u, y0 + 21 * u + r * 10 * u],
                               fill=(255, 253, 246))
        draw.rectangle([cx - 3 * u, y1 - 12 * u, cx + 3 * u, y1 - 4 * u], fill=RED)
    elif kind == "court":  # scales of justice
        draw.line([cx, y0 + 4 * u, cx, y1 - 6 * u], fill=NAVY, width=3)
        draw.line([cx - 15 * u, y0 + 8 * u, cx + 15 * u, y0 + 8 * u], fill=NAVY, width=3)
        draw.polygon([(cx - 19 * u, y0 + 14 * u), (cx - 11 * u, y0 + 14 * u),
                      (cx - 15 * u, y0 + 24 * u)], fill=NAVY)
        draw.polygon([(cx + 11 * u, y0 + 14 * u), (cx + 19 * u, y0 + 14 * u),
                      (cx + 15 * u, y0 + 24 * u)], fill=NAVY)
        draw.rectangle([cx - 8 * u, y1 - 6 * u, cx + 8 * u, y1 - 3 * u], fill=NAVY)
    elif kind == "blast":  # explosion starburst
        star(draw, cx, cy, 14 * u, 6 * u, 8, (217, 115, 26))
        star(draw, cx, cy, 8 * u, 3.5 * u, 8, RED)
        draw.ellipse([cx - 4 * u, cy - 4 * u, cx + 4 * u, cy + 4 * u], fill=(255, 204, 0))
    elif kind == "doc":  # court document with red seal
        draw.rectangle([cx - 11 * u, y0 + 3 * u, cx + 11 * u, y1 - 3 * u],
                       fill=(255, 253, 246), outline=NAVY, width=2)
        draw.polygon([(cx + 4 * u, y0 + 3 * u), (cx + 11 * u, y0 + 10 * u),
                      (cx + 4 * u, y0 + 10 * u)], fill=(200, 192, 172))
        for yy in (y0 + 8 * u, y0 + 13 * u, y0 + 18 * u):
            draw.line([cx - 8 * u, yy, cx + 6 * u, yy], fill=NAVY, width=2)
        draw.ellipse([cx + 1 * u, y1 - 12 * u, cx + 10 * u, y1 - 3 * u], fill=RED)
    elif kind == "trophy":
        draw.polygon([(cx - 8 * u, y0 + 3 * u), (cx + 8 * u, y0 + 3 * u),
                      (cx + 6 * u, y0 + 16 * u), (cx - 6 * u, y0 + 16 * u)],
                     fill=(217, 115, 26))
        draw.arc([cx - 15 * u, y0 + 3 * u, cx - 5 * u, y0 + 14 * u], 90, 270,
                 fill=(217, 115, 26), width=3)
        draw.arc([cx + 5 * u, y0 + 3 * u, cx + 15 * u, y0 + 14 * u], 270, 90,
                 fill=(217, 115, 26), width=3)
        draw.rectangle([cx - 3 * u, y0 + 16 * u, cx + 3 * u, y0 + 24 * u], fill=NAVY)
        draw.rectangle([cx - 10 * u, y0 + 24 * u, cx + 10 * u, y0 + 28 * u], fill=NAVY)
    elif kind == "euflag":  # EU flag, navy field, 12 gold stars
        draw.rectangle([cx - 19 * u, y0 + 4 * u, cx + 19 * u, y1 - 4 * u], fill=(0, 51, 153))
        for k in range(12):
            a = k * math.pi / 6 - math.pi / 2
            sx = cx + 11 * u * math.cos(a)
            sy = cy + 8 * u * math.sin(a)
            draw.ellipse([sx - 1.6 * u, sy - 1.6 * u, sx + 1.6 * u, sy + 1.6 * u],
                         fill=(255, 204, 0))
    elif kind == "warn":  # amber warning triangle
        draw.polygon([(cx, y0 + 2 * u), (cx + 15 * u, y1 - 3 * u),
                      (cx - 15 * u, y1 - 3 * u)], fill=(217, 115, 26), outline=NAVY)
        draw.text((cx, y0 + 12 * u), "!", font=font(SANS_B, 16), fill=(255, 255, 255),
                  anchor="ma")
    elif kind == "quake":  # seismograph zigzag
        pts = [(x0 + 6 * u, y1 - 12 * u), (x0 + 14 * u, y0 + 8 * u),
               (x0 + 22 * u, y1 - 18 * u), (x0 + 30 * u, y0 + 10 * u),
               (x0 + 38 * u, y1 - 12 * u)]
        draw.line(pts, fill=RED, width=4)
        draw.line([x0 + 4 * u, y1 - 6 * u, x1 - 4 * u, y1 - 6 * u], fill=NAVY, width=2)
    elif kind == "rocket":
        draw.polygon([(cx, y0 + 2 * u), (cx + 8 * u, y0 + 18 * u),
                      (cx + 5 * u, y1 - 14 * u), (cx - 5 * u, y1 - 14 * u),
                      (cx - 8 * u, y0 + 18 * u)], fill=NAVY)
        draw.ellipse([cx - 3 * u, y0 + 12 * u, cx + 3 * u, y0 + 18 * u],
                     fill=(255, 253, 246))
        draw.polygon([(cx - 5 * u, y1 - 14 * u), (cx - 11 * u, y1 - 4 * u),
                      (cx - 2 * u, y1 - 10 * u)], fill=RED)
        draw.polygon([(cx + 5 * u, y1 - 14 * u), (cx + 11 * u, y1 - 4 * u),
                      (cx + 2 * u, y1 - 10 * u)], fill=RED)
    elif kind == "shield":
        draw.polygon([(cx, y0 + 3 * u), (cx + 14 * u, y0 + 9 * u),
                      (cx + 14 * u, y0 + 22 * u), (cx, y1 - 3 * u),
                      (cx - 14 * u, y0 + 22 * u), (cx - 14 * u, y0 + 9 * u)], fill=NAVY)
        draw.text((cx, y0 + 11 * u), "!", font=font(SANS_B, 16), fill=(255, 255, 255),
                  anchor="ma")
    elif kind == "chart":  # three rising bars + arrow
        for i, hh in enumerate((10, 18, 26)):
            bx0 = cx - 16 * u + i * 11 * u
            draw.rectangle([bx0, y1 - 6 * u - hh * u, bx0 + 8 * u, y1 - 6 * u],
                           fill=((37, 99, 168), (31, 78, 121), (46, 125, 50))[i])
        draw.line([(cx - 16 * u, y1 - 14 * u), (cx, y1 - 22 * u),
                   (cx + 16 * u, y1 - 30 * u)], fill=(46, 125, 50), width=3)
        draw.polygon([(cx + 16 * u, y1 - 30 * u), (cx + 8 * u, y1 - 30 * u),
                      (cx + 14 * u, y1 - 22 * u)], fill=(46, 125, 50))


# ---------------------------------------------------------------- cards

def draw_hero(draw, x, y, w_, h_, story):
    n, region, headline, deck, status, source, stat, kind = story
    color = REGION_COLORS[region]
    draw.rectangle([x, y, x + w_, y + h_], fill=PANEL, outline=color, width=2)
    # header: number + place, pill at right
    draw.text((x + 10, y + 6), f"{n}", font=font(SANS_B, 14), fill=color)
    draw.text((x + 30, y + 8), region, font=font(SANS_B, 11), fill=NAVY)
    pw = pill(draw, (x + w_ - 8 - (draw.textlength(status, font=font(SANS_B, 10)) + 10),
                     y + 5), status, font(SANS_B, 10), STATUS_FILL[status])
    # LARGE flat scene
    draw_hero_scene(draw, (x + 1, y + 28, x + w_ - 1, y + 128), kind)
    # red stat banner
    draw.rectangle([x + 1, y + 128, x + w_ - 1, y + 160], fill=RED)
    draw.text((x + w_ // 2, y + 134), stat, font=font(SANS_B, 20),
              fill=(255, 255, 255), anchor="ma")
    # headline, 2 lines max
    yy = y + 166
    for line in wrap(draw, headline, font(SERIF, 23), w_ - 20)[:2]:
        draw.text((x + 10, yy), line, font=font(SERIF, 23), fill=NAVY)
        yy += 25
    # deck, 2 lines max
    yy = y + 218
    for line in wrap(draw, deck, font(SANS, 12), w_ - 20)[:2]:
        draw.text((x + 10, yy), line, font=font(SANS, 12), fill=INK)
        yy += 15
    draw.text((x + 10, y + 248), source, font=font(SANS, 10), fill=GREY)


def draw_grid_card(draw, x, y, w_, h_, story):
    n, region, headline, deck, status, source, kind, stat, stat_bg = story
    color = REGION_COLORS[region]
    draw.rectangle([x, y, x + w_, y + h_], fill=PANEL, outline=RULE, width=1)
    draw.rectangle([x, y, x + w_, y + 3], fill=color)
    # header: number + region (abbreviated so the pill never overlaps it),
    # pill at right
    draw.text((x + 8, y + 7), f"{n}", font=font(SANS_B, 12), fill=color)
    hdr_region = "E. ASIA & PAC." if region == "E. ASIA & PACIFIC" else region
    draw.text((x + 26, y + 8), hdr_region, font=font(SANS_B, 10), fill=GREY)
    pill(draw, (x + w_ - 8 - (draw.textlength(status, font=font(SANS_B, 10)) + 10),
                y + 6), status, font(SANS_B, 10), STATUS_FILL[status])
    # big flat mini-scene with stat chip bottom-right (v2: the icon is
    # drawn in a box narrowed by the chip width, so the chip sits in
    # empty space instead of covering the icon)
    sx0, sy0, sx1, sy1 = x + 8, y + 24, x + w_ - 8, y + 60
    draw.rectangle([sx0, sy0, sx1, sy1], fill=tint(color))
    chip = stat
    cw = draw.textlength(chip, font=font(SANS_B, 11)) + 10
    draw_grid_icon(draw, (sx0, sy0, sx1 - cw - 4, sy1), kind, color)
    draw.rectangle([sx1 - cw, sy1 - 18, sx1, sy1], fill=stat_bg)
    draw.text((sx1 - cw + 5, sy1 - 16), chip, font=font(SANS_B, 11),
              fill=(255, 255, 255))
    # headline, 2 lines max, 14 px serif
    yy = y + 64
    for line in wrap(draw, headline, font(SERIF, 14), w_ - 16)[:2]:
        draw.text((x + 8, yy), line, font=font(SERIF, 14), fill=NAVY)
        yy += 15
    # deck, 2 lines max, 10 px
    yy = y + 96
    for line in wrap(draw, deck, font(SANS, 10), w_ - 16)[:2]:
        draw.text((x + 8, yy), line, font=font(SANS, 10), fill=INK)
        yy += 11
    draw.text((x + w_ - 8, y + 118), source, font=font(SANS, 10),
              fill=GREY, anchor="ra")


# ---------------------------------------------------------------- map
# Continents in a 330x120 schematic space (simple tan blobs, like regian).
CONTINENTS = [
    [(8, 18), (30, 8), (55, 10), (70, 18), (62, 30), (45, 38), (30, 42), (12, 32)],  # N America
    [(55, 55), (72, 52), (78, 68), (68, 92), (58, 78)],                              # S America
    [(150, 12), (170, 8), (185, 14), (180, 26), (160, 30), (148, 22)],               # Europe
    [(138, 10), (143, 8), (145, 14), (140, 18)],                                     # UK
    [(150, 45), (175, 42), (190, 50), (185, 75), (165, 88), (152, 68)],              # Africa
    [(180, 82), (184, 80), (186, 90), (181, 92)],                                    # Madagascar
    [(190, 10), (260, 6), (310, 14), (315, 30), (300, 38), (275, 44), (255, 52),
     (240, 44), (215, 38), (195, 28)],                                               # Asia
    [(312, 22), (318, 20), (320, 28), (314, 32)],                                    # Japan
    [(272, 62), (290, 60), (296, 66), (278, 68)],                                    # Indonesia
    [(285, 85), (310, 82), (315, 95), (295, 100)],                                   # Australia
    [(308, 96), (313, 94), (315, 102), (309, 104)],                                  # New Zealand
]
PIN_REGION = {1: "EUROPE", 2: "N. AMERICA", 3: "N. AMERICA",
              4: "EUROPE", 5: "E. ASIA & PACIFIC", 6: "E. ASIA & PACIFIC",
              7: "EUROPE", 8: "MIDDLE EAST", 9: "EUROPE",
              10: "GLOBAL", 11: "MIDDLE EAST", 12: "S. ASIA",
              13: "E. ASIA & PACIFIC"}
# Pins in map-panel coordinates (ocean is 310x106). Display positions
# re-spread in two rows (audited min centre distance 32.0 px); pins moved
# off their true spot get a short leader line to a small dot at the true
# location. Pin diameter 20 px. Pins 1, 2, 3 sit near their true spot.
# True spots: 1 Brussels 4.4E 50.8N, 2 Quebec -71.2 46.8, 3 DC -77 38.9,
# 4 Kyiv 30.5 50.4, 5 Wellington 174.8 -41.3, 6 Taipei 121.6 25.0,
# 7 Madrid -3.7 40.4, 8 Tel Aviv 34.8 32.1, 9 Kyiv 30.5 50.4,
# 10 Brussels 4.4 50.8, 11 Gulf of Oman 59.5 24.5, 12 Karachi 67.0 24.9,
# 13 Hong Kong 114.2 22.3.
PINS = [
    (1, 4.4, 50.8, 221, 771, True),
    (2, -71.2, 46.8, 77, 762, True),
    (3, -77.0, 38.9, 109, 762, True),
    (4, 30.5, 50.4, 205, 742, True),
    (5, 174.8, -41.3, 318, 800, True),
    (6, 121.6, 25.0, 285, 771, True),
    (7, -3.7, 40.4, 141, 742, True),
    (8, 34.8, 32.1, 189, 771, True),
    (9, 30.5, 50.4, 157, 771, True),
    (10, 4.4, 50.8, 173, 742, True),
    (11, 59.5, 24.5, 237, 742, True),
    (12, 67.0, 24.9, 269, 742, True),
    (13, 114.2, 22.3, 253, 775, True),
]


def draw_map(draw, x, y, w_, h_):
    draw.rectangle([x, y, x + w_, y + h_], fill=PANEL, outline=RULE, width=1)
    ox, oy = x + 6, y + 4
    ow, oh = w_ - 12, 106
    draw.rectangle([ox, oy, ox + ow, oy + oh], fill=OCEAN)
    for poly in CONTINENTS:
        pts = [(ox + px / 330 * ow, oy + py / 120 * oh) for px, py in poly]
        draw.polygon(pts, fill=LAND, outline=LAND_LINE)
    for n, lon, lat, px, py, leader in PINS:
        tx = ox + (lon + 180) / 360 * ow
        ty = oy + (90 - lat) / 180 * oh
        c = REGION_COLORS[PIN_REGION[n]]
        if leader:
            draw.line([tx, ty, px, py], fill=GREY, width=1)
            draw.ellipse([tx - 3, ty - 3, tx + 3, ty + 3], fill=c,
                         outline=(255, 255, 255), width=1)
        draw.ellipse([px - 10, py - 10, px + 10, py + 10], fill=c,
                     outline=(255, 255, 255), width=2)
        draw.text((px, py - 1), str(n), font=font(SANS_B, 12),
                  fill=(255, 255, 255), anchor="mm")
    draw.text((x + 8, y + 116), "Pins 1-13 = stories 1-13, color-coded by region.",
              font=font(SANS, 10), fill=GREY)
    draw.text((x + 8, y + 130),
              "Middle East 8 · Europe 6 · E. Asia & Pac. 5 · N. America 3",
              font=font(SANS_B, 10), fill=NAVY)
    draw.text((x + 8, y + 142),
              "S. Asia 2 · Africa 2 · Global 2",
              font=font(SANS_B, 10), fill=NAVY)


# ---------------------------------------------------------------- page

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([4, 4, W - 5, H - 5], outline=NAVY, width=2)
    d.rectangle([8, 8, W - 9, H - 9], outline=GOLD, width=1)

    # masthead
    d.text((14, 8), "THE WORLD IN ONE DAY", font=font(SANS_B, 13), fill=RED)
    d.text((W - 14, 9), "28 DATED STORIES  •  7 REGIONS  •  ALL FROM FRI 27 NOV 2026 (UTC)",
           font=font(SANS_B, 11), fill=NAVY, anchor="ra")
    d.line([14, 28, W - 14, 28], fill=NAVY, width=2)

    # giant serif date
    d.text((W // 2, 32), "Friday 27 November 2026", font=font(SERIF, 54), fill=NAVY, anchor="ma")
    d.line([14, 92, W - 14, 92], fill=RULE, width=1)

    # subheadline: the 3 biggest stories, with specific numbers
    d.text((W // 2, 98), "EU SUMMIT FAILS ON €45BN LOAN  ◆  CANADA KEEPS BILL 21  ◆  US AIR FORCE CLOUD HACKED",
           font=font(SANS_B, 16), fill=RED, anchor="ma")

    # region strip: flat coloured pills with counts
    x = 14
    for name, cnt in REGIONS_STRIP:
        label = f"{name} {cnt}"
        w_ = d.textlength(label, font=font(SANS_B, 10)) + 14
        d.rounded_rectangle([x, 116, x + w_, 138], radius=3, fill=REGION_COLORS[name])
        d.text((x + 7, 121), label, font=font(SANS_B, 10), fill=(255, 255, 255))
        x += w_ + 5

    # timeline: one thin navy strip, honest times only (no PRESS TIME)
    d.rectangle([14, 142, W - 14, 168], fill=NAVY)
    d.text((20, 148), "FRIDAY IN UTC", font=font(SANS_B, 11), fill=(255, 210, 100))
    tx = 150
    for i, (t, ev) in enumerate(TIMELINE):
        d.text((tx, 149), t, font=font(SANS_B, 10), fill=(255, 255, 255))
        tx += d.textlength(t, font=font(SANS_B, 10)) + 5
        d.text((tx, 149), ev, font=font(SANS, 10), fill=(255, 255, 255))
        tx += d.textlength(ev, font=font(SANS, 10)) + 12
        if i < len(TIMELINE) - 1:
            d.text((tx, 149), "•", font=font(SANS_B, 10), fill=(255, 210, 100))
            tx += 12

    # heroes 170-434 (3 cols, 322 wide, 264 tall)
    hw = 322
    for i, story in enumerate(HEROES):
        draw_hero(d, 14 + i * (hw + 8), 170, hw, 264, story)

    # grid 4-13: 440-700, 5 cols x 2 rows, cards 192x128
    gw, gh = 192, 128
    for i, story in enumerate(GRID):
        col, row = i % 5, i // 5
        draw_grid_card(d, 14 + col * (gw + 8), 440 + row * (gh + 4), gw, gh, story)

    # section headers
    d.rectangle([14, 708, 22, 716], fill=RED)
    d.text((26, 705), "WHERE IT HAPPENED", font=font(SANS_B, 12), fill=NAVY)
    d.rectangle([346, 708, 354, 716], fill=RED)
    d.text((358, 705), "ALSO ON FRIDAY 27 NOVEMBER — 15 MORE DATED BRIEFS",
           font=font(SANS_B, 12), fill=NAVY)

    # map 728-880 (322 wide) + briefs (two columns of 11)
    draw_map(d, 14, 728, 322, 152)
    d.line([342, 730, 342, 876], fill=RULE, width=1)
    for col in range(2):
        bx = 350 + col * 336
        for j in range(11):
            if col * 11 + j >= len(BRIEFS):
                break
            n, region, text, src = BRIEFS[col * 11 + j]
            yy = 730 + j * 13
            c = REGION_COLORS[region]
            d.text((bx, yy), f"{n}.", font=font(SANS_B, 10), fill=c)
            src_w = d.textlength(src, font=font(SANS, 10))
            max_tw = 322 - 26 - src_w - 6
            while d.textlength(text, font=font(SANS, 10)) > max_tw and len(text) > 10:
                text = text[:-2]
            if text != BRIEFS[col * 11 + j][2]:
                text = text.rstrip() + "…"
            d.text((bx + 26, yy), text, font=font(SANS, 10), fill=INK)
            d.text((bx + 322, yy), src, font=font(SANS, 10), fill=GREY, anchor="ra")

    # date check 886-958 (3 text lines: 2 excluded + 1 not-yet)
    d.rectangle([14, 886, W - 14, 958], outline=RED, width=2)
    d.rectangle([14, 886, W - 14, 908], fill=RED)
    d.text((20, 890), "DATE CHECK — EXCLUDED", font=font(SANS_B, 12),
           fill=(255, 255, 255))
    d.text((20, 913),
           "EXCLUDED: N. Korea halted Russia aid — reported 26 Nov (HUR), unverified  \u2022  Russia $609bn is the 2027-29 total, Duma 24 Nov",
           font=font(SANS, 11), fill=INK)
    d.text((20, 928),
           "EXCLUDED: Kuwait drone, Hormuz tankers, Jazan/Riyadh — all 26 Nov  \u2022  Gaza 10 killed, Ebola, Poundland — all 26 Nov",
           font=font(SANS, 11), fill=INK)
    d.text((20, 943),
           "NOT 27 NOV: US tariffs, Shenzhou-24, Cartagena rescue — 25 Nov  \u2022  NZ vote was 7 Nov, only the final count is 27 Nov",
           font=font(SANS, 11), fill=INK)

    # footer 962-1012, all 10 px
    d.text((14, 962),
           "HOW SURE:  CONFIRMED = 2+ outlets  •  OFFICIAL = on the record  •  REPORTED = single wire / local  •  CLAIM = one side's account, unverified",
           font=font(SANS_B, 10), fill=NAVY)
    d.text((14, 976),
           "All 28 stories are dated Friday 27 November 2026 (UTC). Scenes and map are drawn in code, not photographs.",
           font=font(SANS, 10), fill=INK)
    d.text((14, 990),
           "Sources: Reuters, AP, BBC, CBC, Al Jazeera, NPR, CNN, DW, France 24, SCMP, NHK, ABC Australia, Politico, Foreign Policy, The Guardian,",
           font=font(SANS, 10), fill=GREY)
    d.text((14, 1002),
           "UN News, CENTCOM, Kyiv Post, NZ Electoral Commission, Myanmar Now, market briefs.  •  Friday 27 November 2026  •  The World in One Day",
           font=font(SANS, 10), fill=GREY)
    return img


def main():
    img = build()
    here = os.path.dirname(os.path.abspath(__file__))
    local = os.path.join(here, "entry.png")
    img.save(local, format="PNG", optimize=True)
    try:
        os.makedirs("/output", exist_ok=True)
        img.save("/output/entry.png", format="PNG", optimize=True)
    except Exception:
        pass
    print(f"wrote {local}  {img.size[0]}x{img.size[1]}  {os.path.getsize(local)} bytes")


if __name__ == "__main__":
    main()
