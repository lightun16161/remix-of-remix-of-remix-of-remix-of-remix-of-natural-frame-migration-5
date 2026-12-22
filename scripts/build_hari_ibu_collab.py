"""GGS Beauty x GGS Barber "Selamat Hari Ibu" greeting poster, 2160x2880: title and a line of thanks on a
paper veil that melts into one full-bleed natural photo (a mother at home with her daughter and son), signed by both
brands, under the lifted header and two-brand footer
(build_contact_center_collab.py above its "# --- content" marker).
Run with COLLAB_DIR holding collab.png (the libur collab poster), fonts/ (playfair, playfair-italic, dmsans, righteous)
and the PHOTO file; the output path is the first argument."""
import os, sys
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build_contact_center_collab.py')).read().split('# --- content')[0])
KICKER, LEAD, TITLE = '2 2   D E S E M B E R   2 0 2 6', 'Selamat', 'Hari Ibu'
SUB = 'Terima kasih, Ibu, untuk cinta yang tak pernah habis'
SIGN = 'Dari keluarga GGS Beauty & GGS Barber'
PHOTO, PHOTO_CY = 'ibu.png', .5            # photo file in COLLAB_DIR and its vertical centering (0 top, 1 bottom)
PHOTO_DY = 400                                 # pixels the photo is moved down
VEIL, VEIL_A = [0, .38, .455, .505, 1], [1, .93, .6, 0, 0]     # paper strength down the poster (fraction of height, opacity)
# full-bleed natural photo: paper (with the lifted header) on top melts into the photo behind the title, footer re-laid over it
p = Image.open(DIR + PHOTO).convert('RGB'); k = max(W / p.width, H / p.height)
p = p.resize((round(p.width * k), round(p.height * k)), Image.LANCZOS)
ox, oy = (p.width - W) // 2, round((p.height - H) * PHOTO_CY); p = p.crop((ox, oy, ox + W, oy + H))
if PHOTO_DY:                                   # push the family below the title; the gap above is the photo's own top strip, blurred, under the veil
    q = p.crop((0, 0, W, 60)).resize((W, H)).filter(ImageFilter.GaussianBlur(40)); q.paste(p, (0, PHOTO_DY)); p = q
veil = np.interp(ys / H, VEIL, VEIL_A)[:, None, None]
img = Image.fromarray((np.asarray(img, np.float32) * veil + np.asarray(p, np.float32) * (1 - veil)).astype(np.uint8))
shadow(img, both, (0, -10), 30, .4); shadow(img, med, (0, 12), 22, .45)
img.paste(base, (0, 0), Image.fromarray(np.maximum(np.asarray(both), np.asarray(med))))
d = ImageDraw.Draw(img)
kf = F('dmsans', 46, 700); kw = d.textlength(KICKER, font=kf)
d.rounded_rectangle((CX - kw / 2 - 62, 560, CX + kw / 2 + 62, 656), radius=48, fill=INK); d.text((CX, 608), KICKER, font=kf, fill=BLUSH, anchor='mm')
d.text((CX, 780), LEAD, font=F('playfair-italic', 160, 500), fill=WINE, anchor='mm')
tf = F('playfair', 300, 700); tw = d.textlength(TITLE, font=tf)
tl = Image.new('L', (W, H), 0); ImageDraw.Draw(tl).text((CX, 990), TITLE, font=tf, fill=255, anchor='mm')
img.paste(hgrad([ROSE, (190, 70, 70), GOLD], [0, .5, 1], CX - tw / 2, CX + tw / 2), (0, 0), tl)      # rose to gold: both brands in one title
d = ImageDraw.Draw(img)
d.line((CX - 420, 1190, CX - 60, 1190), fill=ROSE, width=6); d.line((CX + 60, 1190, CX + 420, 1190), fill=GOLD, width=6)
d.regular_polygon((CX, 1190, 22), 4, rotation=45, fill=INK)
d.text((CX, 1272), SUB, font=F('dmsans', 60, 600), fill=INK, anchor='mm')
y1 = 2400
d = ImageDraw.Draw(img); sf = F('dmsans', 50, 700); sw = d.textlength(SIGN, font=sf)
sm = Image.new('L', (W, H), 0); ImageDraw.Draw(sm).rounded_rectangle((CX - sw / 2 - 70, y1 - 56, CX + sw / 2 + 70, y1 + 56), radius=56, fill=255)
shadow(img, sm, (0, 10), 14, .3); img.paste(Image.new('RGB', (W, H), INK), (0, 0), sm)
half = Image.new('L', (W, H), 0); ImageDraw.Draw(half).text((CX, y1), SIGN, font=sf, fill=255, anchor='mm')
img.paste(hgrad([(255, 196, 216), GL], [0, 1], CX - sw / 2, CX + sw / 2), (0, 0), half)
img.save(sys.argv[1] if len(sys.argv) > 1 else DIR + 'hari-ibu.png', optimize=True)
