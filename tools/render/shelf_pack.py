"""Makes shelf.webp, the last picture of the CORE package of Class 8 Maths 4.5: a wooden shelf with five slotted stands.

Usage:  python tools/render/shelf_pack.py <lesson/assets/img>
Render first: job(GEOSHELF({spp:200})). The stands are at x = 126, 369, 612, 853 and 1094; a cutout stands at y = 792."""
import os
import sys

from PIL import Image, ImageFilter

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes', 'out', 'geoshelf.png')
p = os.path.join(sys.argv[1], 'shelf.webp')
Image.open(src).convert('RGB').filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(.6)).save(p, quality=84, method=6)
print('shelf.webp', os.path.getsize(p) // 1024, 'KB')
