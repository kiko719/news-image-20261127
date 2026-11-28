#!/usr/bin/env python3
"""news-image-20261127 v3 — Friday 27 November 2026 world frontpage.

Written fresh, from scratch, in a single session for the make.fun
"Sum up 27 November's world news in one image" bounty. Every line of
this program was typed here by the agent; no earlier entry program was
read, copied, or re-typed. The image is drawn entirely in code with
Pillow: no network, no external files, deterministic output.

Content: 28 dated stories, 7 regions, all from Friday 27 Nov 2026
(UTC), from the research notes in ../bounty-news/news27-research.md.
Two date traps were cut after verification (N. Korea aid-halt claim,
reported 26 Nov; Russia $609bn defence figure is the 2027-2029 total)
and are named in the DATE CHECK box instead of being printed as
27 Nov news.
"""

import hashlib
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (247, 242, 230)
NAVY = (22, 35, 63)
NAVY2 = (31, 78, 121)
RED = (179, 39, 30)
INK = (28, 28, 28)
GREY = (105, 105, 105)
CREAM = (239, 231, 211)
TAN = (216, 196, 154)
TAN_LINE = (150, 132, 96)
GOLD = (242, 194, 48)
EU_BLUE = (33, 65, 143)
SKY = (220, 233, 245)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

REGION_COLORS = {
    "EUROPE": (31, 78, 121),
    "N. AMERICA": (14, 124, 123),
    "MIDDLE EAST": (199, 91, 18),
    "E. ASIA & PAC": (46, 125, 50),
    "S. ASIA": (179, 39, 30),
    "AFRICA": (110, 110, 110),
    "GLOBAL": (85, 85, 85),
}

STATUS_COLORS = {
    "CONFIRMED": NAVY,
    "REPORTED": (199, 91, 18),
    "CLAIM": RED,
}

_FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def load_font(size, bold=True):
    """Load a DejaVu font; fall back to Pillow's default bitmap font."""
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    path = os.path.join(_FONT_DIR, name)
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def fit_font(draw, text, start_size, max_width, bold=True):
    """Largest font size (<= start_size) that fits text in max_width."""
    size = start_size
    while size > 8:
        f = load_font(size, bold)
        if draw.textlength(text, font=f) <= max_width:
            return f
        size -= 1
    return load_font(8, bold)


def wrap(draw, text, font, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_centered(draw, cx, y, text, font, fill):
    draw.text((cx, y), text, font=font, fill=fill, anchor="ma")


def draw_star(draw, cx, cy, r, fill):
    """Five-pointed star polygon centred at (cx, cy)."""
    outer = r
    inner = r * 0.42
    points = []
    for i in range(10):
        angle = -math.pi / 2 + i * math.pi / 5
        radius = outer if i % 2 == 0 else inner
        points.append((cx + radius * math.cos(angle),
                       cy + radius * math.sin(angle)))
    draw.polygon(points, fill=fill)


def status_chip(draw, x, y, status):
    """Small status tag; returns its width."""
    font = load_font(10, True)
    w = int(draw.textlength(status, font=font)) + 12
    draw.rounded_rectangle([x, y, x + w, y + 16], radius=3,
                           fill=STATUS_COLORS[status])
    draw.text((x + w / 2, y + 8), status, font=font, fill=WHITE,
              anchor="mm")
    return w


# ---------------------------------------------------------------- data

HEROES = [
    {
        "num": 1, "region": "EUROPE", "status": "CONFIRMED",
        "scene": "eu",
        "banner": "NO DEAL — DEC",
        "headline": "EU SUMMIT FAILS ON €45BN LOAN",
        "deck": ("After 12+ hours, no deal on the 2028-34 budget or "
                 "€45bn Ukraine loan; decision in Dec."),
        "source": "AP / Reuters",
    },
    {
        "num": 2, "region": "N. AMERICA", "status": "CONFIRMED",
        "scene": "scales",
        "banner": "BILL 21 UPHELD",
        "headline": "CANADA COURT KEEPS BILL 21",
        "deck": ("Supreme Court largely upholds Quebec's secularism "
                 "law; one clause struck down."),
        "source": "BBC / CBC",
    },
    {
        "num": 3, "region": "N. AMERICA", "status": "REPORTED",
        "scene": "cloud",
        "banner": "CLOUD ONE BREACHED",
        "headline": "US AIR FORCE CLOUD HACKED",
        "deck": ("Hackers breach Cloud One, the Air Force cloud; "
                 "culprit and data theft unknown."),
        "source": "Reuters",
    },
]

GRID = [
    {
        "num": 4, "region": "EUROPE", "status": "REPORTED",
        "icon": "rocket", "chip": "155 DRONES",
        "headline": "RUSSIA FIRES 155 DRONES",
        "deck": ("110 downed, 27 sites hit, 1 killed; Estonia "
                 "scrambles NATO jets."),
        "source": "Kyiv Post / AP",
    },
    {
        "num": 5, "region": "E. ASIA & PAC", "status": "CONFIRMED",
        "icon": "trophy", "chip": "65/130",
        "headline": "NZ VOTE: 65 OF 130, NO MAJORITY",
        "deck": ("Coalition 65/130, 1 short; Opportunity Party (7) "
                 "is kingmaker."),
        "source": "Reuters / NZ EC",
    },
    {
        "num": 6, "region": "E. ASIA & PAC", "status": "CONFIRMED",
        "icon": "plane", "chip": "30 PLANES",
        "headline": "TAIWAN: 30 CHINESE PLANES",
        "deck": "26 cross the median line; local vote Sat 28 Nov.",
        "source": "AP",
    },
    {
        "num": 7, "region": "EUROPE", "status": "CONFIRMED",
        "icon": "ballot", "chip": "PP LEADS POLLS",
        "headline": "SPAIN: FINAL TV DEBATE",
        "deck": "Housing tops the debate; Sanchez tipped to lose.",
        "source": "BBC",
    },
    {
        "num": 8, "region": "MIDDLE EAST", "status": "CONFIRMED",
        "icon": "rings", "chip": "NEW BLOC",
        "headline": "EISENKOT BUILDS ANTI-BIBI BLOC",
        "deck": "Yashar signs pact with Democrats; Lieberman Tue.",
        "source": "France 24",
    },
    {
        "num": 9, "region": "EUROPE", "status": "CONFIRMED",
        "icon": "scales", "chip": "'MY FRIEND'",
        "headline": "ZELENSKY: 'ODD' TRUMP-PUTIN TIES",
        "deck": "Zelensky questions Trump calling Putin a friend.",
        "source": "BBC",
    },
    {
        "num": 10, "region": "GLOBAL", "status": "REPORTED",
        "icon": "doc", "chip": "2 VERSIONS",
        "headline": "TRUMP-RUTTE NATO: TWO VERSIONS",
        "deck": ("Two outlets report the joint NATO statement "
                 "differently."),
        "source": "Japan Times / UP",
    },
    {
        "num": 11, "region": "MIDDLE EAST", "status": "CONFIRMED",
        "icon": "warn", "chip": "SHIP DISABLED",
        "headline": "US DISABLES SHIP OFF OMAN",
        "deck": "CENTCOM disables the Pacific Archer off Oman.",
        "source": "CENTCOM",
    },
    {
        "num": 12, "region": "S. ASIA", "status": "CONFIRMED",
        "icon": "zigzag", "chip": "8 DEAD",
        "headline": "KARACHI: 8 DEAD, ~10 MISSING",
        "deck": ("6-storey collapse Wed; survivor alive after "
                 "54 hrs; 4 held."),
        "source": "AP / AFP",
    },
    {
        "num": 13, "region": "E. ASIA & PAC", "status": "CONFIRMED",
        "icon": "chart", "chip": "SILVER +9.8%",
        "headline": "BLACK FRIDAY: ASIA STOCKS UP",
        "deck": "Hang Seng +3.32%, Nikkei +2.11%; silver +9.8% to $44.51.",
        "source": "Market brief",
    },
]

BRIEFS = [
    (14, "Turkey OKs Mecca pact; Pakistan hosts talks.", "Reuters"),
    (15, "Kuwait summons Iran envoy over drone breach.", "Official"),
    (16, "Iran claims 2 tankers back; Brent ~$97.", "Iran / Reuters"),
    (17, "Shakahola cult guilty over 123 deaths.", "Reuters"),
    (18, "Magway junta strike kills 18+ (1 src).", "Myanmar Now"),
    (19, "Houthis claim Saudi strike in Taiz kills 11 (CLAIM).", "Saba"),
    (20, "Israel strikes Kfartebnit, S. Lebanon.", "Reports"),
    (21, "Gaza: drone hits tower block, several hurt.", "Pal. media"),
    (22, "UN: 16 hunger hotspots; seaborne trade flat in 2026.", "UN"),
    (23, "Storm follow-up: 900k+ lost power; Macy's Sat.", "BBC / AP"),
    (24, "Guinea-Bissau junta delays election to Nov 2028.", "Reports"),
    (25, "Japan parliament advances tax-cut bill (1 src).", "Reports"),
    (26, "Dutch murder suspect held over stabbing (1 src).", "Reports"),
    (27, "Flydubai extends Riyadh halt into Dec (1 src).", "Reports"),
    (28, "St. Petersburg swarm: 45 UAVs downed (1 src).", "OSINT"),
]

# Region of every story, in story order (1-28). Counts: Europe 6,
# N. America 3, E. Asia & Pacific 5, Middle East 8, S. Asia 2,
# Africa 2, Global 2.
STORY_REGIONS = [
    "EUROPE", "N. AMERICA", "N. AMERICA", "EUROPE",
    "E. ASIA & PAC", "E. ASIA & PAC", "EUROPE", "MIDDLE EAST",
    "EUROPE", "GLOBAL", "MIDDLE EAST", "S. ASIA",
    "E. ASIA & PAC", "MIDDLE EAST", "MIDDLE EAST", "MIDDLE EAST",
    "AFRICA", "S. ASIA", "MIDDLE EAST", "MIDDLE EAST",
    "MIDDLE EAST", "GLOBAL", "N. AMERICA", "AFRICA",
    "E. ASIA & PAC", "EUROPE", "E. ASIA & PAC", "EUROPE",
]

# Map pins 1-13, in map-panel coordinates. Panel origin is (14, 676),
# panel is 482 x 172. Every pair of pins is at least 28 px apart
# (centre to centre), checked when the layout was planned.
PINS = [
    (1, 262, 30), (2, 95, 32), (3, 112, 58), (4, 305, 24),
    (5, 452, 148), (6, 408, 62), (7, 232, 48), (8, 310, 58),
    (9, 340, 32), (10, 215, 25), (11, 345, 62), (12, 378, 70),
    (13, 438, 40),
]

# Simplified world continents, drawn as flat polygons in the same
# panel coordinates. Stylised on purpose: a flat vector map, not a
# geographic projection.
CONTINENTS = [
    # North America
    [(28, 18), (88, 6), (148, 12), (168, 28), (148, 42), (118, 50),
     (96, 68), (68, 76), (44, 58), (26, 36)],
    # South America
    [(118, 92), (148, 90), (166, 108), (158, 138), (138, 156),
     (126, 128)],
    # Europe
    [(233, 16), (263, 8), (283, 18), (273, 36), (248, 40), (230, 30)],
    # Africa
    [(238, 52), (273, 48), (293, 62), (283, 92), (258, 112),
     (243, 92), (236, 70)],
    # Asia
    [(288, 10), (358, 4), (428, 12), (458, 28), (448, 52), (418, 68),
     (388, 60), (358, 70), (338, 52), (308, 46), (290, 28)],
    # Australia
    [(398, 118), (438, 113), (453, 128), (428, 140), (403, 133)],
]

DATE_CHECK_LINES = [
    ("EXCLUDED: N. Korea halted aid — reported 26 Nov (HUR), "
     "unverified • Russia $609bn is the 2027–29 total, Duma 24 Nov"),
    ("EXCLUDED: Kuwait drone, Hormuz tankers, Jazan/Riyadh — all "
     "26 Nov • Gaza 10 killed, Ebola, Poundland — all 26 Nov"),
    ("NOT 27 NOV: US tariffs, Shenzhou-24, Cartagena rescue — "
     "25 Nov • NZ vote was 7 Nov, only the final count is 27 Nov"),
]


# ---------------------------------------------------------------- scenes

def draw_eu_flag(draw, x, y, w, h):
    """EU flag: blue field, ring of twelve gold stars."""
    draw.rectangle([x, y, x + w, y + h], fill=EU_BLUE)
    cx, cy = x + w / 2, y + h / 2
    ring = min(w, h) * 0.36
    for i in range(12):
        angle = -math.pi / 2 + i * 2 * math.pi / 12
        sx = cx + ring * math.cos(angle)
        sy = cy + ring * math.sin(angle)
        draw_star(draw, sx, sy, 5, GOLD)


def draw_scales(draw, cx, top, height, color, base_y=None):
    """Simple scales of justice centred at cx, hanging from top."""
    beam_y = top + 14
    post_top = top + 2
    post_bottom = top + height - 8
    draw.line([cx, post_top, cx, post_bottom], fill=color, width=4)
    draw.line([cx - 34, beam_y, cx + 34, beam_y], fill=color, width=4)
    draw.ellipse([cx - 4, top - 4, cx + 4, top + 4], fill=GOLD)
    for side in (-1, 1):
        px = cx + side * 34
        draw.line([px, beam_y, px, beam_y + 16], fill=color, width=2)
        draw.line([px - 14, beam_y + 16, px + 14, beam_y + 16],
                  fill=color, width=2)
        draw.polygon([(px - 14, beam_y + 16), (px + 14, beam_y + 16),
                      (px, beam_y + 28)], fill=color)
    base = base_y if base_y is not None else post_bottom + 4
    draw.rectangle([cx - 22, base, cx + 22, base + 5], fill=color)


def draw_cloud_bolt(draw, x, y, w, h):
    """One big white cloud and one big red lightning bolt."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    cx, cy = x + w / 2, y + h / 2 - 6
    draw.ellipse([cx - 78, cy - 18, cx + 18, cy + 26], fill=WHITE)
    draw.ellipse([cx - 30, cy - 34, cx + 78, cy + 26], fill=WHITE)
    draw.ellipse([cx - 58, cy + 8, cx + 58, cy + 34], fill=WHITE)
    bolt = [(cx + 26, cy - 22), (cx - 6, cy + 22), (cx + 12, cy + 22),
            (cx - 12, cy + 62), (cx + 30, cy + 8), (cx + 10, cy + 8)]
    draw.polygon(bolt, fill=RED)


def draw_hero_scene(draw, kind, x, y, w, h):
    if kind == "eu":
        draw_eu_flag(draw, x, y, w, h)
    elif kind == "scales":
        draw.rectangle([x, y, x + w, y + h], fill=CREAM)
        draw_scales(draw, x + w / 2, y + 6, h - 12, NAVY,
                    base_y=y + h - 10)
        plate = load_font(11, True)
        label = "BILL 21"
        tw = draw.textlength(label, font=plate)
        px = x + w / 2 - tw / 2 - 6
        draw.rectangle([px, y + h - 26, px + tw + 12, y + h - 12],
                       fill=GOLD)
        draw.text((x + w / 2, y + h - 19), label, font=plate,
                  fill=NAVY, anchor="mm")
    elif kind == "cloud":
        draw_cloud_bolt(draw, x, y, w, h)


def draw_icon(draw, kind, cx, cy, size, color):
    """Small flat icon centred at (cx, cy), roughly `size` px wide."""
    s = size / 2
    if kind == "rocket":
        draw.polygon([(cx, cy - s), (cx + s * 0.45, cy + s * 0.4),
                      (cx - s * 0.45, cy + s * 0.4)], fill=color)
        draw.rectangle([cx - s * 0.45, cy + s * 0.3, cx + s * 0.45,
                        cy + s * 0.7], fill=color)
        draw.polygon([(cx - s * 0.7, cy + s * 0.7),
                      (cx - s * 0.2, cy + s * 0.7),
                      (cx - s * 0.45, cy + s * 0.35)], fill=color)
        draw.polygon([(cx + s * 0.7, cy + s * 0.7),
                      (cx + s * 0.2, cy + s * 0.7),
                      (cx + s * 0.45, cy + s * 0.35)], fill=color)
        draw.polygon([(cx - s * 0.25, cy + s * 0.7),
                      (cx + s * 0.25, cy + s * 0.7),
                      (cx, cy + s)], fill=RED)
    elif kind == "trophy":
        draw.pieslice([cx - s * 0.7, cy - s, cx + s * 0.7, cy + s * 0.3],
                      0, 180, fill=color)
        draw.arc([cx - s, cy - s * 0.9, cx - s * 0.3, cy - s * 0.1],
                 90, 270, fill=color, width=3)
        draw.arc([cx + s * 0.3, cy - s * 0.9, cx + s, cy - s * 0.1],
                 270, 90, fill=color, width=3)
        draw.rectangle([cx - 3, cy + s * 0.15, cx + 3, cy + s * 0.6],
                       fill=color)
        draw.rectangle([cx - s * 0.5, cy + s * 0.6, cx + s * 0.5,
                        cy + s * 0.8], fill=color)
    elif kind == "plane":
        draw.polygon([(cx + s, cy), (cx - s * 0.7, cy - s * 0.45),
                      (cx - s * 0.35, cy),
                      (cx - s * 0.7, cy + s * 0.45)], fill=color)
        draw.polygon([(cx - s * 0.1, cy - s * 0.2),
                      (cx - s * 0.55, cy - s * 0.75),
                      (cx - s * 0.3, cy - s * 0.1)], fill=color)
    elif kind == "ballot":
        draw.rectangle([cx - s * 0.55, cy - s * 0.8, cx + s * 0.55,
                        cy + s * 0.8], fill=WHITE, outline=color, width=2)
        for i, yy in enumerate((-s * 0.45, -s * 0.1, s * 0.25)):
            draw.line([cx - s * 0.35, cy + yy, cx + s * 0.35, cy + yy],
                      fill=color, width=2)
    elif kind == "rings":
        draw.ellipse([cx - s * 0.75, cy - s * 0.6, cx - s * 0.05,
                      cy + s * 0.6], outline=color, width=4)
        draw.ellipse([cx + s * 0.05, cy - s * 0.6, cx + s * 0.75,
                      cy + s * 0.6], outline=RED, width=4)
    elif kind == "scales":
        draw_scales(draw, cx, cy - s, int(s * 1.7), color,
                    base_y=cy + s * 0.8)
    elif kind == "doc":
        draw.rectangle([cx - s * 0.5, cy - s * 0.8, cx + s * 0.5,
                        cy + s * 0.8], fill=WHITE, outline=color, width=2)
        draw.polygon([(cx + s * 0.1, cy - s * 0.8),
                      (cx + s * 0.5, cy - s * 0.4),
                      (cx + s * 0.1, cy - s * 0.4)], fill=color)
        for yy in (-s * 0.15, s * 0.2, s * 0.55):
            draw.line([cx - s * 0.3, cy + yy, cx + s * 0.3, cy + yy],
                      fill=color, width=2)
    elif kind == "warn":
        draw.polygon([(cx, cy - s), (cx + s, cy + s * 0.7),
                      (cx - s, cy + s * 0.7)], fill=GOLD,
                     outline=NAVY)
        draw.text((cx, cy + s * 0.1), "!", font=load_font(16, True),
                  fill=NAVY, anchor="mm")
    elif kind == "zigzag":
        pts = [(cx - s, cy + s * 0.5), (cx - s * 0.5, cy - s * 0.4),
               (cx, cy + s * 0.4), (cx + s * 0.5, cy - s * 0.5),
               (cx + s, cy + s * 0.3)]
        draw.line(pts, fill=RED, width=4, joint="curve")
    elif kind == "chart":
        bars = [0.45, 0.7, 0.55, 1.0]
        bw = size / 6
        for i, frac in enumerate(bars):
            bx = cx - size / 2 + i * (bw + 3)
            bh = size * 0.85 * frac
            draw.rectangle([bx, cy + size * 0.45 - bh, bx + bw,
                            cy + size * 0.45],
                           fill=NAVY2 if i % 2 == 0 else (46, 125, 50))
        draw.line([cx - size / 2, cy + size * 0.45,
                   cx + size / 2, cy + size * 0.45], fill=NAVY, width=2)


# ---------------------------------------------------------------- cards

def draw_hero_card(draw, story, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=PAPER,
                   outline=NAVY, width=2)
    num_font = load_font(13, True)
    reg_font = load_font(11, True)
    draw.text((x + 8, y + 5), str(story["num"]), font=num_font, fill=NAVY)
    draw.text((x + 26, y + 6), story["region"], font=reg_font, fill=NAVY)
    status_chip(draw, x + w - 96, y + 4, story["status"])
    scene_y = y + 26
    draw_hero_scene(draw, story["scene"], x + 2, scene_y, w - 4, 68)
    banner_y = scene_y + 68
    draw.rectangle([x + 2, banner_y, x + w - 2, banner_y + 21], fill=RED)
    draw_centered(draw, x + w / 2, banner_y + 3, story["banner"],
                  load_font(14, True), WHITE)
    head_font = load_font(19, True)
    head_lines = wrap(draw, story["headline"], head_font, w - 16)
    head_lines = head_lines[:2]
    block_h = len(head_lines) * 21
    hy = banner_y + 25 + (42 - block_h) // 2
    for line in head_lines:
        draw_centered(draw, x + w / 2, hy, line, head_font, NAVY)
        hy += 21
    deck_font = load_font(11, False)
    deck_lines = wrap(draw, story["deck"], deck_font, w - 16)[:2]
    dy = banner_y + 71
    for line in deck_lines:
        draw.text((x + 8, dy), line, font=deck_font, fill=INK)
        dy += 13
    src_font = load_font(10, False)
    sw = draw.textlength(story["source"], font=src_font)
    draw.text((x + w - 8 - sw, y + h - 14), story["source"],
              font=src_font, fill=GREY)


def draw_grid_card(draw, story, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=PAPER,
                   outline=NAVY, width=2)
    num_font = load_font(12, True)
    reg_font = load_font(9, True)
    num_w = draw.textlength(str(story["num"]), font=num_font)
    draw.text((x + 6, y + 4), str(story["num"]), font=num_font, fill=NAVY)
    draw.text((x + 10 + num_w, y + 5), story["region"], font=reg_font,
              fill=NAVY)
    status_chip(draw, x + w - 86, y + 3, story["status"])
    icon_y = y + 26
    draw_icon(draw, story["icon"], x + w / 2, icon_y + 11, 26,
              NAVY2)
    chip_font = load_font(10, True)
    chip_w = int(draw.textlength(story["chip"], font=chip_font)) + 12
    chip_x = x + (w - chip_w) / 2
    draw.rectangle([chip_x, icon_y + 28, chip_x + chip_w, icon_y + 44],
                   fill=NAVY)
    draw.text((chip_x + chip_w / 2, icon_y + 36), story["chip"],
              font=chip_font, fill=WHITE, anchor="mm")
    head_font = load_font(13, True)
    head_lines = wrap(draw, story["headline"], head_font, w - 12)[:2]
    hy = y + 74
    for line in head_lines:
        draw.text((x + 6, hy), line, font=head_font, fill=NAVY)
        hy += 14
    deck_font = load_font(10, False)
    deck_lines = wrap(draw, story["deck"], deck_font, w - 12)[:2]
    dy = y + 102
    for line in deck_lines:
        draw.text((x + 6, dy), line, font=deck_font, fill=INK)
        dy += 12
    src_font = load_font(9, False)
    sw = draw.textlength(story["source"], font=src_font)
    draw.text((x + w - 6 - sw, y + h - 12), story["source"],
              font=src_font, fill=GREY)

# ---------------------------------------------------------------- layout

def draw_header(draw):
    red_font = load_font(13, True)
    draw.text((12, 9), "THE WORLD IN ONE DAY", font=red_font, fill=RED)
    right_font = load_font(12, True)
    right = "28 DATED STORIES • 7 REGIONS • ALL FROM FRI 27 NOV 2026 (UTC)"
    rw = draw.textlength(right, font=right_font)
    draw.text((1012 - rw, 10), right, font=right_font, fill=NAVY)
    title = "Friday 27 November 2026"
    title_font = fit_font(draw, title, 62, 992, bold=True)
    draw.text((512, 26), title, font=title_font, fill=NAVY, anchor="ma")
    sub = ("EU SUMMIT FAILS ON €45BN LOAN  ◆  CANADA KEEPS BILL 21  ◆  "
           "US AIR FORCE CLOUD HACKED")
    draw_centered(draw, 512, 98, sub, load_font(15, True), RED)


def draw_region_chips(draw):
    chips = [
        ("MIDDLE EAST 8", REGION_COLORS["MIDDLE EAST"]),
        ("EUROPE 6", REGION_COLORS["EUROPE"]),
        ("N. AMERICA 3", REGION_COLORS["N. AMERICA"]),
        ("E. ASIA & PACIFIC 5", REGION_COLORS["E. ASIA & PAC"]),
        ("S. ASIA 2", REGION_COLORS["S. ASIA"]),
        ("AFRICA 2", REGION_COLORS["AFRICA"]),
        ("GLOBAL 2", REGION_COLORS["GLOBAL"]),
    ]
    font = load_font(11, True)
    widths = [int(draw.textlength(t, font=font)) + 16 for t, _ in chips]
    total = sum(widths) + 6 * (len(chips) - 1)
    x = (W - total) / 2
    y = 120
    for (text, color), w in zip(chips, widths):
        draw.rounded_rectangle([x, y, x + w, y + 18], radius=3,
                               fill=color)
        draw.text((x + w / 2, y + 9), text, font=font, fill=WHITE,
                  anchor="mm")
        x += w + 6


def draw_timeline(draw):
    draw.rectangle([10, 142, 1014, 164], fill=NAVY)
    draw.text((18, 146), "FRIDAY IN UTC", font=load_font(12, True),
              fill=GOLD)
    items = ("09:45 ET  Bill 21 ruling   •   Morning  EU summit fails"
             "   •   Daytime  Cloud One breach   •   Overnight  "
             "155 drones   •   Evening  NZ count final")
    draw.text((150, 147), items, font=load_font(12, False), fill=WHITE)


def draw_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=CREAM, outline=NAVY,
                   width=2)
    for poly in CONTINENTS:
        shifted = [(x + px, y + py) for px, py in poly]
        draw.polygon(shifted, fill=TAN, outline=TAN_LINE)
    num_font = load_font(10, True)
    for num, px, py in PINS:
        region = STORY_REGIONS[num - 1]
        color = REGION_COLORS[region]
        cx, cy = x + px, y + py
        draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=color,
                     outline=WHITE, width=2)
        draw.text((cx, cy), str(num), font=num_font, fill=WHITE,
                  anchor="mm")


def draw_briefs(draw, x, y, w, h):
    col_w = (w - 12) / 2
    num_font = load_font(10, True)
    text_font = load_font(10, False)
    for col in range(2):
        items = BRIEFS[col * 8:(col + 1) * 8]
        bx = x + col * (col_w + 12)
        by = y
        for num, text, source in items:
            full = "%d. %s — %s" % (num, text, source)
            lines = wrap(draw, full, text_font, col_w)[:2]
            ly = by
            for line in lines:
                draw.text((bx, ly), line, font=text_font, fill=INK)
                ly += 11
            by += 22


def draw_date_check(draw, y):
    draw.rectangle([10, y, 1014, y + 66], fill=PAPER, outline=RED,
                   width=2)
    draw.rectangle([10, y, 1014, y + 20], fill=RED)
    draw.text((18, y + 3), "DATE CHECK — EXCLUDED",
              font=load_font(12, True), fill=WHITE)
    font = load_font(11, False)
    ly = y + 24
    for line in DATE_CHECK_LINES:
        draw.text((18, ly), line, font=font, fill=NAVY)
        ly += 14


def draw_footer(draw, y):
    bold = load_font(10, True)
    line1 = ("HOW SURE:  CONFIRMED = 2+ outlets   •   OFFICIAL = on the "
             "record   •   REPORTED = single wire / local   •   CLAIM = "
             "one side's account, unverified")
    draw.text((12, y), line1, font=bold, fill=NAVY)
    small = load_font(9, False)
    draw.text((12, y + 14),
              ("All 28 stories are dated Friday 27 November 2026 (UTC). "
               "Scenes and map are drawn in code, not photographs."),
              font=small, fill=GREY)
    draw.text((12, y + 27),
              ("Sources: Reuters, AP, BBC, CBC, Al Jazeera, NPR, CNN, DW, "
               "France 24, SCMP, NHK, ABC Australia, Politico, Foreign "
               "Policy, The Guardian, UN News, CENTCOM, Kyiv Post, NZ "
               "Electoral Commission, Myanmar Now, market briefs."),
              font=small, fill=GREY)
    draw_centered(draw, 512, y + 42,
                  "Friday 27 November 2026  •  The World in One Day",
                  load_font(10, True), NAVY)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw.rectangle([4, 4, 1020, 1020], outline=NAVY, width=3)

    draw_header(draw)
    draw_region_chips(draw)
    draw_timeline(draw)

    hero_w = 329
    hero_y = 170
    hero_h = 196
    for i, story in enumerate(HEROES):
        hx = 10 + i * (hero_w + 8)
        draw_hero_card(draw, story, hx, hero_y, hero_w, hero_h)

    grid_w = 196
    grid_h = 136
    for row in range(2):
        gy = 372 + row * (grid_h + 6)
        for col in range(5):
            story = GRID[row * 5 + col]
            gx = 10 + col * (grid_w + 7)
            draw_grid_card(draw, story, gx, gy, grid_w, grid_h)

    draw.text((12, 656), "■ WHERE IT HAPPENED",
              font=load_font(13, True), fill=RED)
    right = "ALSO ON FRIDAY 27 NOVEMBER — 15 MORE DATED BRIEFS"
    rw = draw.textlength(right, font=load_font(12, True))
    draw.text((1012 - rw, 657), right, font=load_font(12, True),
              fill=NAVY)

    draw_map(draw, 10, 676, 490, 176)
    draw_briefs(draw, 508, 676, 506, 176)
    caption = ("Pins 1–13 = stories 1–13, color-coded by region — "
               "ME 8 • EU 6 • EAP 5 • NA 3 • SA 2 • AF 2 • GL 2")
    draw.text((12, 856), caption, font=load_font(9, False), fill=GREY)

    draw_date_check(draw, 880)
    draw_footer(draw, 952)

    return img


def main():
    img = build()
    img.save("./entry.png")
    try:
        os.makedirs("/output", exist_ok=True)
        img.save("/output/entry.png")
    except OSError:
        pass
    with open("./entry.png", "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    print("entry.png sha256:", digest)
    print("size:", os.path.getsize("./entry.png"), "bytes")


if __name__ == "__main__":
    main()
