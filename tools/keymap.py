# -*- coding: utf-8 -*-
"""Key matrix -> display code map of the U35 monitor (same table as SP-1002).

    python tools/keymap.py  ->  analysis/keymap.md

Decoding (U35 0A50 scan, 08CA lookup):
  scan: row r = 0..9 written to $E000, column bits read from $E001 (active low),
        key index C = r*16 + bit (highest pressed bit)
  table at 0AC9: per row 16 bytes = 8 normal codes (bit 0-7) + 8 SHIFT codes
  Hangul/kana mode (flag 1170 set, no SHIFT): code = table[0xA0 + r*8 + bit]
Key names are MAME's mz80k matrix (src/mame/sharp/mz80.cpp INPUT_PORTS mz80k).
Display codes are named via the monitor's display->ASCII table at 0CC6 and the
control codes handled by the monitor.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rom = open(os.path.join(ROOT, 'rom/U35_M-ROM_V4.bin'), 'rb').read()
TAB, D2A = 0x0AC9, 0x0CC6

MAME = [
    ['1', '3', '5', '7', '9', '-', 'G2', 'G4'],
    ['2', '4', '6', '8', '0', 'G1', 'G3', 'G5'],
    ['Q', 'E', 'T', 'U', 'O', '=', 'G7', 'G9'],
    ['W', 'R', 'Y', 'I', 'P', 'G6', 'G8', 'G10'],
    ['A', 'D', 'G', 'J', 'L', 'QUOTE(£)', 'G12', 'G14'],
    ['S', 'F', 'H', 'K', ';', 'G11', 'G13', 'G15'],
    ['Z', 'C', 'B', 'M', '.', 'SML CAP', 'G17', 'G19'],
    ['X', 'V', 'N', ',', '/', 'G16', 'G18', 'G20'],
    ['L Shift', 'Del/Ins', '-', 'Right/Left', 'CR', 'R Shift', 'G22', 'G24'],
    ['Clr/Home', 'Space', 'Down/Up', 'Break', '-', 'G21', 'G23', 'G25'],
]
CTRL = {0xC0: 'scroll?', 0xC1: 'cursor down', 0xC2: 'cursor up', 0xC3: 'cursor right', 0xC4: 'cursor left',
        0xC5: 'HOME', 0xC6: 'CLR', 0xC7: 'DEL', 0xC8: 'INST', 0xC9: 'Hangul/kana mode', 0xCA: '(CA)',
        0xCB: 'BREAK', 0xCD: 'CR'}
# monitor actions when the key is pressed while BREAK is held (U35 08A6-0858)
WITH_BREAK = {0xD1: 'toggle flag 103B', 0xD3: 'key click on/off', 0xD7: 'screen hardcopy to printer',
              0xDC: 'erase to end of line'}


def name(c):
    if c in CTRL:
        return '`%02X` %s' % (c, CTRL[c])
    a = rom[D2A + c] if D2A + c < len(rom) and c < 0xE0 else 0
    if 0x20 < a < 0x7F:
        return '`%02X` %s' % (c, a == 0x7C and '\\|' or chr(a))
    if c == 0x00:
        return '`00` space'
    return '`%02X`' % c


rows = ['| 키 (MAME) | 행·비트 | 일반 | SHIFT | 한글 모드 | BREAK + 키 |', '| --- | --- | --- | --- | --- | --- |']
for r in range(10):
    for b in range(8):
        k = MAME[r][b]
        if k == '-' or k.startswith('G') and len(k) <= 3 and k[1:].isdigit():
            pass
        n = rom[TAB + r * 16 + b]
        s = rom[TAB + r * 16 + 8 + b]
        h = rom[TAB + 0xA0 + r * 8 + b]
        wb = ', '.join(WITH_BREAK[c] for c in (n, s) if c in WITH_BREAK)
        rows.append('| %s | %d·%d | %s | %s | %s | %s |' % (k, r, b, name(n), name(s), '`%02X`' % h, wb))
out = os.path.join(ROOT, 'analysis', 'keymap.md')
open(out, 'w', encoding='utf-8', newline='\n').write(
    '# U35 키 코드 표 (tools/keymap.py 생성)\n\n한글 모드 열은 표시 코드입니다. 화면 글자는 U50 글꼴의 해당 코드 (docs/08 참고).\n\n' + '\n'.join(rows) + '\n')
for line in rows:
    if any(x in line for x in ('BREAK +', 'toggle', 'click', 'hardcopy', 'erase', 'Hangul')):
        print(line)
print('-> analysis/keymap.md')
