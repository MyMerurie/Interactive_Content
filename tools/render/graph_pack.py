"""Makes the pictures of the lessons on graphs (Class 9 Maths 2.6) from the renders of scenes/graphdesk.glsl.

Usage:  python tools/render/graph_pack.py <lesson/assets/img>
sheet.webp  the desk with a blank sheet      chalk.webp  the empty chalkboard
ruler.webp  the clear ruler, transparent     hero.webp   title picture
Render first: job(GRAPHDESK({spp:160}));job(GRAPHBOARD({spp:160}));job(GRAPHRULER({spp:160}));job(GRAPHHERO({spp:180}))"""
import os
import sys

from PIL import Image, ImageEnhance, ImageFilter

out, src = sys.argv[1], os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes', 'out')
for a, n, flip in (('graphdesk', 'sheet', 1), ('graphboard', 'chalk', 0), ('graphruler', 'ruler', 1), ('graphhero', 'hero', 0)):
    f = os.path.join(src, a + '.png')
    if not os.path.exists(f):
        print('not rendered yet:', a)
        continue
    im = Image.open(f)
    if flip:                                                 # light from the upper left, shadows to the lower right
        im = im.transpose(Image.FLIP_TOP_BOTTOM)
    if n == 'ruler':
        im = im.convert('RGBA')
        im = im.crop(im.getbbox())
    else:
        im = im.convert('RGB').filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(.6))
        if n in ('sheet', 'hero'):                           # the paper is plain white, not grey
            im = ImageEnhance.Brightness(im).enhance(1.10)
    p = os.path.join(out, n + '.webp')
    im.save(p, quality=86, method=6)
    print(n, im.size, os.path.getsize(p) // 1024, 'KB')
