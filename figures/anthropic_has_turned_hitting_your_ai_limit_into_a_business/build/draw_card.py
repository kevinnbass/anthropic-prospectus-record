"""Draws CARD.png: how many times the Pro plan the $200 Claude plan gave, to one scale, and under it the sentence for investors.
The numbers and words come from times_pro.tsv and the_passages.tsv in ../tables.  python3 -IB draw_card.py [folder for the picture]"""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H, L, R = 3000, 3560, 130, 2870
PAPER, INK, SEC, MUTED, RUST, MARK, LINE, BAR = '#faf9f5', '#141413', '#4a4843', '#77736a', '#9a3e20', '#ffe27a', '#cfcabd', '#b9b3a4'
TITLE = ('Anthropic has turned hitting', 'your AI limit into a business')
SOLD = 'The $200-a-month Claude plan was sold as “20x more usage than Pro”'
CHART = 'How many times the Pro plan it gave you'
LABELS = {'pro': ('The Pro plan', ''), 'five_hours': ('In every five hours', ''),
          'week_anthropic': ('In a week', 'by Anthropic’s account'), 'week_customers': ('In a week', 'by the customers’ count*')}
SAYS = 'What Anthropic told investors, October 26, 2026'
# where the lines of the sentence break; * begins a piece that carries the yellow
BREAKS = (('For example, ', '*when subscribers approach or'), ('*exhaust the usage capacity included in their tier,',),
          ('they may utilize a higher subscription tier or',), ('purchase more intelligence directly, creating',), ('*a seamless bridge', ' from subscription to'),
          ('incremental pay-for-intelligence revenue.',))
FOOT = ('* For one version of Claude, Sonnet 4, from the lawsuit. Nothing is decided: a judge called the advertising',
        '“plausibly misleading”, and Anthropic disputes the suits. Its help page said “per session”, and',
        'by October 29, 2026, its price page said “per 5-hour session”. The sentence for investors is about',
        'subscribers in general. Since October 30, 2026, the plan is called Ultra and is sold as 10 times Pro’s week.',
        'Passage set in our type, the yellow is ours.',
        'Sources: order in Kahn v. Anthropic, November 6, 2026; Anthropic’s Form S-1, help page and price page.')


def table(name):
    with (HERE.parent/'tables'/(name+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    said = next(r['the words'] for r in table('the_passages') if r['key'] == 'bridge')
    if ' '.join(''.join(p.lstrip('*') for p in line).strip() for line in BREAKS) != said:
        raise ValueError('the sentence on the card is not the sentence in the table')
    im = Image.new('RGB', (W, H), PAPER)
    g = ImageDraw.Draw(im)
    boxes = []

    def text(x, y, s, n, w, c, serif=False):
        f = font(n, w, serif)
        b = g.textbbox((x, y), s, font=f, anchor='ls')
        if n < 44 or b[0] < L-20 or b[2] > R+4 or b[3] > H-50:
            raise ValueError(f'out of bounds: {s} {b}')
        if any(b[2] > o[0]+2 and b[0]+2 < o[2] and b[3] > o[1] and b[1] < o[3] for o in boxes):
            raise ValueError('overlap: '+s)
        boxes.append(b)
        g.text((x, y), s, font=f, anchor='ls', fill=c)
        return x+g.textlength(s, font=f)

    text(L-6, 262, TITLE[0], 192, 660, INK, True)
    text(L-6, 470, TITLE[1], 192, 660, RUST, True)
    text(L, 600, SOLD, 74, 500, SEC)

    top = 800
    text(L, top-14, CHART, 74, 650, INK)
    rows = table('times_pro')
    x0, unit, high, step = 1010, 76, 176, 250
    for i, r in enumerate(rows):
        y, n = top+70+i*step, int(r['times the Pro plan'])
        a, b = LABELS[r['key']]
        text(L, y+(74 if b else 112), a, 74, 600, INK)
        if b:
            text(L, y+152, b, 62, 450, SEC)
        week = r['key'].startswith('week')
        g.rectangle((x0, y, x0+n*unit, y+high), fill=RUST if week else BAR)
        for k in range(1, n):
            g.rectangle((x0+k*unit-2, y, x0+k*unit+1, y+high), fill=PAPER)
        text(x0+n*unit+34, y+146, f'{n}x', 168, 660, RUST if week else INK, True)
    g.rectangle((x0-4, top+50, x0-1, top+70+3*step+high+20), fill=INK)

    top = 1990
    text(L, top, SAYS, 74, 650, INK)
    g.rectangle((L, top+46, R, top+1046), fill='#ffffff', outline=LINE, width=4)
    n, step = 122, 155
    for i, line in enumerate(BREAKS):
        x, y = L+60, top+190+i*step
        for part in line:
            s, lit = part.lstrip('*'), part.startswith('*')
            if lit:
                g.rectangle((x-10, y-108, x+g.textlength(s, font=font(n, 560, True))+10, y+38), fill=MARK)
            x = text(x, y, s, n, 560, INK, True)
    for i, s in enumerate(FOOT):
        text(L, 3130+i*70, s, 51, 450, SEC if i < 5 else MUTED)
    return im


def pictures():
    """the card and its previews, as build/count.py asks for them"""
    im = draw()
    yield 'CARD.png', im
    for w in (390, 430, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    to = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent
    for name, im in pictures():
        im.save(to/name, optimize=True)
