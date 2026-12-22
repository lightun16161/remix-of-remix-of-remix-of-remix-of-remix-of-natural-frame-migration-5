"""GGS Cowok before/after haircut poster, 2160x2880. The two photos fill the poster and meet on a slanted gold cut
(BEFORE muted to black-and-white, AFTER in full colour); the top melts into a translucent paper veil that carries
the two Cowok logos keyed off FRAME (src/assets/ggs-cowok-libur-latar-foto.png) with the title under them, and the
gold footer ribbon is lifted from the same frame. Usage: build_before_after_cowok.py OUT BEFORE AFTER (env FRAME, FONTS, NAMA)."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

OUT, BEFORE, AFTER = sys.argv[1:4]
FRAME = os.environ.get('FRAME', 'src/assets/ggs-cowok-libur-latar-foto.png')
FONTS = os.environ.get('FONTS', '/tmp/ba/fonts/')
ART = os.environ.get('JUDUL_ART', 'src/assets/ggs-judul-oldschool.png')   # AI lettering for the title, used when NAMA is OLDSCHOOL
ART_W, ART_Y = 1180, 470
HEAD, TITLE_A, TITLE_B = os.environ.get('NAMA', 'OLDSCHOOL'), 'BEFORE', 'AFTER'
TAG = 'Potong rapi di GGS Barber'
OX = (int(os.environ.get('OX_BEFORE', 170)), int(os.environ.get('OX_AFTER', 80)))   # horizontal crop offset per photo
W, H = 2160, 2880
INK, GOLD, GL, PAPER = (22, 23, 22), (160, 121, 40), (228, 189, 97), (240, 240, 236)
Y0, Y1 = 380, 2580                     # photo band; above Y0 the photos' top edge is stretched and blurred
XT, XB = 1190, 970                     # the cut runs from (XT, 0) to (XB, Y1)
VEIL_Y, VEIL_A = [0, 560, 840, 1010], [.86, .84, .7, 0]   # paper veil behind logos and title, gone before the faces
F = lambda n, s: ImageFont.truetype(FONTS + n + '.ttf', s)

frame = Image.open(FRAME).convert('RGB')
img = Image.new('RGB', (W, H), INK)

def panel(path, width, ox):
    ph = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    k = max(width / ph.width, (Y1 - Y0) / ph.height)
    ph = ph.resize((round(ph.width * k), round(ph.height * k)), Image.LANCZOS)
    ox = min(ox, ph.width - width)
    ph = ph.crop((ox, 0, ox + width, Y1 - Y0))
    full = Image.new('RGB', (width, Y1))
    full.paste(ph.crop((0, 0, width, 60)).resize((width, Y0 + 80)).filter(ImageFilter.GaussianBlur(40)), (0, 0))
    m = Image.new('L', (1, Y1 - Y0), 255)
    for y in range(80): m.putpixel((0, y), round(255 * y / 80))
    full.paste(ph, (0, Y0), m.resize((width, Y1 - Y0)))
    return full

left = panel(BEFORE, XT, OX[0])
left = ImageEnhance.Brightness(ImageEnhance.Contrast(ImageOps.grayscale(left).convert('RGB')).enhance(1.08)).enhance(.88)
right = panel(AFTER, W - XB, OX[1])
right = ImageEnhance.Color(ImageEnhance.Contrast(right).enhance(1.1)).enhance(1.08)
right = right.filter(ImageFilter.UnsharpMask(2, 60, 2))
img.paste(left, (0, 0))
S = 2
m = Image.new('L', (W * S, H * S), 0)
ImageDraw.Draw(m).polygon([(XT * S, 0), (W * S, 0), (W * S, Y1 * S), (XB * S, Y1 * S)], fill=255)
m = m.resize((W, H), Image.LANCZOS)
lay = Image.new('RGB', (W, H)); lay.paste(right, (XB, 0)); img.paste(lay, (0, 0), m)

# gold cut line, drawn under the veil so it fades out towards the logos
ov = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
od.line((XT * S, 0, XB * S, Y1 * S), fill=GL + (255,), width=14 * S)
ov = ov.resize((W, H), Image.LANCZOS); img.paste(ov, (0, 0), ov)

# paper veil at the top, soft shade at the bottom
ys = np.arange(H, dtype=np.float32)
veil = Image.fromarray((np.interp(ys, VEIL_Y, VEIL_A) * 255).astype(np.uint8)[:, None]).resize((W, H))
img.paste(Image.new('RGB', (W, H), PAPER), (0, 0), veil)
shade = np.clip((ys - (Y1 - 560)) / 560, 0, 1) ** 1.5 * .82
img.paste(Image.new('RGB', (W, H), INK), (0, 0), Image.fromarray((shade * 255).astype(np.uint8)[:, None]).resize((W, H)))

# the two logos, keyed off the frame's paper header by darkness
hd = np.asarray(frame.crop((0, 0, W, 570)).convert('L'), dtype=np.float32)
key = Image.fromarray((np.clip((222 - hd) / 170, 0, 1) * 255).astype(np.uint8))
img.paste(Image.new('RGB', (W, 570), (8, 8, 8)), (0, 0), key)

# title under the logos
d = ImageDraw.Draw(img)
if HEAD == 'OLDSCHOOL' and os.path.exists(ART):
    # AI-drawn lettering on white: key the white away, keep black and gold, fit it under the logos
    a = np.asarray(Image.open(ART).convert('RGB'), dtype=np.float32)
    al = np.clip((255 - a.min(axis=2)) / 110, 0, 1)
    rgb = np.clip((a - 255 * (1 - al[..., None])) / np.maximum(al[..., None], .05), 0, 255)
    art = Image.fromarray(np.dstack([rgb, al * 255]).astype(np.uint8), 'RGBA')
    art = art.crop(art.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox())
    art = art.resize((ART_W, round(art.height * ART_W / art.width)), Image.LANCZOS)
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    glow.paste(Image.new('RGBA', art.size, PAPER + (255,)), ((W - ART_W) // 2, ART_Y), art.getchannel('A'))
    glow = glow.filter(ImageFilter.GaussianBlur(26))
    img.paste(glow, (0, 0), glow.getchannel('A').point(lambda v: min(255, int(v * 1.2))))
    img.paste(art, ((W - ART_W) // 2, ART_Y), art)
else:
    hs = 170
    while d.textlength(HEAD, font=F('Poppins-ExtraBoldItalic', hs)) > 1700: hs -= 4
    hf = F('Poppins-ExtraBoldItalic', hs); hw = d.textlength(HEAD, font=hf)
    d.text((W / 2, 725), HEAD, font=hf, fill=INK, anchor='mm')
    d.polygon([(W / 2 - hw / 2 + 10, 837), (W / 2 + hw / 2 + 10, 837), (W / 2 + hw / 2 - 2, 859), (W / 2 - hw / 2 - 2, 859)], fill=GOLD)

# arrow badge on the cut
cy = 1900; cx = round(XT + (XB - XT) * cy / Y1)
d.ellipse((cx - 96, cy - 96, cx + 96, cy + 96), fill=INK, outline=GL, width=8)
d.line((cx - 44, cy, cx + 40, cy), fill=GL, width=14)
d.polygon([(cx + 52, cy), (cx + 12, cy - 36), (cx + 12, cy + 36)], fill=GL)

# slanted labels in the bottom corners of the photos
def label(text, x, y, bg, fg):
    f = F('Poppins-ExtraBoldItalic', 104); w = d.textlength(text, font=f); px, h, sk = 54, 150, 34
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.polygon([(x + sk + 14, y + 14), (x + w + 2 * px + sk + 14, y + 14), (x + w + 2 * px + 14, y + h + 14), (x + 14, y + h + 14)], fill=(0, 0, 0, 150))
    ld.polygon([(x + sk, y), (x + w + 2 * px + sk, y), (x + w + 2 * px, y + h), (x, y + h)], fill=bg + (255,))
    ld.text((x + px + sk / 2 + w / 2, y + h / 2 + 4), text, font=f, fill=fg, anchor='mm')
    img.paste(L, (0, 0), L)
LY = 2170
label(TITLE_A, 90, LY, INK, (240, 240, 236))
aw = d.textlength(TITLE_B, font=F('Poppins-ExtraBoldItalic', 104))
label(TITLE_B, W - 90 - aw - 108 - 34, LY, GL, INK)
d = ImageDraw.Draw(img)

# tagline pill above the footer
f = F('Poppins-SemiBold', 60); tw = d.textlength(TAG, font=f)
d.rounded_rectangle((W / 2 - tw / 2 - 70, 2382, W / 2 + tw / 2 + 70, 2510), radius=64, fill=INK, outline=GL, width=5)
d.text((W / 2, 2448), TAG, font=f, fill=PAPER, anchor='mm')

# footer ribbon from the frame
rm = Image.new('L', (W * S, H * S), 0)
ImageDraw.Draw(rm).polygon([(p[0] * S, p[1] * S) for p in [(200, 2590), (1960, 2590), (2040, 2900), (120, 2900)]], fill=255)
rm = rm.filter(ImageFilter.GaussianBlur(26 * S)).point(lambda v: 255 if v > 127 else 0).resize((W, H), Image.LANCZOS)
img.paste(frame, (0, 0), rm)
img.save(OUT, optimize=True)
