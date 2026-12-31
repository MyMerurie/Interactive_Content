"""Makes the pictures that Class 8 Maths 4.3 adds to the shared Chapter 4 set, and copies the approved ones it reuses.

Usage:  python tools/render/parallelogram/pack.py <folder with the unpacked Chapter 4 samples>
New:    oval_g, oval_r, oval_y  painted wooden boards for the family picture (green, red, yellow, as in the script)
        hero2                   title picture of Part 2: a green and a red card triangle on the workbench
Needs Pillow and numpy."""
import os
import sys
import glob
import shutil
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

SRC = sys.argv[1]
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
OUT = [os.path.join(ROOT, 'quadrilaterals_t3', p, 'intensive', 'lesson', 'assets', 'img') for p in ('p01', 'p02')]


def find(name, part):
    return glob.glob(os.path.join(SRC, part, 'assets', 'img', name))[0]


def grain(w, h, seed):
    """long soft lines like wood, about -1 to 1"""
    r = np.random.default_rng(seed)
    a = Image.fromarray((r.random((h // 3, max(2, w // 60))) * 255).astype('uint8')).resize((w, h), Image.BICUBIC)
    a = np.asarray(a.filter(ImageFilter.GaussianBlur(1.2)), float) / 127.5 - 1
    return a


def oval(rx, ry, col, seed, k=1.6):
    """an elliptical painted board with a round rim, light from the upper left"""
    rx, ry = int(rx * k), int(ry * k)
    m = 8
    W, H = 2 * (rx + m), 2 * (ry + m)
    y, x = np.mgrid[0:H, 0:W].astype(float)
    x, y = x - W / 2 + .5, y - H / 2 + .5
    q = np.sqrt((x / rx) ** 2 + (y / ry) ** 2)
    g = np.sqrt((x / rx ** 2) ** 2 + (y / ry ** 2) ** 2) / np.maximum(q, 1e-6)
    dist = (1 - q) / np.maximum(g, 1e-9)                                # pixels inside the edge
    rim = 26.0
    nx, ny = x / rx ** 2, y / ry ** 2
    n = np.maximum(np.hypot(nx, ny), 1e-9)
    side = -(nx * -.55 + ny * -.83) / n * -1                            # +1 where the rim faces the light
    u = np.clip(dist / rim, 0, 1)
    slope = np.where(u < .5, np.cos(u * np.pi), -np.sin((u - .5) * np.pi) * .75) * (u < 1)
    light = 1 + .10 * grain(W, H, seed) + .38 * slope * side - .10 * (u < 1)
    light += .05 * (-(x / rx) - (y / ry)) / 2
    rgb = np.clip(np.array(col, float)[None, None] * light[..., None] + 26 * np.clip(slope * side - .55, 0, 1)[..., None], 0, 255)
    a = np.clip(dist + .5, 0, 1) * 255
    return Image.fromarray(np.dstack([rgb, a]).astype('uint8'), 'RGBA')


def card(size, P, col, stripes, seed):
    """a card triangle seen from above: colour, paper grain, light edge"""
    im = Image.new('L', size, 0)
    ImageDraw.Draw(im).polygon(P, fill=255)
    w, h = size
    g = np.random.default_rng(seed).normal(0, 3.2, (h, w))
    base = np.zeros((h, w, 3)) + np.array(col, float)
    if stripes:
        y, x = np.mgrid[0:h, 0:w]
        s = ((x + y) % 74) < 24
        base[s] = base[s] * .62 + 255 * .38 * np.array([.62, .9, .7])
    base = np.clip(base + g[..., None], 0, 255)
    return Image.fromarray(np.dstack([base, np.asarray(im, float)]).astype('uint8'), 'RGBA')


def hero2():
    bg = Image.open(find('bench.webp', '*P03*')).convert('RGBA')
    k = 2
    size = (bg.width * k, bg.height * k)
    bg = bg.resize(size, Image.LANCZOS)
    A, B, C, D = [(x * k, y * k) for x, y in ((1010, 640), (1500, 640), (1690, 300), (1200, 300))]     # the title page shows x from 800 on
    gap = 13 * k
    up = lambda P, dx, dy: [(x + dx, y + dy) for x, y in P]
    green, red = up([A, B, D], -gap, gap * .55), up([C, D, B], gap, -gap * .55)
    for P, col, st, s in ((green, (36, 134, 82), 1, 1), (red, (196, 44, 40), 0, 2)):
        sh = Image.new('L', size, 0)
        ImageDraw.Draw(sh).polygon(up(P, 9 * k, 15 * k), fill=130)
        sh = sh.filter(ImageFilter.GaussianBlur(9 * k))
        bg.paste(Image.new('RGBA', size, (45, 24, 5, 255)), (0, 0), sh)
        e = Image.new('RGBA', size, (0, 0, 0, 0))
        ImageDraw.Draw(e).polygon(up(P, 1.5 * k, 4 * k), fill=tuple(int(c * .55) for c in col) + (255,))
        bg.alpha_composite(e)
        bg.alpha_composite(card(size, P, col, st, s))
    return bg.resize((1920, 1080), Image.LANCZOS).convert('RGB')


def main():
    new = {'oval_g': (oval(560, 330, (46, 140, 88), 3), 'p01'), 'oval_r': (oval(400, 225, (206, 66, 66), 5), 'p01'),
           'oval_y': (oval(165, 165, (247, 200, 48), 7), 'p01'), 'hero2': (hero2(), 'p02')}
    for n, (im, p) in new.items():
        d = OUT[0] if p == 'p01' else OUT[1]
        im.save(os.path.join(d, n + '.webp'), quality=86, method=6)
        print(n, im.size, os.path.getsize(os.path.join(d, n + '.webp')))
    reuse = {'p01': ['bench', 'paper', 'hero', 'rail', 'thin1', 'pin'], 'p02': ['bench', 'paper', 'thin1', 'knob']}
    for p, names in reuse.items():
        for n in names:
            shutil.copy2(find(n + '.webp', '*P03*'), OUT[0] if p == 'p01' else OUT[1])
    for d in OUT:
        shutil.copy2(os.path.join(SRC, 't5', 'assets', 'img', 'card.webp'), d)


main()
