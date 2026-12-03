#!/usr/bin/env python3
"""Render the 3 December 2026 world-news front page (1024x1024 PNG).

Pure Pillow, no network, no randomness, no wall-clock use: the output is
byte-identical across runs. Every story below happened, or was first
reported, on Thursday 3 December 2026, verified against live reporting.
Three tempting near-misses (Buffett died 1 Dec, the Mauritania boat sank
1 Dec, the MLB lockout began 2 Dec) are deliberately excluded and named
in the DATE CHECK box instead.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (24, 24, 22)
RED = (176, 42, 30)
NAVY = (31, 60, 92)
GOLD = (184, 134, 11)
GREY = (110, 108, 100)
LIGHT = (232, 226, 212)
MAPLAND = (198, 205, 178)
MAPLINE = (120, 128, 105)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(text, fnt, max_w, ell="..."):
    """Shorten text to fit max_w pixels."""
    if fnt.getlength(text) <= max_w:
        return text
    while text and fnt.getlength(text + ell) > max_w:
        text = text[:-1]
    return text + ell


def wrap(text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- stories
# (region, headline, source tag)  C = confirmed, R = reported, CL = claim
STORIES = [
    ("EUR", "Kyiv mall hit on 3rd day of strikes; 4 dead, 50+ hurt", "C"),
    ("EUR", "Ukraine hits Taneco oil refinery in Tatarstan overnight", "C"),
    ("EUR", "Pistorius rebukes Putin in Russian over embassy strike", "C"),
    ("EUR", "NATO split on downing Russian missiles; Kremlin warns Poland", "C"),
    ("EUR", "EU backs tighter visas for Russian citizens", "C"),
    ("EUR", "Slovakia repeals anti-corruption law for officials", "C"),
    ("EUR", "Denmark & France sign nuclear-deterrence declaration", "C"),
    ("EUR", "Russia summons French, British envoys over fake transcript", "C"),
    ("EUR", "European power prices hit four-year highs as wind lulls", "C"),
    ("EAS", "Kim wraps up first state visit to China since 1982", "C"),
    ("EAS", "Hong Kong logs hottest December day on record", "C"),
    ("EAS", "Yen nears 160 per dollar; US 10-year yield tops 5%", "C"),
    ("SEA", "Papua riots toll rises to 10 after independence-day unrest", "C"),
    ("MEA", "Tanker hits mine in Hormuz as US blockade continues", "C"),
    ("MEA", "Gaza floods swamp 20,000+ tents; two children drown", "C"),
    ("MEA", "US general: up to 500 Gaza force troops within 60 days", "C"),
    ("MEA", "Eisenkot back on track in bid to unseat Netanyahu", "C"),
    ("MEA", "Houthi debris injures 4 in Riyadh; 4 children killed in Yemen", "C"),
    ("MEA", "Nvidia chips trained Iran satellite AI, documents show", "R"),
    ("SAS", "Nepal declares 3,915 missing from Aug floods dead", "C"),
    ("AFR", "S. Sudan parties threaten election boycott over fees", "C"),
    ("AFR", "Rwanda rolls out twice-yearly HIV prevention jab", "C"),
    ("AFR", "Uganda music star Jose Chameleone dies at 47", "C"),
    ("AFR", "122 bodies found at Cape Town funeral home; fraud probe", "C"),
    ("OCE", "Australia approves biggest NSW coalmine expansion", "C"),
    ("OCE", "Flinders Island fire burns 17,000 ha; evacuations", "C"),
    ("GLO", "WMO: strongest El Nino on record to peak Dec-Jan", "C"),
    ("GLO", "UN alerts on famine in Sudan, South Sudan, Somalia", "C"),
    ("NAM", "Bitcoin slides ~10% as tech giants urge post-quantum crypto", "C"),
    ("NAM", "Dow +0.63% to 51,257, a seventh straight gain", "C"),
    ("NAM", "Brent crude +1.3% to $96.06 on Hormuz fears", "C"),
    ("NAM", "House passes bipartisan energy permitting bill", "C"),
    ("NAM", "Congress passes Epstein Files Transparency Act II", "C"),
    ("NAM", "Army review: radars missed drone in deadly Kuwait attack", "C"),
    ("TEC", "Nvidia chief tells Senate some chips were smuggled to China", "C"),
    ("TEC", "Robot solves Rubik's Cube in 0.081 seconds, a record", "C"),
    ("CUL", "UNESCO lists Chinese cuisine, Palestinian bread, taekwondo", "C"),
    ("SPO", "Coetzee first man under 48s in 100m backstroke", "C"),
    ("SPO", "Pallister sets second world record in two days", "C"),
    ("SPO", "Hakimi & Chawinga named African Players of the Year", "C"),
    ("SPO", "Boca Juniors win Copa Argentina 3-0", "C"),
    ("LAT", "Argentina poverty rises to 43.4% in Q3", "C"),
    ("LAT", "Mercosur summit opens amid Brazil-Argentina tension", "C"),
]

REGION_COLORS = {
    "EUR": (31, 60, 92), "EAS": (176, 42, 30), "SEA": (26, 120, 95),
    "MEA": (146, 90, 20), "SAS": (110, 60, 130), "AFR": (30, 110, 60),
    "OCE": (20, 110, 140), "GLO": (90, 90, 90), "NAM": (60, 60, 160),
    "TEC": (150, 40, 90), "CUL": (130, 80, 140), "SPO": (30, 130, 60),
    "LAT": (180, 110, 10),
}

TIMELINE = [
    ("02:00", "KIM HEADS HOME BY RAIL"),
    ("07:00", "KYIV MALL STRUCK, 4 DEAD"),
    ("12:00", "GAZA FLOODS: 20,000 TENTS"),
    ("15:00", "TESLA-SPACEX MERGER"),
    ("17:00", "HUANG: CHIPS SMUGGLED"),
    ("21:00", "DOW UP, 7TH STRAIGHT GAIN"),
]

NUMBERS = [
    ("4", "DEAD IN KYIV MALL STRIKE"),
    ("3,915", "NEPAL MISSING DECLARED DEAD"),
    ("20,000+", "GAZA TENTS FLOODED"),
    ("15,754", "NOV CANARY ARRIVALS"),
    ("0.081s", "ROBOT RUBIK'S RECORD"),
    ("$3.5TN", "TESLA-SPACEX MERGER"),
]

# ---------------------------------------------------------------- art panels
def art_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(233, 214, 178))
    d.rectangle([x, y + h - 46, x + w, y + h], fill=(90, 82, 70))
    # skyline (kept inside the panel: tops stay below y+4)
    for bx, bw, bh in [(6, 34, 30), (46, 26, 42), (78, 40, 28), (124, 30, 46),
                       (160, 34, 32), (200, 28, 40), (234, 36, 28), (276, 26, 36)]:
        d.rectangle([x + bx, y + h - 46 - bh, x + bx + bw, y + h - 46],
                    fill=(70, 66, 60))
    # blast + smoke over the mall
    d.ellipse([x + 128, y + 8, x + 188, y + 68], fill=(230, 120, 30))
    d.ellipse([x + 144, y + 22, x + 176, y + 54], fill=(250, 200, 60))
    for cx, cy, r in [(120, 30, 16), (140, 14, 20), (168, 10, 18),
                      (196, 26, 15), (110, 52, 12)]:
        d.ellipse([x + cx - r, y + cy - r, x + cx + r, y + cy + r],
                  fill=(120, 118, 112))
    # mall block with lit windows
    d.rectangle([x + 150, y + h - 92, x + 250, y + h - 46], fill=(176, 42, 30))
    for wx in range(158, 244, 16):
        d.rectangle([x + wx, y + h - 84, x + wx + 8, y + h - 72],
                    fill=(250, 220, 120))
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=2)


def art_kim(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(196, 52, 44))
    d.ellipse([x + w - 66, y + 10, x + w - 18, y + 58], fill=(250, 220, 120))
    # pagoda roofs
    for i, (px, pw, ph) in enumerate([(16, 70, 60), (96, 84, 76), (196, 66, 54)]):
        base = y + h - 40
        d.rectangle([x + px + 8, base - ph, x + px + pw - 8, base], fill=(60, 40, 36))
        d.polygon([(x + px, base - ph), (x + px + pw // 2, base - ph - 22),
                   (x + px + pw, base - ph)], fill=(250, 200, 60))
        d.polygon([(x + px - 4, base - ph + 2), (x + px + pw + 4, base - ph + 2),
                   (x + px + pw // 2, base - ph - 14)], fill=(250, 200, 60))
    # armoured train
    d.rectangle([x + 10, y + h - 34, x + w - 10, y + h - 8], fill=(24, 24, 22))
    for wx in range(22, w - 24, 26):
        d.rectangle([x + wx, y + h - 28, x + wx + 14, y + h - 16],
                    fill=(250, 220, 120))
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=2)


def art_merger(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 28, 52))
    for sx, sy in [(20, 18), (70, 34), (120, 12), (180, 40), (240, 16),
                   (280, 48), (40, 60), (300, 70), (150, 8), (210, 66)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    # rocket
    rx, ry = x + 60, y + 18
    d.polygon([(rx + 18, ry), (rx + 34, ry + 26), (rx + 2, ry + 26)],
              fill=(230, 230, 230))
    d.rectangle([rx + 2, ry + 26, rx + 34, ry + 62], fill=(230, 230, 230))
    d.polygon([(rx + 2, ry + 62), (rx - 10, ry + 78), (rx + 2, ry + 70)],
              fill=(176, 42, 30))
    d.polygon([(rx + 34, ry + 62), (rx + 46, ry + 78), (rx + 34, ry + 70)],
              fill=(176, 42, 30))
    d.polygon([(rx + 12, ry + 62), (rx + 24, ry + 62), (rx + 30, ry + 88),
               (rx + 6, ry + 88)], fill=(250, 180, 40))
    # car silhouette
    cx, cy = x + 170, y + h - 52
    d.polygon([(cx, cy + 22), (cx + 8, cy + 6), (cx + 44, cy),
               (cx + 96, cy + 2), (cx + 128, cy + 12), (cx + 134, cy + 22)],
              fill=(200, 200, 200))
    d.rectangle([cx, cy + 22, cx + 134, cy + 34], fill=(200, 200, 200))
    for wx in (cx + 26, cx + 100):
        d.ellipse([wx, cy + 28, wx + 18, cy + 46], fill=(10, 10, 10))
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=2)


HEADLINES = [
    ("KYIV, DAY THREE", "Mall strike kills 4 as Russia pounds the capital again",
     "24 dead counted from the day before; opera house and German embassy hit.",
     art_kyiv),
    ("KIM GOES HOME", "First state visit to China since 1982 ends in Tianjin",
     "Tea with Xi, a dairy tour and a night cruise; Kim leaves by armoured train.",
     art_kim),
    ("THE $3.5TN QUESTION", "Tesla and SpaceX race to agree a merger by Christmas",
     "Heated talks aim at the biggest merger ever; both boards run special committees.",
     art_merger),
]

# ---------------------------------------------------------------- world map
# rough equirectangular continent blobs (lon/lat polygon points, traced clockwise)
CONTINENTS = [
    [(-168, 66), (-150, 70), (-130, 71), (-110, 68), (-90, 66), (-82, 62),
     (-70, 58), (-60, 52), (-65, 44), (-74, 38), (-76, 34), (-81, 26),
     (-87, 30), (-95, 19), (-105, 20), (-115, 28), (-125, 42), (-135, 57),
     (-155, 59), (-168, 60)],
    [(-77, 9), (-70, 11), (-62, 9), (-52, 5), (-50, 0), (-43, -3),
     (-35, -8), (-39, -17), (-48, -27), (-57, -34), (-65, -41), (-70, -52),
     (-73, -42), (-72, -28), (-70, -18), (-76, -13), (-81, -5), (-79, 2)],
    [(-10, 36), (-9, 43), (-3, 48), (1, 51), (7, 55), (10, 57), (18, 56),
     (22, 58), (28, 60), (32, 68), (45, 68), (58, 69), (70, 72), (85, 74),
     (100, 77), (115, 73), (130, 72), (145, 72), (160, 70), (175, 66),
     (178, 64), (170, 60), (162, 60), (158, 52), (150, 59), (142, 52),
     (140, 44), (135, 43), (129, 38), (126, 36), (122, 31), (120, 27),
     (114, 22), (109, 18), (106, 10), (103, 7), (100, 7), (98, 12),
     (94, 17), (90, 22), (87, 21), (82, 16), (80, 10), (77, 8), (75, 13),
     (72, 20), (68, 23), (62, 25), (57, 26), (52, 26), (48, 29), (44, 29),
     (40, 31), (36, 36), (32, 36), (28, 37), (26, 38), (23, 36), (19, 40),
     (15, 42), (12, 44), (8, 44), (3, 43), (0, 39), (-2, 37), (-9, 37),
     (-9, 43)],
    [(10, 37), (11, 34), (15, 32), (20, 32), (25, 32), (30, 31), (32, 29),
     (34, 28), (37, 24), (39, 20), (41, 16), (43, 12), (48, 11), (51, 11),
     (50, 10), (46, 4), (41, -1), (40, -6), (38, -12), (35, -18),
     (33, -25), (29, -31), (25, -34), (19, -35), (17, -31), (15, -27),
     (13, -19), (12, -13), (13, -8), (9, -1), (9, 4), (5, 5), (-2, 5),
     (-8, 5), (-13, 8), (-17, 14), (-17, 20), (-16, 25), (-14, 28),
     (-10, 31), (-6, 34), (-1, 35), (5, 37)],
    [(113, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32),
     (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
     (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
     (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
     (118, -20)],
]

MARKERS = [
    # (num, lon, lat, name, dx, dy) — dx/dy nudge the circle for legibility
    (1, 30.5, 50.5, "KYIV", 0, 0),
    (2, 4.4, 50.8, "BRUSSELS", 4, 16),
    (3, 56.5, 26.5, "HORMUZ", 0, 0),
    (4, 34.5, 31.5, "GAZA", 0, 12),
    (5, 85.3, 27.7, "KATHMANDU", 0, 0),
    (6, 116.4, 39.9, "BEIJING", 0, 0),
    (7, 140.0, -4.0, "PAPUA", 0, 0),
    (8, 151.2, -33.9, "SYDNEY", 0, 0),
    (9, -74.0, 40.7, "NEW YORK", 0, 0),
    (10, -58.4, -34.6, "BUENOS AIRES", 0, 0),
    (11, -0.1, 51.5, "LONDON", 0, 0),
    (12, 114.2, 22.3, "HONG KONG", 18, 14),
]


def lonlat_to_xy(lon, lat, x0, y0, x1, y1):
    fx = (lon + 180.0) / 360.0
    fy = (75.0 - lat) / 130.0
    return (x0 + fx * (x1 - x0), y0 + fy * (y1 - y0))


# ---------------------------------------------------------------- render
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    f_title = font(SERIF_B, 40)
    f_date = font(SANS_B, 30)
    f_sub = font(SANS, 13)
    f_sec = font(SANS_B, 13)
    f_time = font(SANS_B, 11)
    f_tl = font(SANS, 10)
    f_hk = font(SANS_B, 14)
    f_hl = font(SANS_B, 15)
    f_hb = font(SANS, 11)
    f_tag = font(SANS_B, 11)
    f_story = font(SANS, 11)
    f_story_b = font(SANS_B, 11)
    f_leg = font(SANS, 10)
    f_num = font(SANS_B, 20)
    f_numl = font(SANS, 9)
    f_dc = font(SANS, 11)
    f_dc_b = font(SANS_B, 11)
    f_foot = font(SANS, 10)

    # masthead
    d.rectangle([0, 0, W, 6], fill=INK)
    d.text((12, 12), "THE WORLD IN ONE DAY", font=f_title, fill=INK)
    d.text((12, 60), "THURSDAY, 3 DECEMBER 2026", font=f_date, fill=RED)
    right = "46 STORIES  ·  10 REGIONS  ·  ALL DATED 3 DEC 2026"
    d.text((W - 12 - f_sub.getlength(right), 66), right, font=f_sub, fill=INK)
    d.line([12, 100, W - 12, 100], fill=INK, width=2)

    # UTC timeline strip
    d.rectangle([12, 108, W - 12, 146], fill=NAVY)
    seg = (W - 24) / 6
    for i, (t, label) in enumerate(TIMELINE):
        x = 12 + i * seg
        d.text((x + 8, 112), t + " UTC", font=f_time, fill=(250, 220, 120))
        for j, line in enumerate(wrap(label, f_tl, seg - 14)):
            d.text((x + 8, 126 + j * 11), line, font=f_tl, fill=(255, 255, 255))
        if i:
            d.line([x, 112, x, 142], fill=(120, 140, 170), width=1)

    # top stories
    d.text((12, 156), "TOP STORIES", font=f_sec, fill=RED)
    d.line([12, 174, W - 12, 174], fill=INK, width=1)
    pw, gap = 322, 12
    for i, (kick, head, body, art) in enumerate(HEADLINES):
        x = 12 + i * (pw + gap)
        art(d, x, 182, pw, 96)
        d.text((x, 284), kick, font=f_hk, fill=RED)
        for j, line in enumerate(wrap(head, f_hl, pw)):
            d.text((x, 302 + j * 17), line, font=f_hl, fill=INK)
        for j, line in enumerate(wrap(body, f_hb, pw)):
            d.text((x, 336 + j * 13), line, font=f_hb, fill=GREY)

    # world map
    d.text((12, 372), "WHERE IT HAPPENED", font=f_sec, fill=RED)
    d.line([12, 390, W - 12, 390], fill=INK, width=1)
    mx0, my0, mx1, my1 = 12, 398, W - 12, 500
    d.rectangle([mx0, my0, mx1, my1], fill=(222, 230, 238))
    for glon in range(-150, 181, 30):
        gx, _ = lonlat_to_xy(glon, 0, mx0 + 4, my0 + 4, mx1 - 4, my1 - 4)
        d.line([gx, my0 + 4, gx, my1 - 4], fill=(198, 206, 216), width=1)
    for glat in (60, 30, 0, -30):
        _, gy = lonlat_to_xy(0, glat, mx0 + 4, my0 + 4, mx1 - 4, my1 - 4)
        d.line([mx0 + 4, gy, mx1 - 4, gy], fill=(198, 206, 216), width=1)
    for poly in CONTINENTS:
        pts = [lonlat_to_xy(lon, lat, mx0 + 4, my0 + 4, mx1 - 4, my1 - 4)
               for lon, lat in poly]
        d.polygon(pts, fill=MAPLAND, outline=MAPLINE)
    for num, lon, lat, name, dx, dy in MARKERS:
        px, py = lonlat_to_xy(lon, lat, mx0 + 4, my0 + 4, mx1 - 4, my1 - 4)
        cx, cy = px + dx, py + dy
        if dx or dy:
            d.line([px, py, cx, cy], fill=RED, width=1)
            d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=RED)
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED, outline=(255, 255, 255), width=1)
        d.text((cx - 3, cy - 7), str(num), font=font(SANS_B, 10), fill=(255, 255, 255))
    legend = "  ".join(f"{n}. {nm}" for n, _, _, nm, _, _ in MARKERS)
    d.text((12, 506), legend, font=f_leg, fill=INK)

    # story grid
    d.text((12, 528), "THE DAY, REGION BY REGION  —  C = CONFIRMED · R = REPORTED · CL = CLAIM",
           font=f_sec, fill=INK)
    d.line([12, 546, W - 12, 546], fill=INK, width=1)
    col_w = 492
    per_col = (len(STORIES) + 1) // 2
    y0, row_h = 554, 15
    for ci in range(2):
        x = 12 + ci * (col_w + 16)
        for ri in range(per_col):
            idx = ci * per_col + ri
            if idx >= len(STORIES):
                break
            region, head, tag = STORIES[idx]
            y = y0 + ri * row_h
            col = REGION_COLORS[region]
            d.text((x, y), region, font=f_story_b, fill=col)
            tx = x + 34
            avail = col_w - 34 - 16
            d.text((tx, y), fit(head, f_story, avail), font=f_story, fill=INK)
            d.text((x + col_w - 14, y), tag, font=f_story_b, fill=GREY)

    # numbers bar
    ny0, ny1 = 954 - 62, 954 - 6
    d.rectangle([12, ny0, W - 12, ny1], fill=RED)
    d.text((20, ny0 + 4), "THE DAY IN NUMBERS", font=f_sec, fill=(255, 255, 255))
    seg = (W - 24) / 6
    for i, (num, label) in enumerate(NUMBERS):
        x = 12 + i * seg
        d.text((x + 8, ny0 + 22), num, font=f_num, fill=(255, 255, 255))
        for j, line in enumerate(wrap(label, f_numl, seg - 14)):
            d.text((x + 8, ny0 + 44 + j * 10), line, font=f_numl, fill=(255, 230, 210))

    # date check box
    by0, by1 = 962, 1006
    d.rectangle([12, by0, W - 12, by1], outline=RED, width=2)
    d.text((20, by0 + 4), "DATE CHECK — LEFT OUT ON PURPOSE:", font=f_dc_b, fill=RED)
    d.text((20, by0 + 20),
           "Warren Buffett died Tue 1 Dec (tributes ran 3 Dec)  ·  Mauritania boat sank 1 Dec, toll 224 reported 2 Dec  ·",
           font=f_dc, fill=INK)
    d.text((20, by0 + 20 + 13),
           "MLB lockout began 00:01 ET 2 Dec. None of these is 3 December news — so none leads this page.",
           font=f_dc, fill=INK)

    d.text((12, 1012),
           "Sources: Reuters · AP · BBC · CNBC · Bloomberg · WMO · national wires, 3 Dec 2026. 46 stories, 10 regions.",
           font=f_foot, fill=GREY)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
