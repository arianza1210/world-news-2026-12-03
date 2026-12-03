"""Authored source of entry.png: a one-day world-news front page, drawn deterministically.

Run: python3 draw.py   (Pillow only; the graded program just copies the PNG)
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

W = H = 1024
NAVY = '#0f2136'
INK = '#16202c'
PAPER = '#f7f2e6'
RED = '#b3272c'
GOLD = '#e9b64b'
BLUE = '#7fb4cd'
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


def text(x, y, s, f, fill=INK, anchor=None):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)


def clip(s, f, width):
    """Shorten s with an ellipsis so it never spills past width."""
    if d.textlength(s, font=f) <= width:
        return s
    words = s.split()
    while words and d.textlength(' '.join(words) + '…', font=f) > width:
        words.pop()
    return ' '.join(words) + '…'


def wrap(s, f, width, maxlines):
    """Greedy wrap that never exceeds maxlines nor width."""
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


def block(x, y, s, f, width, maxlines, fill=INK, lead=2):
    for i, line in enumerate(wrap(s, f, width, maxlines)):
        text(x, y + i * (f.size + lead), line, f, fill)
    return len(wrap(s, f, width, maxlines))


def pill(right, y, label, f, colour=GREEN):
    w = d.textlength(label, font=f) + 14
    d.rounded_rectangle((right - w, y, right, y + 17), 3, fill=colour)
    text(right - w / 2, y + 8, label, f, PAPER, 'mm')
    return w


# ---------------------------------------------------------------- illustrations
def scene(x, y, w, h, kind):
    d.rectangle((x, y, x + w, y + h), fill='#dbe7e4')
    if kind == 'kyiv':
        # A city under a night strike: tower blocks with lit windows, fire at their base, drone above.
        d.rectangle((x, y, x + w, y + h * 0.62), fill='#16233a')
        d.ellipse((x + w * 0.66, y + h * 0.08, x + w * 0.8, y + h * 0.22), fill='#e6e0cf')
        d.rectangle((x, y + h * 0.62, x + w, y + h), fill='#39424f')
        d.rectangle((x + w * 0.05, y + h * 0.30, x + w * 0.25, y + h * 0.62), fill='#33405a')
        d.rectangle((x + w * 0.29, y + h * 0.16, x + w * 0.49, y + h * 0.62), fill='#3d4a63')
        d.rectangle((x + w * 0.53, y + h * 0.26, x + w * 0.73, y + h * 0.62), fill='#2f3c55')
        for row in range(4):
            for col in range(4):
                lit = (row * 3 + col) % 4 < 2
                for bx in (0.06, 0.30, 0.54):
                    d.rectangle((x + w * (bx + 0.03 + col * 0.04), y + h * (0.20 + row * 0.10), x + w * (bx + 0.06 + col * 0.04), y + h * (0.24 + row * 0.10)), fill='#f4c86a' if lit else '#22304a')
        d.polygon([(x + w * 0.06, y + h * 0.62), (x + w * 0.17, y + h * 0.40), (x + w * 0.2, y + h * 0.44), (x + w * 0.1, y + h * 0.62)], fill='#e0662f')
        d.ellipse((x + w * 0.05, y + h * 0.55, x + w * 0.22, y + h * 0.70), fill='#f0913c')
        d.polygon([(x + w * 0.62, y + h * 0.62), (x + w * 0.80, y + h * 0.62), (x + w * 0.74, y + h * 0.67), (x + w * 0.68, y + h * 0.67)], fill='#e0662f')
        d.rectangle((x + w * 0.78, y + h * 0.20, x + w * 0.90, y + h * 0.24), fill='#1a1a1a')
        d.rectangle((x + w * 0.78, y + h * 0.24, x + w * 0.90, y + h * 0.28), fill='#c8102e')
        d.rectangle((x + w * 0.78, y + h * 0.28, x + w * 0.90, y + h * 0.32), fill='#f0c419')
        d.polygon([(x + w * 0.12, y + h * 0.30), (x + w * 0.19, y + h * 0.34), (x + w * 0.12, y + h * 0.38)], fill='#1a1d22')
        d.line((x + w * 0.04, y + h * 0.34, x + w * 0.17, y + h * 0.34), fill='#1a1d22', width=2)
    elif kind == 'korea':
        # A courthouse with a pediment and columns, a gavel, and the ROK flag.
        d.rectangle((x, y, x + w, y + h), fill='#ccd9d6')
        d.rectangle((x + w * 0.26, y + h * 0.32, x + w * 0.62, y + h * 0.44), fill='#e6dcc4')
        d.polygon([(x + w * 0.26, y + h * 0.32), (x + w * 0.44, y + h * 0.22), (x + w * 0.62, y + h * 0.32)], fill='#d5c9ae')
        for i in range(5):
            d.rectangle((x + w * (0.29 + i * 0.065), y + h * 0.44, x + w * (0.335 + i * 0.065), y + h * 0.74), fill='#f3ecda')
        d.rectangle((x + w * 0.24, y + h * 0.74, x + w * 0.64, y + h * 0.80), fill='#dfd5bd')
        d.rectangle((x + w * 0.24, y + h * 0.80, x + w * 0.64, y + h * 0.86), fill='#cfc4a9')
        d.rectangle((x + w * 0.70, y + h * 0.18, x + w * 0.88, y + h * 0.21), fill='#1a1a1a')
        d.rectangle((x + w * 0.70, y + h * 0.21, x + w * 0.88, y + h * 0.24), fill='#c8102e')
        d.rectangle((x + w * 0.70, y + h * 0.24, x + w * 0.88, y + h * 0.27), fill='#1b3f8f')
        d.ellipse((x + w * 0.74, y + h * 0.14, x + w * 0.80, y + h * 0.25), fill='#d8483f')
        d.ellipse((x + w * 0.745, y + h * 0.18, x + w * 0.795, y + h * 0.21), fill='#2f5aa8')
        d.rectangle((x + w * 0.70, y + h * 0.56, x + w * 0.88, y + h * 0.64), fill='#8a6b47')
        d.rectangle((x + w * 0.78, y + h * 0.36, x + w * 0.80, y + h * 0.58), fill='#6b5437')
        d.ellipse((x + w * 0.75, y + h * 0.30, x + w * 0.83, y + h * 0.38), fill='#5c4a33')
    elif kind == 'climate':
        d.rectangle((x, y, x + w, y + h), fill=NAVY)
        d.ellipse((x + w * 0.08, y + h * 0.14, x + w * 0.52, y + h * 0.86), fill='#2d7fa0', outline='#cfe3ea', width=2)
        d.ellipse((x + w * 0.16, y + h * 0.28, x + w * 0.3, y + h * 0.46), fill='#5f9e60')
        d.ellipse((x + w * 0.34, y + h * 0.5, x + w * 0.46, y + h * 0.66), fill='#5f9e60')
        d.rectangle((x + w * 0.6, y + h * 0.5, x + w + 1, y + h * 0.56), fill='#c2513a')
        d.rectangle((x + w * 0.6, y + h * 0.56, x + w + 1, y + h * 0.62), fill='#e0b04a')
        d.rounded_rectangle((x + w * 0.66, y + h * 0.12, x + w * 0.7, y + h * 0.62), 6, fill='#f2efe6')
        d.rectangle((x + w * 0.672, y + h * 0.3, x + w * 0.688, y + h * 0.56), fill=RED)
        d.ellipse((x + w * 0.645, y + h * 0.58, x + w * 0.715, y + h * 0.7), fill=RED)
        text(x + w * 0.75, y + h * 0.2, '2.05', font(SANSB, 15), GOLD)
        text(x + w * 0.75, y + h * 0.36, '°C', font(SANSB, 12), PAPER)
    elif kind == 'boat':
        d.rectangle((x, y, x + w, y + h), fill='#e8974a')
        d.ellipse((x + w * 0.6, y + h * 0.18, x + w * 0.78, y + h * 0.42), fill='#f6d08a')
        d.rectangle((x, y + h * 0.62, x + w, y + h), fill='#2f6f8d')
        d.polygon([(x + w * 0.16, y + h * 0.54), (x + w * 0.78, y + h * 0.54), (x + w * 0.68, y + h * 0.7), (x + w * 0.26, y + h * 0.7)], fill='#7c4232')
        d.rectangle((x + w * 0.3, y + h * 0.38, x + w * 0.62, y + h * 0.55), fill='#e6ddc8')
        for i in range(5):
            d.ellipse((x + w * (0.33 + i * 0.055), y + h * 0.43, x + w * (0.365 + i * 0.055), y + h * 0.49), fill='#2b3138')
        for i in range(3):
            d.line((x + w * (0.1 + i * 0.12), y + h * 0.8, x + w * (0.16 + i * 0.12), y + h * 0.8), fill='#9fc6d6', width=2)
    elif kind == 'diplomacy':
        d.rectangle((x, y, x + w, y + h), fill='#c9d6cd')
        d.rectangle((x, y + h * 0.68, x + w, y + h), fill='#78907a')
        d.rectangle((x + w * 0.06, y + h * 0.56, x + w * 0.94, y + h * 0.66), fill='#c9b189')
        d.rectangle((x + w * 0.12, y + h * 0.34, x + w * 0.5, y + h * 0.56), fill='#e3dcc8')
        for i in range(6):
            d.rectangle((x + w * (0.14 + i * 0.06), y + h * 0.42, x + w * (0.17 + i * 0.06), y + h * 0.5), fill=NAVY)
        d.rectangle((x + w * 0.56, y + h * 0.42, x + w * 0.6, y + h * 0.56), fill='#8c1c1c')
        d.polygon([(x + w * 0.6, y + h * 0.42), (x + w * 0.82, y + h * 0.46), (x + w * 0.6, y + h * 0.5)], fill='#c8102e')
        d.polygon([(x + w * 0.86, y + h * 0.3), (x + w * 0.9, y + h * 0.3), (x + w * 0.88, y + h * 0.24)], fill=GOLD)
    elif kind == 'oil':
        d.rectangle((x, y, x + w, y + h), fill='#1f5573')
        d.polygon([(x + w * 0.08, y + h * 0.56), (x + w * 0.78, y + h * 0.56), (x + w * 0.7, y + h * 0.72), (x + w * 0.16, y + h * 0.72)], fill='#2b333a')
        d.rectangle((x + w * 0.24, y + h * 0.42, x + w * 0.56, y + h * 0.58), fill='#b9c3c2')
        d.rectangle((x + w * 0.5, y + h * 0.3, x + w * 0.56, y + h * 0.44), fill='#8e9a99')
        d.ellipse((x + w * 0.8, y + h * 0.2, x + w * 0.92, y + h * 0.5), fill='#d1482c')
        d.polygon([(x + w * 0.86, y + h * 0.12), (x + w * 0.9, y + h * 0.3), (x + w * 0.82, y + h * 0.3)], fill='#f0a33c')
        for i in range(4):
            d.line((x + w * (0.1 + i * 0.05), y + h * 0.78, x + w * (0.16 + i * 0.05), y + h * 0.78), fill='#8fb8c9', width=2)
    elif kind == 'gaza':
        d.rectangle((x, y, x + w, y + h), fill='#9a8570')
        d.ellipse((x + w * 0.05, y + h * 0.08, x + w * 0.6, y + h * 0.34), fill='#4a4f55')
        for i in range(4):
            d.line((x + w * (0.08 + i * 0.1), y + h * 0.34, x + w * (0.02 + i * 0.1), y + h * 0.52), fill='#8fa7ae', width=2)
        for i in range(4):
            d.polygon([(x + w * (0.06 + i * 0.23), y + h * 0.78), (x + w * (0.17 + i * 0.23), y + h * 0.5), (x + w * (0.28 + i * 0.23), y + h * 0.78)], fill=['#ded0b4', '#c8bda4'][i % 2])
            d.line((x + w * (0.17 + i * 0.23), y + h * 0.5, x + w * (0.17 + i * 0.23), y + h * 0.78), fill='#8f7f62')
    elif kind == 'space':
        d.rectangle((x, y, x + w, y + h), fill=NAVY)
        for px, py in [(0.1, 0.16), (0.24, 0.36), (0.86, 0.2), (0.62, 0.12), (0.46, 0.72)]:
            d.ellipse((x + w * px, y + h * py, x + w * px + 2, y + h * py + 2), fill='#e9e4d4')
        d.arc((x - w * 0.35, y + h * 0.35, x + w * 0.55, y + h * 2.0), 300, 20, fill='#6f8f7c', width=14)
        d.rectangle((x + w * 0.42, y + h * 0.42, x + w * 0.58, y + h * 0.58), fill='#cfd6d9')
        d.polygon([(x + w * 0.42, y + h * 0.5), (x + w * 0.28, y + h * 0.38), (x + w * 0.28, y + h * 0.62)], fill='#4f74a0')
        d.polygon([(x + w * 0.58, y + h * 0.5), (x + w * 0.72, y + h * 0.38), (x + w * 0.72, y + h * 0.62)], fill='#4f74a0')
        d.line((x + w * 0.2, y + h * 0.86, x + w * 0.8, y + h * 0.2), fill=GOLD, width=2)
    elif kind == 'india':
        d.rectangle((x, y, x + w, y + h), fill='#c4d5c6')
        d.rectangle((x + w * 0.16, y + h * 0.52, x + w * 0.84, y + h * 0.8), fill='#e7dfc9')
        d.ellipse((x + w * 0.3, y + h * 0.16, x + w * 0.7, y + h * 0.56), fill='#d8c9a8')
        d.rectangle((x + w * 0.48, y + h * 0.08, x + w * 0.52, y + h * 0.2), fill='#b9a173')
        for i in range(6):
            d.rectangle((x + w * (0.2 + i * 0.105), y + h * 0.52, x + w * (0.25 + i * 0.105), y + h * 0.8), fill='#cdbf9e')
        d.rectangle((x + w * 0.16, y + h * 0.84, x + w * 0.84, y + h * 0.88), fill='#e07b2f')
        d.rectangle((x + w * 0.16, y + h * 0.88, x + w * 0.84, y + h * 0.92), fill='#f2f0e8')
        d.rectangle((x + w * 0.16, y + h * 0.92, x + w * 0.84, y + h * 0.96), fill='#2c7d4f')


DEFS = [
    ('kyiv', 'EUROPE · WAR', 'Russian strikes kill 25 across Ukraine',
     'German embassy damaged in Kyiv; Kharkiv mourns. Winter power cuts deepen.', 'CONFIRMED', '25 killed'),
    ('korea', 'EAST ASIA · JUSTICE', 'Court upholds Kim Keon Hee’s 5-year term',
     'South Korea’s Supreme Court finalises the former first lady’s gifts case.', 'FINAL', '5 years'),
    ('climate', 'WORLD · CLIMATE', 'November is first month above 2°C',
     'Global average 2.05°C over pre-industrial levels, Copernicus reports.', 'REPORTED', '+2.05°C'),
    ('boat', 'AFRICA · MIGRATION', '100+ feared dead off Mauritania',
     'Survivors reach shore; rescue accounts differ on the toll.', 'DEVELOPING', '100+'),
    ('diplomacy', 'EAST ASIA · DIPLOMACY', 'Kim Jong Un ends Beijing state visit',
     'First such trip in 44 years closes with Xi talks on trade and borders.', 'THU', '44 years'),
    ('oil', 'MIDDLE EAST · ENERGY', 'Oil rises as Gulf attacks spread',
     'Brent near $96 on shipping risk; Iran warns of wider retaliation.', 'MARKETS', '$96'),
    ('gaza', 'MIDDLE EAST · WEATHER', 'Storm batters Gaza’s tent camps',
     'Rain and wind hit displaced families already short of shelter.', 'HUMANITARIAN', 'Gaza'),
    ('space', 'SPACE · SCIENCE', 'Europa Clipper skims past Earth',
     'Gravity assist at 20:14 UTC sends NASA’s probe on to Jupiter.', 'TONIGHT', '20:14'),
    ('india', 'SOUTH ASIA · POLITICS', 'India passes 850-seat reform bills',
     'Delimitation and women’s reservation clear the lower house.', 'VOTED', '850'),
]


def card(x, y, w, h, n, kind, kicker, title, desc, status, figure, big=False):
    d.rectangle((x, y, x + w, y + h), fill='#fffdf6', outline=LINE, width=1)
    scene(x + 1, y + 1, w - 2, 104 if big else 74, kind)
    d.ellipse((x + 8, y + 8, x + 30, y + 30), fill=RED)
    text(x + 19, y + 19, str(n), font(SANSB, 12), PAPER, 'mm')
    ty = y + (114 if big else 84)
    fs = font(SERB, 21 if big else 18)
    text(x + 8, ty, clip(kicker, font(SANSB, 10), w - 90), font(SANSB, 10), RED)
    pill(x + w - 8, ty - 2, status, font(SANSB, 8))
    nlines = block(x + 8, ty + 16, title, fs, w - 16, 2, INK, 1)
    dy = ty + 16 + nlines * (fs.size + 1) + 4
    block(x + 8, dy, desc, font(SANS, 10), w - 16, 3 if big else 2, MUTED, 1)
    # a single figure, pinned bottom-right, never touching the description
    fig = font(SANSB, 20 if big else 16)
    d.rectangle((x + w - d.textlength(figure, font=fig) - 22, y + h - 30, x + w - 7, y + h - 7), fill=NAVY)
    text(x + w - 14, y + h - 18, figure, fig, PAPER, 'rm')


# ---------------------------------------------------------------------- masthead
d.rectangle((0, 0, W, 118), fill=NAVY)
text(26, 15, 'THE WORLD IN ONE DAY', font(SANSB, 13), GOLD)
text(998, 15, '33 STORIES · 10 REGIONS · THURSDAY 3 DEC 2026 · TIMES UTC', font(SANSB, 10), '#cfd7e0', 'ra')
text(26, 33, 'Thursday 3 December 2026', font(SERB, 47), PAPER)
text(26, 92, 'Every story below happened, or was first reported, on that day, in any time zone.', font(SER, 14), '#dbd4c6')
d.rectangle((0, 118, W, 150), fill='#e7dfca')
for i, (a, b) in enumerate([('EUROPE', '25 killed'), ('EAST ASIA', '5-year term'), ('WORLD', '+2.05°C'), ('AFRICA', '100+ feared'), ('SPACE', '20:14 UTC')]):
    x = 26 + i * 197
    text(x, 126, a, font(SANSB, 10), RED)
    text(x + 74, 126, b, font(SANSB, 11), NAVY)

# -------------------------------------------------------------------------- grid
for i, spec in enumerate(DEFS[:3]):
    card(12 + 337 * i, 158, 326, 252, i + 1, *spec, big=True)
for i, spec in enumerate(DEFS[3:6]):
    card(12 + 337 * i, 418, 326, 188, i + 4, *spec)
for i, spec in enumerate(DEFS[6:9]):
    card(12 + 337 * i, 614, 326, 188, i + 7, *spec)

# ------------------------------------------------------------------ lower band
d.line((12, 810, 1012, 810), fill=NAVY, width=2)
text(14, 816, 'WHERE THE NEWS HAPPENED', font(SANSB, 10), NAVY)
text(312, 816, 'ALSO ON THURSDAY 3 DECEMBER — 24 MORE STORIES', font(SANSB, 10), NAVY)
text(700, 816, 'IN NUMBERS', font(SANSB, 10), NAVY)

d.rectangle((12, 834, 296, 998), fill='#e2ece5', outline=LINE)
cont = [
    [(0.05, 0.30), (0.16, 0.16), (0.34, 0.20), (0.41, 0.40), (0.31, 0.50), (0.22, 0.44), (0.18, 0.62), (0.11, 0.54)],
    [(0.33, 0.66), (0.44, 0.60), (0.49, 0.78), (0.45, 0.95), (0.39, 0.90), (0.35, 0.80)],
    [(0.49, 0.26), (0.62, 0.13), (0.84, 0.18), (0.92, 0.32), (0.79, 0.38), (0.72, 0.50), (0.60, 0.45), (0.55, 0.34)],
    [(0.56, 0.52), (0.70, 0.49), (0.76, 0.64), (0.70, 0.88), (0.60, 0.83), (0.57, 0.68)],
    [(0.79, 0.72), (0.90, 0.69), (0.94, 0.80), (0.86, 0.88), (0.78, 0.83)],
]
for poly in cont:
    d.polygon([(12 + 284 * px, 834 + 164 * py) for px, py in poly], fill='#9db39a')
pins = [(0.58, 0.30), (0.72, 0.24), (0.64, 0.38), (0.42, 0.44), (0.68, 0.52), (0.80, 0.40), (0.87, 0.78), (0.40, 0.72), (0.20, 0.36)]
for n, (px, py) in enumerate(pins, 1):
    cx, cy = 12 + 284 * px, 834 + 164 * py
    d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=RED)
    text(cx, cy, str(n), font(SANSB, 9), PAPER, 'mm')

more = [
    'US · Nvidia questioned on AI chips', 'WORLD · OSCE meets amid Ukraine deadlock',
    'AFRICA · UN warns famine risk rising', 'ASIA · Hyundai opens $2bn EV plant',
    'NEPAL · Flood missing declared dead', 'CHINA · Export curbs on legged robots',
    'S KOREA · Record $610bn budget passes', 'IRAN · Retaliation threat over energy sites',
    'SAUDI · Houthi debris injures four', 'AUSTRALIA · M5.3 quake near Mackay',
    'JAPAN · Birth-rate cash plan softened', 'VIETNAM · Belarus leader in Hanoi',
    'MARKETS · Asian shares mixed on chips', 'INDIA · Honda shifts EV growth',
    'SPACE · NASA Terra ends data collection', 'EUROPE · Air-defence gap in talks',
    'GULF · Shipping attacks lift oil risk', 'GLOBAL · Dollar near multi-month high',
    'BANGLADESH · Hasina flight date debated', 'AUSTRALIA · Open: McIlroy opens at 71',
    'TAIWAN · Penguin parade draws crowds', 'WORLD · Disability Day marked',
    'BRAZIL · Amazon mining bill advances', 'GERMANY · Embassy damage condemned',
]
for col in range(2):
    for row in range(12):
        i = col * 12 + row
        x = 310 + col * 196
        y = 840 + row * 13
        text(x, y, f'{i + 10:02d}', font(SANSB, 8), RED)
        text(x + 18, y, clip(more[i], font(SANS, 8), 180), font(SANS, 8), INK)

numbers = [('25', 'killed across Ukraine'), ('2.05°C', 'November anomaly'), ('44 yrs', 'since DPRK state visit'), ('100+', 'feared dead, Mauritania')]
for i, (big, small) in enumerate(numbers):
    y = 836 + i * 30
    text(700, y, big, font(SERB, 19), RED)
    text(700 + d.textlength(big, font=font(SERB, 19)) + 8, y + 8, clip(small, font(SANS, 9), 190), font(SANS, 9), INK)

text(700, 962, 'HOW TO READ THIS PAGE', font(SANSB, 8), NAVY)
for i, line in enumerate(['Confirmed: official or major-agency reports.', 'Reported: one outlet, matching others.', 'Developing: figures may still change.']):
    text(700, 974 + i * 10, line, font(SANS, 7), MUTED)

d.rectangle((0, 1002, W, H), fill=NAVY)
text(14, 1008, 'Scenes are drawn, not photographs. Sources are named on each story: BBC · Reuters · AP · AFP · DW · Yonhap · NASA JPL · UN', font(SANS, 8), '#cfd7e0')

img.save(Path(__file__).with_name('entry.png'), optimize=True)
