"""Makes the pictures of the lessons on graphs (Class 9 Maths 2.6) from the renders of scenes/graphdesk.glsl.

Usage:  python tools/render/graph_pack.py <lesson/assets/img>
sheet.webp  the desk with a blank sheet      chalk.webp  the empty chalkboard
ruler.webp  the clear ruler, transparent     hero.webp   title picture
cork.webp   cork board, thread and two pins   hero2.webp  title picture with two points and the line (save it as hero.webp)
pins.webp   the cork board without a thread   card.webp   one blank pinned card, transparent
book.webp   an open blank register            hero3.webp  title picture with pinned cards and threads (save it as hero.webp)
sand.webp   five pebbles on sand              hero4.webp  title picture with the pebbles (save it as hero.webp)
ramp.webp   a gentle and a steep ramp         hero5.webp  title picture with the ramps (save it as hero.webp)
tiles.webp  groups of 1, 3, 5 and 7 tiles
Render first: job(GRAPHDESK({spp:160}));job(GRAPHBOARD({spp:160}));job(GRAPHRULER({spp:160}));job(GRAPHHERO({spp:180}));job(GRAPHCORK({spp:160}));job(GRAPHTWO({spp:180}));job(GRAPHPINS({spp:160}));job(GRAPHCARD({spp:160}));job(GRAPHBOOK({spp:160}));job(GRAPHCLUE({spp:180}));job(GRAPHSAND({spp:120}));job(GRAPHSHORE({spp:120}));job(GRAPHRAMP({spp:120}));job(GRAPHSLOPE({spp:120}));job(GRAPHTILES({spp:120}))"""
import os
import sys

from PIL import Image, ImageEnhance, ImageFilter

out, src = sys.argv[1], os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes', 'out')
for a, n, flip in (('graphdesk', 'sheet', 1), ('graphboard', 'chalk', 0), ('graphruler', 'ruler', 1), ('graphhero', 'hero', 0), ('graphcork', 'cork', 0), ('graphtwo', 'hero2', 0), ('graphpins', 'pins', 0), ('graphcard', 'card', 0),
                   ('graphbook', 'book', 1), ('graphclue', 'hero3', 0), ('graphsand', 'sand', 1), ('graphshore', 'hero4', 0),
                   ('graphramp', 'ramp', 0), ('graphslope', 'hero5', 0), ('graphtiles', 'tiles', 1)):
    f = os.path.join(src, a + '.png')
    if not os.path.exists(f):
        print('not rendered yet:', a)
        continue
    im = Image.open(f)
    if flip:                                                 # light from the upper left, shadows to the lower right
        im = im.transpose(Image.FLIP_TOP_BOTTOM)
    if n in ('ruler', 'card'):
        im = im.convert('RGBA')
        im = im.crop(im.getbbox())
    else:
        im = im.convert('RGB').filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(.6))
        if n in ('sheet', 'hero', 'hero2', 'book'):                           # the paper is plain white, not grey
            im = ImageEnhance.Brightness(im).enhance(1.10)
    p = os.path.join(out, n + '.webp')
    im.save(p, quality=86, method=6)
    print(n, im.size, os.path.getsize(p) // 1024, 'KB')
