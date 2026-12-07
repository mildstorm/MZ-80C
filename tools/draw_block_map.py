# -*- coding: utf-8 -*-
"""IC block map: every part coloured by functional block on the reference photo.

    python tools/draw_block_map.py  ->  analysis/block_map.jpg, docs/03-bom.md
"""
import os

from PIL import Image, ImageDraw

from common import BLK, ROOT, box, chip_key, font, ref_image, rows

K = 0.55
im, m = ref_image(K)
im = Image.blend(im, Image.new('RGB', im.size, (0, 0, 0)), 0.45)
top, side = 70, 330
cv = Image.new('RGB', (im.width + side, im.height + top), (255, 255, 255))
cv.paste(im, (0, top))
ov = Image.new('RGBA', cv.size, (0, 0, 0, 0))
od = ImageDraw.Draw(ov)
d = ImageDraw.Draw(cv)
d.text((12, 8), 'MZ-80C IC 블록 배치도 — 기능 블록별 색 구분 (기준 사진 20261207_190744)', font=font(26), fill=(0, 0, 0))
d.text((12, 42), '굵은 자홍 테두리 = ROM (덤프 대상). 역할은 대부분 MZ-80K 구조에 맞춘 추정이며 결선 확인 전입니다.',
       font=font(15), fill=(60, 60, 60))

data = rows()
for r in data:
    X0, Y0, X1, Y1 = m(box(r))
    Y0 += top
    Y1 += top
    col = BLK[r['block']][1]
    od.rectangle((X0, Y0, X1, Y1), fill=col + (70,))
for r in data:
    X0, Y0, X1, Y1 = m(box(r))
    Y0 += top
    Y1 += top
    col = BLK[r['block']][1]
    rom = 'EPROM' in r['part']
    od.rectangle((X0, Y0, X1, Y1), outline=col + (255,), width=6 if rom else 2)
cv = Image.alpha_composite(cv.convert('RGBA'), ov).convert('RGB')
d = ImageDraw.Draw(cv)
for r in data:
    X0, Y0, X1, Y1 = m(box(r))
    Y0 += top
    Y1 += top
    cx, cy = (X0 + X1) / 2, (Y0 + Y1) / 2
    part = r['part'].replace(' EPROM', '').replace(' DRAM', '').replace(' SRAM', '')
    if r['ref'] in ('U35', 'U50'):
        part = ('M-ROM ' if r['ref'] == 'U35' else 'CG-ROM ') + part
    small = (X1 - X0) < 60
    d.text((cx, cy - (0 if small else 8)), r['ref'], font=font(14 if small else 16), fill=(255, 255, 0),
           anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0))
    if not small and r['ref'][0] == 'U':
        d.text((cx, cy + 9), part, font=font(12), fill=(255, 255, 255), anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0))

# legend
lx, ly = im.width + 15, top + 10
d.text((lx, ly), '블록', font=font(20), fill=(0, 0, 0))
ly += 34
count = {}
for r in data:
    count[r['block']] = count.get(r['block'], 0) + 1
for k, (label, col) in BLK.items():
    if k not in count:
        continue
    d.rectangle((lx, ly, lx + 26, ly + 20), fill=col, outline=(0, 0, 0))
    d.text((lx + 34, ly + 10), f'{label} ({count[k]})', font=font(14), fill=(0, 0, 0), anchor='lm')
    ly += 30
ly += 10
for t in ('방향: CN1 에지 커넥터 오른쪽,', '전원 입력 아래쪽 (사진 그대로)', '',
          'U 번호는 이 저장소에서 붙인 것', '(보드에는 실크 번호 없음)'):
    d.text((lx, ly), t, font=font(13), fill=(60, 60, 60))
    ly += 20

out = os.path.join(ROOT, 'analysis/block_map.jpg')
os.makedirs(os.path.dirname(out), exist_ok=True)
cv.save(out, quality=90)

# docs/03-bom.md
lines = ['# 03. 부품표 (BOM)', '',
         '참조번호는 이 저장소에서 붙인 것입니다 (보드 실크에는 M-ROM·CG-ROM·CN1–CN5·CS1·CS2·RAM1/11/111 같은 이름만 있음). '
         '기준 사진 [`photos/20261207_190744.jpg`](../photos/20261207_190744.jpg)에서 **CN1 에지 커넥터가 오른쪽, 전원 입력이 아래쪽**인 방향으로 '
         '왼쪽 열부터 위→아래 순서로 번호를 붙였습니다.', '',
         '원본 데이터(좌표 포함): [`data/bom.csv`](../data/bom.csv) — 좌표는 기준 사진(EXIF 회전 적용 후 4000×3000) 픽셀. '
         '블록 배치도: [`analysis/block_map.jpg`](../analysis/block_map.jpg) (`python tools/draw_block_map.py`로 다시 생성).', '',
         '`판독`은 칩 표기를 사진으로 읽었는지입니다. 기능 열의 **"추정"** 은 MZ-80K 구조와 위치로 짐작한 것이며 결선으로 확인하지 않았습니다.', '',
         '| 참조 | 부품 | 표기 | 블록 | 판독 | 기능 / 비고 |', '| --- | --- | --- | --- | --- | --- |']
for r in sorted(data, key=lambda r: chip_key(r['ref'])):
    lines.append(f"| {r['ref']} | {r['part']} | {r['marking']} | {BLK[r['block']][0]} | {r['confidence']} | {r['note']} |")
summary = {}
for r in data:
    if r['ref'][0] == 'U':
        summary[r['part']] = summary.get(r['part'], 0) + 1
lines += ['', '## 품번별 개수 (IC)', '', '| 부품 | 개수 |', '| --- | --- |']
for p, n in sorted(summary.items(), key=lambda x: (-x[1], x[0])):
    lines.append(f'| {p} | {n} |')
lines += ['', f"IC 합계 {sum(summary.values())}개.", '']
with open(os.path.join(ROOT, 'docs/03-bom.md'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(lines))
print('wrote analysis/block_map.jpg, docs/03-bom.md, parts:', len(data))
