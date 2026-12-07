# -*- coding: utf-8 -*-
"""Compare this machine's ROM dumps with the original Sharp MZ-80K ROMs.

    python tools/compare_rom.py  ->  analysis/rom_compare.txt, analysis/cgrom_compare.png

Inputs: rom/U35_M-ROM_V4.bin, rom/U50_CG-ROM.bin, ref/sharp/{sp1002,80kcg,80kcgj}.rom
"""
import difflib
import hashlib
import os
import re
import zlib

from PIL import Image, ImageDraw

from common import ROOT, font


def load(p):
    return open(os.path.join(ROOT, p), 'rb').read()


out = []


def say(s=''):
    out.append(s)


def ident(name, b):
    say('%-24s %5d bytes  sum=0x%08X  crc32=%08X  sha1=%s' % (
        name, len(b), sum(b), zlib.crc32(b), hashlib.sha1(b).hexdigest()))


u35, u50 = load('rom/U35_M-ROM_V4.bin'), load('rom/U50_CG-ROM.bin')
sp, cg_eu, cg_jp = load('ref/sharp/sp1002.rom'), load('ref/sharp/80kcg.rom'), load('ref/sharp/80kcgj.rom')

say('# Files')
for n, b in (('rom/U35_M-ROM_V4.bin', u35), ('rom/U50_CG-ROM.bin', u50), ('ref/sharp/sp1002.rom', sp),
             ('ref/sharp/80kcg.rom', cg_eu), ('ref/sharp/80kcgj.rom', cg_jp)):
    ident(n, b)

# ---- monitor ----
say()
say('# U35 vs SP-1002')
same = sum(1 for a, b in zip(u35, sp) if a == b)
say('same byte at same address: %d / %d (%.1f%%)' % (same, len(sp), 100 * same / len(sp)))
sm = difflib.SequenceMatcher(None, sp, u35, autojunk=False)
blocks = [b for b in sm.get_matching_blocks() if b.size >= 16]
cov = sum(b.size for b in blocks)
say('matching blocks >= 16 bytes: %d, covering %d bytes (%.1f%%) of SP-1002' % (len(blocks), cov, 100 * cov / len(sp)))
for b in blocks:
    say('  SP-1002 %04X-%04X -> U35 %04X-%04X  %4d bytes  shift %+d' % (b.a, b.a + b.size - 1, b.b, b.b + b.size - 1, b.size, b.b - b.a))
say('changed regions (> 8 bytes on either side):')
for tag, a0, a1, b0, b1 in sm.get_opcodes():
    if tag != 'equal' and (a1 - a0 > 8 or b1 - b0 > 8):
        say('  %-7s SP-1002 %04X-%04X (%3d)  U35 %04X-%04X (%3d)' % (tag, a0, max(a0, a1 - 1), a1 - a0, b0, max(b0, b1 - 1), b1 - b0))
say('isolated single-byte differences (4 equal bytes on both sides), bit-rot check:')
for i in range(4, len(sp) - 4):
    if u35[i] != sp[i] and u35[i - 4:i] == sp[i - 4:i] and u35[i + 1:i + 5] == sp[i + 1:i + 5]:
        say('  %04X  SP-1002 %02X  U35 %02X  (%d bits differ)' % (i, sp[i], u35[i], bin(sp[i] ^ u35[i]).count('1')))


def strings(b):
    return [(m.start(), m.group().decode()) for m in re.finditer(rb'[ -~]{5,}', b)]


for n, b in (('U35', u35), ('SP-1002', sp)):
    say('%s strings (>= 5 printable chars):' % n)
    for a, s in strings(b):
        say('  %04X %r' % (a, s))

# ---- character generator ----
say()
say('# U50 vs character generators')
for n, r in (('80kcgj (Japanese)', cg_jp), ('80kcg (European)', cg_eu)):
    diff = [c for c in range(256) if u50[c * 8:c * 8 + 8] != r[c * 8:c * 8 + 8]]
    runs, s = [], None
    for c in range(257):
        d = c < 256 and c in diff
        if d and s is None:
            s = c
        if not d and s is not None:
            runs.append('%02X' % s if s == c - 1 else '%02X-%02X' % (s, c - 1))
            s = None
    say('%-18s same %3d / 256, differ %3d: %s' % (n, 256 - len(diff), len(diff), ', '.join(runs)))

with open(os.path.join(ROOT, 'analysis/rom_compare.txt'), 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(out) + '\n')

# ---- picture: Japanese CG vs U50 for the codes that differ ----
codes = [c for c in range(256) if u50[c * 8:c * 8 + 8] != cg_jp[c * 8:c * 8 + 8]]
S, GAP, COLS = 4, 10, 16
cw = 8 * S * 2 + GAP + 14
rows = (len(codes) + COLS - 1) // COLS
im = Image.new('RGB', (COLS * cw + 20, rows * (8 * S + 34) + 70), (255, 255, 255))
d = ImageDraw.Draw(im)
d.text((10, 8), '일본판 CG-ROM(80kcgj, 왼쪽 회색) ↔ U50(오른쪽 검정): 다른 글자 %d개' % len(codes), font=font(20), fill=(0, 0, 0))


def glyph(b, c, x0, y0, col):
    for r in range(8):
        for k in range(8):
            if b[c * 8 + r] & (0x80 >> k):
                d.rectangle((x0 + k * S, y0 + r * S, x0 + k * S + S - 1, y0 + r * S + S - 1), fill=col)


for i, c in enumerate(codes):
    row, col = divmod(i, COLS)
    x0, y0 = 10 + col * cw, 50 + row * (8 * S + 34)
    d.text((x0, y0), '%02X' % c, font=font(12), fill=(150, 0, 0))
    glyph(cg_jp, c, x0, y0 + 16, (150, 150, 150))
    glyph(u50, c, x0 + 8 * S + GAP // 2, y0 + 16, (0, 0, 0))
im.save(os.path.join(ROOT, 'analysis/cgrom_compare.png'))
print('wrote analysis/rom_compare.txt, analysis/cgrom_compare.png')
