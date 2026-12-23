"""Builds responsive AVIF/WebP from the Pexels originals. Only ever downsizes.
usage: python3 -I scripts/images.py <folder with the original ID.jpg files>
Needs Pillow and numpy."""
import sys, os
import numpy as np
from PIL import Image, ImageFilter, ImageEnhance
src, root = sys.argv[1], os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
out = f'{root}/public/img'

def save(im, name, widths):
    for w in widths:
        assert w <= im.width, (name, w, im.width)
        r = im if w == im.width else im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        r.save(f'{out}/{name}-{w}.avif', quality=62, speed=4)
        r.save(f'{out}/{name}-{w}.webp', quality=82, method=6)

def grade(im, sat, con, bri=1.0):
    im = ImageEnhance.Brightness(im).enhance(bri)
    im = ImageEnhance.Contrast(im).enhance(con)
    return ImageEnhance.Color(im).enhance(sat)

def smooth_edge(c):
    """Rounds off the stair steps in the mask. Pixels inside the cookie are not touched."""
    a = c.getchannel('A')
    soft = a.filter(ImageFilter.GaussianBlur(3)).point(lambda v: max(0, min(255, int((v - 140) * 2.4 + 128))))
    # give rim pixels the colour of the nearby crumb, so a notch that fills in is not black
    px = np.asarray(c, dtype=np.float32)
    rgb, al = px[..., :3], px[..., 3]
    w = np.where(al > 250, 1.0, 0.0)
    blur = lambda x: np.asarray(Image.fromarray(x.astype(np.uint8)).filter(ImageFilter.GaussianBlur(5)), dtype=np.float32)
    num, den = blur(rgb * w[..., None]), blur(w * 255)[..., None] / 255
    fill = np.where(den > 0.02, num / np.maximum(den, 0.02), rgb)
    out = Image.fromarray(np.where((al < 200)[..., None], fill.clip(0, 255), rgb).astype(np.uint8), 'RGB').convert('RGBA')
    out.putalpha(soft)
    return out

# cut-out (made once by scripts/cutout.py): smoothed mask, gentle warm grade
c = smooth_edge(Image.open(f'{root}/scripts/cookie-cutout.webp').convert('RGBA'))
a = c.getchannel('A')
rgb = grade(c.convert('RGB'), 1.14, 1.08, 1.02).filter(ImageFilter.UnsharpMask(1.4, 45, 2))
c = rgb.convert('RGBA'); c.putalpha(a)
save(c, 'cookie', [600, 900, 1400, 1800, c.width])

# soft shadow taken from the real silhouette: tight contact + wide ambient
S = 800
sa = a.resize((S, round(S * a.height / a.width)), Image.LANCZOS)
pad = 120
canvas = Image.new('L', (S + 2 * pad, sa.height + 2 * pad), 0)
def layer(blur, k):
    l = Image.new('L', canvas.size, 0); l.paste(sa, (pad, pad))
    return l.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * k))
from PIL import ImageChops
sh = ImageChops.screen(layer(7, .34), layer(38, .46))
s = Image.new('RGBA', canvas.size, (38, 16, 4, 0)); s.putalpha(sh)
s.save(f'{out}/shadow.webp', quality=80, method=6)
print('cookie', c.size, 'shadow pad ratio', pad / S)

m = Image.open(f'{src}/40864564.jpg').convert('RGB')
save(grade(m.crop((0, 1900, 4000, 4150)), 1.05, 1.04), 'macro-wide', [960, 1600, 2560, 3200, 3840, 4000])
save(grade(m.crop((0, 0, 4000, 6000)), 1.05, 1.04), 'macro-tall', [640, 960, 1440, 2160])
save(grade(Image.open(f'{src}/11154964.jpg').convert('RGB').crop((0, 850, 4160, 6050)), 1.08, 1.04, 1.05), 'chunk', [640, 960, 1440, 2160, 2880])
r = Image.open(f'{src}/13815328.jpg').convert('RGB')
save(r.crop((550, 0, 2950, 3000)), 'warm', [640, 960, 1440, 2160, 2400])
