# -*- coding: utf-8 -*-
"""Annotated photo of the DRAM tester: where to measure and adjust the 12V boost output.

    python tools/annotate_tester.py  ->  analysis/dramtester_12v.jpg
"""
import os
from PIL import Image, ImageOps, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = 'C:/Windows/Fonts/malgunbd.ttf'
im = ImageOps.exif_transpose(Image.open(os.path.join(ROOT, 'photos', '20261207_225620.jpg'))).convert('RGB')
im = im.crop((500, 700, 3000, 3200))  # tester board only
ox, oy = 500, 700
d = ImageDraw.Draw(im)


def label(xy, text, color, size=64, anchor='la'):
    f = ImageFont.truetype(FONT, size)
    b = d.textbbox(xy, text, font=f, anchor=anchor)
    p = size // 5
    d.rectangle((b[0] - p, b[1] - p, b[2] + p, b[3] + p), fill=(0, 0, 0))
    d.text(xy, text, font=f, fill=color, anchor=anchor)


def circle(c, r, color, w=12):
    x, y = c[0] - ox, c[1] - oy
    d.ellipse((x - r, y - r, x + r, y + r), outline=color, width=w)
    return x, y


RED, BLK, YEL, CYA, MAG = (255, 60, 60), (255, 255, 255), (255, 220, 0), (0, 230, 255), (255, 0, 255)
x, y = circle((2070, 1850), 60, RED)
d.line((x, y + 60, x - 150, y + 330), fill=RED, width=10)
label((x - 150, y + 340), 'VOUT+ : 테스터 빨강 리드', RED, 60, 'mt')
x, y = circle((2240, 1850), 60, BLK)
d.line((x + 40, y + 50, x + 120, y + 500), fill=BLK, width=10)
label((x + 120, y + 510), 'VOUT- : 검정 리드', BLK, 60, 'mt')
x, y = circle((2395, 1690), 55, YEL)
d.line((x + 40, y - 40, x + 60, y - 420), fill=YEL, width=10)
label((x + 60, y - 430), '조정 나사 (작은 일자 드라이버)', YEL, 56, 'mb')
d.rectangle((1890 - ox, 1060 - oy, 2440 - ox, 1960 - oy), outline=CYA, width=10)
label((1890 - ox, 1040 - oy), 'MT3608 승압 모듈', CYA, 60, 'lb')
x, y = 1650 - ox, 1250 - oy
label((x, y), 'ZIF: 칩 빼고 측정', MAG, 56, 'mm')
label((40, 40), '12V 확인: USB 전원만 연결, 칩 없이, 테스터 DC V', (255, 255, 255), 64)
label((40, 2380), '12.0V가 아니면 나사를 조금씩 돌리며 맞춤 (다회전, 여러 바퀴 필요할 수 있음)', YEL, 52)
im.thumbnail((1800, 1800))
out = os.path.join(ROOT, 'analysis', 'dramtester_12v.jpg')
im.save(out, quality=88)
print('->', os.path.relpath(out, ROOT))
