"""KDP full-wrap paperback cover for Bamo's Easter Egg Hunt: 8.5x11 trim, white paper, bleed 0.125"."""
import os, sys, math, random
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from PIL import Image

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for n in ('Medium', 'SemiBold', 'Bold'):
    pdfmetrics.registerFont(TTFont(f'Fredoka-{n}', f'{D}/fonts/Fredoka-{n}.ttf'))
PAGES = int(os.environ.get('PAGES', 86))
AUTHOR = os.environ.get('BOOK_AUTHOR', 'Blobby World Official')
TITLE = "Bamo's Easter Egg Hunt"
BLEED, TW, TH = 0.125 * inch, 8.5 * inch, 11 * inch
SPINE = PAGES * 0.002252 * inch
W = 2 * (TW + BLEED) + SPINE
H = TH + 2 * BLEED
SPINE_X0 = BLEED + TW; FRONT_X0 = SPINE_X0 + SPINE
TEAL, PINK, SUN, CREAM = HexColor('#1F5F8B'), HexColor('#F06292'), HexColor('#FFC93C'), HexColor('#FFF8E7')

def outlined(c, text, x, y, font, size, fill=white, stroke=TEAL, sw=None):
    sw = sw or size * 0.16
    w = c.stringWidth(text, font, size); x = x - w / 2
    c.saveState(); c.setLineJoin(1); c.setLineWidth(sw); c.setStrokeColor(stroke)
    t = c.beginText(); t.setFont(font, size); t.setTextOrigin(x, y); t.setTextRenderMode(1); t.textLine(text); t.setTextRenderMode(0); c.drawText(t)
    t2 = c.beginText(); t2.setFont(font, size); t2.setTextOrigin(x, y); t2.setTextRenderMode(0); t2.setFillColor(fill); t2.textLine(text); c.drawText(t2)
    c.restoreState()

def build(out):
    c = canvas.Canvas(out, pagesize=(W, H), initialFontName='Fredoka-Medium'); c.setTitle(TITLE + ' - Cover')
    art = Image.open(f'{D}/art/cover/cover_art_raw.jpeg').convert('RGB')
    fw = TW + BLEED; s = fw / art.width; dh = art.height * s
    art.save(f'{D}/art/cover/cover_art_final.jpg', quality=93)
    c.drawImage(f'{D}/art/cover/cover_art_final.jpg', FRONT_X0, H - dh, fw, dh)
    if dh < H:  # fill any shortfall below with meadow green
        c.setFillColor(HexColor('#8BC34A')); c.rect(FRONT_X0, 0, fw, H - dh + 1, fill=1, stroke=0)
    cx = FRONT_X0 + TW / 2
    outlined(c, "Bamo's Easter", cx, H - 1.45 * inch, 'Fredoka-Bold', 62, fill=white)
    outlined(c, 'Egg Hunt', cx, H - 2.3 * inch, 'Fredoka-Bold', 76, fill=SUN)
    bw, bh, by = 7.5 * inch, 1.0 * inch, BLEED + 0.38 * inch
    c.setFillColor(CREAM); c.setStrokeColor(TEAL); c.setLineWidth(3)
    c.roundRect(cx - bw / 2, by, bw, bh, 22, fill=1, stroke=1)
    c.setFillColor(TEAL); c.setFont('Fredoka-Bold', 22)
    c.drawCentredString(cx, by + 0.58 * inch, 'A Rhyming Easter Coloring Book')
    c.setFont('Fredoka-Medium', 14.5); c.setFillColor(PINK)
    c.drawCentredString(cx, by + 0.22 * inch, 'For Toddlers Ages 2-5  +  30 Big & Easy Pages')
    outlined(c, AUTHOR, cx, by + bh + 0.14 * inch, 'Fredoka-SemiBold', 15, sw=2.5)
    # spine
    c.setFillColor(TEAL); c.rect(SPINE_X0, 0, SPINE, H, fill=1, stroke=0)
    if PAGES >= 80:
        c.saveState(); c.translate(SPINE_X0 + SPINE / 2, H / 2); c.rotate(-90)
        c.setFillColor(white); c.setFont('Fredoka-SemiBold', 8.5)
        c.drawCentredString(0, -3, f"BAMO'S EASTER EGG HUNT   •   {AUTHOR.upper()}"); c.restoreState()
    # back
    c.setFillColor(TEAL); c.rect(0, 0, SPINE_X0, H, fill=1, stroke=0)
    c.setFillColor(HexColor('#2C79AD')); random.seed(11)
    for _ in range(70):
        c.circle(random.uniform(0.2, 8.4) * inch, random.uniform(0.2, 11.0) * inch, random.uniform(1.5, 4.5), fill=1, stroke=0)
    bx0 = BLEED + 0.55 * inch; bx1 = SPINE_X0 - 0.55 * inch; bcx = (bx0 + bx1) / 2
    outlined(c, 'Help Bamo find the Golden Egg!', bcx, H - 1.25 * inch, 'Fredoka-Bold', 29, fill=SUN, stroke=TEAL, sw=1)
    c.setFillColor(white); c.setFont('Fredoka-Medium', 15)
    y = H - 1.85 * inch
    for l in ["The Golden Egg has gone missing! Join Bamo the penguin",
              "and his friends on a happy hunt, and find Flutter the",
              "butterfly hiding on every page. Read the rhyme together,",
              "then color the big, bold picture!"]:
        c.drawCentredString(bcx, y, l); y -= 0.27 * inch
    tw_, th_ = 1.95 * inch, 2.5 * inch; gap = (bx1 - bx0 - 3 * tw_) / 2; ty = y - 0.25 * inch - th_
    for i, p in enumerate((2, 11, 26)):
        x = bx0 + i * (tw_ + gap)
        c.setFillColor(white); c.setStrokeColor(SUN); c.setLineWidth(3)
        c.roundRect(x, ty, tw_, th_, 12, fill=1, stroke=1)
        im = Image.open(f'{D}/art/pages/p{p:02d}.png').convert('L'); s2 = min((tw_ - 16) / im.width, (th_ - 16) / im.height)
        c.drawImage(ImageReader(im), x + (tw_ - im.width * s2) / 2, ty + (th_ - im.height * s2) / 2, im.width * s2, im.height * s2)
    feats = ['30 big, easy coloring pages made for little hands',
             'A short read-aloud rhyme on every page',
             'Find-Flutter hidden butterfly game on every page',
             'Egg checklist, activity pages and a champion certificate',
             'One design per sheet, so markers will not bleed through']
    y = ty - 0.42 * inch
    for f in feats:
        c.setFillColor(SUN); c.circle(bx0 + 8, y + 5, 5, fill=1, stroke=0)
        c.setFillColor(white); c.setFont('Fredoka-Medium', 13.5); c.drawString(bx0 + 24, y, f); y -= 0.3 * inch
    c.setFillColor(SUN); c.setFont('Fredoka-SemiBold', 15)
    c.drawString(bx0, BLEED + 0.75 * inch, 'A sweet Easter basket gift')
    c.drawString(bx0, BLEED + 0.48 * inch, 'for ages 2-5!')
    c.setFillColor(white); c.rect(SPINE_X0 - 0.25 * inch - 2.0 * inch, BLEED + 0.25 * inch, 2.0 * inch, 1.2 * inch, fill=1, stroke=0)
    c.showPage(); c.save()
    print(f'cover {W/inch:.4f} x {H/inch:.4f} in, spine {SPINE/inch:.4f} in')

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else f'{D}/output/kdp/Bamos_Easter_Egg_Hunt_Cover.pdf')
