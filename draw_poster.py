#!/usr/bin/env python3
"""Draw the news-image-20261127 front page (1024x1024 PNG) with PIL.

Newspaper front page "THE WORLD IN ONE DAY — FRIDAY, 27 NOVEMBER 2026".
All stories are events of 27 November 2026 as reported that day.
Flat PIL illustrations only; no text is drawn inside any illustration.
Grid-card decks are wrapped and clamped to at most two lines.
Design follows the family's best entry (20261122 "Polar Obelisk", #857):
one clear lead, a 7-story grid, a footer ticker — legible at 300 px.
"""
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (246, 241, 227)
INK = (20, 20, 20)
MUTED = (90, 84, 70)
RED = (178, 38, 30)
NAVY = (31, 58, 95)
TEAL = (46, 125, 107)
SKY = (174, 205, 224)
SEA = (58, 110, 150)
SAND = (226, 205, 160)
CARD = (255, 252, 244)
RULE = (180, 172, 150)
GOLD = (255, 204, 0)


def font(name, size):
    paths = {
        "serif_b": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
        "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "sans_b": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    }
    try:
        return ImageFont.truetype(paths[name], size)
    except Exception:
        return ImageFont.load_default(size)


def text_w(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0]


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for word in words:
            trial = (cur + " " + word).strip()
            if text_w(draw, trial, fnt) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def fit_lines(draw, text, max_w, sizes, max_lines=2):
    """Pick the largest size whose wrap fits in max_lines; clamp with ellipsis."""
    for size in sizes:
        fnt = font("sans", size)
        lines = wrap(draw, text, fnt, max_w)
        if len(lines) <= max_lines:
            return fnt, lines
    fnt = font("sans", sizes[-1])
    lines = wrap(draw, text, fnt, max_w)[:max_lines]
    while lines and text_w(draw, lines[-1] + " …", fnt) > max_w:
        lines[-1] = lines[-1][:-1].rstrip()
    if lines:
        lines[-1] = lines[-1].rstrip() + " …"
    return fnt, lines


def draw_text(draw, xy, text, fnt, fill=INK, anchor="la"):
    draw.text(xy, text, font=fnt, fill=fill, anchor=anchor)


# ---------------------------------------------------------------- illustrations
def star(d, cx, cy, r, fill):
    """Five-point star centred at (cx, cy) with outer radius r."""
    import math
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


def eu_stars(draw, cx, cy, r):
    """Cracked EU flag: navy disc, ring of 12 gold stars, jagged crack."""
    import math
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY,
                 outline=NAVY, width=4)
    for k in range(12):
        ang = -math.pi / 2 + k * (2 * math.pi / 12)
        sx = cx + r * 0.72 * math.cos(ang)
        sy = cy + r * 0.72 * math.sin(ang)
        star(draw, sx, sy, r * 0.085, GOLD)
    # crack: jagged dark line across the disc
    crack = [(cx - r * 0.55, cy - r * 0.95), (cx - r * 0.25, cy - r * 0.45),
             (cx - r * 0.50, cy - r * 0.05), (cx - r * 0.10, cy + r * 0.30),
             (cx - r * 0.35, cy + r * 0.65), (cx + r * 0.05, cy + r * 0.95)]
    draw.line(crack, fill=(15, 15, 15), width=7, joint="curve")
    # small shards falling off the crack
    for sx, sy, s in [(cx + r * 0.55, cy - r * 0.55, 9),
                      (cx - r * 0.85, cy + r * 0.35, 7),
                      (cx + r * 0.15, cy - r * 1.05, 6)]:
        draw.polygon([(sx, sy - s), (sx + s, sy), (sx, sy + s), (sx - s, sy)],
                     fill=(15, 15, 15))


def gulf_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(250, 190, 120))
    d.rectangle([x, y + h * 0.60, x + w, y + h], fill=(40, 70, 110))
    d.polygon([(x + w * 0.15, y + h * 0.60), (x + w * 0.85, y + h * 0.60),
               (x + w * 0.78, y + h * 0.82), (x + w * 0.22, y + h * 0.82)],
              fill=(40, 40, 44))
    d.rectangle([x + w * 0.60, y + h * 0.35, x + w * 0.68, y + h * 0.60],
                fill=(40, 40, 44))
    # flame
    d.polygon([(x + w * 0.38, y + h * 0.55), (x + w * 0.46, y + h * 0.15),
               (x + w * 0.54, y + h * 0.55)], fill=(230, 90, 20))
    d.polygon([(x + w * 0.42, y + h * 0.55), (x + w * 0.47, y + h * 0.30),
               (x + w * 0.52, y + h * 0.55)], fill=(250, 200, 60))
    d.ellipse([x + w * 0.10, y + h * 0.10, x + w * 0.22, y + h * 0.28],
              fill=(255, 240, 200))


def storm_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(90, 100, 120))
    # dark storm clouds
    d.ellipse([x + w * 0.05, y + h * 0.05, x + w * 0.45, y + h * 0.45],
              fill=(50, 55, 70))
    d.ellipse([x + w * 0.35, y - h * 0.05, x + w * 0.80, y + h * 0.38],
              fill=(40, 45, 60))
    d.ellipse([x + w * 0.60, y + h * 0.10, x + w * 0.98, y + h * 0.45],
              fill=(55, 60, 75))
    # lightning bolt
    bolt = [(x + w * 0.48, y + h * 0.35), (x + w * 0.38, y + h * 0.62),
            (x + w * 0.46, y + h * 0.62), (x + w * 0.36, y + h * 0.92),
            (x + w * 0.52, y + h * 0.58), (x + w * 0.44, y + h * 0.58),
            (x + w * 0.56, y + h * 0.35)]
    d.polygon(bolt, fill=(255, 220, 60))
    # rain lines
    for rx in (0.12, 0.22, 0.68, 0.78, 0.88):
        d.line([(x + w * rx, y + h * 0.55), (x + w * (rx - 0.04),
                y + h * 0.85)], fill=(180, 200, 220), width=3)


def ballot_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 214, 180))
    # ballot box
    d.rectangle([x + w * 0.30, y + h * 0.45, x + w * 0.72, y + h * 0.95],
                fill=(120, 40, 40))
    d.polygon([(x + w * 0.30, y + h * 0.45), (x + w * 0.38, y + h * 0.30),
               (x + w * 0.80, y + h * 0.30), (x + w * 0.72, y + h * 0.45)],
              fill=(150, 50, 50))
    d.rectangle([x + w * 0.46, y + h * 0.32, x + w * 0.56, y + h * 0.38],
                fill=(30, 30, 30))
    # ballot paper going in, with a tick
    d.polygon([(x + w * 0.42, y + h * 0.05), (x + w * 0.60, y + h * 0.05),
               (x + w * 0.58, y + h * 0.35), (x + w * 0.44, y + h * 0.35)],
              fill=(255, 255, 255))
    d.line([(x + w * 0.45, y + h * 0.20), (x + w * 0.49, y + h * 0.26),
            (x + w * 0.57, y + h * 0.12)], fill=RED, width=4)
    # small flag poles
    d.line([(x + w * 0.10, y + h * 0.55), (x + w * 0.10, y + h * 0.95)],
           fill=INK, width=3)
    d.rectangle([x + w * 0.10, y + h * 0.55, x + w * 0.22, y + h * 0.68],
                fill=(200, 40, 40))
    d.rectangle([x + w * 0.10, y + h * 0.68, x + w * 0.22, y + h * 0.80],
                fill=(255, 220, 60))


def cyber_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 45, 70))
    # circuit traces
    for cx0, cy0, cx1, cy1 in [(0.08, 0.25, 0.35, 0.25), (0.35, 0.25, 0.35, 0.55),
                               (0.65, 0.75, 0.65, 0.45), (0.65, 0.45, 0.92, 0.45),
                               (0.10, 0.80, 0.30, 0.80), (0.85, 0.15, 0.85, 0.35)]:
        d.line([(x + w * cx0, y + h * cy0), (x + w * cx1, y + h * cy1)],
               fill=(80, 180, 120), width=3)
    for px, py in [(0.08, 0.25), (0.35, 0.55), (0.65, 0.75), (0.92, 0.45),
                   (0.10, 0.80), (0.85, 0.15)]:
        d.ellipse([x + w * px - 4, y + h * py - 4, x + w * px + 4,
                   y + h * py + 4], fill=(80, 180, 120))
    # padlock
    d.rectangle([x + w * 0.38, y + h * 0.45, x + w * 0.62, y + h * 0.85],
                fill=(220, 180, 40))
    d.arc([x + w * 0.42, y + h * 0.22, x + w * 0.58, y + h * 0.55],
          180, 360, fill=(220, 180, 40), width=6)
    d.ellipse([x + w * 0.48, y + h * 0.58, x + w * 0.52, y + h * 0.64],
              fill=(30, 45, 70))
    d.rectangle([x + w * 0.49, y + h * 0.63, x + w * 0.51, y + h * 0.72],
                fill=(30, 45, 70))


def chart_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 228, 200))
    # rising bars
    bars = [(0.12, 0.35), (0.26, 0.48), (0.40, 0.42), (0.54, 0.62),
            (0.68, 0.78)]
    for bx, bh in bars:
        d.rectangle([x + w * bx, y + h * (0.90 - bh), x + w * (bx + 0.09),
                     y + h * 0.90], fill=TEAL)
    # rising arrow
    d.line([(x + w * 0.10, y + h * 0.55), (x + w * 0.85, y + h * 0.12)],
           fill=RED, width=5)
    d.polygon([(x + w * 0.85, y + h * 0.12), (x + w * 0.72, y + h * 0.10),
               (x + w * 0.78, y + h * 0.24)], fill=RED)
    d.line([(x, y + h * 0.90), (x + w, y + h * 0.90)], fill=INK, width=2)


def medical_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 235, 225))
    # big medical cross
    d.rectangle([x + w * 0.42, y + h * 0.15, x + w * 0.58, y + h * 0.85],
                fill=RED)
    d.rectangle([x + w * 0.25, y + h * 0.35, x + w * 0.75, y + h * 0.62],
                fill=RED)
    # small virus dots
    for px, py, pr in [(0.12, 0.20, 5), (0.85, 0.18, 6), (0.88, 0.80, 5),
                       (0.10, 0.82, 6)]:
        d.ellipse([x + w * px - pr, y + h * py - pr, x + w * px + pr,
                   y + h * py + pr], fill=(90, 90, 90))


def skater_scene(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 220, 235))
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(235, 245, 250))
    # stylised skater: head, torso, extended leg, arm
    cx, cy = x + w * 0.48, y + h * 0.38
    d.ellipse([cx - 9, cy - 26, cx + 9, cy - 8], fill=INK)          # head
    d.line([(cx, cy - 8), (cx + 4, cy + 18)], fill=INK, width=5)   # torso
    d.line([(cx + 4, cy + 18), (cx - 16, cy + 38)], fill=INK, width=5)  # leg
    d.line([(cx + 4, cy + 18), (cx + 20, cy + 30)], fill=INK, width=5)  # leg
    d.line([(cx, cy - 2), (cx - 22, cy - 14)], fill=INK, width=4)  # arm
    d.line([(cx, cy - 2), (cx + 20, cy - 10)], fill=INK, width=4)  # arm
    # skate blades
    d.line([(cx - 24, cy + 40), (cx - 8, cy + 40)], fill=(150, 150, 150),
           width=3)
    d.line([(cx + 14, cy + 32), (cx + 28, cy + 32)], fill=(150, 150, 150),
           width=3)
    # motion lines
    for my in (0.45, 0.55, 0.65):
        d.line([(x + w * 0.08, y + h * my), (x + w * 0.28, y + h * my)],
               fill=(255, 255, 255), width=3)
    # gold medal dot
    d.ellipse([x + w * 0.82, y + h * 0.12, x + w * 0.82 + 16,
               y + h * 0.12 + 16], fill=GOLD, outline=INK, width=2)


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # outer frame
    d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=3)
    d.rectangle([16, 16, W - 17, H - 17], outline=RULE, width=1)

    # masthead
    f_mast = font("serif_b", 62)
    draw_text(d, (W // 2, 30), "THE WORLD IN ONE DAY", f_mast, anchor="ma")
    d.line([(40, 104), (W - 40, 104)], fill=RED, width=4)
    f_date = font("sans_b", 27)
    draw_text(d, (W // 2, 114), "FRIDAY, 27 NOVEMBER 2026", f_date,
              fill=RED, anchor="ma")
    d.line([(40, 150), (W - 40, 150)], fill=INK, width=2)

    # ---- hero: EU / Ukraine cash
    hy = 162
    f_kick = font("sans_b", 19)
    draw_text(d, (32, hy), "EUROPE  •  BRUSSELS", f_kick, fill=RED)
    f_lead = font("serif_b", 52)
    draw_text(d, (32, hy + 28), "EU FAILS ON", f_lead)
    draw_text(d, (32, hy + 88), "UKRAINE CASH", f_lead)
    d.line([(32, hy + 158), (620, hy + 158)], fill=RULE, width=1)
    f_deck = font("sans", 24)
    deck = ("Leaders end their summit with no deal on a €45bn loan for "
            "Kyiv — and no agreement on the bloc's next long-term budget.")
    y = hy + 172
    for line in wrap(d, deck, f_deck, 588):
        draw_text(d, (32, y), line, f_deck)
        y += 31
    f_fact = font("sans", 20)
    facts = ("€45bn loan unresolved · 2028–2034 budget stalled · Kyiv warns "
             "of new strikes on its energy grid")
    y += 8
    for line in wrap(d, facts, f_fact, 588):
        draw_text(d, (32, y), line, f_fact, fill=MUTED)
        y += 26
    eu_stars(d, 828, 318, 128)
    d.line([(40, 486), (W - 40, 486)], fill=INK, width=2)

    # ---- grid: 7 stories, 4 + 3
    cards = [
        ("GULF", "US DISABLES SECOND SHIP IN IRAN BLOCKADE",
         "US stops a second ship at Iranian ports.",
         gulf_scene),
        ("USA", "THANKSGIVING STORM CUTS POWER",
         "East Coast blackouts; Macy's parade postponed.",
         storm_scene),
        ("SPAIN", "SPAIN VOTES SUNDAY, RIGHT AHEAD",
         "Snap vote Sunday; conservatives lead polls.",
         ballot_scene),
        ("CYBER", "US AIR FORCE CLOUD BREACHED",
         "Hackers breach the Air Force's Cloud One platform.",
         cyber_scene),
        ("ECONOMY", "STOCKS RALLY AS AI FEARS EASE",
         "S&P 500 up 1.6%; Shanghai jumps 3.74% as AI profit worries fade.",
         chart_scene),
        ("AFRICA", "CONGO EBOLA CASES PASS 12,000",
         "Outbreak grows as fighting disrupts aid; Uganda tests a Moderna vaccine.",
         medical_scene),
        ("SPORT", "MALININ SMASHES SHORT-PROGRAM RECORD",
         "Malinin scores 114.81 at the NHK Trophy, beating Chen's 113.97 world record.",
         skater_scene),
    ]
    gx, gy = 20, 500
    gap = 12
    cw4 = (984 - 3 * gap) // 4          # 237
    cw3 = (984 - 2 * gap) // 3          # 320
    ch = 206
    row2_y = gy + ch + 12
    for i, (kick, head, deck_text, scene) in enumerate(cards):
        if i < 4:
            cx = gx + i * (cw4 + gap)
            cw = cw4
            cy = gy
        else:
            j = i - 4
            cx = gx + j * (cw3 + gap)
            cw = cw3
            cy = row2_y
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD, outline=INK,
                    width=2)
        # illustration band on top (no text inside)
        scene(d, cx + 2, cy + 2, cw - 4, 58)
        d.line([(cx, cy + 60), (cx + cw, cy + 60)], fill=RULE, width=1)
        tx = cx + 10
        tw = cw - 20
        draw_text(d, (tx, cy + 68), kick, font("sans_b", 16), fill=RED)
        # headline: auto-fit size so the full headline fits in 2 lines
        f_head, hlines = None, []
        for hsize in (22, 20, 18, 16):
            f_head = font("serif_b", hsize)
            hlines = wrap(d, head, f_head, tw)
            if len(hlines) <= 2:
                break
        hlines = hlines[:2]
        hy2 = cy + 90
        for line in hlines:
            draw_text(d, (tx, hy2), line, f_head)
            hy2 += 27
        # deck: clamped to 2 lines, auto-fit size
        f_deck2, dlines = fit_lines(d, deck_text, tw, [16, 15, 14, 13])
        dy = cy + ch - 8 - len(dlines) * 20
        for line in dlines:
            draw_text(d, (tx, dy), line, f_deck2, fill=(50, 48, 44))
            dy += 20

    # ---- footer (one line, auto-fit)
    footer = ("NZ COALITION LOSES MAJORITY  ·  UN NAMES 16 HUNGER HOTSPOTS  ·  "
              "BRENT $90.84  ·  KENYA CULT LEADER CONVICTED  ·  EGYPT TANKER FIRE "
              "KILLS 31  ·  TAIWAN VOTES IN LOCAL POLLS")
    size = 13
    f_foot = font("sans", size)
    while size > 9:
        f_foot = font("sans", size)
        if text_w(d, footer, f_foot) <= 984:
            break
        size -= 1
    draw_text(d, (W // 2, 946), footer, f_foot, fill=MUTED, anchor="ma")
    d.line([(40, 976), (W - 40, 976)], fill=RULE, width=1)
    f_tag = font("sans", 15)
    draw_text(d, (W // 2, 984), "THE WORLD IN ONE DAY — ALL THE NEWS OF "
              "FRIDAY, 27 NOVEMBER 2026", f_tag, fill=MUTED, anchor="ma")

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
