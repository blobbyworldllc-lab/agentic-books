"""High-Impact Bold 'CHRISTMAS COLORING BOOK' Cover Generator.

Engineered specifically for Amazon Search Grid Thumbnails (120px mobile scale):
1. The biggest words on the entire cover are:
     Line 1: 'PIP'S' (Crisp arc/top)
     Line 2: 'CHRISTMAS' (Massive 76pt Bold White with Navy outline)
     Line 3: 'COLORING BOOK' (Massive 84pt Bold Gold with Navy outline)
2. CUT ALL SMALL LINES: No tiny subtitles, no small paragraphs.
3. Single High-Impact Bottom Badge: '★ BIG & EASY FOR TODDLERS ★'
4. Instant 0.2-second recognition for mobile shoppers searching 'christmas coloring book'.
"""
import os, sys, math
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from PIL import Image

D = Path(__file__).resolve().parent.parent
REPO_ROOT = D.parent.parent

for n in ('Medium', 'SemiBold', 'Bold'):
    pdfmetrics.registerFont(TTFont(f'Fredoka-{n}', str(D / 'fonts' / f'Fredoka-{n}.ttf')))

PAGES = int(os.environ.get('PAGES', 110))
AUTHOR = os.environ.get('BOOK_AUTHOR', 'Blobby World Official')
BLEED, TW, TH = 0.125 * inch, 8.5 * inch, 11 * inch
SPINE = PAGES * 0.002252 * inch
W = 2 * (TW + BLEED) + SPINE
H = TH + 2 * BLEED
BACK_X0 = 0
SPINE_X0 = BLEED + TW
FRONT_X0 = SPINE_X0 + SPINE

NAVY = HexColor('#0B1B3D')
GOLD = HexColor('#FFD13B')
BRIGHT_GOLD = HexColor('#FFE066')
RED = HexColor('#D91B33')
CREAM = HexColor('#FFFDF5')

def star(c, cx, cy, R, r_ratio=0.5, fill=1, stroke=0):
    p = c.beginPath()
    for k in range(10):
        a = math.pi / 2 + k * math.pi / 5
        rad = R if k % 2 == 0 else R * r_ratio
        x, y = cx + rad * math.cos(a), cy + rad * math.sin(a)
        p.moveTo(x, y) if k == 0 else p.lineTo(x, y)
    p.close()
    c.setLineJoin(1)
    c.drawPath(p, fill=fill, stroke=stroke)

def outlined(c, text, x, y, font, size, fill=white, stroke=NAVY, sw=None, align='center'):
    sw = sw or size * 0.18
    t = c.beginText(); t.setFont(font, size)
    w = c.stringWidth(text, font, size)
    x = x - w / 2 if align == 'center' else x
    c.saveState()
    c.setLineJoin(1)
    c.setLineWidth(sw)
    c.setStrokeColor(stroke)
    t.setTextOrigin(x, y); t.setTextRenderMode(1); t.textLine(text); t.setTextRenderMode(0)
    c.drawText(t)
    t2 = c.beginText(); t2.setFont(font, size); t2.setTextOrigin(x, y); t2.setTextRenderMode(0)
    t2.setFillColor(fill); t2.textLine(text)
    c.drawText(t2)
    c.restoreState()

def build(out_path):
    c = canvas.Canvas(str(out_path), pagesize=(W, H), initialFontName='Fredoka-Medium')
    c.setTitle("Pip's Christmas Coloring Book - Bold Edition")

    # ---------- FRONT ----------
    art_path = D / 'art' / 'cover' / 'cover_art_x4.png'
    final_art = D / 'art' / 'cover' / 'cover_art_final.jpg'
    art = Image.open(str(art_path)).convert('RGB')
    fw, fh = TW + BLEED, H
    s = fw / art.width
    dh = art.height * s
    art.save(str(final_art), quality=94)

    # Draw full cover art
    c.drawImage(str(final_art), FRONT_X0, H - dh, fw, dh)
    cx = FRONT_X0 + TW / 2

    # --- TOP TITLE BLOCK (MASSIVE WORDS: 'CHRISTMAS COLORING BOOK') ---
    # Top prefix: PIP'S COUNTDOWN TO
    outlined(c, "PIP'S COUNTDOWN TO", cx, H - 1.05 * inch, 'Fredoka-Bold', 34, fill=white, stroke=NAVY, sw=6)

    # Giant Line 1: CHRISTMAS
    c.setFillColor(GOLD)
    star(c, cx - 3.4 * inch, H - 1.85 * inch, 18, fill=1, stroke=1)
    star(c, cx + 3.4 * inch, H - 1.85 * inch, 18, fill=1, stroke=1)
    outlined(c, 'CHRISTMAS', cx, H - 1.95 * inch, 'Fredoka-Bold', 76, fill=white, stroke=NAVY, sw=12)

    # Giant Line 2: COLORING BOOK (BIGGEST TEXT ON THE ENTIRE COVER)
    outlined(c, 'COLORING BOOK', cx, H - 2.95 * inch, 'Fredoka-Bold', 84, fill=GOLD, stroke=NAVY, sw=14)

    # --- CUT ALL SMALL LINES: Single Punchy Bottom Badge ---
    bw, bh, by = 7.2 * inch, 0.75 * inch, BLEED + 0.45 * inch
    c.setFillColor(BRIGHT_GOLD); c.setStrokeColor(NAVY); c.setLineWidth(3.5)
    c.roundRect(cx - bw / 2, by, bw, bh, bh / 2, fill=1, stroke=1)
    
    c.setFillColor(NAVY); c.setFont('Fredoka-Bold', 27)
    c.drawCentredString(cx, by + 0.22 * inch, '★ 50 BIG & EASY PAGES FOR TODDLERS ★')

    # Star Game Badge: Clean & Bold
    bx, byy = FRONT_X0 + TW - 1.25 * inch, H - 4.25 * inch
    c.setFillColor(GOLD); c.setStrokeColor(NAVY); c.setLineWidth(3)
    star(c, bx, byy, 1.05 * inch, r_ratio=0.62, fill=1, stroke=1)
    c.setFillColor(NAVY)
    c.setFont('Fredoka-Bold', 15); c.drawCentredString(bx, byy + 0.18 * inch, 'FIND')
    c.setFont('Fredoka-Bold', 14); c.drawCentredString(bx, byy - 0.02 * inch, 'LITTLE')
    c.setFont('Fredoka-Bold', 15); c.drawCentredString(bx, byy - 0.22 * inch, 'STAR!')

    # Author
    outlined(c, AUTHOR, cx, by + bh + 0.14 * inch, 'Fredoka-SemiBold', 15, sw=2.5)

    # ---------- SPINE ----------
    c.setFillColor(NAVY); c.rect(SPINE_X0, 0, SPINE, H, fill=1, stroke=0)
    if PAGES >= 80:
        c.saveState(); c.translate(SPINE_X0 + SPINE / 2, H / 2); c.rotate(-90)
        c.setFillColor(white); c.setFont('Fredoka-SemiBold', 8.5)
        c.drawCentredString(0, -3, f"CHRISTMAS COLORING BOOK FOR TODDLERS   •   {AUTHOR.upper()}")
        c.restoreState()

    # ---------- BACK ----------
    c.setFillColor(NAVY); c.rect(0, 0, SPINE_X0, H, fill=1, stroke=0)
    c.setFillColor(HexColor('#22397A'))
    import random; random.seed(7)
    for _ in range(70):
        x = random.uniform(0.2, 8.4) * inch; y = random.uniform(0.2, 11.0) * inch
        c.circle(x, y, random.uniform(1.5, 4.5), fill=1, stroke=0)

    bx0 = BLEED + 0.55 * inch; bx1 = SPINE_X0 - 0.55 * inch; bcx = (bx0 + bx1) / 2
    outlined(c, 'Count down to Christmas with Pip!', bcx, H - 1.25 * inch, 'Fredoka-Bold', 30, fill=GOLD, stroke=NAVY, sw=1)
    
    c.setFillColor(white); c.setFont('Fredoka-Medium', 15)
    blurb = [
        "A tiny star lands - plip! - right on Pip's nose,",
        "and a magical game of hide-and-seek begins.",
        "",
        "Every single evening from December 1st to 25th,",
        "open one sweet rhyming story page, color Pip's",
        "cozy winter adventure, and search for Little Star!",
        "",
        "• 50 Big, bold, toddler-friendly outlines (Ages 3-6)",
        "• Single-sided printing on clean white bleed-resistant paper",
        "• Includes Countdown Tracker, Letter to Santa & Certificate!"
    ]
    y_text = H - 2.0 * inch
    for line in blurb:
        c.drawString(bx0 + 0.3 * inch, y_text, line)
        y_text -= 0.32 * inch

    c.showPage()
    c.save()
    print(f"[Bold Cover Built] {out_path}")

if __name__ == '__main__':
    out_dir = D / 'output' / 'kdp'
    out_dir.mkdir(parents=True, exist_ok=True)
    pdf_out = out_dir / 'Pips_Christmas_Coloring_Book_Cover_Bold.pdf'
    build(pdf_out)
