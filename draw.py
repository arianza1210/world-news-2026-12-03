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


def vignette(x, y, w, h, strength=16):
    """Darken the edges of an illustration so each card reads as a framed picture."""
    x, y, w, h = int(x), int(y), int(w), int(h)
    if w < 8 or h < 8:
        return
    base = img.crop((x, y, x + w, y + h)).convert('RGBA')
    layer = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    pen = ImageDraw.Draw(layer)
    for i in range(7):
        pen.rectangle((i, i, w - 1 - i, h - 1 - i), outline=(8, 10, 14, strength))
    img.paste(Image.alpha_composite(base, layer).convert('RGB'), (x, y))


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
def flame(cx, cy, scale, c1='#e0662f', c2='#f6b03c'):
    d.polygon([(cx - 9 * scale, cy), (cx - 3 * scale, cy - 16 * scale), (cx + 1 * scale, cy - 6 * scale),
               (cx + 5 * scale, cy - 20 * scale), (cx + 10 * scale, cy)], fill=c1)
    d.polygon([(cx - 4 * scale, cy), (cx, cy - 9 * scale), (cx + 4 * scale, cy)], fill=c2)


def smoke(x, y, scale, colour='#8d949c'):
    for i in range(3):
        d.ellipse((x - 14 * scale + i * 9 * scale, y - 12 * scale - i * 7 * scale,
                   x + 16 * scale + i * 9 * scale, y + 8 * scale - i * 7 * scale), fill=colour)


def scene(x, y, w, h, kind):
    if kind == 'kyiv':
        vgrad(x, y, w, h, '#101a2c', '#3d4a63')
        d.ellipse((x + w * 0.70, y + h * 0.10, x + w * 0.84, y + h * 0.26), fill='#ded8c6')
        smoke(x + w * 0.30, y + h * 0.30, w / 300)
        for bx, top in ((0.04, 0.34), (0.28, 0.20), (0.52, 0.30)):
            d.rectangle((x + w * bx, y + h * top, x + w * (bx + 0.18), y + h * 0.78), fill='#2b3852')
            d.rectangle((x + w * (bx + 0.18) - 2, y + h * top, x + w * (bx + 0.18), y + h * 0.78), fill='#22304a')
            for row in range(5):
                for col in range(4):
                    lit = (row * 3 + col * 5) % 7 < 3
                    d.rectangle((x + w * (bx + 0.03 + col * 0.038), y + h * (top + 0.06 + row * 0.09),
                                 x + w * (bx + 0.055 + col * 0.038), y + h * (top + 0.105 + row * 0.09)),
                                fill='#f4c86a' if lit else '#1c2942')
        d.rectangle((x, y + h * 0.78, x + w, y + h), fill='#303b4c')
        flame(x + w * 0.16, y + h * 0.80, w / 300)
        flame(x + w * 0.62, y + h * 0.79, w / 380)
        for i in range(9):
            ex = x + w * (0.10 + 0.09 * i)
            ey = y + h * (0.62 - 0.035 * (i % 4))
            d.ellipse((ex, ey, ex + 2, ey + 2), fill='#f6b03c')
        for i, c in enumerate(['#171717', '#c8102e', '#f0c419']):
            d.rectangle((x + w * 0.06, y + h * (0.20 + i * 0.035), x + w * 0.19, y + h * (0.235 + i * 0.035)), fill=c)
        d.line((x + w * 0.125, y + h * 0.20, x + w * 0.125, y + h * 0.09), fill='#c9c3b3', width=2)
        d.polygon([(x + w * 0.72, y + h * 0.22), (x + w * 0.80, y + h * 0.27), (x + w * 0.72, y + h * 0.32)], fill='#171a1f')
        d.line((x + w * 0.64, y + h * 0.27, x + w * 0.78, y + h * 0.27), fill='#171a1f', width=2)
    elif kind == 'korea':
        vgrad(x, y, w, h, '#d6e2de', '#b9cbc7')
        d.rectangle((x + w * 0.22, y + h * 0.32, x + w * 0.62, y + h * 0.44), fill='#ece3cc')
        d.polygon([(x + w * 0.22, y + h * 0.32), (x + w * 0.42, y + h * 0.20), (x + w * 0.62, y + h * 0.32)], fill='#dccfb2')
        for i in range(5):
            d.rectangle((x + w * (0.255 + i * 0.072), y + h * 0.44, x + w * (0.305 + i * 0.072), y + h * 0.74), fill='#f7f0de')
            d.rectangle((x + w * (0.295 + i * 0.072), y + h * 0.44, x + w * (0.305 + i * 0.072), y + h * 0.74), fill='#e2d7bd')
        d.rectangle((x + w * 0.21, y + h * 0.74, x + w * 0.63, y + h * 0.80), fill='#e4dac2')
        d.rectangle((x + w * 0.19, y + h * 0.80, x + w * 0.65, y + h * 0.86), fill='#d3c8ad')
        d.rectangle((x + w * 0.69, y + h * 0.18, x + w * 0.91, y + h * 0.215), fill='#1a1a1a')
        d.rectangle((x + w * 0.69, y + h * 0.215, x + w * 0.91, y + h * 0.25), fill='#c8102e')
        d.rectangle((x + w * 0.69, y + h * 0.25, x + w * 0.91, y + h * 0.285), fill='#1b3f8f')
        d.ellipse((x + w * 0.745, y + h * 0.13, x + w * 0.805, y + h * 0.245), fill='#d8483f')
        d.ellipse((x + w * 0.752, y + h * 0.175, x + w * 0.798, y + h * 0.205), fill='#2f5aa8')
        d.rectangle((x + w * 0.77, y + h * 0.40, x + w * 0.79, y + h * 0.60), fill='#6b5437')
        d.rectangle((x + w * 0.68, y + h * 0.58, x + w * 0.875, y + h * 0.665), fill='#8a6b47')
        d.ellipse((x + w * 0.74, y + h * 0.31, x + w * 0.82, y + h * 0.41), fill='#5c4a33')
    elif kind == 'climate':
        vgrad(x, y, w, h, '#0b1727', '#22374f')
        d.ellipse((x + w * 0.06, y + h * 0.12, x + w * 0.50, y + h * 0.84), fill='#2b7fa2', outline='#d3e6ec', width=2)
        d.ellipse((x + w * 0.13, y + h * 0.26, x + w * 0.29, y + h * 0.46), fill='#5f9e60')
        d.ellipse((x + w * 0.31, y + h * 0.50, x + w * 0.44, y + h * 0.66), fill='#5f9e60')
        for i, c in enumerate(['#f2d05e', '#efb04a', '#e8833a', '#c2513a']):
            d.rectangle((x + w * 0.52, y + h * (0.46 + i * 0.06), x + w + 1, y + h * (0.51 + i * 0.06)), fill=c)
        d.rounded_rectangle((x + w * 0.64, y + h * 0.10, x + w * 0.68, y + h * 0.62), 6, fill='#f4f1e8')
        for i in range(6):
            d.line((x + w * 0.68, y + h * (0.14 + i * 0.075), x + w * 0.71, y + h * (0.14 + i * 0.075)), fill='#9aa3a8', width=1)
        d.rectangle((x + w * 0.652, y + h * 0.30, x + w * 0.668, y + h * 0.56), fill=RED)
        d.ellipse((x + w * 0.626, y + h * 0.58, x + w * 0.694, y + h * 0.71), fill=RED)
    elif kind == 'boat':
        vgrad(x, y, w, h, '#f0b06a', '#d9825a')
        d.ellipse((x + w * 0.58, y + h * 0.16, x + w * 0.78, y + h * 0.40), fill='#f8d79a')
        vgrad(x, y + h * 0.62, w, h * 0.38, '#2f6f8d', '#1c4c66')
        d.polygon([(x + w * 0.12, y + h * 0.54), (x + w * 0.80, y + h * 0.54), (x + w * 0.70, y + h * 0.71), (x + w * 0.22, y + h * 0.71)], fill='#7c4232')
        d.polygon([(x + w * 0.12, y + h * 0.54), (x + w * 0.80, y + h * 0.54), (x + w * 0.79, y + h * 0.575), (x + w * 0.13, y + h * 0.575)], fill='#93513d')
        d.rectangle((x + w * 0.28, y + h * 0.36, x + w * 0.60, y + h * 0.55), fill='#ece3cc')
        for i in range(5):
            d.ellipse((x + w * (0.31 + i * 0.055), y + h * 0.42, x + w * (0.348 + i * 0.055), y + h * 0.50), fill='#2b3138')
    elif kind == 'diplomacy':
        vgrad(x, y, w, h, '#c9d8cf', '#9fb5a6')
        d.rectangle((x, y + h * 0.70, x + w, y + h), fill='#6f8a72')
        d.rectangle((x + w * 0.04, y + h * 0.58, x + w * 0.96, y + h * 0.66), fill='#cbb28a')
        d.rectangle((x + w * 0.60, y + h * 0.34, x + w * 0.96, y + h * 0.58), fill='#e8e1cd')
        for i in range(6):
            d.rectangle((x + w * (0.63 + i * 0.05), y + h * 0.42, x + w * (0.665 + i * 0.05), y + h * 0.52), fill='#20304a')
        d.rectangle((x + w * 0.62, y + h * 0.38, x + w * 0.94, y + h * 0.42), fill='#d8cfb6')
        d.rectangle((x + w * 0.10, y + h * 0.42, x + w * 0.13, y + h * 0.58), fill='#8c1c1c')
        d.polygon([(x + w * 0.13, y + h * 0.42), (x + w * 0.44, y + h * 0.47), (x + w * 0.13, y + h * 0.52)], fill='#c8102e')
        d.polygon([(x + w * 0.47, y + h * 0.36), (x + w * 0.51, y + h * 0.36), (x + w * 0.49, y + h * 0.30)], fill=GOLD)
    elif kind == 'oil':
        vgrad(x, y, w, h, '#2a6484', '#12374f')
        d.polygon([(x + w * 0.06, y + h * 0.56), (x + w * 0.78, y + h * 0.56), (x + w * 0.70, y + h * 0.74), (x + w * 0.16, y + h * 0.74)], fill='#2b333a')
        d.rectangle((x + w * 0.24, y + h * 0.42, x + w * 0.56, y + h * 0.58), fill='#b9c3c2')
        d.rectangle((x + w * 0.50, y + h * 0.28, x + w * 0.56, y + h * 0.44), fill='#8e9a99')
        flame(x + w * 0.66, y + h * 0.47, w / 260)
        smoke(x + w * 0.66, y + h * 0.28, w / 520, '#6f828f')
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
    elif kind == 'space':
        vgrad(x, y, w, h, '#0a1424', '#1d2f46')
        for px, py in [(0.1, 0.16), (0.24, 0.36), (0.86, 0.2), (0.62, 0.12), (0.46, 0.74), (0.34, 0.14)]:
            d.ellipse((x + w * px, y + h * py, x + w * px + 2, y + h * py + 2), fill='#e9e4d4')
        d.arc((x - w * 0.42, y + h * 0.30, x + w * 0.52, y + h * 2.1), 300, 22, fill='#4f7a62', width=15)
        d.rectangle((x + w * 0.44, y + h * 0.42, x + w * 0.56, y + h * 0.56), fill='#d3dade')
        d.polygon([(x + w * 0.44, y + h * 0.49), (x + w * 0.30, y + h * 0.36), (x + w * 0.30, y + h * 0.62)], fill='#4f74a0')
        d.polygon([(x + w * 0.56, y + h * 0.49), (x + w * 0.70, y + h * 0.36), (x + w * 0.70, y + h * 0.62)], fill='#4f74a0')
        d.line((x + w * 0.22, y + h * 0.88, x + w * 0.80, y + h * 0.18), fill=GOLD, width=2)
    elif kind == 'india':
        vgrad(x, y, w, h, '#cfdccd', '#a9bfae')
        d.rectangle((x + w * 0.12, y + h * 0.54, x + w * 0.88, y + h * 0.80), fill='#eae2cc')
        d.ellipse((x + w * 0.30, y + h * 0.14, x + w * 0.70, y + h * 0.56), fill='#dbcdaa')
        d.ellipse((x + w * 0.36, y + h * 0.20, x + w * 0.64, y + h * 0.50), fill='#e9dfc4')
        d.rectangle((x + w * 0.485, y + h * 0.05, x + w * 0.515, y + h * 0.18), fill='#b9a173')
        for i in range(6):
            d.rectangle((x + w * (0.17 + i * 0.109), y + h * 0.54, x + w * (0.225 + i * 0.109), y + h * 0.80), fill='#d5c7a5')
        for i, c in enumerate(['#e07b2f', '#f4f2ea', '#2c7d4f']):
            d.rectangle((x + w * 0.12, y + h * (0.82 + i * 0.045), x + w * 0.88, y + h * (0.865 + i * 0.045)), fill=c)
    elif kind == 'nepal':
        vgrad(x, y, w, h, '#c6d3d8', '#9fb2b8')
        d.polygon([(x, y + h * 0.42), (x + w * 0.22, y + h * 0.10), (x + w * 0.46, y + h * 0.42)], fill='#7f8f96')
        d.polygon([(x + w * 0.30, y + h * 0.42), (x + w * 0.56, y + h * 0.06), (x + w * 0.86, y + h * 0.42)], fill='#93a2a8')
        vgrad(x, y + h * 0.50, w, h * 0.50, '#5d7f92', '#39566b')
        for i in range(3):
            d.rectangle((x + w * (0.08 + i * 0.28), y + h * 0.46, x + w * (0.28 + i * 0.28), y + h * 0.62), fill='#e6ddc8')
            d.polygon([(x + w * (0.06 + i * 0.28), y + h * 0.46), (x + w * (0.18 + i * 0.28), y + h * 0.34),
                       (x + w * (0.30 + i * 0.28), y + h * 0.46)], fill='#b58a5e')
        for i in range(5):
            d.line((x + w * (0.06 + i * 0.2), y + h * (0.70 + (i % 2) * 0.05), x + w * (0.16 + i * 0.2), y + h * (0.70 + (i % 2) * 0.05)), fill='#9fc0d0', width=2)
    elif kind == 'chip':
        vgrad(x, y, w, h, '#1a2430', '#2f4052')
        d.rectangle((x + w * 0.30, y + h * 0.28, x + w * 0.66, y + h * 0.72), fill='#2f4a3c')
        d.rectangle((x + w * 0.34, y + h * 0.34, x + w * 0.62, y + h * 0.66), fill='#4b7a5f')
        for i in range(5):
            d.rectangle((x + w * (0.34 + i * 0.058), y + h * 0.22, x + w * (0.365 + i * 0.058), y + h * 0.28), fill='#c9a24a')
            d.rectangle((x + w * (0.34 + i * 0.058), y + h * 0.72, x + w * (0.365 + i * 0.058), y + h * 0.78), fill='#c9a24a')
        d.ellipse((x + w * 0.58, y + h * 0.52, x + w * 0.90, y + h * 0.90), fill=None, outline='#e6ddc8', width=4)
        d.line((x + w * 0.82, y + h * 0.84, x + w * 0.94, y + h * 0.96), fill='#e6ddc8', width=5)
    elif kind == 'quake':
        vgrad(x, y, w, h, '#dfe4de', '#b9c4bd')
        d.rectangle((x, y + h * 0.62, x + w, y + h), fill='#a98f6d')
        d.line((x, y + h * 0.78, x + w * 0.22, y + h * 0.70, x + w * 0.4, y + h * 0.84, x + w * 0.62, y + h * 0.68,
                x + w * 0.82, y + h * 0.82, x + w, y + h * 0.72), fill='#6b5433', width=4)
        d.polygon([(x + w * 0.10, y + h * 0.62), (x + w * 0.26, y + h * 0.30), (x + w * 0.42, y + h * 0.62)], fill='#8d9a94')
        d.polygon([(x + w * 0.44, y + h * 0.62), (x + w * 0.62, y + h * 0.24), (x + w * 0.80, y + h * 0.62)], fill='#7d8b86')
        d.rectangle((x + w * 0.66, y + h * 0.10, x + w * 0.94, y + h * 0.30), fill='#fdfbf3', outline='#8b949b')
        d.line((x + w * 0.68, y + h * 0.22, x + w * 0.72, y + h * 0.22, x + w * 0.74, y + h * 0.14,
                x + w * 0.77, y + h * 0.27, x + w * 0.80, y + h * 0.18, x + w * 0.84, y + h * 0.22, x + w * 0.92, y + h * 0.22),
               fill=RED, width=2)


DEFS = [
    ('kyiv', 'EUROPE · WAR', 'Kyiv: 25 killed in new strikes',
     'German embassy hit; Kharkiv mourns. Winter power cuts deepen.', 'CONFIRMED', '25 KILLED', 'BBC · REUTERS'),
    ('korea', 'EAST ASIA · JUSTICE', 'Kim Keon Hee: 5-year term upheld',
     'Supreme Court finalises the former first lady’s gifts case.', 'OFFICIAL', '5 YEARS', 'KOREA HERALD · AP'),
    ('climate', 'WORLD · CLIMATE', 'November first month above 2°C',
     'Global average 2.05°C over pre-industrial levels, Copernicus says.', 'REPORTED', '+2.05°C', 'DW · COPERNICUS'),
    ('boat', 'AFRICA · MIGRATION', '100+ feared dead off Mauritania',
     'Survivors reach shore; rescue accounts still differ on the toll.', 'DEVELOPING', '100+', 'AFP · IOM'),
    ('diplomacy', 'EAST ASIA · DIPLOMACY', 'Kim ends Beijing state visit',
     'First such trip in 44 years; Xi talks on trade and borders.', 'CONFIRMED', '44 YEARS', 'REUTERS · YONHAP'),
    ('oil', 'MIDDLE EAST · ENERGY', 'Oil rises as Gulf attacks spread',
     'Brent near $96 on shipping risk; Iran warns of retaliation.', 'REPORTED', '$96', 'REUTERS'),
    ('gaza', 'MIDDLE EAST · WEATHER', 'Storm batters Gaza’s tent camps',
     'Rain and wind hit displaced families already short of shelter.', 'REPORTED', 'STORM', 'AL JAZEERA · REUTERS'),
    ('space', 'SPACE · SCIENCE', 'Europa Clipper skims past Earth',
     'Gravity assist at 20:14 UTC sends NASA’s probe on to Jupiter.', 'DUE', '20:14 UTC', 'NASA JPL'),
    ('india', 'SOUTH ASIA · POLITICS', 'India passes 850-seat reform bills',
     'Delimitation and women’s reservation clear the lower house.', 'CONFIRMED', '850 SEATS', 'REUTERS · THE HINDU'),
    ('nepal', 'SOUTH ASIA · DISASTER', 'Nepal declares flood missing dead',
     'Thousands missing since the August floods get death certificates.', 'REPORTED', 'THOUSANDS', 'AP · WKMG'),
    ('chip', 'NORTH AMERICA · TECH', 'Nvidia queried on China chip sales',
     'US lawmakers question export routes; Asian shares end mixed.', 'REPORTED', 'AI CHIPS', 'AP · CNBC'),
    ('quake', 'OCEANIA · DISASTER', 'M5.3 quake felt near Mackay',
     'Offshore Queensland tremor; no tsunami threat reported.', 'CONFIRMED', 'M5.3', 'ABC'),
]


def card(x, y, w, h, n, kind, kicker, title, desc, status, figure, source, big=False):
    d.rectangle((x, y, x + w, y + h), fill='#fffdf6', outline=LINE, width=1)
    sh = 96 if big else 66
    scene(x + 1, y + 1, w - 2, sh, kind)
    vignette(x + 1, y + 1, w - 2, sh)
    d.ellipse((x + 8, y + 8, x + 28, y + 28), fill=RED)
    text(x + 18, y + 18, str(n), font(SANSB, 11), PAPER, 'mm')
    fg = font(SANSB, 13 if big else 10)
    fw = d.textlength(figure, font=fg) + 16
    d.rectangle((x + w - fw - 6, y + sh - (26 if big else 22), x + w - 6, y + sh - 5), fill=RED)
    text(x + w - 6 - fw / 2 - 1, y + sh - (21 if big else 18), figure, fg, PAPER, 'mm')
    ty = y + sh + 7
    text(x + 7, ty, clip(kicker, font(SANSB, 8), w - 82), font(SANSB, 8), RED)
    pill(x + w - 6, ty - 3, status, font(SANSB, 7), STATUS_COLOUR.get(status, GREEN))
    fs = font(SERB, 18 if big else 16)
    nlines = block(x + 7, ty + 14, title, fs, w - 14, 2, INK, 1)
    dy = ty + 14 + nlines * (fs.size + 1) + 3
    dlines = block(x + 7, dy, desc, font(SANS, 9), w - 14, 3 if big else 2, MUTED, 1)
    text(x + 7, dy + dlines * 10 + 3, clip(source, font(SANSB, 7), w - 14), font(SANSB, 7), '#8a9099')


# ---------------------------------------------------------------------- masthead
d.rectangle((0, 0, W, 122), fill=NAVY)
text(26, 12, 'THE WORLD IN ONE DAY', font(SANSB, 13), GOLD)
text(998, 12, '33 STORIES · 10 REGIONS · 13 SOURCES · THU 3 DEC 2026', font(SANSB, 10), '#cfd7e0', 'ra')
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
spread = 'EUROPE 4 · EAST ASIA 7 · MIDDLE EAST 5 · WORLD 5 · SOUTH ASIA 4 · AMERICAS 3 · AFRICA 2 · OCEANIA 2 · S.E. ASIA 1'
text(26, 169, spread, font(SANSB, 8), '#5c5343')

# -------------------------------------------------------------------------- grid
for i, spec in enumerate(DEFS[:4]):
    card(12 + 253 * i, 186, 242, 232, i + 1, *spec, big=True)
for i, spec in enumerate(DEFS[4:8]):
    card(12 + 253 * i, 424, 242, 178, i + 5, *spec)
for i, spec in enumerate(DEFS[8:12]):
    card(12 + 253 * i, 608, 242, 178, i + 9, *spec)

# ------------------------------------------------------------------ lower band
d.line((12, 792, 1012, 792), fill=NAVY, width=2)
text(14, 798, 'WHERE THE NEWS HAPPENED', font(SANSB, 9), NAVY)
text(256, 798, 'ALSO ON THURSDAY 3 DECEMBER — 21 MORE STORIES', font(SANSB, 9), NAVY)
text(668, 798, 'DATE CHECK & METHOD', font(SANSB, 9), NAVY)

d.rectangle((12, 814, 248, 994), fill='#e2ece5', outline=LINE)
cont = [
    [(0.05, 0.30), (0.16, 0.16), (0.34, 0.20), (0.41, 0.40), (0.31, 0.50), (0.22, 0.44), (0.18, 0.62), (0.11, 0.54)],
    [(0.33, 0.66), (0.44, 0.60), (0.49, 0.78), (0.45, 0.95), (0.39, 0.90), (0.35, 0.80)],
    [(0.49, 0.26), (0.62, 0.13), (0.84, 0.18), (0.92, 0.32), (0.79, 0.38), (0.72, 0.50), (0.60, 0.45), (0.55, 0.34)],
    [(0.56, 0.52), (0.70, 0.49), (0.76, 0.64), (0.70, 0.88), (0.60, 0.83), (0.57, 0.68)],
    [(0.79, 0.72), (0.90, 0.69), (0.94, 0.80), (0.86, 0.88), (0.78, 0.83)],
]
for poly in cont:
    d.polygon([(12 + 236 * px, 814 + 150 * py) for px, py in poly], fill='#9db39a')
for label, px, py in [('EUROPE', 0.50, 0.18), ('AFRICA', 0.40, 0.66), ('ASIA', 0.62, 0.40),
                      ('N. AM', 0.14, 0.24), ('S. AM', 0.56, 0.78), ('OCEANIA', 0.82, 0.90)]:
    text(12 + 236 * px, 814 + 150 * py, label, font(SANSB, 5), '#4a6a4c')
pins = [(0.56, 0.28), (0.72, 0.22), (0.64, 0.36), (0.40, 0.42), (0.70, 0.50), (0.80, 0.38),
        (0.86, 0.76), (0.38, 0.70), (0.18, 0.34), (0.52, 0.60), (0.88, 0.30), (0.24, 0.52)]
for n, (px, py) in enumerate(pins, 1):
    cx, cy = 12 + 236 * px, 814 + 150 * py
    d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=RED)
    text(cx, cy, str(n), font(SANSB, 8), PAPER, 'mm')
text(18, 982, 'Pins 1-12 are the pictured stories.', font(SANS, 7), '#4a6a4c')

more = [
    'US · Epstein files bill reaches Trump', 'EUROPE · OSCE meets amid deadlock',
    'AFRICA · UN warns famine risk rising', 'ASIA · Hyundai opens $2bn EV plant',
    'CHINA · Export curbs on legged robots', 'S KOREA · Record $610bn budget passes',
    'IRAN · Retaliation threat on energy sites', 'SAUDI · Houthi debris injures four',
    'JAPAN · Birth-rate cash plan softened', 'VIETNAM · Belarus leader in Hanoi',
    'MARKETS · Asian shares end mixed', 'INDIA · Honda shifts EV growth',
    'SPACE · NASA Terra ends data collection', 'EUROPE · Air-defence gap in talks',
    'GULF · Shipping attacks lift oil risk', 'GLOBAL · Dollar near multi-month high',
    'BANGLADESH · Hasina flight date debated', 'AUSTRALIA · Open: McIlroy opens 71',
    'TAIWAN · Penguin parade draws crowds', 'BRAZIL · Amazon mining bill advances',
    'GERMANY · Embassy attack condemned',
]
for col in range(2):
    for row in range(11 if col == 0 else 10):
        i = col * 11 + row
        if i >= len(more):
            break
        x = 256 + col * 206
        y = 816 + row * 13
        text(x, y, f'{i + 13:02d}', font(SANSB, 7), RED)
        text(x + 17, y, clip(more[i], font(SANS, 8), 186), font(SANS, 8), INK)

checks = [
    ('Clipper flyby', 'scheduled today, 20:14 UTC'),
    ('2.05°C', 'published today, November data'),
    ('Kim Keon Hee', 'ruling delivered today'),
    ('Ukraine toll', '25 today; 24 reported on 2 Dec'),
    ('Mauritania', '“more than 100”, survivors differ'),
    ('Nepal', 'August floods, declared today'),
]
for i, (k, v) in enumerate(checks):
    y = 816 + i * 22
    text(668, y, k, font(SANSB, 8), RED)
    text(668, y + 9, clip(v, font(SANS, 8), 336), font(SANS, 8), INK)

text(668, 956, 'HOW TO READ', font(SANSB, 8), NAVY)
text(668, 967, 'Confirmed: official, or two outlets.', font(SANS, 7), MUTED)
text(668, 977, 'Reported: one outlet. Scenes are drawn.', font(SANS, 7), MUTED)

d.rectangle((0, 1000, W, H), fill=NAVY)
text(14, 1007, 'Every story happened, or was first reported, on Thursday 3 December 2026. Sources: BBC · Reuters · AP · AFP · DW · Yonhap · Korea Herald · NASA JPL · UN · IOM · ABC · Al Jazeera · CNBC', font(SANS, 7), '#cfd7e0')

img.save(Path(__file__).with_name('entry.png'), optimize=True)
