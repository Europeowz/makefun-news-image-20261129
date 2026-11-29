#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news front page, 1024x1024 PNG.

Written from scratch in this session with Pillow + DejaVu fonts.
Flat newspaper style: masthead with the date, six story panels in a
2x3 grid, each with a pictogram band, a headline and a short summary.
"""
import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (246, 241, 229)
INK = (25, 23, 19)
RED = (179, 38, 30)
PANEL = (255, 253, 246)
PANEL_EDGE = (205, 196, 172)
MUTED = (90, 84, 72)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(drw, xy, s, fnt, fill=INK, anchor="la"):
    drw.text(xy, s, font=fnt, fill=fill, anchor=anchor)


# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 8], fill=RED)
text(d, (W // 2, 28), "THE WORLD IN ONE DAY", font(SERIF_B, 58), anchor="ma")
d.line([(36, 104), (W - 36, 104)], fill=INK, width=3)
text(d, (W // 2, 116), "SUNDAY, 29 NOVEMBER 2026", font(SANS_B, 40), fill=RED, anchor="ma")
d.line([(36, 168), (W - 36, 168)], fill=INK, width=3)
text(d, (W // 2, 176), "Six stories that defined the day — from Taipei to Madrid, Hormuz to Los Angeles",
     font(SANS, 19), fill=MUTED, anchor="ma")

# ---------------------------------------------------------------- pictograms
# Each draws inside a band (x, y, w, h) with h = 84.


def pic_taiwan(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(31, 74, 110))
    # ballot box
    d.rectangle([x + 30, y + 44, x + 130, y + 82], fill=(255, 253, 246))
    d.rectangle([x + 30, y + 44, x + 130, y + 56], fill=RED)
    d.rectangle([x + 66, y + 48, x + 94, y + 52], fill=(25, 23, 19))
    # ballot paper rising out of the box with a check
    d.polygon([(x + 74, y + 46), (x + 106, y + 46), (x + 106, y + 12), (x + 74, y + 12)], fill=(255, 253, 246))
    d.line([(x + 80, y + 32), (x + 86, y + 40), (x + 100, y + 18)], fill=(31, 140, 60), width=5)
    # atom: nucleus + two perpendicular orbits
    cx, cy = x + w - 110, y + 46
    d.ellipse([cx - 44, cy - 16, cx + 44, cy + 16], outline=(255, 200, 60), width=4)
    d.ellipse([cx - 16, cy - 38, cx + 16, cy + 38], outline=(255, 200, 60), width=4)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(255, 200, 60))
    # small stars
    for sx, sy in [(x + 170, y + 18), (x + 200, y + 66), (x + 300, y + 14)]:
        d.polygon([(sx, sy - 6), (sx + 2, sy - 2), (sx + 6, sy), (sx + 2, sy + 2),
                   (sx, sy + 6), (sx - 2, sy + 2), (sx - 6, sy), (sx - 2, sy - 2)],
                  fill=(255, 255, 255))


def pic_spain(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(170, 21, 27))
    d.rectangle([x, y + 26, x + w, y + 58], fill=(252, 191, 0))
    # ballot box in front, centre-left
    d.rectangle([x + 30, y + 44, x + 140, y + 82], fill=(255, 253, 246))
    d.rectangle([x + 30, y + 44, x + 140, y + 57], fill=(25, 23, 19))
    d.rectangle([x + 72, y + 48, x + 98, y + 53], fill=(255, 253, 246))
    d.polygon([(x + 80, y + 46), (x + 112, y + 46), (x + 112, y + 12), (x + 80, y + 12)], fill=(255, 253, 246))
    d.line([(x + 86, y + 32), (x + 92, y + 40), (x + 106, y + 18)], fill=(31, 140, 60), width=5)
    # row of ballot slips = voters queuing
    for i, bx in enumerate([x + 260, x + 300, x + 340, x + 380]):
        d.rectangle([bx, y + 62 - i * 4, bx + 26, y + 82], fill=(255, 253, 246))
        d.line([(bx + 4, y + 72 - i * 4), (bx + 22, y + 72 - i * 4)], fill=(170, 21, 27), width=3)


def pic_hormuz(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 52, 84))
    # sea
    d.rectangle([x, y + 58, x + w, y + h], fill=(24, 90, 130))
    for wy in (y + 64, y + 76):
        for wx in range(x + 8, x + w - 20, 46):
            d.arc([wx, wy, wx + 34, wy + 12], 180, 360, fill=(140, 200, 235), width=4)
    # tanker hull + deck
    d.polygon([(x + 60, y + 56), (x + 330, y + 56), (x + 310, y + 80), (x + 80, y + 80)], fill=(40, 40, 44))
    d.rectangle([x + 260, y + 34, x + 300, y + 56], fill=(200, 60, 40))
    d.rectangle([x + 96, y + 42, x + 180, y + 56], fill=(230, 230, 225))
    # explosion burst above the tanker
    ex, ey = x + 200, y + 28
    for ang in range(0, 360, 30):
        r1, r2 = 10, 25
        a = math.radians(ang)
        d.line([(ex + r1 * math.cos(a), ey + r1 * math.sin(a)),
                (ex + r2 * math.cos(a), ey + r2 * math.sin(a))], fill=(255, 170, 30), width=6)
    d.ellipse([ex - 11, ey - 11, ex + 11, ey + 11], fill=(255, 120, 20))
    d.ellipse([ex - 5, ey - 5, ex + 5, ey + 5], fill=(255, 220, 90))


def pic_afghan(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(122, 106, 82))
    # school building
    d.rectangle([x + 60, y + 34, x + 300, y + 82], fill=(240, 232, 214))
    d.polygon([(x + 50, y + 36), (x + 180, y + 10), (x + 310, y + 36)], fill=(140, 40, 32))
    d.rectangle([x + 164, y + 58, x + 196, y + 82], fill=(90, 60, 40))
    for wx in (x + 84, x + 116, x + 244, x + 276):
        d.rectangle([wx, y + 48, wx + 20, y + 66], fill=(60, 90, 120))
    # crack in the wall + smoke plume
    d.line([(x + 330, y + 16), (x + 318, y + 38), (x + 332, y + 54), (x + 320, y + 76)],
           fill=(60, 50, 40), width=5)
    d.ellipse([x + 330, y + 6, x + 372, y + 38], fill=(200, 190, 175))
    d.ellipse([x + 352, y + 22, x + 392, y + 50], fill=(180, 170, 155))


def pic_kuwait(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(44, 62, 80))
    d.rectangle([x, y + 72, x + w, y + h], fill=(30, 30, 32))
    # drone: body + 4 rotors
    cx, cy = x + 130, y + 38
    d.rectangle([cx - 34, cy - 10, cx + 34, cy + 10], fill=(210, 210, 205))
    d.ellipse([cx - 8, cy - 6, cx + 8, cy + 6], fill=RED)
    for rx, ry in [(cx - 44, cy - 18), (cx + 44, cy - 18), (cx - 44, cy + 18), (cx + 44, cy + 18)]:
        d.ellipse([rx - 12, ry - 4, rx + 12, ry + 4], fill=(160, 160, 155))
        d.line([(cx, cy), (rx, ry)], fill=(160, 160, 155), width=3)
    # falling debris lines
    for dx in (x + 250, x + 300, x + 350):
        d.line([(dx, y + 14), (dx - 8, y + 56)], fill=(255, 190, 60), width=4)
        d.ellipse([dx - 16, y + 50, dx, y + 66], fill=(255, 190, 60))
    # impact star on the ground
    gx, gy = x + 330, y + 76
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([(gx, gy), (gx + 20 * math.cos(a), gy + 8 * math.sin(a))], fill=(255, 120, 20), width=4)


def pic_quake(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(246, 200, 90))
    # skyline, one tower leaning
    d.rectangle([x + 30, y + 40, x + 90, y + 82], fill=(70, 70, 78))
    d.polygon([(x + 110, y + 82), (x + 122, y + 18), (x + 178, y + 26), (x + 170, y + 82)], fill=(52, 52, 60))
    d.rectangle([x + 200, y + 50, x + 250, y + 82], fill=(90, 90, 100))
    d.rectangle([x + 268, y + 34, x + 330, y + 82], fill=(70, 70, 78))
    for wx in range(x + 40, x + 86, 16):
        for wy in (y + 48, y + 62):
            d.rectangle([wx, wy, wx + 8, wy + 8], fill=(255, 220, 120))
    # ground crack
    d.line([(x + 60, y + 82), (x + 130, y + 76), (x + 200, y + 82), (x + 280, y + 78), (x + 360, y + 82)],
           fill=(120, 60, 20), width=5)
    # seismograph trace across the top
    pts = [(x + 350, y + 26), (x + 366, y + 26), (x + 372, y + 10), (x + 380, y + 42),
           (x + 388, y + 20), (x + 396, y + 32), (x + 404, y + 26), (x + 430, y + 26)]
    d.line(pts, fill=RED, width=4, joint="curve")


# ---------------------------------------------------------------- stories
STORIES = [
    dict(tag="TAIWAN  ·  ASIA", pic=pic_taiwan,
         head="Taiwan votes: KMT keeps 11 seats",
         body="DPP takes 10 of 22 mayor and county races. Voters also back nuclear power in a referendum, 7.4m yes to 4.6m no."),
    dict(tag="SPAIN  ·  EUROPE", pic=pic_spain,
         head="Spain votes in snap election",
         body="38.7m voters choose 350 MPs. The far right could join government for the first time since Franco."),
    dict(tag="STRAIT OF HORMUZ", pic=pic_hormuz,
         head="Two more tankers hit mines off Hormuz",
         body="Blasts and fires near Khasab as Gulf shipping tensions rise. Iran's navy says the ships struck mines."),
    dict(tag="AFGHANISTAN  ·  ASIA", pic=pic_afghan,
         head="Blast by Afghan school kills 10",
         body="110 wounded, most of them children, as a mining-explosives depot explodes beside a school in Kunar."),
    dict(tag="KUWAIT  ·  MIDDLE EAST", pic=pic_kuwait,
         head="Two Italians killed in Kuwait drone attack",
         body="Debris from intercepted drones hits a military site. A Kuwaiti and a Pakistani are wounded."),
    dict(tag="LOS ANGELES  ·  USA", pic=pic_quake,
         head="Magnitude 5.0 quake rattles Los Angeles",
         body="Temblor off Manhattan Beach shakes Southern California, followed by multiple aftershocks."),
]

GRID_X, GRID_Y = 36, 204
COL_W, ROW_H, GAP = 468, 252, 16
PIC_H = 84
for i, s in enumerate(STORIES):
    col, row = i % 2, i // 2
    px = GRID_X + col * (COL_W + GAP)
    py = GRID_Y + row * (ROW_H + 12)
    d.rectangle([px, py, px + COL_W, py + ROW_H], fill=PANEL, outline=PANEL_EDGE, width=2)
    s["pic"](px + 2, py + 2, COL_W - 4, PIC_H)
    ty = py + PIC_H + 10
    text(d, (px + 16, ty), s["tag"], font(SANS_B, 15), fill=RED)
    head_lines = wrap(s["head"], font(SANS_B, 24), COL_W - 32)
    hy = ty + 24
    for ln in head_lines[:2]:
        text(d, (px + 16, hy), ln, font(SANS_B, 24))
        hy += 29
    body_lines = wrap(s["body"], font(SANS, 17), COL_W - 32)
    by = hy + 4
    for ln in body_lines[:3]:
        text(d, (px + 16, by), ln, font(SANS, 17))
        by += 21

# ---------------------------------------------------------------- footer
fy = GRID_Y + 3 * ROW_H + 2 * 12 + 6
d.line([(36, fy), (W - 36, fy)], fill=INK, width=2)
text(d, (W // 2, fy + 8),
     "Sources: Focus Taiwan / CEC  ·  Reuters  ·  AFP  ·  The Hindu  ·  29 Nov 2026",
     font(SANS, 16), fill=MUTED, anchor="ma")

img.save(OUT, optimize=True)
print("saved", OUT)
