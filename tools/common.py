# -*- coding: utf-8 -*-
"""Shared helpers: reference photo, BOM rows, block colours.

All coordinates in data/bom.csv are pixels of the reference photo
photos/20261207_190744.jpg after EXIF rotation (4000x3000, edge connector CN1
on the right, power input at the bottom).
"""
import csv
import os

from PIL import Image, ImageOps, ImageFont

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
REF_PHOTO = 'photos/20261207_190744.jpg'
CROP = (250, 400, 3850, 2900)   # board area of the reference photo
FONT = 'C:/Windows/Fonts/malgunbd.ttf'

# block key -> (Korean label, RGB)
BLK = {
    'cpu':  ('CPU / 버스 버퍼', (255, 80, 80)),
    'dec':  ('주소 디코드', (255, 160, 0)),
    'rom':  ('ROM (M-ROM · CG-ROM)', (255, 0, 255)),
    'ram':  ('메인 DRAM 48KB + 주소 MUX', (60, 140, 255)),
    'vram': ('VRAM 1KB + 주소 MUX', (0, 220, 255)),
    'vid':  ('비디오 (문자 발생·도트 출력)', (170, 120, 255)),
    'tim':  ('클럭 / 타이밍 / 리셋', (255, 240, 0)),
    'io':   ('I/O (키보드·카세트·사운드)', (0, 230, 90)),
    'exp':  ('확장 버스', (200, 200, 200)),
    'pwr':  ('전원', (255, 255, 255)),
    'mod':  ('개조로 추가된 부분', (255, 60, 160)),
    'unk':  ('역할 미확인', (150, 150, 150)),
}


def font(size):
    return ImageFont.truetype(FONT, size)


def rows():
    with open(os.path.join(ROOT, 'data/bom.csv'), encoding='utf-8') as f:
        return [r for r in csv.DictReader(f)]


def box(r):
    return tuple(int(r[k]) for k in ('x0', 'y0', 'x1', 'y1'))


def ref_image(scale):
    """Reference photo, upright, cropped to the board, scaled; plus a mapper for bom coords."""
    im = ImageOps.exif_transpose(Image.open(os.path.join(ROOT, REF_PHOTO))).convert('RGB')
    im = im.crop(CROP)
    im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)

    def m(b):
        x0, y0, x1, y1 = b
        return ((x0 - CROP[0]) * scale, (y0 - CROP[1]) * scale,
                (x1 - CROP[0]) * scale, (y1 - CROP[1]) * scale)
    return im, m


def chip_key(ref):
    """U1 < U2 < ... < U10, then other refs alphabetically."""
    head = ref.rstrip('0123456789')
    num = ref[len(head):]
    return (head != 'U', head, int(num) if num else 0)
