"""GGS Beauty x GGS Barber "Akustik Malam Natal" event feed, 2160x2880: one dark stage photo fills the whole poster;
the brand row is keyed off the collab paper header and recoloured for the dark photo, and the two-brand footer comes
from build_contact_center_collab.py (above its "# --- content" marker). On top: a big yellow title, the date, the
hours and the performer. Run with COLLAB_DIR holding collab.png, fonts/ (dmsans, anton, yellowtail TTFs) and the
PHOTO file; the output path is the first argument."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'build_contact_center_collab.py')).read().split('# --- content')[0])
sys.path.insert(0, HERE)
from pertajam_foto import tajam
KICKER, TITLE, SCRIPT = 'L I V E   M U S I C', 'AKUSTIK', 'Malam Natal'
DATE, TIME, WITH = 'Jumat, 25 Desember 2026', '18.00 – selesai', 'Bersama Si Mata Kaca'
PHOTO = 'bg.png'
PERSON, P_W, P_TOP = os.environ.get('PERSON'), 1260, 1430     # optional cut-out performer (RGBA): width and top row; pills then move onto the chest
YELLOW, NIGHT = (255, 205, 40), (14, 12, 12)
ART = os.environ.get('JUDUL_ART', os.path.join(HERE, '../src/assets/ggs-judul-akustik-malam-natal.png'))   # AI lettering of both title lines (transparent PNG); set JUDUL_ART='' for the font title
ART_W, ART_Y = 1720, 740
HDR = 520                                    # the brand row (logos, wordmarks) sits above this line, straight on the photo
p = Image.open(DIR + PHOTO).convert('RGB'); k = max(W / p.width, H / p.height)
p = tajam(p.resize((round(p.width * k), round(p.height * k)), Image.LANCZOS), 1.0, 60, 2)
p = p.crop(((p.width - W) // 2, p.height - H, (p.width - W) // 2 + W, p.height))
# darken behind the brand row and the words so they read on any photo
sh = np.interp(ys, [0, HDR, 1900, 2300, H], [.78, .62, .5, 0, 0])[:, None, None]
p = Image.fromarray((np.asarray(p, np.float32) * (1 - sh) + np.array(NIGHT, np.float32) * sh).astype(np.uint8))
hdr = base.crop((0, 0, W, HDR - 10)); img.paste(p, (0, 0))
if PERSON:
    m = Image.open(PERSON).convert('RGBA'); m = m.resize((P_W, round(m.height * P_W / m.width)), Image.LANCZOS)
    a = m.getchannel('A'); pos = (CX - P_W // 2, P_TOP)
    shadow(img, a, pos, 60, .75, (0, 0, 0)); img.paste(tajam(m.convert('RGB'), 1.2, 50, 2), pos, a.filter(ImageFilter.GaussianBlur(1)))
# brand row keyed off BASE's paper header: the round Beauty badge as a disc, the rest by darkness and recoloured for the dark photo
L = np.asarray(hdr.convert('L'), np.float32); key = np.clip((228 - L) / 130, 0, 1)
xs = np.arange(W)[None, :]; yy = np.arange(HDR - 10)[:, None]
for x0, x1, y0, y1, col in ((560, 1045, 150, 386, (240, 62, 128)), (1045, 1110, 150, 400, GL), (1110, 1620, 150, 372, (255, 250, 244)),
                            (700, 1500, 386, 440, (255, 226, 234)), (1620, W, 100, HDR - 10, (255, 250, 244))):
    reg = key * ((xs >= x0) & (xs < x1) & (yy >= y0) & (yy < y1))
    img.paste(Image.new('RGB', (W, HDR - 10), col), (0, 0), Image.fromarray((reg * 255).astype(np.uint8)))
bx = np.where((key[:, :560] > .5).any(0))[0]; by = np.where((key[:, :560] > .5).any(1))[0]
bc, br = ((bx[0] + bx[-1]) // 2, (by[0] + by[-1]) // 2), (bx[-1] - bx[0]) // 2 + 2
disc = Image.new('L', (W * 2, (HDR - 10) * 2), 0)
ImageDraw.Draw(disc).ellipse(((bc[0] - br) * 2, (bc[1] - br) * 2, (bc[0] + br) * 2, (bc[1] + br) * 2), fill=255)
disc = disc.resize((W, HDR - 10), Image.LANCZOS); full = Image.new('L', (W, H), 0); full.paste(disc, (0, 0))
shadow(img, full, (0, 8), 26, .7, (0, 0, 0)); img.paste(hdr, (0, 0), disc)
shadow(img, both, (0, -10), 30, .5, (0, 0, 0)); shadow(img, med, (0, 12), 22, .5, (0, 0, 0))
img.paste(base, (0, 0), Image.fromarray(np.maximum(np.asarray(both), np.asarray(med))))
d = ImageDraw.Draw(img)
def F2(name, s): return ImageFont.truetype(FONTS + name + '.ttf', s)
def glow(draw_fn, off, blur, strength):
    m = Image.new('L', (W, H), 0); draw_fn(ImageDraw.Draw(m)); shadow(img, m, off, blur, strength, (0, 0, 0)); return m
kf = F('dmsans', 50, 700); d.text((CX, 660), KICKER, font=kf, fill=GL, anchor='mm')
kw = d.textlength(KICKER, font=kf)
d.line((CX - kw / 2 - 260, 660, CX - kw / 2 - 50, 660), fill=ROSE, width=6); d.line((CX + kw / 2 + 50, 660, CX + kw / 2 + 260, 660), fill=GL, width=6)
ts = 620
while d.textlength(TITLE, font=F2('anton', ts)) > 1860: ts -= 6
tf = F2('anton', ts)
TY, SY, PY, WY = (930, 1235, 2335, 2462) if PERSON else (1010, 1370, 1650, 1830)
if PERSON: ts = 540; tf = F2('anton', ts)
if ART and os.path.exists(ART):
    art = Image.open(ART).convert('RGBA'); art = art.resize((ART_W, round(art.height * ART_W / art.width)), Image.LANCZOS)
    am = Image.new('L', (W, H), 0); am.paste(art.getchannel('A'), (CX - ART_W // 2, ART_Y))
    shadow(img, am, (12, 16), 12, .9, (0, 0, 0)); img.paste(art, (CX - ART_W // 2, ART_Y), art); d = ImageDraw.Draw(img)
else:
    glow(lambda g: g.text((CX, TY), TITLE, font=tf, fill=255, anchor='mm'), (14, 18), 10, .9)
    ImageDraw.Draw(img).text((CX, TY), TITLE, font=tf, fill=YELLOW, anchor='mm')
    sf = F2('yellowtail', 330)
    glow(lambda g: g.text((CX, SY), SCRIPT, font=sf, fill=255, anchor='mm', stroke_width=14), (8, 12), 8, .95)
    d = ImageDraw.Draw(img); d.text((CX, SY), SCRIPT, font=sf, fill=(255, 250, 244), anchor='mm', stroke_width=14, stroke_fill=NIGHT)
    d.text((CX, SY), SCRIPT, font=sf, fill=(255, 250, 244), anchor='mm')
# date and hours side by side, performer underneath
pf = F('dmsans', 62, 700); dw, tw = d.textlength(DATE, font=pf), d.textlength(TIME, font=pf); gap, pad, y = 40, 64, PY
x = CX - (dw + tw + 4 * pad + gap) / 2
for text, w_, fill, ink in ((DATE, dw, YELLOW, NIGHT), (TIME, tw, ROSE, (255, 255, 255))):
    box = (x, y - 68, x + w_ + 2 * pad, y + 68)
    glow(lambda g: g.rounded_rectangle(box, radius=68, fill=255), (0, 10), 14, .6)
    d = ImageDraw.Draw(img); d.rounded_rectangle(box, radius=68, fill=fill); d.text((x + pad + w_ / 2, y), text, font=pf, fill=ink, anchor='mm')
    x += w_ + 2 * pad + gap
wf = F('dmsans', 66, 700)
ww = d.textlength(WITH, font=wf); wb = (CX - ww / 2 - 60, WY - 62, CX + ww / 2 + 60, WY + 62)
glow(lambda g: g.rounded_rectangle(wb, radius=62, fill=255), (0, 10), 14, .6)
ImageDraw.Draw(img).rounded_rectangle(wb, radius=62, fill=NIGHT)
ImageDraw.Draw(img).text((CX, WY), WITH, font=wf, fill=(255, 250, 244), anchor='mm')
img.save(sys.argv[1] if len(sys.argv) > 1 else DIR + 'akustik-natal.png', optimize=True)
