# -*- coding: utf-8 -*-
"""Re-insertion map: every chip with its ref, part, notch side and pin 1 on the reference photo.

    python tools/draw_chip_map.py  ->  analysis/chip_placement_map.jpg, docs/04-chip-placement.md

Notch rule on the reference photo (checked from the printing direction):
a chip lying across reads left to right, so its notch is on the left and pin 1
bottom-left; a chip standing up (U60, U68, U74-U77) reads top to bottom, so its
notch is at the top and pin 1 top-left.
"""
import os

from PIL import Image, ImageDraw

from common import ROOT, box, chip_key, font, ref_image, rows

K = 0.55
im, m = ref_image(K)
im = Image.blend(im, Image.new('RGB', im.size, (0, 0, 0)), 0.35)
top = 80
cv = Image.new('RGB', (im.width, im.height + top), (255, 255, 255))
cv.paste(im, (0, top))
d = ImageDraw.Draw(cv)
d.text((12, 8), 'MZ-80C 칩 다시 꽂기 배치도 — 노치(반원 홈) 방향과 1번 핀', font=font(26), fill=(0, 0, 0))
d.text((12, 46), '노란 반원 = 노치 쪽, 빨간 점 = 1번 핀. 가로 칩은 노치 왼쪽, 세로 칩(U60·U68·U74–U77)은 노치 위쪽. 굵은 자홍 = ROM.',
       font=font(16), fill=(0, 0, 0))

chips = sorted([r for r in rows() if r['ref'].startswith('U')], key=lambda r: chip_key(r['ref']))
same = {}
for r in chips:
    same.setdefault(r['part'], []).append(r['ref'])

lines = ['# 04. 칩 배치와 방향 (다시 꽂기용)', '',
         '기준 사진 [`photos/20261207_190744.jpg`](../photos/20261207_190744.jpg) 방향 (CN1 에지 커넥터 오른쪽, 전원 입력 아래쪽). '
         '가로 칩은 글씨가 왼쪽→오른쪽으로 읽혀 **노치 왼쪽·1번 핀 왼쪽 아래**, 세로 칩은 글씨가 위→아래로 읽혀 **노치 위쪽·1번 핀 왼쪽 위**입니다. '
         '방향은 기준 사진의 글씨 방향으로 판단했고, 칩을 뺄 때 노치를 직접 확인해 표를 고치세요.', '',
         '그림: [`analysis/chip_placement_map.jpg`](../analysis/chip_placement_map.jpg) (`python tools/draw_chip_map.py`로 다시 생성).', '',
         '| 자리 | 부품 | 표기 | 놓인 방향 | 노치 | 같은 부품이 있는 자리 |',
         '| --- | --- | --- | --- | --- | --- |']
for r in chips:
    X0, Y0, X1, Y1 = m(box(r))
    Y0 += top
    Y1 += top
    across = (X1 - X0) > (Y1 - Y0)
    rom = 'EPROM' in r['part']
    d.rectangle((X0, Y0, X1, Y1), outline=(255, 0, 255) if rom else (0, 230, 0), width=5 if rom else 2)
    if across:                       # notch on the left edge, pin 1 bottom-left
        cy = (Y0 + Y1) / 2
        d.pieslice((X0 - 8, cy - 8, X0 + 8, cy + 8), 270, 90, fill=(255, 220, 0))
        p1 = (X0 + 5, Y1 - 5)
    else:                            # notch on the top edge, pin 1 top-left
        cx = (X0 + X1) / 2
        d.pieslice((cx - 8, Y0 - 8, cx + 8, Y0 + 8), 0, 180, fill=(255, 220, 0))
        p1 = (X0 + 5, Y0 + 5)
    d.ellipse((p1[0] - 4, p1[1] - 4, p1[0] + 4, p1[1] + 4), fill=(255, 0, 0))
    cx, cy = (X0 + X1) / 2, (Y0 + Y1) / 2
    part = r['part'].replace(' EPROM', '').replace(' DRAM', '').replace(' SRAM', '')
    d.text((cx, cy - 8), r['ref'], font=font(15), fill=(255, 255, 0), anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0))
    d.text((cx, cy + 9), part, font=font(11), fill=(255, 255, 255), anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0))
    others = [o for o in same[r['part']] if o != r['ref']]
    lines.append(f"| {r['ref']} | {r['part']} | {r['marking']} | {'가로' if across else '세로'} | "
                 f"{'왼쪽' if across else '위'} | {', '.join(others) if others else '-'} |")

cv.save(os.path.join(ROOT, 'analysis/chip_placement_map.jpg'), quality=90)
lines += ['', '같은 품번끼리는 전기적으로 바꿔 꽂을 수 있는 경우가 많지만, **ROM(U35 M-ROM 2732, U50 CG-ROM 2716)은 내용이 달라 반드시 제자리**에 꽂아야 합니다. '
          '4116 DRAM(U1–U24)도 소켓에 꽂혀 있습니다 (사용자 확인). 뺄 때 위치와 방향을 기록해 두십시오.', '']
with open(os.path.join(ROOT, 'docs/04-chip-placement.md'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines))
print('wrote analysis/chip_placement_map.jpg, docs/04-chip-placement.md, chips:', len(chips))
