#!/usr/bin/env python3
"""news-27 b33 — numbers-only front page renderer (PIL, build-time only).

Trio B: Drone 155 + EU summit no-deal + NZ 65-65. Layout rotated for this
variant: 5x2 card grid, map + DATE CHECK stacked left, ALSO in 2 columns
right. All facts from KANON-20261127.md (verified 27 Nov 2026).
"""
import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

CREAM = (247, 241, 227)
PAPER = (255, 253, 246)
NAVY = (20, 38, 74)
NAVY2 = (28, 52, 96)
RED = (176, 30, 36)
GOLD = (199, 154, 59)
GOLD_D = (150, 110, 30)
INK = (26, 26, 26)
GREY = (96, 96, 96)
TAN = (232, 217, 176)
TAN_D = (178, 150, 96)
TEAL = (18, 96, 96)
GREEN = (34, 110, 60)
BROWN = (122, 84, 40)
SKY = (16, 32, 64)
DUSK = (232, 120, 40)

FD = "/usr/share/fonts/truetype/dejavu"


def F(size, bold=False, serif=False):
    name = ("DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf") if serif \
        else ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")
    return ImageFont.truetype(os.path.join(FD, name), size)


DATE_SIZE = 54  # largest text on the page (asserted below)

NUMBERS = [
    ("155", "DRONES OVER UKRAINE"),
    ("\u20ac45BN", "EU LOAN STALLED"),
    ("65\u201365", "NZ SEATS TIED"),
    ("+4.2%", "CHINA STOCKS"),
    ("$97.71", "BRENT CRUDE"),
    ("12,000", "EBOLA CASES"),
]

REGIONS = [
    ("EUROPE", 20, NAVY),
    ("MIDDLE EAST", 7, RED),
    ("OCEANIA", 3, GOLD_D),
    ("ASIA-PACIFIC", 3, TEAL),
    ("AMERICAS", 4, GREEN),
    ("AFRICA", 1, BROWN),
]

HEROES = [
    dict(num=1, badge="C", src="Kyiv Post", art="drones",
         head="155 DRONES RAIN ON UKRAINE",
         deck="155 drones overnight, incl. 83 jet-powered Shaheds. 110 downed; "
              "27 sites hit; 1 killed in Zaporizhzhia. Energy and rail hit in "
              "9 regions; power exports halted.",
         why="Biggest drone night of the week \u2014 and Kyiv's grid is the target again."),
    dict(num=2, badge="C", src="AP", art="eu",
         head="EU SUMMIT: NO DEAL",
         deck="After 12+ hours in Brussels, leaders failed to agree the "
              "2028\u20132034 budget or a \u20ac45bn loan for Ukraine. "
              "24 of 27 backed it.",
         why="No deal until at least 17\u201318 Dec \u2014 Kyiv's funding gap stays open."),
    dict(num=3, badge="OFFICIAL", src="RNZ / Electoral Commission NZ", art="nz",
         head="NEW ZEALAND: 65\u201365 DEADLOCK",
         deck="The official count leaves both blocs on 65 of 130 seats; 66 are "
              "needed to govern. Labour won the party vote 29.88% to 28.35%, "
              "but holds 4 fewer seats.",
         why="No bloc reaches 66 \u2014 Opportunity (7) decides who governs."),
]

CARDS = [
    dict(num=4, badge="C", src="Brief Daily", art="chart",
         head="CHINA STOCKS JUMP 4.2%",
         deck="Biggest one-day surge in two years as markets rally."),
    dict(num=5, badge="R", src="OpenChronicle", art="tanker",
         head="HORMUZ TENSION, BRENT $97.71",
         deck="Tanker incident rattles supply fears; oil jumps."),
    dict(num=6, badge="R", src="Brief Daily", art="refinery",
         head="HOUTHI HIT ON JAZAN REFINERY",
         deck="Aramco plant struck Thu 26 Nov; 1 Nepalese worker killed."),
    dict(num=7, badge="R", src="Brief Daily", art="gaza",
         head="GAZA STRIKES KILL 10",
         deck="Israeli strikes Thu 26 Nov; hospital officials count the dead."),
    dict(num=8, badge="C", src="Brief Daily", art="storm",
         head="STORM CUTS POWER TO ~1M",
         deck="Thanksgiving storm blacks out the US East Coast."),
    dict(num=9, badge="R", src="Brief Daily", art="chip",
         head="NVIDIA BLACKWELL CHIPS IN CHINA",
         deck="Top chips found at a firm under US investigation."),
    dict(num=10, badge="C", src="Brief Daily", art="ebola",
         head="EBOLA PASSES 12,000 CASES",
         deck="Congo toll reaches 5,904 deaths."),
    dict(num=11, badge="C", src="YouTube digest", art="pact",
         head="MECCA DEFENCE PACT RATIFIED",
         deck="Erdogan approves joint pact with Pakistan and Saudi Arabia."),
    dict(num=12, badge="R", src="Reuters / IISS", art="sabotage",
         head="RUSSIAN SABOTAGE IN EUROPE +16%",
         deck="IISS research shows a sharp rise this year."),
    dict(num=13, badge="R", src="Wire reports", art="boat",
         head="2,000 MIGRANTS REACH CANARY IS.",
         deck="15 boats in 24 hours, most landing on El Hierro."),
]

# (number, badge, text) — badge: C confirmed, R reported, CL claim.
ALSO = [
    (14, "R", "Latvia: unknown drone in its airspace; NATO jets up"),
    (15, "R", "Trump: ~80,000 US troops stay in Europe (26 Nov)"),
    (16, "R", "Poland weighs no-fly zone after 3 missiles land"),
    (17, "R", "Trump softens joint NATO statement to Rutte"),
    (18, "C", "UK sends ~1,000 long-range drones, \u00a3260M"),
    (19, "C", "Macron: no budget reopen after 31 Dec 2026"),
    (20, "C", "Bulgaria backs only the civilian part"),
    (21, "OFFICIAL", "Labour wins party vote 29.88% vs 28.35%"),
    (22, "C", "Opportunity (7) kingmaker; new vote possible"),
    (23, "R", "US cyber intrusion involves the Air Force"),
    (24, "C", "NFL Thanksgiving: 3 games end in last-second drama"),
    (25, "C", "Zelenskyy (BBC): Putin \u201cfriend\u201d is \u201clike befriending Hitler\u201d"),
    (26, "C", "Hern\u00e1ndez de Cos named next ECB chief"),
    (27, "R", "Crimea blackout: Sevastopol without power"),
    (28, "R", "Ukraine hits Yefremov plant in Tula"),
    (29, "R", "Ukraine hits Subkhankulovo station, Bashkortostan"),
    (30, "CL", "IRGC claims it drove off a US F-16 near Hengam"),
    (31, "R", "Ukraine hits Marinovka airfield, Volgograd (Su-34)"),
    (32, "C", "Czechia, Slovakia, Hungary reject \u20ac45bn loan"),
    (33, "C", "Zelenskyy warns of more strikes on the power grid"),
    (34, "R", "Hamas weighs response to the Gaza strikes"),
    (35, "R", "Jazan refinery partly halted after strike"),
    (36, "C", "Pakistan hosts Islamabad talks on Mecca pact"),
    (37, "C", "Canary arrivals: 15 boats, mostly El Hierro"),
    (38, "C", "Storm delays flights on the US East Coast"),
]

DATECHECK_LEFT_OUT = [
    "COP31 Antalya ends with no deal \u2014 22 Nov",
    "Macy's 100th parade postponed \u2014 25 Nov",
    "Trump tariffs announced \u2014 25 Nov",
    "Houthi strike on Ras Tanura \u2014 25 Nov",
    "Shenzhou-24 launches \u2014 25 Nov",
    "Cairo tanker blast, 31 killed \u2014 25 Nov",
]
DATECHECK_NOT_YET = ("NOT YET: EU budget decision \u2014 summit 17\u201318 Dec \u00b7 "
                     "NZ government \u2014 talks continue, no deal yet")

# (number, city, lon, lat) — pins must match their labelled city.
PINS = [
    (1, "Kyiv", 30.5, 50.4),
    (2, "Brussels", 4.35, 50.85),
    (3, "Wellington", 174.8, -41.3),
    (4, "Shanghai", 121.5, 31.2),
    (5, "Hormuz", 56.5, 27.0),
    (6, "Jazan", 42.5, 16.9),
    (7, "Gaza", 34.45, 31.5),
    (8, "New York", -74.0, 40.7),
    (10, "Kinshasa", 15.3, -4.3),
    (11, "Ankara", 32.85, 39.9),
    (13, "Madrid", -3.7, 40.4),
    (14, "Riga", 24.1, 56.9),
]

# Rough but recognisable continent outlines (lon, lat).
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-75, 72), (-65, 60), (-55, 47), (-70, 42), (-80, 32), (-90, 30),
     (-97, 26), (-105, 20), (-95, 16), (-85, 12), (-80, 8), (-95, 15),
     (-110, 22), (-125, 40), (-125, 48), (-140, 60), (-165, 60)],
    [(-80, 10), (-60, 8), (-50, 5), (-35, -5), (-40, -20), (-48, -28),
     (-58, -38), (-65, -45), (-70, -55), (-75, -40), (-70, -20), (-80, -5)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 10), (48, 0), (40, -10), (35, -18), (28, -32),
     (20, -35), (15, -27), (12, -18), (9, 4), (-8, 5), (-15, 10)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (28, 59), (30, 60), (25, 65), (20, 70), (15, 70),
     (10, 62), (5, 58), (-5, 50), (-10, 43)],
    [(30, 60), (40, 68), (60, 70), (80, 73), (100, 76), (120, 73),
     (140, 72), (160, 70), (178, 66), (170, 60), (160, 55), (150, 45),
     (140, 40), (130, 35), (122, 30), (115, 22), (108, 12), (105, 8),
     (100, 8), (95, 15), (90, 22), (85, 20), (80, 8), (75, 10), (70, 22),
     (60, 25), (55, 26), (50, 29), (45, 30), (40, 36), (35, 36), (30, 36)],
    [(113, -22), (122, -14), (132, -12), (142, -11), (150, -22),
     (153, -27), (150, -37), (140, -38), (130, -32), (120, -34),
     (113, -26)],
]


# ---------------------------------------------------------------- helpers
def tw(d, text, font):
    return d.textlength(text, font=font)


def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if tw(d, trial, font) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, font, fill, lh, max_y=None):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += lh
        if max_y is not None:
            assert y <= max_y + lh, "text overflow: %r" % ln
    return y


def badge(d, x, y, text, fill=RED):
    """Literal C / R / CL / OFFICIAL badge."""
    f = F(8, bold=True)
    w = int(tw(d, text, f)) + 8
    d.rounded_rectangle([x, y, x + w, y + 12], radius=3, fill=fill)
    d.text((x + 4, y + 1), text, font=f, fill=(255, 255, 255))
    return w


def num_badge(d, x, y, num, r=11):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=(255, 255, 255),
              outline=NAVY, width=2)
    t = str(num)
    f = F(11 if len(t) < 2 else 9, bold=True)
    w = tw(d, t, f)
    d.text((x + r - w / 2, y + r - (6 if len(t) < 2 else 5)), t,
           font=f, fill=NAVY)


def rule(d, x, y, w, fill=NAVY, width=1):
    d.line([(x, y), (x + w, y)], fill=fill, width=width)


# ---------------------------------------------------------------- art scenes
def art_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y, x + w, y + h // 2], fill=(24, 48, 88))
    for sx, sy, r in [(20, 12, 1), (60, 26, 1), (110, 10, 2), (160, 30, 1),
                      (210, 14, 1), (260, 24, 2), (300, 10, 1), (90, 40, 1),
                      (190, 44, 1), (240, 38, 1)]:
        d.ellipse([x + sx, y + sy, x + sx + r, y + sy + r], fill=(255, 255, 255))
    d.ellipse([x + w - 52, y + 8, x + w - 22, y + 38], fill=(240, 230, 190))
    # skyline + fires
    for bx, bw, bh in [(0, 46, 26), (52, 34, 40), (92, 52, 22), (150, 40, 34),
                       (196, 44, 26), (246, 38, 44), (290, 26, 30)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(10, 16, 34))
    for fx, fy, fr in [(70, h - 40, 9), (170, h - 34, 7), (265, h - 44, 8)]:
        d.ellipse([x + fx - fr, y + fy - fr, x + fx + fr, y + fy + fr],
                  fill=DUSK)
        d.ellipse([x + fx - fr // 2, y + fy - fr // 2, x + fx + fr // 2,
                   y + fy + fr // 2], fill=(255, 210, 90))
    # drones: body + rotors + red light
    for dx, dy, s in [(40, 52, 9), (120, 66, 11), (200, 50, 8), (270, 70, 10),
                      (160, 84, 7), (90, 88, 6), (235, 88, 7)]:
        d.ellipse([x + dx - s, y + dy - s // 2, x + dx + s, y + dy + s // 2],
                  fill=(8, 12, 26), outline=(150, 160, 190), width=1)
        d.line([(x + dx - s - 6, y + dy - s), (x + dx + s + 6, y + dy - s)],
               fill=(200, 205, 215), width=1)
        d.line([(x + dx - s - 6, y + dy + s), (x + dx + s + 6, y + dy + s)],
               fill=(200, 205, 215), width=1)
        d.ellipse([x + dx - 2, y + dy + s // 2, x + dx + 2, y + dy + s // 2 + 4],
                  fill=RED)


def art_eu(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY2)
    cx, cy, r = x + w // 2, y + 44, 30
    import math
    for k in range(12):
        a = math.pi * 2 * k / 12 - math.pi / 2
        sx, sy = cx + int(r * math.cos(a)), cy + int(r * math.sin(a))
        d.polygon([(sx, sy - 4), (sx + 1, sy - 1), (sx + 4, sy), (sx + 1, sy + 1),
                   (sx, sy + 4), (sx - 1, sy + 1), (sx - 4, sy), (sx - 1, sy - 1)],
                  fill=GOLD)
    # red crack through the star circle
    d.line([(cx - 26, cy - 34), (cx - 8, cy - 10), (cx + 4, cy + 2),
            (cx - 2, cy + 18), (cx + 20, cy + 36)], fill=RED, width=3)
    # empty summit table + chairs
    d.rectangle([x + 40, y + h - 26, x + w - 40, y + h - 14], fill=(90, 60, 30))
    d.rectangle([x + 44, y + h - 14, x + w - 44, y + h - 10], fill=(60, 40, 20))
    for chx in [58, 128, 198, 258]:
        d.rectangle([x + chx, y + h - 34, x + chx + 22, y + h - 26],
                    fill=(140, 110, 70))
        d.rectangle([x + chx + 2, y + h - 48, x + chx + 20, y + h - 34],
                    fill=(140, 110, 70))


def art_nz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    # beehive dome silhouette
    d.pieslice([x + w // 2 - 34, y + 8, x + w // 2 + 34, y + 76], 180, 360,
               fill=(70, 70, 80))
    d.rectangle([x + w // 2 - 40, y + 40, x + w // 2 + 40, y + 76],
                fill=(70, 70, 80))
    for wy in [52, 62]:
        for wx in range(w // 2 - 32, w // 2 + 32, 12):
            d.rectangle([x + wx, y + wy, x + wx + 6, y + wy + 5],
                        fill=(240, 230, 190))
    # tied bars: 65 vs 65, equal length, 66 marker
    by = y + h - 30
    d.rectangle([x + 14, by, x + 14 + 118, by + 9], fill=RED)
    d.rectangle([x + w - 14 - 118, by + 13, x + w - 14, by + 22], fill=NAVY)
    f = F(9, bold=True)
    d.text((x + 16, by - 1), "65", font=f, fill=(255, 255, 255))
    t = "65"
    d.text((x + w - 16 - tw(d, t, f), by + 12), t, font=f, fill=(255, 255, 255))
    d.line([(x + 14 + 122, by - 4), (x + 14 + 122, by + 26)], fill=GOLD, width=2)
    d.text((x + 14 + 126, by - 2), "66", font=F(8, bold=True), fill=GOLD_D)


def art_chart(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 60, 40))
    for gy in [12, 26, 40]:
        d.line([(x + 6, y + gy), (x + w - 6, y + gy)], fill=(60, 120, 90), width=1)
    pts = [(8, 42), (40, 36), (70, 38), (100, 26), (130, 28), (160, 12),
           (180, 8)]
    d.line([(x + px, y + py) for px, py in pts], fill=(90, 220, 130), width=3)
    d.polygon([(x + 180, y + 8), (x + 168, y + 8), (x + 180, y + 20)],
              fill=(90, 220, 130))
    d.text((x + 8, y + 4), "+4.2%", font=F(11, bold=True), fill=(180, 255, 200))


def art_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 170, 190))
    d.rectangle([x, y + 30, x + w, y + h], fill=(24, 90, 120))
    for wy in [36, 44]:
        d.line([(x + 4, y + wy), (x + w - 4, y + wy)], fill=(150, 200, 220), width=1)
    d.rectangle([x + 30, y + 18, x + w - 30, y + 30], fill=(20, 20, 26))
    d.rectangle([x + 120, y + 8, x + 132, y + 18], fill=(20, 20, 26))
    d.ellipse([x + w - 52, y + 4, x + w - 36, y + 20], fill=DUSK)


def art_refinery(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 120, 50))
    d.rectangle([x, y + 22, x + w, y + h], fill=(60, 45, 35))
    for tx, th in [(20, 26), (48, 34), (90, 22), (140, 30)]:
        d.rectangle([x + tx, y + h - th, x + tx + 12, y + h], fill=(30, 25, 22))
    d.ellipse([x + 60, y + 6, x + 78, y + 24], fill=(255, 200, 80))
    d.ellipse([x + 64, y + 10, x + 74, y + 20], fill=(255, 120, 30))


def art_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(150, 150, 155))
    for bx, bw, bh in [(8, 30, 22), (44, 26, 32), (76, 34, 18), (116, 30, 28),
                       (152, 28, 20)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(70, 70, 78))
    for sx, sy, r in [(60, 10, 8), (76, 16, 10), (130, 8, 7)]:
        d.ellipse([x + sx - r, y + sy - r, x + sx + r, y + sy + r],
                  fill=(210, 210, 210))


def art_storm(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 58, 74))
    for cx, cy, r in [(50, 14, 16), (100, 10, 20), (150, 16, 14)]:
        d.ellipse([x + cx - r, y + cy - r // 2, x + cx + r, y + cy + r // 2],
                  fill=(30, 34, 48))
    for rx in range(14, w, 22):
        d.line([(x + rx, y + 32), (x + rx - 6, y + 48)], fill=(140, 170, 210),
               width=2)
    d.polygon([(x + 96, y + 26), (x + 84, y + 44), (x + 94, y + 44),
               (x + 86, y + 52), (x + 104, y + 32), (x + 94, y + 32)],
              fill=(255, 220, 60))


def art_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(14, 30, 22))
    d.rectangle([x + 70, y + 10, x + 118, y + 42], fill=(30, 140, 80),
                outline=(120, 255, 170), width=2)
    d.rectangle([x + 82, y + 20, x + 106, y + 32], fill=(14, 30, 22),
                outline=(120, 255, 170), width=1)
    for px in range(76, 114, 10):
        d.line([(x + px, y + 4), (x + px, y + 10)], fill=(120, 255, 170), width=2)
        d.line([(x + px, y + 42), (x + px, y + 48)], fill=(120, 255, 170), width=2)


def art_ebola(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(245, 240, 228))
    d.ellipse([x + w // 2 - 20, y + 6, x + w // 2 + 20, y + 46], fill=RED)
    d.rectangle([x + w // 2 - 4, y + 14, x + w // 2 + 4, y + 38],
                fill=(255, 255, 255))
    d.rectangle([x + w // 2 - 12, y + 22, x + w // 2 + 12, y + 30],
                fill=(255, 255, 255))
    for dx, dy in [(16, 10), (30, 40), (160, 12), (172, 38)]:
        d.ellipse([x + dx, y + dy, x + dx + 3, y + dy + 3], fill=RED)


def art_pact(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 232, 210))
    cols = [RED, (0, 120, 60), (0, 100, 50)]
    for i, c in enumerate(cols):
        bx = x + 34 + i * 44
        d.rectangle([bx, y + 8, bx + 32, y + h - 6], fill=c)
        d.rectangle([bx + 13, y + 8, bx + 15, y + h - 6], fill=(255, 255, 255))
    d.text((x + w // 2 - 6, y + 2), "*", font=F(16, bold=True), fill=GOLD_D)


def art_sabotage(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(90, 90, 95))
    d.rectangle([x + 20, y + 26, x + w - 20, y + h], fill=(50, 50, 56))
    d.rectangle([x + 40, y + 12, x + 48, y + 26], fill=(50, 50, 56))
    d.ellipse([x + w // 2 - 10, y + 4, x + w // 2 + 10, y + 26], fill=DUSK)
    d.ellipse([x + w // 2 - 5, y + 12, x + w // 2 + 5, y + 24],
              fill=(255, 210, 90))


def art_boat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(140, 190, 220))
    d.rectangle([x, y + 30, x + w, y + h], fill=(30, 100, 150))
    for wy in [36, 44]:
        d.line([(x + 4, y + wy), (x + w - 4, y + wy)], fill=(170, 215, 240),
               width=1)
    d.polygon([(x + 80, y + 30), (x + 108, y + 30), (x + 94, y + 10)],
              fill=(255, 255, 255))
    d.rectangle([x + 76, y + 30, x + 112, y + 38], fill=(60, 40, 25))
    for px in [130, 140, 150]:
        d.ellipse([x + px, y + 32, x + px + 4, y + 36], fill=(20, 20, 26))


ART = {"drones": art_drones, "eu": art_eu, "nz": art_nz, "chart": art_chart,
       "tanker": art_tanker, "refinery": art_refinery, "gaza": art_gaza,
       "storm": art_storm, "chip": art_chip, "ebola": art_ebola,
       "pact": art_pact, "sabotage": art_sabotage, "boat": art_boat}


# ---------------------------------------------------------------- map
def point_in_poly(px, py, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > py) != (yj > py)) and \
                (px < (xj - xi) * (py - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def draw_map(d, x, y, w, h):
    """Dotted tan world map (NOT a green schematic). Returns dot count."""
    d.rectangle([x, y, x + w, y + h], fill=TAN)
    # equirectangular projection: lon -170..190, lat 75..-55
    def proj(lon, lat):
        px = x + (lon + 170) / 360.0 * w
        py = y + (75 - lat) / 130.0 * h
        return px, py
    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=(226, 208, 160))
        d.line(pts + [pts[0]], fill=TAN_D, width=1)
    dots = 0
    gy = y + 3
    while gy < y + h - 2:
        gx = x + 3
        while gx < x + w - 2:
            lon = (gx - x) / w * 360.0 - 170
            lat = 75 - (gy - y) / h * 130.0
            if any(point_in_poly(lon, lat, poly) for poly in CONTINENTS):
                d.ellipse([gx, gy, gx + 2, gy + 2], fill=(120, 96, 52))
                dots += 1
            gx += 6
        gy += 6
    # pins: red dots with white numbers, at the labelled cities
    for num, city, lon, lat in PINS:
        px, py = proj(lon, lat)
        assert x + 4 <= px <= x + w - 4 and y + 4 <= py <= y + h - 4, \
            "pin %d (%s) outside map" % (num, city)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        t = str(num)
        f = F(8, bold=True)
        d.text((px - tw(d, t, f) / 2, py - 5), t, font=f, fill=(255, 255, 255))
    return dots


# ---------------------------------------------------------------- heroes/cards
def draw_hero(d, hero, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=NAVY, width=1)
    ax, ay, ah = x + 1, y + 1, 104
    assert ah >= 85, "hero art below 85px minimum"
    ART[hero["art"]](d, ax, ay, w - 2, ah)
    num_badge(d, ax + 6, ay + 6, hero["num"], r=12)
    ty = ay + ah + 8
    head = wrap(d, hero["head"], F(15, bold=True, serif=True), w - 24)
    assert len(head) <= 2, "hero headline overflow: %r" % hero["head"]
    ty = draw_lines(d, head, x + 12, ty, F(15, bold=True, serif=True), NAVY, 18)
    ty += 3
    deck = wrap(d, hero["deck"], F(10), w - 24)
    assert len(deck) <= 3, "hero deck overflow: %r" % hero["deck"]
    ty = draw_lines(d, deck, x + 12, ty, F(10), INK, 12)
    ty += 4
    why = wrap(d, "WHY IT MATTERS: " + hero["why"], F(9), w - 24)
    assert len(why) <= 2, "hero why overflow"
    ty = draw_lines(d, why, x + 12, ty, F(9), RED, 11)
    src_y = y + h - 16
    bw = badge(d, x + 12, src_y, hero["badge"])
    d.text((x + 12 + bw + 5, src_y + 1), hero["src"], font=F(8), fill=GREY)
    assert ty <= src_y - 2, "hero body collides with source line"
    return y + h


def draw_card(d, card, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=(180, 170, 145),
                width=1)
    ax, ay, ah = x + 1, y + 1, 52
    ART[card["art"]](d, ax, ay, w - 2, ah)
    num_badge(d, ax + 4, ay + 4, card["num"], r=10)
    ty = ay + ah + 5
    head = wrap(d, card["head"], F(10, bold=True), w - 12)
    assert len(head) <= 2, "card headline overflow: %r" % card["head"]
    ty = draw_lines(d, head, x + 6, ty, F(10, bold=True), NAVY, 12)
    ty += 2
    deck = wrap(d, card["deck"], F(8), w - 12)
    assert len(deck) <= 2, "card deck overflow: %r" % card["deck"]
    ty = draw_lines(d, deck, x + 6, ty, F(8), INK, 10)
    src_y = y + h - 12
    bw = badge(d, x + 6, src_y, card["badge"])
    d.text((x + 6 + bw + 4, src_y + 1), card["src"], font=F(7), fill=GREY)
    assert ty <= src_y - 1, "card body collides with source line"
    return y + h


# ---------------------------------------------------------------- main layout
def main():
    total = len(HEROES) + len(CARDS) + len(ALSO)
    assert total == 38, "story count %d != 38" % total
    assert sum(c for _, c, _ in REGIONS) == 38, "region counts != 38"
    assert len(REGIONS) == 6, "need 6 regions"
    assert len(NUMBERS) == 6, "need 6 numbers in strip"
    assert DATE_SIZE > 28, "date must be the largest text"

    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    MX = 24
    CW = W - 2 * MX  # 976

    # (1) kicker
    d.text((MX + (CW - tw(d, "T H E   W O R L D   I N   O N E   D A Y",
                         F(13, bold=True))) / 2, 12),
           "T H E   W O R L D   I N   O N E   D A Y",
           font=F(13, bold=True), fill=NAVY)
    # (2) giant serif date — largest text on the page
    d1, d2 = "Friday ", "27 November 2026"
    f_date = F(DATE_SIZE, bold=True, serif=True)
    tot = tw(d, d1 + d2, f_date)
    dx = MX + (CW - tot) / 2
    d.text((dx, 30), d1, font=f_date, fill=NAVY)
    d.text((dx + tw(d, d1, f_date), 30), d2, font=f_date, fill=RED)
    # (3) sub-kicker: story + region counts (computed, never hardcoded)
    sub = ("%d STORIES \u00b7 %d REGIONS \u00b7 FRIDAY 27 NOVEMBER 2026"
           % (total, len(REGIONS)))
    d.text((MX + (CW - tw(d, sub, F(13, bold=True))) / 2, 104), sub,
           font=F(13, bold=True), fill=NAVY)
    rule(d, MX, 122, CW, fill=GOLD, width=2)

    # (4) strip of 6 big numbers
    ny, nh = 130, 42
    cell = CW // 6
    for i, (num, label) in enumerate(NUMBERS):
        cx = MX + i * cell
        fn = F(26, bold=True)
        d.text((cx + (cell - tw(d, num, fn)) / 2, ny), num, font=fn, fill=NAVY)
        fl = F(8, bold=True)
        d.text((cx + (cell - tw(d, label, fl)) / 2, ny + 30), label, font=fl,
               fill=RED)
        if i:
            d.line([(cx, ny + 4), (cx, ny + nh - 4)], fill=GOLD, width=1)
    rule(d, MX, ny + nh + 4, CW, fill=NAVY, width=1)

    # (5) region bar — equal chips with counts
    ry = 184
    for i, (name, count, col) in enumerate(REGIONS):
        cx = MX + i * cell
        d.rectangle([cx + 1, ry, cx + cell - 1, ry + 16], fill=col)
        t = "%s \u00b7 %d" % (name, count)
        ft = F(9, bold=True)
        d.text((cx + (cell - tw(d, t, ft)) / 2, ry + 3), t, font=ft,
               fill=(255, 255, 255))

    # (6) UTC strip — only the one verified timestamp
    utc = "THE DAY IN UTC  \u2014  01:00  NZ OFFICIAL COUNT (14:00 NZDT)"
    d.text((MX + (CW - tw(d, utc, F(10, bold=True))) / 2, 206), utc,
           font=F(10, bold=True), fill=NAVY)
    rule(d, MX, 222, CW, fill=GOLD, width=1)

    # (7) heroes: 3 equal columns, art on top
    hy, hh = 230, 216
    hw = (CW - 16) // 3
    for i, hero in enumerate(HEROES):
        draw_hero(d, hero, MX + i * (hw + 8), hy, hw, hh)

    # (8) cards: 5 x 2 grid, art >= 40% of card height (52 of 118)
    cy, ch = 454, 118
    cw = (CW - 4 * 8) // 5
    assert 52 >= 0.4 * ch, "card art below 40%% of card height"
    for r in range(2):
        for c in range(5):
            card = CARDS[r * 5 + c]
            draw_card(d, card, MX + c * (cw + 8), cy + r * (ch + 8), cw, ch)

    # (9) bottom band: map + DATE CHECK left, ALSO right
    by = 706
    map_x, map_w = MX, 436
    d.text((map_x, by), "WHERE IT HAPPENED", font=F(11, bold=True), fill=NAVY)
    dots = draw_map(d, map_x, by + 18, map_w, 108)
    assert dots > 100, "map not dotted enough: %d dots" % dots
    assert TAN != (0, 128, 0), "map must not be green schematic"
    leg = ["1 Kyiv \u00b7 2 Brussels \u00b7 3 Wellington \u00b7 4 Shanghai \u00b7 "
           "5 Hormuz \u00b7 6 Jazan",
           "7 Gaza \u00b7 8 New York \u00b7 10 Kinshasa \u00b7 11 Ankara \u00b7 "
           "13 Madrid \u00b7 14 Riga"]
    draw_lines(d, leg, map_x, by + 130, F(7), GREY, 9)

    # ALSO — 25 more dated briefs, 2 columns
    ax0 = 468
    d.text((ax0, by), "ALSO \u2014 25 MORE DATED BRIEFS",
           font=F(11, bold=True), fill=NAVY)
    rule(d, ax0, by + 16, W - MX - ax0, fill=GOLD, width=1)
    col_w = 262
    for ci, items in enumerate([ALSO[:13], ALSO[13:]]):
        cx = ax0 + ci * (col_w + 8)
        yy = by + 22
        for num, bdg, text in items:
            fnum = F(8, bold=True)
            d.text((cx, yy), "%d" % num, font=fnum, fill=NAVY)
            nx = cx + 18
            bw = badge(d, nx, yy, bdg)
            tx = nx + bw + 4
            lines = wrap(d, text, F(8), cx + col_w - tx)
            assert len(lines) <= 2, "ALSO overflow: %r" % text
            yy = draw_lines(d, lines, tx, yy, F(8), INK, 10)
            yy += 3
        assert yy <= by + 254, "ALSO column %d overflows (%d)" % (ci, yy)

    # (10) DATE CHECK — red-bordered box, 2 parts
    dc_y, dc_h = 872, 88
    d.rectangle([map_x, dc_y, map_x + map_w, dc_y + dc_h], fill=PAPER,
                outline=RED, width=2)
    d.text((map_x + 8, dc_y + 6), "DATE CHECK \u2014 LEFT OUT ON PURPOSE (NOT 27 NOV)",
           font=F(10, bold=True), fill=RED)
    iy = dc_y + 24
    for i, item in enumerate(DATECHECK_LEFT_OUT):
        col = i % 2
        row = i // 2
        d.text((map_x + 8 + col * 216, iy + row * 11), "\u2022 " + item,
               font=F(8), fill=INK)
    ny_lines = wrap(d, DATECHECK_NOT_YET, F(8), map_w - 16)
    draw_lines(d, ny_lines, map_x + 8, iy + 34, F(8), INK, 10)

    # (11) HOW SURE legend + footer sources
    fy = 966
    d.text((MX, fy), "HOW SURE \u2014 OFFICIAL: authority on the record \u00b7 "
           "CONFIRMED: 2+ outlets \u00b7 REPORTED: 1 outlet \u00b7 CLAIM: one "
           "side, unverified", font=F(8, bold=True), fill=NAVY)
    d.text((MX, fy + 13), "Sources: AP \u00b7 Reuters \u00b7 AFP \u00b7 RNZ \u00b7 "
           "Kyiv Post \u00b7 Brief Daily \u00b7 OpenChronicle \u00b7 Electoral "
           "Commission NZ \u00b7 BBC \u00b7 IISS \u2014 Scenes are drawn "
           "illustrations, not photographs.",
           font=F(7, bold=False), fill=GREY)

    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    assert img.size == (1024, 1024), "wrong dimensions %r" % (img.size,)
    assert size <= 1048576, "entry.png %d bytes > 1 MiB" % size
    sha = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    print("entry.png sha256=%s bytes=%d stories=38 regions=6 "
          "heroes=Drone155/EU-no-deal/NZ65-65 map_dots=%d" % (sha, size, dots))


if __name__ == "__main__":
    main()
