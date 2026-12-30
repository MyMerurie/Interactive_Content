"""Makes the lesson pictures of the geoboard package (Class 8 Maths 4.5) from the renders of scenes/geoboard.glsl.

Usage:  python tools/render/geoboard_pack.py <lesson/assets/img>
board.webp  the board from above, transparent     pins.webp  only the pin heads, laid over the rubber bands
hero.webp   title picture                         table.webp the table of the last screen
card.webp   kraft cardboard that repeats without a seam, for cutouts drawn in SVG
Render first: job(GEO({spp:200}));job(GEOHERO({spp:220}));job(GEOTABLE({spp:220}))"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

out, src = sys.argv[1], os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes', 'out')


def save(im, name, q=86):
    p = os.path.join(out, name + '.webp')
    im.save(p, quality=q, method=6)
    print(name, im.size, os.path.getsize(p) // 1024, 'KB')


b = Image.open(os.path.join(src, 'geoboard.png')).convert('RGBA').transpose(Image.FLIP_TOP_BOTTOM)     # light from the upper left, shadows to the lower right
save(b, 'board', 88)
PX = 700 / (.1475 * (35 - .34))                       # pixels between two pins, at the height of the pin heads
m = Image.new('L', (b.width * 4, b.height * 4), 0)
d = ImageDraw.Draw(m)
for i in range(-4, 5):
    for j in range(-4, 5):
        x, y, r = (700 + i * PX) * 4, (700 + j * PX) * 4, .100 * PX * 4
        d.ellipse((x - r, y - r, x + r, y + r), fill=255)
pins = Image.new('RGBA', b.size, (0, 0, 0, 0))
pins.paste(b, (0, 0), m.resize(b.size, Image.LANCZOS))
save(pins, 'pins', 88)
for a, n in (('geohero', 'hero'), ('geotable', 'table')):
    im = Image.open(os.path.join(src, a + '.png')).convert('RGB').filter(ImageFilter.MedianFilter(3)).filter(ImageFilter.GaussianBlur(.6))
    save(im, n, 84)

rng, n = np.random.default_rng(8), 512


def tile_noise(sx, sy):
    """Smooth noise that wraps round at the edges."""
    f = np.fft.fft2(rng.standard_normal((n, n)))
    ky, kx = np.meshgrid(np.fft.fftfreq(n), np.fft.fftfreq(n), indexing='ij')
    z = np.fft.ifft2(f * np.exp(-((kx * sx) ** 2 + (ky * sy) ** 2) * 20)).real
    return z / z.std()


flute = np.sin(np.arange(n) * 2 * np.pi * 32 / n)[None, :]              # the faint waves inside corrugated card
v = 1 + .007 * tile_noise(14, 2.4) + .010 * tile_noise(2.2, 2.2) + .012 * tile_noise(60, 60) + .009 * flute
rgb = np.clip(np.array([216, 172, 122])[None, None] * v[..., None], 0, 255)
speck = tile_noise(1.6, 1.6) > 3.1
rgb[speck] *= .80
save(Image.fromarray(rgb.astype('uint8')), 'card', 82)
