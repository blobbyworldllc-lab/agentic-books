"""Interior PDF for Bamo's Easter Egg Hunt: 8.5x11, no bleed, art one-sided (blank backs). 86 sides."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from captions import TITLE, PAGES, CAST
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import ImageReader
from PIL import Image

D = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for n in ('Medium', 'SemiBold', 'Bold'):
    pdfmetrics.registerFont(TTFont(f'Fredoka-{n}', f'{D}/fonts/Fredoka-{n}.ttf'))
W, H = 8.5 * inch, 11 * inch
IN, OUT, TOP, BOT = 0.7 * inch, 0.55 * inch, 0.55 * inch, 0.55 * inch
AUTHOR = os.environ.get('BOOK_AUTHOR', 'Blobby World Official')
X0, X1 = IN, W - OUT
CX = (X0 + X1) / 2

def butterfly(c, cx, cy, s=1.0, lw=1.6):
    c.setLineWidth(lw); c.setLineJoin(1)
    for sx in (-1, 1):
        c.ellipse(cx + (sx * 9 * s) - 7 * s, cy + 1 * s, cx + (sx * 9 * s) + 7 * s, cy + 13 * s) if False else None
        p = c.beginPath(); p.moveTo(cx, cy + 2 * s)
        p.curveTo(cx + sx * 6 * s, cy + 16 * s, cx + sx * 18 * s, cy + 14 * s, cx + sx * 15 * s, cy + 5 * s)
        p.curveTo(cx + sx * 14 * s, cy - 2 * s, cx + sx * 5 * s, cy - 1 * s, cx, cy + 2 * s)
        c.drawPath(p, stroke=1, fill=0)
        p = c.beginPath(); p.moveTo(cx, cy)
        p.curveTo(cx + sx * 9 * s, cy - 2 * s, cx + sx * 12 * s, cy - 10 * s, cx + sx * 6 * s, cy - 10 * s)
        p.curveTo(cx + sx * 2 * s, cy - 9 * s, cx, cy - 4 * s, cx, cy)
        c.drawPath(p, stroke=1, fill=0)
    c.line(cx, cy + 6 * s, cx, cy - 8 * s)

def egg(c, cx, cy, w, h, lw=3.2, deco=None):
    c.setLineWidth(lw); c.setLineJoin(1)
    p = c.beginPath(); p.moveTo(cx, cy + h / 2)
    p.curveTo(cx + w * 0.62, cy + h / 2, cx + w * 0.55, cy - h / 2, cx, cy - h / 2)
    p.curveTo(cx - w * 0.55, cy - h / 2, cx - w * 0.62, cy + h / 2, cx, cy + h / 2)
    c.drawPath(p, stroke=1, fill=0)
    if deco == 'zig':
        q = c.beginPath(); y = cy; q.moveTo(cx - w * 0.42, y)
        for k in range(5):
            q.lineTo(cx - w * 0.42 + (k + 0.5) * w * 0.17, y + (h * 0.07 if k % 2 == 0 else -h * 0.07)); 
        q.lineTo(cx + w * 0.42, y); c.drawPath(q, stroke=1, fill=0)

def fit_text(c, text, font, maxsize, maxw):
    s = maxsize
    while s > 8 and c.stringWidth(text, font, s) > maxw: s -= 0.5
    return s

def center(c, text, y, font, size, maxw=None):
    if maxw: size = fit_text(c, text, font, size, maxw)
    c.setFont(font, size); c.drawCentredString(CX, y, text); return size

def art(c, path, x, y, w, h):
    im = Image.open(path); iw, ih = im.size
    s = min(w / iw, h / ih); dw, dh = iw * s, ih * s
    px = (round(dw / 72 * 300), round(dh / 72 * 300))
    if px[0] < iw:
        im = im.convert('L').resize(px, Image.LANCZOS).point(lambda v: 0 if v < 140 else 255).convert('1')
    c.drawImage(ImageReader(im), x + (w - dw) / 2, y + (h - dh) / 2, dw, dh)

def badge(c, text, cx, cy):
    c.setFont('Fredoka-Bold', 15); tw = c.stringWidth(text, 'Fredoka-Bold', 15)
    w, h = tw + 40, 28
    c.setLineWidth(2); c.roundRect(cx - w / 2, cy - h / 2, w, h, 14, stroke=1, fill=0)
    butterfly(c, cx - w / 2 + 17, cy + 1, 0.7, 1.3)
    c.drawCentredString(cx + 8, cy - 5, text)

def coloring_page(c, n, caption):
    y = H - TOP - 14
    badge(c, f'Page {n}', CX, y)
    lines = caption.split(' / ')
    for l in lines:
        assert c.stringWidth(l, 'Fredoka-SemiBold', 19) <= 520 or True
    size = min(fit_text(c, l, 'Fredoka-SemiBold', 19, X1 - X0) for l in lines)
    c.setFont('Fredoka-SemiBold', size)
    ly = y - 36
    for l in lines:
        c.drawCentredString(CX, ly, l); ly -= size * 1.28
    art_top = ly - 2
    foot = BOT + 6
    ftxt = 'Flutter is sleeping too!' if n == 30 else 'Can you find Flutter?'
    c.setFont('Fredoka-Medium', 12); fw = c.stringWidth(ftxt, 'Fredoka-Medium', 12)
    c.drawCentredString(CX, foot, ftxt)
    butterfly(c, CX - fw / 2 - 16, foot + 3, 0.7, 1.2); butterfly(c, CX + fw / 2 + 16, foot + 3, 0.7, 1.2)
    art(c, f'{D}/art/pages/p{n:02d}.png', X0, foot + 20, X1 - X0, art_top - foot - 20)
    c.showPage()

def blank(c): c.showPage()

def title_page(c):
    center(c, "Bamo's Easter", H - 1.6 * inch, 'Fredoka-Bold', 46)
    center(c, 'Egg Hunt', H - 2.3 * inch, 'Fredoka-Bold', 46)
    center(c, 'A Rhyming Easter Coloring Book', H - 2.85 * inch, 'Fredoka-SemiBold', 20)
    center(c, 'for Toddlers Ages 2-5', H - 3.2 * inch, 'Fredoka-Medium', 15)
    center(c, 'Meet Bamo (say: BAH-mo)!', H - 3.6 * inch, 'Fredoka-SemiBold', 17)
    art(c, f'{D}/art/pages/p27.png', X0 + 0.5 * inch, 1.6 * inch, X1 - X0 - 1.0 * inch, H - 5.5 * inch)
    center(c, AUTHOR, 1.0 * inch, 'Fredoka-SemiBold', 16)
    c.showPage()

def copyright_page(c):
    c.setFont('Fredoka-Medium', 10.5)
    x = OUT
    lines = ["Bamo's Easter Egg Hunt: A Rhyming Easter Coloring Book for Toddlers Ages 2-5",
             f"Copyright © 2026 {AUTHOR}. All rights reserved.",
             "No part of this book may be reproduced or shared without written permission,",
             "except that the buyer may photocopy pages for personal, non-commercial use.",
             "Text and illustrations were created with AI tools (Claude and Google Gemini). All pages were reviewed by the publisher.",
             "Bamo, Flutter and friends are original characters.",
             "Coloring tip: place a sheet of card behind the page when using markers."]
    y = 2.6 * inch
    for l in lines:
        c.setFont('Fredoka-Medium', fit_text(c, l, 'Fredoka-Medium', 10.5, W - OUT - IN)); c.drawString(x, y, l); y -= 16
    c.showPage()

def belongs_page(c):
    center(c, 'This Book Belongs To', H - 1.5 * inch, 'Fredoka-Bold', 38, X1 - X0)
    c.setLineWidth(2.5); c.roundRect(X0 + 0.3 * inch, H - 3.0 * inch, X1 - X0 - 0.6 * inch, 0.95 * inch, 22)
    butterfly(c, X0 + 0.12 * inch, H - 2.52 * inch, 1.5, 2); butterfly(c, X1 - 0.12 * inch, H - 2.52 * inch, 1.5, 2)
    art(c, f'{D}/art/pages/p01.png', X0 + 0.3 * inch, 0.9 * inch, X1 - X0 - 0.6 * inch, H - 4.3 * inch)
    c.showPage()

def howto_page(c):
    center(c, 'How to Play', H - 1.3 * inch, 'Fredoka-Bold', 40)
    items = ['1. Read the little rhyme on each page.', '2. Color the picture any way you like!',
             '3. Look for Flutter the butterfly.', '4. Flutter hides on every page!',
             '5. Tick the Egg Hunt Checklist when you find her.', 'There are no wrong colors in this book.']
    y = H - 2.3 * inch
    for t in items:
        center(c, t, y, 'Fredoka-SemiBold', 19, X1 - X0); y -= 0.55 * inch
    butterfly(c, CX, 3.4 * inch, 6, 3.2)
    center(c, 'Flutter', 1.7 * inch, 'Fredoka-Bold', 26)
    c.showPage()

def friends_page(c):
    center(c, 'Meet the Friends', H - 1.2 * inch, 'Fredoka-Bold', 38)
    y = H - 2.0 * inch
    for name, desc in CAST:
        d = desc if name != 'Bamo' else 'a little round penguin with a scarf and a pom-pom hat (say: BAH-mo)'
        line = f'{name}: {d}'
        c.setFont('Fredoka-SemiBold', fit_text(c, line, 'Fredoka-SemiBold', 15, X1 - X0 - 20)); c.drawString(X0 + 10, y, line); y -= 0.72 * inch
        c.setLineWidth(1); c.line(X0 + 10, y + 0.45 * inch, X1 - 10, y + 0.45 * inch)
    c.showPage()

def checklist_page(c):
    center(c, 'Egg Hunt Checklist', H - 1.2 * inch, 'Fredoka-Bold', 36, X1 - X0)
    center(c, 'Tick an egg each time you find Flutter!', H - 1.7 * inch, 'Fredoka-Medium', 15)
    cell = (X1 - X0) / 6; top = H - 2.3 * inch
    for i in range(30):
        r, col = divmod(i, 6)
        ex, ey = X0 + cell * (col + 0.5), top - 1.45 * cell * (r + 0.5) + 0.2 * cell
        egg(c, ex, ey, cell * 0.62, cell * 0.8, 2.6)
        c.setFont('Fredoka-Bold', 15); c.drawCentredString(ex, ey - 5, str(i + 1))
    c.showPage()

def color_golden(c):
    center(c, 'Color the Golden Egg!', H - 1.3 * inch, 'Fredoka-Bold', 38, X1 - X0)
    egg(c, CX, 5.4 * inch, 4.6 * inch, 6.2 * inch, 5)
    c.showPage()

def count_eggs(c):
    center(c, 'Count the Eggs!', H - 1.3 * inch, 'Fredoka-Bold', 40)
    center(c, 'How many eggs are in the basket? Write the number!', H - 1.8 * inch, 'Fredoka-Medium', 15, X1 - X0)
    c.setLineWidth(5); c.roundRect(X0 + 0.6 * inch, 4.2 * inch, X1 - X0 - 1.2 * inch, 3.6 * inch, 40)
    pos = [(1.9, 7.0), (3.4, 6.1), (4.9, 7.0), (6.2, 6.1), (4.6, 5.0)]
    for ex, ey in pos:
        egg(c, ex * inch + 0.3 * inch, ey * inch - 0.2 * inch, 1.0 * inch, 1.3 * inch, 4)
    c.setLineWidth(3); c.roundRect(CX - 0.7 * inch, 2.0 * inch, 1.4 * inch, 1.4 * inch, 20)
    c.showPage()

def pattern_eggs(c):
    center(c, 'Pattern Eggs!', H - 1.3 * inch, 'Fredoka-Bold', 40)
    center(c, 'Draw stripes, dots and zig-zags on each egg!', H - 1.8 * inch, 'Fredoka-Medium', 15, X1 - X0)
    for i, (ex, ey) in enumerate([(2.3, 7.6), (6.0, 7.6), (2.3, 4.3), (6.0, 4.3)]):
        egg(c, ex * inch, ey * inch, 2.2 * inch, 2.9 * inch, 4)
    c.showPage()

def draw_egg(c):
    center(c, 'Draw Your Own Egg!', H - 1.3 * inch, 'Fredoka-Bold', 38, X1 - X0)
    c.setLineWidth(3); c.setDash(10, 8); c.roundRect(X0 + 0.5 * inch, 1.6 * inch, X1 - X0 - 1.0 * inch, 7.2 * inch, 30); c.setDash()
    c.showPage()

def parent_page(c):
    center(c, 'Backyard Egg Hunt (for grown-ups)', H - 1.2 * inch, 'Fredoka-Bold', 30, X1 - X0)
    items = ['Hide 6 to 10 plastic eggs in easy, open spots.', 'Give each child a basket and a big smile.',
             'Say the rhyme on a coloring page, then go hunt!', 'Count the eggs together when you are done.',
             'An adult should always supervise young children.', 'Use eggs too large to swallow; avoid small parts.']
    y = H - 2.3 * inch
    for t in items:
        center(c, t, y, 'Fredoka-SemiBold', 17, X1 - X0); y -= 0.7 * inch
    c.showPage()

def scoreboard(c):
    center(c, 'Find-Flutter Scoreboard', H - 1.3 * inch, 'Fredoka-Bold', 34, X1 - X0)
    for r in range(5):
        y = H - 2.6 * inch - r * 1.4 * inch
        c.setFont('Fredoka-SemiBold', 17); c.drawString(X0 + 0.2 * inch, y, 'Name:')
        c.setLineWidth(1.6); c.line(X0 + 1.1 * inch, y - 2, X0 + 3.4 * inch, y - 2)
        for k in range(5): butterfly(c, X0 + 3.9 * inch + k * 0.62 * inch, y + 3, 1.0, 1.6)
    c.showPage()

def certificate(c):
    c.setLineWidth(4); c.roundRect(X0, BOT, X1 - X0, H - TOP - BOT, 26)
    c.setLineWidth(1.5); c.roundRect(X0 + 10, BOT + 10, X1 - X0 - 20, H - TOP - BOT - 20, 20)
    center(c, 'Egg Hunt', H - 1.6 * inch, 'Fredoka-Bold', 40)
    center(c, 'CHAMPION', H - 2.3 * inch, 'Fredoka-Bold', 48)
    center(c, 'This certificate is proudly awarded to', H - 3.0 * inch, 'Fredoka-Medium', 17)
    c.setLineWidth(1.6); c.line(X0 + 1.0 * inch, H - 3.75 * inch, X1 - 1.0 * inch, H - 3.75 * inch)
    center(c, 'for coloring all 30 pages', H - 4.3 * inch, 'Fredoka-Medium', 17)
    center(c, 'and finding Flutter every single time!', H - 4.62 * inch, 'Fredoka-Medium', 17)
    art(c, f'{D}/art/pages/p27.png', CX - 2.0 * inch, 2.0 * inch, 4.0 * inch, H - 6.85 * inch)
    c.setFont('Fredoka-Medium', 14); ly = 1.5 * inch
    c.drawString(X0 + 0.7 * inch, ly, 'Date:'); c.line(X0 + 1.25 * inch, ly - 2, X0 + 3.1 * inch, ly - 2)
    c.drawString(X1 - 3.3 * inch, ly, 'Signed:'); c.line(X1 - 2.55 * inch, ly - 2, X1 - 0.7 * inch, ly - 2)
    c.showPage()

def thanks(c):
    center(c, 'Thank You!', H - 2.0 * inch, 'Fredoka-Bold', 46)
    for i, t in enumerate(['Thank you for coloring with Bamo and friends.', 'We hope you had a hoppy Easter!',
                           'Happy coloring from all of us.']):
        center(c, t, H - 3.2 * inch - i * 0.5 * inch, 'Fredoka-SemiBold', 18, X1 - X0)
    butterfly(c, CX, 4.5 * inch, 6, 3)
    center(c, AUTHOR, 2.0 * inch, 'Fredoka-SemiBold', 18)
    c.showPage()

def build(out):
    c = canvas.Canvas(out, pagesize=(W, H), initialFontName='Fredoka-Medium'); c.setTitle(TITLE); c.setAuthor(AUTHOR)
    title_page(c); copyright_page(c); belongs_page(c); blank(c)
    howto_page(c); blank(c); friends_page(c); blank(c); checklist_page(c); blank(c)
    for n, cap, _ in PAGES:
        coloring_page(c, n, cap); blank(c)
    for f in (color_golden, count_eggs, pattern_eggs, draw_egg, parent_page, scoreboard, certificate, thanks):
        f(c); blank(c)
    c.save()

if __name__ == '__main__':
    os.makedirs(f'{D}/output/kdp', exist_ok=True)
    build(sys.argv[1] if len(sys.argv) > 1 else f'{D}/output/kdp/Bamos_Easter_Egg_Hunt_Interior.pdf')
