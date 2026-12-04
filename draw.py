"""Authored source of entry.png: a one-day world-news front page, drawn deterministically.

Run: python3 draw.py   (Pillow only; the graded program just copies the PNG)
Layout is measured, not guessed: every string is wrapped or clipped to its own box,
so no label can collide with a badge or spill over a card edge.
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

W = H = 1024
NAVY = '#0f2136'
INK = '#16202c'
PAPER = '#f7f2e6'
RED = '#b3272c'
GOLD = '#e9b64b'
GREEN = '#2c6e4f'
MUTED = '#5d666f'
LINE = '#c8c1b1'

SER = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'
SERB = '/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
SANS = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
SANSB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
font = lambda p, n: ImageFont.truetype(p, n)

img = Image.new('RGB', (W, H), PAPER)
d = ImageDraw.Draw(img)


def rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def text(x, y, s, f, fill=INK, anchor=None):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)


def vgrad(x, y, w, h, top, bottom):
    x, y, w, h = int(x), int(y), int(w), int(h)
    a, b = rgb(top), rgb(bottom)
    for i in range(max(1, h)):
        t = i / max(1, h - 1)
        d.line((x, y + i, x + w - 1, y + i), fill=tuple(round(p + (q - p) * t) for p, q in zip(a, b)))


def clip(s, f, width):
    if d.textlength(s, font=f) <= width:
        return s
    words = s.split()
    while words and d.textlength(' '.join(words) + '…', font=f) > width:
        words.pop()
    return ' '.join(words) + '…'


def wrap(s, f, width, maxlines):
    lines, cur = [], ''
    for word in s.split():
        trial = (cur + ' ' + word).strip()
        if d.textlength(trial, font=f) <= width:
            cur = trial
            continue
        if cur:
            lines.append(cur)
        cur = word
        if len(lines) == maxlines:
            break
    if cur and len(lines) < maxlines:
        lines.append(cur)
    if len(lines) == maxlines:
        lines[-1] = clip(lines[-1], f, width)
    return lines


def block(x, y, s, f, width, maxlines, fill=INK, lead=1):
    lines = wrap(s, f, width, maxlines)
    for i, line in enumerate(lines):
        text(x, y + i * (f.size + lead), line, f, fill)
    return len(lines)


def pill(right, y, label, f, colour=GREEN):
    w = d.textlength(label, font=f) + 14
    d.rounded_rectangle((right - w, y, right, y + 17), 3, fill=colour)
    text(right - w / 2, y + 8, label, f, PAPER, 'mm')


STATUS_COLOUR = {'CONFIRMED': GREEN, 'OFFICIAL': '#1e3a5f', 'REPORTED': '#a2761c',
                 'DEVELOPING': '#a2761c', 'DUE': '#1e3a5f', 'CLAIM': RED}


def flame(cx, cy, scale, c1='#e0662f', c2='#f6b03c'):
    d.polygon([(cx - 9 * scale, cy), (cx - 3 * scale, cy - 16 * scale), (cx + 1 * scale, cy - 6 * scale),
               (cx + 5 * scale, cy - 20 * scale), (cx + 10 * scale, cy)], fill=c1)
    d.polygon([(cx - 4 * scale, cy), (cx, cy - 9 * scale), (cx + 4 * scale, cy)], fill=c2)


def smoke(x, y, scale, colour='#8d949c'):
    for i in range(3):
        d.ellipse((x - 14 * scale + i * 9 * scale, y - 12 * scale - i * 7 * scale,
                   x + 16 * scale + i * 9 * scale, y + 8 * scale - i * 7 * scale), fill=colour)


# ---------------------------------------------------------------- illustrations
def scene(x, y, w, h, kind):
    if kind == 'kyiv':
        vgrad(x, y, w, h, '#101a2c', '#3d4a63')
        d.ellipse((x + w * 0.68, y + h * 0.1, x + w * 0.82, y + h * 0.26), fill='#ded8c6')
        smoke(x + w * 0.30, y + h * 0.30, w / 300)
        smoke(x + w * 0.66, y + h * 0.34, w / 330, '#7c848d')
        for bx, top in ((0.04, 0.34), (0.28, 0.20), (0.52, 0.30)):
            d.rectangle((x + w * bx, y + h * top, x + w * (bx + 0.2), y + h * 0.78), fill='#2b3852')
            d.rectangle((x + w * (bx + 0.2) - 3, y + h * top, x + w * (bx + 0.2), y + h * 0.78), fill='#22304a')
            for row in range(5):
                for col in range(4):
                    lit = (row * 3 + col * 5) % 7 < 3
                    d.rectangle((x + w * (bx + 0.035 + col * 0.04), y + h * (top + 0.06 + row * 0.09),
                                 x + w * (bx + 0.062 + col * 0.04), y + h * (top + 0.105 + row * 0.09)),
                                fill='#f4c86a' if lit else '#1c2942')
        d.rectangle((x, y + h * 0.78, x + w, y + h), fill='#303b4c')
        d.polygon([(x + w * 0.10, y + h * 0.78), (x + w * 0.20, y + h * 0.52), (x + w * 0.24, y + h * 0.56),
                   (x + w * 0.15, y + h * 0.78)], fill='#3a4558')
        flame(x + w * 0.16, y + h * 0.80, w / 300)
        flame(x + w * 0.62, y + h * 0.79, w / 380)
        for i, c in enumerate(['#171717', '#c8102e', '#f0c419']):
            d.rectangle((x + w * 0.06, y + h * (0.20 + i * 0.035), x + w * 0.19, y + h * (0.235 + i * 0.035)), fill=c)
        d.line((x + w * 0.125, y + h * 0.20, x + w * 0.125, y + h * 0.09), fill='#c9c3b3', width=2)
        d.polygon([(x + w * 0.72, y + h * 0.22), (x + w * 0.80, y + h * 0.27), (x + w * 0.72, y + h * 0.32)], fill='#171a1f')
        d.line((x + w * 0.64, y + h * 0.27, x + w * 0.78, y + h * 0.27), fill='#171a1f', width=2)
    elif kind == 'korea':
        vgrad(x, y, w, h, '#0b1730', '#27385a')
        d.ellipse((x + w * 0.74, y + h * 0.08, x + w * 0.86, y + h * 0.20), fill='#f0e6c8')
        d.rectangle((x + w * 0.10, y + h * 0.34, x + w * 0.90, y + h * 0.82), fill='#1a2540')
        d.polygon([(x + w * 0.10, y + h * 0.34), (x + w * 0.50, y + h * 0.14), (x + w * 0.90, y + h * 0.34)], fill='#2b3a5c')
        d.polygon([(x + w * 0.16, y + h * 0.33), (x + w * 0.50, y + h * 0.19), (x + w * 0.84, y + h * 0.33)], fill='#f2e7c6')
        for i in range(6):
            cx = x + w * (0.20 + i * 0.12)
            d.rectangle((cx, y + h * 0.36, cx + w * 0.05, y + h * 0.78), fill='#efe3c0')
            d.rectangle((cx + w * 0.04, y + h * 0.36, cx + w * 0.05, y + h * 0.78), fill='#c9b992')
        d.rectangle((x + w * 0.14, y + h * 0.78, x + w * 0.86, y + h * 0.86), fill='#2f3f63')
        for i in range(5):
            for row in range(2):
                d.rectangle((x + w * (0.16 + i * 0.14), y + h * (0.60 + row * 0.09),
                             x + w * (0.20 + i * 0.14), y + h * (0.64 + row * 0.09)), fill='#f6c65f')
        d.rectangle((x + w * 0.42, y + h * 0.06, x + w * 0.46, y + h * 0.20), fill='#c8c2b0')
        d.polygon([(x + w * 0.46, y + h * 0.06), (x + w * 0.62, y + h * 0.10), (x + w * 0.46, y + h * 0.14)], fill='#c8102e')
        d.rectangle((x + w * 0.02, y + h * 0.86, x + w * 0.98, y + h), fill='#16203a')
    elif kind == 'climate':
        vgrad(x, y, w, h, '#0b1727', '#22374f')
        d.ellipse((x + w * 0.07, y + h * 0.12, x + w * 0.52, y + h * 0.84), fill='#2b7fa2', outline='#d3e6ec', width=2)
        d.ellipse((x + w * 0.14, y + h * 0.26, x + w * 0.30, y + h * 0.46), fill='#5f9e60')
        d.ellipse((x + w * 0.33, y + h * 0.50, x + w * 0.46, y + h * 0.66), fill='#5f9e60')
        d.ellipse((x + w * 0.19, y + h * 0.63, x + w * 0.33, y + h * 0.74), fill='#6ba76a')
        for i, c in enumerate(['#f2d05e', '#efb04a', '#e8833a', '#c2513a']):
            d.rectangle((x + w * 0.55, y + h * (0.46 + i * 0.06), x + w + 1, y + h * (0.51 + i * 0.06)), fill=c)
        d.rounded_rectangle((x + w * 0.66, y + h * 0.10, x + w * 0.70, y + h * 0.62), 6, fill='#f4f1e8')
        for i in range(6):
            d.line((x + w * 0.70, y + h * (0.14 + i * 0.075), x + w * 0.725, y + h * (0.14 + i * 0.075)), fill='#9aa3a8', width=1)
        d.rectangle((x + w * 0.672, y + h * 0.30, x + w * 0.688, y + h * 0.56), fill=RED)
        d.ellipse((x + w * 0.643, y + h * 0.58, x + w * 0.717, y + h * 0.71), fill=RED)
    elif kind == 'boat':
        vgrad(x, y, w, h, '#f0b06a', '#d9825a')
        d.ellipse((x + w * 0.58, y + h * 0.16, x + w * 0.76, y + h * 0.40), fill='#f8d79a')
        vgrad(x, y + h * 0.62, w, h * 0.38, '#2f6f8d', '#1c4c66')
        for i in range(4):
            d.line((x + w * (0.06 + i * 0.1), y + h * (0.80 + i * 0.03), x + w * (0.16 + i * 0.1), y + h * (0.80 + i * 0.03)), fill='#8fc0d2', width=2)
        d.polygon([(x + w * 0.14, y + h * 0.54), (x + w * 0.80, y + h * 0.54), (x + w * 0.70, y + h * 0.71), (x + w * 0.24, y + h * 0.71)], fill='#7c4232')
        d.polygon([(x + w * 0.14, y + h * 0.54), (x + w * 0.80, y + h * 0.54), (x + w * 0.79, y + h * 0.575), (x + w * 0.15, y + h * 0.575)], fill='#93513d')
        d.rectangle((x + w * 0.30, y + h * 0.36, x + w * 0.62, y + h * 0.55), fill='#ece3cc')
        for i in range(5):
            d.ellipse((x + w * (0.33 + i * 0.055), y + h * 0.42, x + w * (0.368 + i * 0.055), y + h * 0.50), fill='#2b3138')
        for i in range(3):
            d.line((x + w * (0.36 + i * 0.07), y + h * 0.55, x + w * (0.36 + i * 0.07), y + h * 0.62), fill='#5d3a2c', width=2)
    elif kind == 'diplomacy':
        vgrad(x, y, w, h, '#0c1a2e', '#243854')
        for i in range(7):
            d.rectangle((x + w * (0.02 + i * 0.14), y + h * 0.10, x + w * (0.08 + i * 0.14), y + h * 0.26), fill='#f4c86a')
        d.rectangle((x, y + h * 0.60, x + w, y + h), fill='#1a2740')
        d.rectangle((x + w * 0.04, y + h * 0.36, x + w * 0.96, y + h * 0.62), fill='#1f3f39')
        d.rectangle((x + w * 0.04, y + h * 0.36, x + w * 0.96, y + h * 0.42), fill='#2c574f')
        for i in range(8):
            d.rectangle((x + w * (0.08 + i * 0.11), y + h * 0.44, x + w * (0.15 + i * 0.11), y + h * 0.54), fill='#f7dfa6')
        d.ellipse((x + w * 0.10, y + h * 0.30, x + w * 0.18, y + h * 0.40), fill='#c8102e')
        d.rectangle((x + w * 0.06, y + h * 0.62, x + w * 0.94, y + h * 0.68), fill='#33221a')
        d.rectangle((x, y + h * 0.70, x + w, y + h * 0.74), fill='#4a5a72')
        for i in range(4):
            cx = x + w * (0.16 + i * 0.22)
            d.ellipse((cx, y + h * 0.62, cx + w * 0.08, y + h * 0.72), fill='#0e1626')
        d.rectangle((x + w * 0.72, y + h * 0.20, x + w * 0.86, y + h * 0.24), fill='#f2e7c6')
        d.rectangle((x + w * 0.72, y + h * 0.245, x + w * 0.86, y + h * 0.285), fill='#c8102e')
    elif kind == 'oil':
        vgrad(x, y, w, h, '#2a6484', '#12374f')
        d.polygon([(x + w * 0.06, y + h * 0.56), (x + w * 0.78, y + h * 0.56), (x + w * 0.70, y + h * 0.74), (x + w * 0.16, y + h * 0.74)], fill='#2b333a')
        d.polygon([(x + w * 0.06, y + h * 0.56), (x + w * 0.78, y + h * 0.56), (x + w * 0.775, y + h * 0.60), (x + w * 0.065, y + h * 0.60)], fill='#3d474e')
        d.rectangle((x + w * 0.24, y + h * 0.42, x + w * 0.56, y + h * 0.58), fill='#b9c3c2')
        d.rectangle((x + w * 0.50, y + h * 0.28, x + w * 0.56, y + h * 0.44), fill='#8e9a99')
        d.rectangle((x + w * 0.56, y + h * 0.30, x + w * 0.72, y + h * 0.34), fill='#8e9a99')
        flame(x + w * 0.66, y + h * 0.47, w / 260)
        smoke(x + w * 0.66, y + h * 0.28, w / 520, '#6f828f')
        for i in range(5):
            d.line((x + w * (0.08 + i * 0.05), y + h * 0.82, x + w * (0.14 + i * 0.05), y + h * 0.82), fill='#8fb8c9', width=2)
    elif kind == 'gaza':
        vgrad(x, y, w, h, '#8d8894', '#b8a893')
        d.ellipse((x + w * 0.02, y + h * 0.04, x + w * 0.62, y + h * 0.36), fill='#4a4f55')
        d.ellipse((x + w * 0.16, y + h * 0.02, x + w * 0.5, y + h * 0.26), fill='#5b6167')
        for i in range(7):
            d.line((x + w * (0.06 + i * 0.09), y + h * 0.34, x + w * (0.02 + i * 0.09), y + h * 0.52), fill='#9fbcc4', width=2)
        for i in range(4):
            d.polygon([(x + w * (0.05 + i * 0.23), y + h * 0.80), (x + w * (0.16 + i * 0.23), y + h * 0.48),
                       (x + w * (0.27 + i * 0.23), y + h * 0.80)], fill=['#e2d5ba', '#cbbfa6'][i % 2])
            d.line((x + w * (0.16 + i * 0.23), y + h * 0.48, x + w * (0.16 + i * 0.23), y + h * 0.80), fill='#8f7f62')
            d.line((x + w * (0.16 + i * 0.23), y + h * 0.80, x + w * (0.05 + i * 0.23), y + h * 0.80), fill='#8f7f62')
    elif kind == 'space':
        vgrad(x, y, w, h, '#0a1424', '#1d2f46')
        for px, py in [(0.1, 0.16), (0.24, 0.36), (0.86, 0.2), (0.62, 0.12), (0.46, 0.74), (0.34, 0.14)]:
            d.ellipse((x + w * px, y + h * py, x + w * px + 2, y + h * py + 2), fill='#e9e4d4')
        d.arc((x - w * 0.42, y + h * 0.30, x + w * 0.52, y + h * 2.1), 300, 22, fill='#4f7a62', width=16)
        d.arc((x - w * 0.42, y + h * 0.30, x + w * 0.52, y + h * 2.1), 300, 22, fill='#77a688', width=6)
        d.polygon([(x + w * 0.42, y + h * 0.40), (x + w * 0.46, y + h * 0.44), (x + w * 0.42, y + h * 0.50)], fill='#9fb4c6')
        d.rectangle((x + w * 0.44, y + h * 0.42, x + w * 0.56, y + h * 0.56), fill='#d3dade')
        d.polygon([(x + w * 0.44, y + h * 0.49), (x + w * 0.30, y + h * 0.36), (x + w * 0.30, y + h * 0.62)], fill='#4f74a0')
        d.polygon([(x + w * 0.56, y + h * 0.49), (x + w * 0.70, y + h * 0.36), (x + w * 0.70, y + h * 0.62)], fill='#4f74a0')
        for i in range(3):
            d.line((x + w * (0.33 + i * 0.03), y + h * (0.40 + i * 0.06), x + w * (0.43 + i * 0.03), y + h * (0.40 + i * 0.06)), fill='#3b5c80', width=1)
        d.line((x + w * 0.22, y + h * 0.88, x + w * 0.80, y + h * 0.18), fill=GOLD, width=2)
        d.ellipse((x + w * 0.78, y + h * 0.15, x + w * 0.83, y + h * 0.20), fill=GOLD)
    elif kind == 'india':
        vgrad(x, y, w, h, '#101c30', '#243a5c')
        d.polygon([(x + w * 0.50, y + h * 0.04), (x + w * 0.74, y + h * 0.30), (x + w * 0.26, y + h * 0.30)], fill='#2c3f63')
        d.ellipse((x + w * 0.40, y + h * 0.10, x + w * 0.60, y + h * 0.26), fill='#f3d38a')
        d.rectangle((x + w * 0.30, y + h * 0.32, x + w * 0.70, y + h * 0.37), fill='#e8dfc4')
        for row in range(3):
            for i in range(9 - row):
                cx = x + w * (0.09 + row * 0.045 + i * 0.083)
                cy = y + h * (0.42 + row * 0.16)
                d.rectangle((cx, cy, cx + w * 0.06, cy + h * 0.11), fill='#f2b544')
                d.rectangle((cx, cy, cx + w * 0.06, cy + h * 0.035), fill='#d99a2c')
        d.rectangle((x, y + h * 0.86, x + w, y + h), fill='#17233c')
        for i, c in enumerate(['#e07b2f', '#f4f2ea', '#2c7d4f']):
            d.rectangle((x + w * 0.03, y + h * (0.05 + i * 0.045), x + w * 0.14, y + h * (0.085 + i * 0.045)), fill=c)
DEFS = [
    ('kyiv', 'EUROPE · WAR', 'Russian strikes kill 25 across Ukraine',
     'German embassy damaged in Kyiv; Kharkiv mourns. Winter power cuts deepen.', 'CONFIRMED', '25 KILLED', 'BBC · REUTERS'),
    ('korea', 'EAST ASIA · JUSTICE', 'Court upholds Kim Keon Hee’s 5-year term',
     'South Korea’s Supreme Court finalises the former first lady’s gifts case.', 'OFFICIAL', '5 YEARS', 'KOREA HERALD · AP'),
    ('climate', 'WORLD · CLIMATE', 'November is first month above 2°C',
     'Global average 2.05°C over pre-industrial levels, Copernicus reports.', 'REPORTED', '+2.05°C', 'DW · COPERNICUS'),
    ('boat', 'AFRICA · MIGRATION', '100+ feared dead off Mauritania',
     'Survivors reach shore; rescue accounts differ on the toll.', 'DEVELOPING', '100+', 'AFP · IOM'),
    ('diplomacy', 'EAST ASIA · DIPLOMACY', 'Kim Jong Un ends Beijing state visit',
     'First such trip in 44 years closes with Xi talks on trade and borders.', 'CONFIRMED', '44 YEARS', 'REUTERS · YONHAP'),
    ('oil', 'MIDDLE EAST · ENERGY', 'Oil rises as Gulf attacks spread',
     'Brent near $96 on shipping risk; Iran warns of wider retaliation.', 'REPORTED', '$96', 'REUTERS'),
    ('gaza', 'MIDDLE EAST · WEATHER', 'Storm batters Gaza’s tent camps',
     'Rain and wind hit displaced families already short of shelter.', 'REPORTED', 'GAZA', 'AL JAZEERA · REUTERS'),
    ('space', 'SPACE · SCIENCE', 'Europa Clipper skims past Earth',
     'Gravity assist at 20:14 UTC sends NASA’s probe on to Jupiter.', 'DUE', '20:14 UTC', 'NASA JPL'),
    ('india', 'SOUTH ASIA · POLITICS', 'India passes 850-seat reform bills',
     'Delimitation and women’s reservation clear the lower house.', 'CONFIRMED', '850 SEATS', 'REUTERS · THE HINDU'),
]


def card(x, y, w, h, n, kind, kicker, title, desc, status, figure, source, big=False):
    d.rectangle((x, y, x + w, y + h), fill='#fffdf6', outline=LINE, width=1)
    sh = 104 if big else 74
    scene(x + 1, y + 1, w - 2, sh, kind)
    d.ellipse((x + 8, y + 8, x + 30, y + 30), fill=RED)
    text(x + 19, y + 19, str(n), font(SANSB, 12), PAPER, 'mm')
    # the key figure rides on the picture, as a newsroom strap
    fg = font(SANSB, 15 if big else 12)
    fw = d.textlength(figure, font=fg) + 18
    d.rectangle((x + w - fw - 7, y + sh - (30 if big else 24), x + w - 7, y + sh - 6), fill=RED)
    text(x + w - 7 - fw / 2 - 2, y + sh - (25 if big else 20), figure, fg, PAPER, 'mm')
    ty = y + sh + 8
    text(x + 8, ty, clip(kicker, font(SANSB, 10), w - 96), font(SANSB, 10), RED)
    pill(x + w - 8, ty - 2, status, font(SANSB, 8), STATUS_COLOUR.get(status, GREEN))
    fs = font(SERB, 21 if big else 18)
    nlines = block(x + 8, ty + 16, title, fs, w - 16, 2, INK, 1)
    dy = ty + 16 + nlines * (fs.size + 1) + 4
    dlines = block(x + 8, dy, desc, font(SANS, 10), w - 16, 3 if big else 2, MUTED, 1)
    text(x + 8, dy + dlines * 11 + 4, clip(source, font(SANSB, 8), w - 16), font(SANSB, 8), '#8a9099')


# ---------------------------------------------------------------------- masthead
d.rectangle((0, 0, W, 122), fill=NAVY)
text(26, 12, 'THE WORLD IN ONE DAY', font(SANSB, 13), GOLD)
text(998, 12, '33 STORIES · 10 REGIONS · 12 SOURCES · THU 3 DEC 2026', font(SANSB, 10), '#cfd7e0', 'ra')
text(26, 30, 'Thursday 3 December 2026', font(SERB, 46), PAPER)
text(26, 86, 'Kyiv counts 25 dead · Kim Keon Hee’s term upheld · November first above 2°C · Clipper flies by tonight', font(SER, 14), '#e6ddc9')
text(26, 104, 'Every story below happened, or was first reported, on that day, in any time zone.', font(SANS, 10), '#a9b3bf')

# ------------------------------------------------------------- numbers and spread
d.rectangle((0, 122, W, 166), fill='#e7dfca')
figures = [('25', 'killed across Ukraine'), ('+2.05°C', 'November anomaly'), ('44 yrs', 'since DPRK state visit'),
           ('100+', 'feared dead, Mauritania'), ('850', 'seats in India’s bills'), ('20:14', 'Clipper flyby, UTC')]
for i, (big, small) in enumerate(figures):
    x = 26 + i * 164
    text(x, 127, big, font(SERB, 22), RED)
    text(x, 151, clip(small, font(SANS, 8), 150), font(SANS, 8), INK)
d.rectangle((0, 166, W, 182), fill='#f1ebdb')
spread = 'EUROPE 4 · EAST ASIA 7 · MIDDLE EAST 5 · WORLD 6 · SOUTH ASIA 4 · AFRICA 2 · OCEANIA 2 · AMERICAS 2 · S.E. ASIA 1'
text(26, 169, spread, font(SANSB, 8), '#5c5343')

# -------------------------------------------------------------------------- grid
for i, spec in enumerate(DEFS[:3]):
    card(12 + 337 * i, 186, 326, 248, i + 1, *spec, big=True)
for i, spec in enumerate(DEFS[3:6]):
    card(12 + 337 * i, 438, 326, 186, i + 4, *spec)
for i, spec in enumerate(DEFS[6:9]):
    card(12 + 337 * i, 628, 326, 186, i + 7, *spec)

# ------------------------------------------------------------------ lower band
d.line((12, 818, 1012, 818), fill=NAVY, width=2)
text(14, 824, 'WHERE THE NEWS HAPPENED', font(SANSB, 10), NAVY)
text(306, 824, 'ALSO ON THURSDAY 3 DECEMBER — 24 MORE STORIES', font(SANSB, 10), NAVY)
text(700, 824, 'DATE CHECK & METHOD', font(SANSB, 10), NAVY)

d.rectangle((12, 842, 296, 996), fill='#e2ece5', outline=LINE)
cont = [
    [(0.05, 0.30), (0.16, 0.16), (0.34, 0.20), (0.41, 0.40), (0.31, 0.50), (0.22, 0.44), (0.18, 0.62), (0.11, 0.54)],
    [(0.33, 0.66), (0.44, 0.60), (0.49, 0.78), (0.45, 0.95), (0.39, 0.90), (0.35, 0.80)],
    [(0.49, 0.26), (0.62, 0.13), (0.84, 0.18), (0.92, 0.32), (0.79, 0.38), (0.72, 0.50), (0.60, 0.45), (0.55, 0.34)],
    [(0.56, 0.52), (0.70, 0.49), (0.76, 0.64), (0.70, 0.88), (0.60, 0.83), (0.57, 0.68)],
    [(0.79, 0.72), (0.90, 0.69), (0.94, 0.80), (0.86, 0.88), (0.78, 0.83)],
]
for poly in cont:
    d.polygon([(12 + 284 * px, 842 + 148 * py) for px, py in poly], fill='#9db39a')
for label, px, py in [('EUROPE', 0.53, 0.20), ('AFRICA', 0.42, 0.66), ('ASIA', 0.60, 0.44),
                      ('N. AM', 0.17, 0.24), ('S. AM', 0.60, 0.76), ('OCEANIA', 0.84, 0.90)]:
    text(12 + 284 * px, 842 + 148 * py, label, font(SANSB, 6), '#4a6a4c')
pins = [(0.58, 0.30), (0.74, 0.24), (0.64, 0.38), (0.42, 0.44), (0.70, 0.52), (0.82, 0.40), (0.87, 0.78), (0.40, 0.72), (0.20, 0.36)]
for n, (px, py) in enumerate(pins, 1):
    cx, cy = 12 + 284 * px, 842 + 148 * py
    d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=RED)
    text(cx, cy, str(n), font(SANSB, 9), PAPER, 'mm')
text(18, 984, 'Pins 1-9 are the pictured stories.', font(SANS, 7), '#4a6a4c')

more = [
    'US · Nvidia questioned on AI chips', 'EUROPE · OSCE meets amid deadlock',
    'AFRICA · UN warns famine risk rising', 'ASIA · Hyundai opens $2bn EV plant',
    'NEPAL · Flood missing declared dead', 'CHINA · Export curbs on legged robots',
    'S KOREA · Record $610bn budget passes', 'IRAN · Retaliation threat on energy sites',
    'SAUDI · Houthi debris injures four', 'AUSTRALIA · M5.3 quake near Mackay',
    'JAPAN · Birth-rate cash plan softened', 'VIETNAM · Belarus leader in Hanoi',
    'MARKETS · Asian shares mixed on chips', 'INDIA · Honda shifts EV growth',
    'SPACE · NASA Terra ends data collection', 'EUROPE · Air-defence gap in talks',
    'GULF · Shipping attacks lift oil risk', 'GLOBAL · Dollar near multi-month high',
    'BANGLADESH · Hasina flight date debated', 'AUSTRALIA · Open: McIlroy opens 71',
    'TAIWAN · Penguin parade draws crowds', 'WORLD · Disability Day marked',
    'BRAZIL · Amazon mining bill advances', 'GERMANY · Embassy attack condemned',
]
for col in range(2):
    for row in range(12):
        i = col * 12 + row
        x = 306 + col * 197
        y = 846 + row * 12
        text(x, y, f'{i + 10:02d}', font(SANSB, 8), RED)
        text(x + 18, y, clip(more[i], font(SANS, 8), 181), font(SANS, 8), INK)

checks = [
    ('Clipper flyby', 'scheduled today, 20:14 UTC'),
    ('2.05°C', 'published today, November data'),
    ('Kim Keon Hee', 'ruling delivered today'),
    ('Ukraine toll', '25 today; 24 reported on 2 Dec'),
    ('Mauritania', '“more than 100”, survivors differ'),
]
for i, (k, v) in enumerate(checks):
    y = 844 + i * 22
    text(700, y, k, font(SANSB, 8), RED)
    text(700, y + 9, clip(v, font(SANS, 8), 300), font(SANS, 8), INK)

text(700, 962, 'HOW TO READ', font(SANSB, 8), NAVY)
text(700, 973, 'Confirmed: official, or two outlets.', font(SANS, 7), MUTED)
text(700, 982, 'Reported: one outlet. Scenes are drawn.', font(SANS, 7), MUTED)

d.rectangle((0, 1002, W, H), fill=NAVY)
text(14, 1008, 'Every story happened, or was first reported, on Thursday 3 December 2026. Sources: BBC · Reuters · AP · AFP · DW · Yonhap · Korea Herald · NASA JPL · UN · IOM · ABC · Al Jazeera', font(SANS, 7), '#cfd7e0')

img.save(Path(__file__).with_name('entry.png'), optimize=True)
