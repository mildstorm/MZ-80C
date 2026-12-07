# -*- coding: utf-8 -*-
"""Annotated photos for the power check (README 4절 단계 1).

    python tools/annotate_power.py  ->  analysis/power_*.jpg

Coordinates are in pixels of the EXIF-rotated original photos.
"""
import os
from PIL import Image, ImageOps, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = 'C:/Windows/Fonts/malgunbd.ttf'
COL = {'w': (255, 255, 255), 'g': (0, 200, 120), 'b': (60, 140, 255), 'r': (255, 50, 50),
       'y': (255, 220, 0), 'm': (255, 0, 255), 'c': (0, 230, 255)}


def load(name):
    return ImageOps.exif_transpose(Image.open(os.path.join(ROOT, 'photos', '20261207_%s.jpg' % name))).convert('RGB')


def label(d, xy, text, color, size, anchor='la'):
    f = ImageFont.truetype(FONT, size)
    box = d.textbbox(xy, text, font=f, anchor=anchor)
    pad = size // 5
    d.rectangle((box[0] - pad, box[1] - pad, box[2] + pad, box[3] + pad), fill=(0, 0, 0))
    d.text(xy, text, font=f, fill=color, anchor=anchor)


def rect(d, box, color, w=12):
    d.rectangle(box, outline=color, width=w)


def circle(d, c, r, color, w=12):
    d.ellipse((c[0] - r, c[1] - r, c[0] + r, c[1] + r), outline=color, width=w)


def save(im, name, width=2000):
    im.thumbnail((width, width))
    out = os.path.join(ROOT, 'analysis', name)
    im.save(out, quality=88)
    print('->', os.path.relpath(out, ROOT))


# 1. whole board: where things are
im = load('190744')
d = ImageDraw.Draw(im)
rect(d, (230, 790, 1030, 1870), COL['y'])
label(d, (240, 700), '① 4116 DRAM 24개 (전압 확인 3단계)', COL['y'], 80)
rect(d, (2130, 2520, 2470, 2650), COL['m'])
label(d, (2500, 2420), '② 전원 패드 (-5V / GND / +5V / "-12V")', COL['m'], 70)
d.line((2470, 2560, 2500, 2480), fill=COL['m'], width=10)
rect(d, (1625, 2730, 3250, 2995), COL['c'])
label(d, (1650, 2890), '③ 전원 장치 (금속 상자, 보드 아래)', COL['c'], 70)
rect(d, (1680, 2215, 2170, 2395), COL['w'], 8)
label(d, (1700, 2140), 'Z80 CPU', COL['w'], 60)
save(im, 'power_1_overview.jpg')

# 2. power pads close-up: wire colours and what to measure
im = load('190653')
d = ImageDraw.Draw(im)
pads = [((1525, 1725), 'w', '-5V  (흰 선)   정상 -4.75 ~ -5.25V'),
        ((1540, 1885), 'g', 'GND  (초록 선)  측정 기준 (검정 리드)'),
        ((1540, 2060), 'b', '+5V  (파랑 선)  정상 +4.75 ~ +5.25V'),
        ((1550, 2235), 'r', '"-12V" (빨강 선)  ! +11.4 ~ +12.6V 여야 함')]
for (x, y), c, t in pads:
    circle(d, (x, y), 55, COL[c], 14)
    d.line((x + 60, y, 1950, y), fill=COL[c], width=8)
label(d, (1960, 1725), pads[0][2], COL['w'], 70, 'lm')
label(d, (1960, 1885), pads[1][2], COL['g'], 70, 'lm')
label(d, (1960, 2060), pads[2][2], COL['b'], 70, 'lm')
label(d, (1960, 2235), pads[3][2], COL['r'], 70, 'lm')
label(d, (1960, 2420), '빨강이 음수(-)로 나오면 보드에 연결 금지', COL['r'], 64, 'lm')
label(d, (60, 60), '전원 패드 (보드 왼쪽 아래, 사진 190653)', COL['y'], 80)
label(d, (60, 2850), '선 4가닥은 보드 아래 전원 장치에서 옴 ↓', COL['y'], 70)
save(im, 'power_2_pads.jpg')

# 3. one 4116 chip: pins to measure
im = load('190744').crop((450, 880, 850, 1120)).resize((1600, 960), Image.LANCZOS)
d = ImageDraw.Draw(im)
sx = 4  # crop scale
pins = {1: ((583 - 450) * sx, (1042 - 880) * sx, 'r'), 8: ((727 - 450) * sx, (1042 - 880) * sx, 'r'),
        9: ((727 - 450) * sx, (962 - 880) * sx, 'r'), 16: ((583 - 450) * sx, (962 - 880) * sx, 'r')}
text = {1: '1번 -5V (V_BB)', 8: '8번 +12V (V_DD)', 9: '9번 +5V (V_CC)', 16: '16번 GND (V_SS)'}
for p, (x, y, c) in pins.items():
    circle(d, (x, y), 30, COL['y'], 8)
for p in (1, 8):
    x, y, _ = pins[p]
    label(d, (x, y + 70), text[p], COL['y'], 52, 'mt')
for p in (16, 9):
    x, y, _ = pins[p]
    label(d, (x, y - 70), text[p], COL['y'], 52, 'mb')
label(d, (20, 20), '4116 (NEC D416C-2) 핀: 글자가 바로 읽히는 방향에서 왼쪽 아래가 1번', COL['w'], 40)
save(im, 'power_3_dram_pins.jpg', 1600)

# 4. inside the case: power supply box, wires, modulator
im = load('213401')
d = ImageDraw.Draw(im)
rect(d, (600, 2075, 2760, 3990), COL['c'])
label(d, (640, 3780), '전원 장치 (금속 상자)', COL['c'], 90)
rect(d, (1340, 1690, 1680, 1810), COL['m'])
label(d, (1100, 1560), '보드 전원 패드 (선 4가닥 직접 납땜)', COL['m'], 70)
label(d, (1700, 2120), '흰·초록·파랑·빨강 선 → 전원 장치', COL['m'], 60)
rect(d, (850, 2400, 1850, 3150), COL['y'], 10)
label(d, (870, 3180), 'RF 모듈레이터 (상자 위, 테이프)', COL['y'], 60)
rect(d, (270, 1860, 640, 2230), COL['w'], 10)
label(d, (280, 2260), '스피커', COL['w'], 60)
save(im, 'power_4_case.jpg')
