"""GGS Cowok before/after haircut poster, 2160x2880: the Cowok header and gold footer ribbon are lifted from FRAME
(src/assets/ggs-cowok-libur-latar-foto.png), the two photos meet on a slanted gold cut, BEFORE is muted to
black-and-white and AFTER keeps full colour. Usage: build_before_after_cowok.py OUT BEFORE AFTER (env FRAME, FONTS)."""
import os, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

OUT, BEFORE, AFTER = sys.argv[1:4]
FRAME = os.environ.get('FRAME', 'src/assets/ggs-cowok-libur-latar-foto.png')
FONTS = os.environ.get('FONTS', '/tmp/ba/fonts/')
KICKER, HEAD, TITLE_A, TITLE_B = 'P E R B E D A A N   P O T O N G A N', os.environ.get('NAMA', 'OLDSCHOOL'), 'BEFORE', 'AFTER'   # KICKER and HEAD sit in the header between the logos
TAG = 'Potong rapi di GGS Barber'
OX = (int(os.environ.get('OX_BEFORE', 70)), int(os.environ.get('OX_AFTER', 30)))   # horizontal crop offset per photo
W, H = 2160, 2880
INK, GOLD, GL, PAPER = (22, 23, 22), (160, 121, 40), (228, 189, 97), (240, 240, 236)
Y0, Y1 = 580, 2580                     # photo band, straight under the header
XT, XB = 1190, 970                     # the cut runs from (XT, Y0) to (XB, Y1)
F = lambda n, s: ImageFont.truetype(FONTS + n + '.ttf', s)

frame = Image.open(FRAME).convert('RGB')
img = Image.new('RGB', (W, H), INK)
img.paste(frame.crop((0, 0, W, 575)), (0, 0))
d = ImageDraw.Draw(img)
d.rectangle((120, 575, 2040, 580), fill=GOLD)
d.text((W / 2, 205), KICKER, font=F('Poppins-SemiBold', 46), fill=GOLD, anchor='mm')
hs = 168
while d.textlength(HEAD, font=F('Poppins-ExtraBoldItalic', hs)) > 1140: hs -= 4      # the cut name must fit between the logos
hf = F('Poppins-ExtraBoldItalic', hs); hw = d.textlength(HEAD, font=hf)
d.text((W / 2, 335), HEAD, font=hf, fill=INK, anchor='mm')
d.polygon([(W / 2 - hw / 2 + 10, 436), (W / 2 + hw / 2 + 10, 436), (W / 2 + hw / 2 - 2, 458), (W / 2 - hw / 2 - 2, 458)], fill=GOLD)

def panel(path, width, ox):
    ph = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    k = max(width / ph.width, (Y1 - Y0) / ph.height)
    ph = ph.resize((round(ph.width * k), round(ph.height * k)), Image.LANCZOS)
    ox = min(ox, ph.width - width)
    return ph.crop((ox, 0, ox + width, Y1 - Y0))

left = panel(BEFORE, XT, OX[0])
left = ImageEnhance.Brightness(ImageEnhance.Contrast(ImageOps.grayscale(left).convert('RGB')).enhance(1.08)).enhance(.88)
right = panel(AFTER, W - XB, OX[1])
right = ImageEnhance.Color(ImageEnhance.Contrast(right).enhance(1.1)).enhance(1.08)
right = right.filter(ImageFilter.UnsharpMask(2, 60, 2))
img.paste(left, (0, Y0))
S = 2
m = Image.new('L', (W * S, H * S), 0)
ImageDraw.Draw(m).polygon([(XT * S, Y0 * S), (W * S, Y0 * S), (W * S, Y1 * S), (XB * S, Y1 * S)], fill=255)
m = m.resize((W, H), Image.LANCZOS)
lay = Image.new('RGB', (W, H)); lay.paste(right, (XB, Y0)); img.paste(lay, (0, 0), m)

# soft shade at the top and bottom of the photos so labels and footer sit cleanly
sh = Image.new('L', (1, H), 0)
for y in range(Y0, Y1):
    t = max(0, 1 - (y - Y0) / 260) * .45 + max(0, (y - (Y1 - 520)) / 520) ** 1.5 * .8
    sh.putpixel((0, y), round(min(1, t) * 255))
img.paste(Image.new('RGB', (W, H), INK), (0, 0), sh.resize((W, H)))

# gold cut line with a round "VS"-style arrow badge
ov = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
od.line((XT * S, Y0 * S, XB * S, Y1 * S), fill=GL + (255,), width=14 * S)
ov = ov.resize((W, H), Image.LANCZOS); img.paste(ov, (0, 0), ov)
d = ImageDraw.Draw(img)
cx, cy = (XT + XB) // 2, (Y0 + Y1) // 2 + 380
d.ellipse((cx - 96, cy - 96, cx + 96, cy + 96), fill=INK, outline=GL, width=8)
d.line((cx - 44, cy, cx + 40, cy), fill=GL, width=14)
d.polygon([(cx + 52, cy), (cx + 12, cy - 36), (cx + 12, cy + 36)], fill=GL)

# slanted labels
def label(text, x, y, bg, fg):
    f = F('Poppins-ExtraBoldItalic', 104); w = d.textlength(text, font=f); px, h, sk = 54, 150, 34
    L = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(L)
    ld.polygon([(x + sk + 14, y + 14), (x + w + 2 * px + sk + 14, y + 14), (x + w + 2 * px + 14, y + h + 14), (x + 14, y + h + 14)], fill=(0, 0, 0, 150))
    ld.polygon([(x + sk, y), (x + w + 2 * px + sk, y), (x + w + 2 * px, y + h), (x, y + h)], fill=bg + (255,))
    ld.text((x + px + sk / 2 + w / 2, y + h / 2 + 4), text, font=f, fill=fg, anchor='mm')
    img.paste(L, (0, 0), L)
label(TITLE_A, 90, Y0 + 70, INK, (240, 240, 236))
aw = d.textlength(TITLE_B, font=F('Poppins-ExtraBoldItalic', 104))
label(TITLE_B, W - 90 - aw - 108 - 34, Y0 + 70, GL, INK)
d = ImageDraw.Draw(img)

# tagline pill above the footer
f = F('Poppins-SemiBold', 60); tw = d.textlength(TAG, font=f)
d.rounded_rectangle((W / 2 - tw / 2 - 70, 2372, W / 2 + tw / 2 + 70, 2500), radius=64, fill=INK, outline=GL, width=5)
d.text((W / 2, 2438), TAG, font=f, fill=PAPER, anchor='mm')

# footer ribbon from the frame
rm = Image.new('L', (W * S, H * S), 0)
ImageDraw.Draw(rm).polygon([(p[0] * S, p[1] * S) for p in [(200, 2590), (1960, 2590), (2040, 2900), (120, 2900)]], fill=255)
rm = rm.filter(ImageFilter.GaussianBlur(26 * S)).point(lambda v: 255 if v > 127 else 0).resize((W, H), Image.LANCZOS)
img.paste(frame, (0, 0), rm)
img.save(OUT, optimize=True)
