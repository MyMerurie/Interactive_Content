"""Turns a rendered PNG into a lesson picture: trims the empty edge, resizes and saves WebP (CLAUDE.md, Section 3.3).

Usage:  python tools/render/pack.py <render.png> <lesson/assets/img/name.webp> --width 840 [--full]
        --full keeps the whole frame, for backgrounds. Without it the transparent edge is trimmed.
Needs `pip install pillow`."""
import argparse
import os

from PIL import Image

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('png')
ap.add_argument('webp')
ap.add_argument('--width', type=int, required=True)
ap.add_argument('--full', action='store_true')
a = ap.parse_args()
im = Image.open(a.png).convert('RGB' if a.full else 'RGBA')
if not a.full:
    im = im.crop(im.getbbox())
if a.width > im.width:
    print('WARNING the render is only %d px wide: render it larger instead of enlarging it' % im.width)
im = im.resize((a.width, round(im.height * a.width / im.width)), Image.LANCZOS)
im.save(a.webp, quality=86, method=6)
print('%s %dx%d %d KB' % (a.webp, im.width, im.height, os.path.getsize(a.webp) // 1024))
