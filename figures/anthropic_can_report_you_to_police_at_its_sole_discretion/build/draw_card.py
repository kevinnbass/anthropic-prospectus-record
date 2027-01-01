"""Draws CARD.png: the sentence in Anthropic's consumer terms, large, and under it what its transparency page counts.
The words and numbers come from the_passages.tsv and what_the_page_counts.tsv in ../tables.  python3 -IB draw_card.py [folder for the picture]"""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H, L, R = 3000, 3540, 130, 2870
PAPER, INK, SEC, MUTED, RUST, MARK, LINE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#9a3e20', '#ffe27a', '#cfcabd'
TITLE = ('Anthropic wrote itself a blank check', 'to call the police on you')
SAYS = 'Anthropic’s consumer terms, word for word'
# where the lines of the sentence break, and which of them carry the yellow; "" ends a mark
BREAKS = (('We reserve the right, ', '*at our sole discretion,'), ('*to report information from or about you,',),
          ('including but not limited to Inputs, Outputs,',), ('or Actions ', '*to law enforcement.'))
GLOSS = 'Inputs are what you type. Outputs are what Claude answers.'
COUNTS = 'What Anthropic’s transparency page counts'
FOOT = ('Anthropic’s privacy policy asks for a “good-faith belief that disclosure is reasonably necessary”.',
        'A threat can be real: Anthropic reported a synagogue threat in San Antonio in December 2026,',
        'and police arrested a man a day later. In South Korea police found no explosives.',
        'The 22 leave out seven requests to preserve data. The sentence is set in our type, the yellow is ours.',
        'Sources: Anthropic’s Consumer Terms, Privacy Policy, Transparency Hub and Government Requests',
        'Report, read December 31, 2026; The Forward; Digital Daily.')


def table(name):
    with (HERE.parent/'tables'/(name+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    said = next(r['the words'] for r in table('the_passages') if r['key'] == 'terms')
    if ' '.join(''.join(p.lstrip('*') for p in line).strip() for line in BREAKS) != said:
        raise ValueError('the sentence on the card is not the sentence in the table')
    im = Image.new('RGB', (W, H), PAPER)
    g = ImageDraw.Draw(im)
    boxes = []

    def text(x, y, s, n, w, c, serif=False, right=False):
        f = font(n, w, serif)
        if right:
            x -= g.textlength(s, font=f)
        b = g.textbbox((x, y), s, font=f, anchor='ls')
        if n < 44 or b[0] < L-20 or b[2] > R+4 or b[3] > H-50:
            raise ValueError(f'out of bounds: {s} {b}')
        if any(b[2] > o[0]+2 and b[0]+2 < o[2] and b[3] > o[1] and b[1] < o[3] for o in boxes):
            raise ValueError('overlap: '+s)
        boxes.append(b)
        g.text((x, y), s, font=f, anchor='ls', fill=c)
        return x+g.textlength(s, font=f)

    text(L-6, 270, TITLE[0], 164, 660, INK, True)
    text(L-6, 452, TITLE[1], 164, 660, RUST, True)

    top = 600
    text(L, top+40, SAYS, 66, 600, INK)
    g.rectangle((L, top+90, R, top+1080), fill='#ffffff', outline=LINE, width=4)
    n, x0, step = 128, L+64, 196
    for i, line in enumerate(BREAKS):
        x, y = x0, top+270+i*step
        for part in line:
            s, lit = part.lstrip('*'), part.startswith('*')
            if lit:
                g.rectangle((x-12, y-118, x+g.textlength(s, font=font(n, 560, True))+12, y+42), fill=MARK)
            x = text(x, y, s, n, 560, INK, True)
    text(x0, top+1012, GLOSS, 60, 450, SEC)

    top = 1850
    text(L, top, COUNTS, 66, 600, INK)
    for i, r in enumerate(table('what_the_page_counts')):
        y = top+50+i*248
        g.rectangle((L, y, R, y+3), fill=LINE)
        none = not r['as printed']
        text(L, y+172, r['number'], 152, 640, RUST if none else INK, True)
        what = r['what'][0].upper()+r['what'][1:].replace(' to the child protection center NCMEC', ' to a child protection center')
        text(1060, y+(150 if none else 112), what, 66, 600, RUST if none else INK)
        if r['period']:
            text(1060, y+196, r['period'], 56, 450, SEC)
    g.rectangle((L, top+50+4*248, R, top+53+4*248), fill=LINE)
    for i, s in enumerate(FOOT):
        text(L, H-470+i*76, s, 56, 450, SEC if i < 3 else MUTED)
    return im


def pictures():
    """the card and its previews, as build/count.py of the page asks for them"""
    im = draw()
    yield 'CARD.png', im
    for w in (390, 430, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    to = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent
    for name, im in pictures():
        im.save(to/name, optimize=True)
