# -*- coding: utf-8 -*-
"""Render the CG-ROM dump (U50, 2KB = 256 glyphs x 8x8) as a 16x16 grid.

    python tools/draw_cgrom.py  ->  analysis/cgrom_font.png

Glyph n is bytes n*8 .. n*8+7, one byte per row, bit 7 = leftmost dot.
Labels are the code in hex (MZ-80K display code order: 00 = space, 01 = A).
"""
import os

from PIL import Image, ImageDraw

from common import ROOT, font

data = open(os.path.join(ROOT, 'rom/U50_CG-ROM.bin'), 'rb').read()
S, PAD, HEAD = 5, 22, 60          # dot size, label space, title height
cell = 8 * S + PAD
im = Image.new('RGB', (16 * cell + PAD, 16 * cell + HEAD + PAD), (255, 255, 255))
d = ImageDraw.Draw(im)
d.text((10, 10), 'U50 CG-ROM (HN462716) 글꼴 256자 — 표시 코드 순서', font=font(22), fill=(0, 0, 0))
for col in range(16):
    d.text((PAD + col * cell + 4 * S, HEAD - 14), f'x{col:X}', font=font(13), fill=(120, 0, 0), anchor='mm')
for code in range(256):
    row, col = divmod(code, 16)
    x0, y0 = PAD + col * cell, HEAD + row * cell
    if col == 0:
        d.text((4, y0 + 4 * S), f'{row:X}x', font=font(13), fill=(120, 0, 0), anchor='lm')
    d.rectangle((x0 - 1, y0 - 1, x0 + 8 * S, y0 + 8 * S), outline=(200, 200, 200))
    for r in range(8):
        bits = data[code * 8 + r]
        for c in range(8):
            if bits & (0x80 >> c):
                d.rectangle((x0 + c * S, y0 + r * S, x0 + c * S + S - 1, y0 + r * S + S - 1), fill=(0, 0, 0))
out = os.path.join(ROOT, 'analysis/cgrom_font.png')
im.save(out)
print('wrote', out)
