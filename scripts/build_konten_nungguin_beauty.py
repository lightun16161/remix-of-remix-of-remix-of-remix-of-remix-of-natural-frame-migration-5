"""GGS Beauty funny carousel "nanti aku ke store langsung aja", 2160x2880: one photo of the team waiting in front of the
store (seen from behind) fills the slide; the customer's chat line and "Team kita :" sit top-left on a soft dark veil,
and the round sign on the pole gets the real Beauty logo pasted over its glow. No caption at the bottom (the owner
removed it); an optional LABEL brings one back. Usage: build_konten_nungguin_beauty.py OUT PHOTO ["LABEL"]; env FONTS (folder with dmsans.ttf),
LOGO (round Beauty logo, default src/assets/ggs-beauty-logo-papan.png)."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from pertajam_foto import tajam
OUT, PHOTO = sys.argv[1:3]; LABEL = sys.argv[3] if len(sys.argv) > 3 else ''
FONTS = os.environ.get('FONTS', '/tmp/nt/fonts/')
LOGO = os.environ.get('LOGO', os.path.join(HERE, '../src/assets/ggs-beauty-logo-papan.png'))
WHO, SAYS, TEAM = 'Customer :', ['oke kak, nanti aku ke', 'store langsung aja'], 'Team kita :'
W, H = 2160, 2880
ROSE, INK, PAPER, YELLOW = (214, 36, 110), (30, 18, 24), (255, 250, 246), (255, 213, 74)
SIGN = (1480, 380, 2020, 940)        # where to look for the glowing round sign
def F(s, w):
    f = ImageFont.truetype(FONTS + 'dmsans.ttf', s); f.set_variation_by_axes([14, w]); return f
def shadow(img, mask, off, blur, strength):
    m = Image.new('L', (W, H), 0); m.paste(mask, off); m = m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * strength))
    img.paste(Image.new('RGB', (W, H), (0, 0, 0)), (0, 0), m)
img = ImageOps.fit(Image.open(PHOTO).convert('RGB'), (W, H), method=Image.Resampling.LANCZOS)
img = tajam(img, 1.3, 60, 2)
# the real logo over the sign: the blown-out disc is found by brightness, the logo is cut round and gets a soft glow
x0, y0, x1, y1 = SIGN; L = np.asarray(img.crop(SIGN).convert('L').filter(ImageFilter.GaussianBlur(4)))
ys_, xs_ = np.where(L > 205)
if len(xs_) > 20000:
    cx, cy = x0 + float(np.median(xs_)), y0 + float(np.median(ys_))      # centre and radius from the disc's area, so stray glare does not stretch it
    rx = ry = (len(xs_) / np.pi) ** .5 + 8
    lg = Image.open(LOGO).convert('RGB'); n = lg.width; k = .478      # logo ring radius as a share of the file's width
    cm = Image.new('L', (n, n), 0); ImageDraw.Draw(cm).ellipse((n / 2 - n * k, n / 2 - n * k, n / 2 + n * k, n / 2 + n * k), fill=255)
    box = (round(n / 2 - n * k), round(n / 2 - n * k), round(n / 2 + n * k), round(n / 2 + n * k))
    lg, cm = lg.crop(box).resize((round(2 * rx), round(2 * ry)), Image.LANCZOS), cm.crop(box).resize((round(2 * rx), round(2 * ry)), Image.LANCZOS)
    pos = (round(cx - rx), round(cy - ry)); full = Image.new('L', (W, H), 0); full.paste(cm, pos)
    glow = full.filter(ImageFilter.GaussianBlur(46)).point(lambda v: int(v * .75))
    img.paste(Image.new('RGB', (W, H), (255, 236, 244)), (0, 0), glow); img.paste(lg, pos, cm)
    print('sign', round(cx), round(cy), round(rx), round(ry))
else: print('sign not found')
# soft dark veil top-left behind the words
ys = np.arange(H, dtype=np.float32)[:, None]; xs = np.arange(W, dtype=np.float32)[None, :]
v = np.interp(ys, [0, 620, 900], [.62, .45, 0]) * np.interp(xs, [0, 1300, 1700], [1, 1, .15])
b = np.interp(ys, [2480, 2880], [0, .6 if LABEL else 0]) * np.ones_like(xs)
a = np.maximum(v, b)[..., None]
img = Image.fromarray((np.asarray(img, np.float32) * (1 - a) + np.array(INK, np.float32) * a).astype(np.uint8))
def pill(x, cy, text, font, fill, ink, pad=56, hh=62, outline=None):
    w = ImageDraw.Draw(img).textlength(text, font=font); box = (x, cy - hh, x + w + 2 * pad, cy + hh)
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rounded_rectangle(box, radius=hh, fill=255); shadow(img, m, (0, 10), 14, .55)
    d = ImageDraw.Draw(img); d.rounded_rectangle(box, radius=hh, fill=fill, outline=outline, width=5); d.text((x + pad + w / 2, cy), text, font=font, fill=ink, anchor='mm')
    return box
X = 90
pill(X, 150, WHO, F(64, 700), ROSE, (255, 255, 255))
sf = F(92, 700); d = ImageDraw.Draw(img); bw = max(d.textlength(t, font=sf) for t in SAYS) + 130
bub = (X, 250, X + bw, 250 + 118 * len(SAYS) + 80)
m = Image.new('L', (W, H), 0); dm = ImageDraw.Draw(m); dm.rounded_rectangle(bub, radius=64, fill=255); dm.polygon([(X + 70, bub[3] - 4), (X + 170, bub[3] - 4), (X + 60, bub[3] + 70)], fill=255)
shadow(img, m, (0, 12), 18, .6); img.paste(Image.new('RGB', (W, H), PAPER), (0, 0), m); d = ImageDraw.Draw(img)
for i, t in enumerate(SAYS): d.text((X + 65, 250 + 40 + 59 + 118 * i), t, font=sf, fill=INK, anchor='lm')
pill(X, bub[3] + 170, TEAM, F(64, 700), INK, YELLOW, outline=YELLOW)
if LABEL:
    lf = F(84, 800); lw = d.textlength(LABEL, font=lf)
    pill(W / 2 - lw / 2 - 70, 2760, LABEL, lf, YELLOW, INK, pad=70, hh=82)
img.save(OUT, optimize=True)
