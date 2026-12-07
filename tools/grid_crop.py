# -*- coding: utf-8 -*-
"""Crop part of a photo with a coordinate grid, to read off part positions for data/bom.csv.

    python tools/grid_crop.py PHOTO OUT.jpg X0 Y0 X1 Y1

Coordinates are pixels of the photo AFTER EXIF rotation (the camera stores the
board photos rotated 180 degrees; PIL needs ImageOps.exif_transpose to match
what image viewers show). Red lines every 200 px with labels, yellow every 50 px.
"""
import sys

from PIL import Image, ImageDraw, ImageFont, ImageOps

src, out = sys.argv[1], sys.argv[2]
x0, y0, x1, y1 = map(int, sys.argv[3:7])
im = ImageOps.exif_transpose(Image.open(src)).convert('RGB').crop((x0, y0, x1, y1))
d = ImageDraw.Draw(im)
f = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 22)
for x in range((x0 // 50 + 1) * 50, x1, 50):
    major = x % 200 == 0
    d.line((x - x0, 0, x - x0, im.height), fill=(255, 0, 0) if major else (255, 255, 0), width=2 if major else 1)
    if major:
        d.text((x - x0 + 3, 3), str(x), font=f, fill=(255, 0, 0), stroke_width=2, stroke_fill=(0, 0, 0))
for y in range((y0 // 50 + 1) * 50, y1, 50):
    major = y % 200 == 0
    d.line((0, y - y0, im.width, y - y0), fill=(255, 0, 0) if major else (255, 255, 0), width=2 if major else 1)
    if major:
        d.text((3, y - y0 + 3), str(y), font=f, fill=(255, 0, 0), stroke_width=2, stroke_fill=(0, 0, 0))
im.save(out, quality=90)
