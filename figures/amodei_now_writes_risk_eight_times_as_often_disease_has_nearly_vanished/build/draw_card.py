"""Draws CARD.png out of tables/the_two_words.tsv and the fonts in build.
python3 -IB build/draw_card.py          draws the card again and compares every pixel with CARD.png, the last line is "card: PASS"
python3 -IB build/draw_card.py --write  writes CARD.png"""
import sys
from pathlib import Path
O = Path(__file__).resolve().parent.parent
PAPER, INK, SEC, MUT, HAIR = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0'
GREEN, RED = '#2f6b4a', '#9a3e20'
W, H, MX = 3000, 3300, 100
HEAD = (('Amodei now writes \u201crisk\u201d', RED), ('eight times as often.', RED), ('\u201cDisease\u201d has nearly vanished.', GREEN))
SUB = 'Uses per 10,000 words, in all seven texts on the website of Anthropic\u2019s CEO'
ENDS = (('October 2024', 'An essay on AI\u2019s upside'), ('November 2026', 'A plan for AI laws'))
SOURCE = 'Source: darioamodei.com, read December 28, 2026'
MONTH = {'January': 1, 'April': 4, 'June': 6, 'September': 9, 'October': 10, 'November': 11}


def rows():
    L = [x.split('\t') for x in (O / 'tables' / 'the_two_words.tsv').read_text(encoding='utf-8').rstrip('\n').split('\n')]
    return [dict(zip(L[0], r)) for r in L[1:]]


def points():
    """month number, disease and risk per 10,000 words"""
    out = []
    for r in rows():
        m, y = r['day'].split()
        n = int(r['words'])
        out.append((12 * int(y) + MONTH[m], 10000 * int(r['disease']) / n, 10000 * int(r['risk']) / n))
    return out


def draw():
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new('RGB', (W, H), PAPER)
    D = ImageDraw.Draw(im)

    def font(name, size, weight):
        f = ImageFont.truetype(str(O / 'build' / 'fonts' / name), size)
        v = []
        for q in f.get_variation_axes():
            n = q['name'].decode() if isinstance(q['name'], bytes) else q['name']
            v.append(weight if 'eight' in n else min(max(size, q['minimum']), q['maximum']))
        f.set_variation_by_axes(v)
        return f

    serif = lambda s, w=640: font('newsreader.woff2', s, w)
    sans = lambda s, w: font('inter.woff2', s, w)
    s = 300
    while max(D.textlength(t, font=serif(s)) for t, _ in HEAD) > W - 2 * MX:
        s -= 2
    y = 70
    for t, c in HEAD:
        D.text((MX, y), t, font=serif(s), fill=c)
        y += round(s * 1.06)
    y += 60
    D.text((MX, y), SUB, font=sans(82, 550), fill=SEC)

    P = points()
    x0, x1, top, base = MX + 330, W - MX - 330, y + 260, H - 480
    X = lambda m: x0 + (x1 - x0) * (m - P[0][0]) / (P[-1][0] - P[0][0])
    Y = lambda v: base - (base - top) * v / 70
    D.line((MX, base, W - MX, base), fill=INK, width=5)

    def line(k, c, shape):
        q = [(X(p[0]), Y(p[k])) for p in P]
        big = Image.new('L', (W * 2, H * 2), 0)
        B = ImageDraw.Draw(big)
        B.line([(a * 2, b * 2) for a, b in q], fill=255, width=52, joint='curve')
        im.paste(c, (0, 0), big.resize((W, H), Image.LANCZOS))
        for i, (a, b) in enumerate(q):
            r = 44 if i in (0, len(q) - 1) else 30
            shape((a - r - 8, b - r - 8, a + r + 8, b + r + 8), fill=PAPER)
            shape((a - r, b - r, a + r, b + r), fill=c)
        return q

    g = line(1, GREEN, D.rectangle)
    r = line(2, RED, D.ellipse)
    num, wrd = sans(190, 800), sans(100, 750)
    for q, k, c in ((g, 1, GREEN), (r, 2, RED)):
        D.text((q[0][0] - 80, q[0][1]), f'{P[0][k]:.0f}', font=num, fill=c, anchor='rm')
        D.text((q[-1][0] + 80, q[-1][1] - (70 if k == 1 else 0)), f'{P[-1][k]:.0f}', font=num, fill=c, anchor='lm')
    D.text((g[0][0] + 20, g[0][1] - 90), '\u201cdisease\u201d', font=wrd, fill=GREEN, anchor='ls')
    D.text((r[-1][0] - 110, r[-1][1] - 40), '\u201crisk\u201d', font=wrd, fill=RED, anchor='rs')
    for (day, what), x, a in zip(ENDS, (MX, W - MX), ('la', 'ra')):
        D.text((x, base + 60), day, font=sans(92, 750), fill=INK, anchor=a)
        D.text((x, base + 180), what, font=sans(78, 550), fill=SEC, anchor=a)
    D.text((MX, H - 110), SOURCE, font=sans(52, 600), fill=MUT)
    return im


def difference(im):
    """how many pixels of CARD.png are not as drawn"""
    from PIL import Image, ImageChops
    with Image.open(O / 'CARD.png') as f:
        old = f.convert('RGB')
    if old.size != im.size:
        return im.size[0] * im.size[1]
    a, b, c = ImageChops.difference(old, im).split()
    return im.size[0] * im.size[1] - ImageChops.lighter(ImageChops.lighter(a, b), c).histogram()[0]


if __name__ == '__main__':
    card = draw()
    if '--write' in sys.argv:
        card.save(O / 'CARD.png')
        print('card written')
    else:
        n = difference(card)
        print(n, 'pixels differ')
        print('card: FAIL' if n else 'card: PASS')
        sys.exit(1 if n else 0)
