"""GGS Beauty x GGS Barber year-end promo feed, 2160x2880: 30% off all treatments, and Keratin Smoothing for men and women
at half price. Frame (paper header, two-brand footer) comes from build_contact_center_collab.py (above its "# --- content"
marker); the promo price is computed by harga_promo(). Run with COLLAB_DIR holding collab.png, fonts/ (dmsans, playfair,
playfair-italic TTFs) and foto.png; the output path is the first argument."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'build_contact_center_collab.py')).read().split('# --- content')[0])
sys.path.insert(0, HERE)
from harga_promo import harga_promo
from pertajam_foto import tajam
KICKER, PERIOD = 'P R O M O   A K H I R   T A H U N', 'Berlaku sampai 31 Desember 2026'
ALL, ALL_PCT, ALL_FOR = 'All Treatment', 30, 'BEAUTY  &  BARBER   ·   SEMUA TREATMENT'
ITEM, WHO, NORMAL, ITEM_DISKON = ('Keratin', 'Smoothing'), 'C O W O K   &   C E W E K', '750.000', .5
PROMO = harga_promo(NORMAL, ITEM_DISKON)
def tracked(t): return ' '.join(t.replace(' ', '  '))
def pill(box, fill, blur=12, strength=.25, radius=None):
    global d
    m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).rounded_rectangle(box, radius=radius or (box[3] - box[1]) / 2, fill=255)
    shadow(img, m, (0, 10), blur, strength); img.paste(Image.new('RGB', (W, H), fill), (0, 0), m); d = ImageDraw.Draw(img); return m
def grad_text(xy, text, font):
    global d
    w = d.textlength(text, font=font); m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).text(xy, text, font=font, fill=255, anchor='mm')
    shadow(img, m, (8, 12), 10, .18); img.paste(hgrad([ROSE, (190, 70, 70), GOLD], [0, .5, 1], xy[0] - w / 2, xy[0] + w / 2), (0, 0), m); d = ImageDraw.Draw(img)
d = ImageDraw.Draw(img)
kf = F('dmsans', 46, 700); kw = d.textlength(KICKER, font=kf)
d.rounded_rectangle((CX - kw / 2 - 62, 560, CX + kw / 2 + 62, 656), radius=48, fill=INK); d.text((CX, 608), KICKER, font=kf, fill=BLUSH, anchor='mm')
# offer 1: the big percentage beside "Diskon / All Treatment"
pf = F('playfair', 430, 800); pt = f'{ALL_PCT}%'; pw = d.textlength(pt, font=pf)
af = F('playfair-italic', 150, 500); aw = d.textlength(ALL, font=af); df = F('dmsans', 76, 700); dt = tracked('DISKON')
gap = 70; x0 = CX - (pw + gap + aw) / 2
grad_text((x0 + pw / 2, 900), pt, pf)
tx = x0 + pw + gap
d.text((tx, 800), dt, font=df, fill=INK, anchor='lm'); d.line((tx + d.textlength(dt, font=df) + 40, 800, tx + aw, 800), fill=GOLD, width=6)
d.text((tx, 960), ALL, font=af, fill=WINE, anchor='lm')
ff = F('dmsans', 50, 700); fw = d.textlength(ALL_FOR, font=ff)
pill((CX - fw / 2 - 64, 1170, CX + fw / 2 + 64, 1270), ROSE); d.text((CX, 1220), ALL_FOR, font=ff, fill=(255, 255, 255), anchor='mm')
# offer 2: one card, photo on the left and the Keratin Smoothing price on the right
CX0, CY0, CX1, CY1, PX = 120, 1370, 2040, 2340, 900
card = pill((CX0, CY0, CX1, CY1), CARD, 38, .4, 70)
ph = Image.open(DIR + 'foto.png').convert('RGB'); pw_, ph_ = PX - CX0, CY1 - CY0; k = max(pw_ / ph.width, ph_ / ph.height)
ph = tajam(ph.resize((round(ph.width * k), round(ph.height * k)), Image.LANCZOS), 1.0, 60, 2)
top = min(60, ph.height - ph_); ph = ph.crop(((ph.width - pw_) // 2, top, (ph.width - pw_) // 2 + pw_, top + ph_))
pm_ = Image.new('L', (W, H), 0); ImageDraw.Draw(pm_).rectangle((CX0, CY0, PX, CY1), fill=255)
full = Image.new('RGB', (W, H)); full.paste(ph, (CX0, CY0)); img.paste(full, (0, 0), Image.fromarray(np.minimum(np.asarray(pm_), np.asarray(card))))
ring = Image.new('L', (W, H), 0); ImageDraw.Draw(ring).rounded_rectangle((CX0, CY0, CX1, CY1), radius=70, outline=255, width=7)
img.paste(hgrad([(226, 110, 160), (214, 168, 74)], [0, 1], CX0, CX1), (0, 0), ring); d = ImageDraw.Draw(img)
rx = (PX + CX1) // 2
wf = F('dmsans', 40, 700); ww = d.textlength(WHO, font=wf)
d.rounded_rectangle((rx - ww / 2 - 50, CY0 + 80, rx + ww / 2 + 50, CY0 + 164), radius=42, fill=INK); d.text((rx, CY0 + 122), WHO, font=wf, fill=GL, anchor='mm')
tf = F('playfair', 150, 700)
d.text((rx, CY0 + 290), ITEM[0], font=tf, fill=WINE, anchor='mm'); d.text((rx, CY0 + 450), ITEM[1], font=tf, fill=WINE, anchor='mm')
d.line((rx - 300, CY0 + 570, rx - 40, CY0 + 570), fill=ROSE, width=6); d.line((rx + 40, CY0 + 570, rx + 300, CY0 + 570), fill=GOLD, width=6)
d.regular_polygon((rx, CY0 + 570, 18), 4, rotation=45, fill=INK)
nf = F('dmsans', 76, 600); nt = f'Rp {NORMAL}'; nw = d.textlength(nt, font=nf)
d.text((rx, CY0 + 672), nt, font=nf, fill=(130, 118, 118), anchor='mm'); d.line((rx - nw / 2 - 16, CY0 + 676, rx + nw / 2 + 16, CY0 + 676), fill=ROSE, width=8)
grad_text((rx, CY0 + 825), f'Rp {PROMO}', F('dmsans', 170, 800))
# round "50%" badge on the card's top-left corner
bx, by, br = CX0 + 150, CY0 + 50, 170; bm = Image.new('L', (W * 2, H * 2), 0)
ImageDraw.Draw(bm).ellipse(((bx - br) * 2, (by - br) * 2, (bx + br) * 2, (by + br) * 2), fill=255); bm = bm.resize((W, H), Image.LANCZOS)
shadow(img, bm, (0, 14), 20, .45); img.paste(Image.new('RGB', (W, H), ROSE), (0, 0), bm); d = ImageDraw.Draw(img)
d.ellipse((bx - br + 14, by - br + 14, bx + br - 14, by + br - 14), outline=(255, 226, 234), width=5)
d.text((bx, by - 62), 'DISKON', font=F('dmsans', 44, 700), fill=(255, 255, 255), anchor='mm')
d.text((bx, by + 34), f'{round(ITEM_DISKON * 100)}%', font=F('playfair', 150, 800), fill=(255, 255, 255), anchor='mm')
# period above the footer
ef = F('dmsans', 52, 700); ew = d.textlength(PERIOD, font=ef)
pill((CX - ew / 2 - 64, 2374, CX + ew / 2 + 64, 2470), INK); d.text((CX, 2422), PERIOD, font=ef, fill=GL, anchor='mm')
# the footer again on top, so its medallion sits over the period pill
shadow(img, med, (0, 12), 22, .45); img.paste(base, (0, 0), Image.fromarray(np.maximum(np.asarray(both), np.asarray(med))))
img.save(sys.argv[1] if len(sys.argv) > 1 else DIR + 'promo-keratin.png', optimize=True)
