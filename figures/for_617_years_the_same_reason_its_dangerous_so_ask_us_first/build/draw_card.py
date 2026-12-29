"""Draws CARD.png out of tables/gates.tsv and the fonts in build.
python3 -IB build/draw_card.py          draws the card again and compares every pixel with CARD.png, the last line is "card: PASS"
python3 -IB build/draw_card.py --write  writes CARD.png"""
import sys
from pathlib import Path
O = Path(__file__).resolve().parent.parent
PAPER, INK, SEC, MUT = '#faf9f5', '#141413', '#4a4843', '#77736a'
GREEN, RED = '#2f6b4a', '#9a3e20'
W, H, MX = 3000, 3750, 100
HEAD = ('For {} years, the same reason:', 'It\u2019s dangerous, so ask us first.')
FOOT = ('We picked these six. The government lost in 1971.', 'The two AI companies wanted the government to decide.')
YEAR_X, LINE_X, TEXT_X = MX, 725, 900


def table(name):
    lines = [x.split('\t') for x in (O / 'tables' / name).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    return [dict(zip(lines[0], x)) for x in lines[1:]]


def words():
    """every line on the card, in its order"""
    g = table('gates.tsv')
    out = [HEAD[0].format(int(g[-1]['year']) - int(g[0]['year'])), HEAD[1]]
    for r in g:
        out += [r['year'], r['label_on_the_card'], '\u201c' + r['reason_on_the_card'] + '\u201d']
    return out + list(FOOT)


def draw():
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new('RGB', (W, H), PAPER)
    D = ImageDraw.Draw(im)
    cache = {}

    def font(name, size, weight):
        if (name, size, weight) not in cache:
            f = ImageFont.truetype(str(O / 'build' / 'fonts' / name), size)
            v = []
            for q in f.get_variation_axes():
                n = q['name'].decode() if isinstance(q['name'], bytes) else q['name']
                v.append(weight if 'eight' in n else min(max(size, q['minimum']), q['maximum']))
            f.set_variation_by_axes(v)
            cache[name, size, weight] = f
        return cache[name, size, weight]

    serif = lambda s, w=640: font('newsreader.woff2', s, w)
    sans = lambda s, w: font('inter.woff2', s, w)

    def fit(lines, width, start):
        s = start
        while max(D.textlength(t, font=serif(s)) for t in lines) > width:
            s -= 2
        return s

    T = words()
    n = len(FOOT)
    head, rows, foot = T[:2], [T[i:i + 3] for i in range(2, len(T) - n, 3)], T[-n:]
    s = fit(head, W - 2 * MX, 260)
    D.text((MX, 60), head[0], font=serif(s), fill=INK)
    D.text((MX, 60 + round(s * 1.1)), head[1], font=serif(s), fill=RED)
    top = 60 + round(s * 2.2) + 130
    q = fit([r[2] for r in rows], W - MX - TEXT_X, 220)
    step = 450
    mid = [top + step * i + 170 for i in range(len(rows))]
    D.line((LINE_X, mid[0] - 150, LINE_X, mid[-1]), fill=MUT, width=16)
    for y, (year, label, quote) in zip(mid, rows):
        c = RED if int(year) > 2000 else INK
        D.rounded_rectangle((LINE_X - 110, y - 34, LINE_X + 110, y + 34), 14, fill=c)
        for x in (LINE_X - 110, LINE_X + 78):
            D.rounded_rectangle((x, y - 84, x + 32, y + 84), 10, fill=c)
        D.text((YEAR_X, y), year, font=sans(172, 800), fill=c, anchor='lm')
        D.text((TEXT_X, y - 92), label, font=sans(92, 650), fill=SEC, anchor='lm')
        D.text((TEXT_X, y + 42), quote, font=serif(q), fill=c, anchor='lm')
    y = mid[-1] + 200
    D.line((MX, y, W - MX, y), fill=INK, width=5)
    for i, line in enumerate(foot):
        D.text((MX, y + 85 + 110 * i), line, font=sans(84, 600), fill=SEC, anchor='lm')
    end = y + 170 + 110 * (n - 1)
    if end > H:
        raise ValueError(f'the card is too long: {end}')
    return im.crop((0, 0, W, end))


def difference(im):
    """how many pixels of CARD.png are not as drawn"""
    from PIL import Image, ImageChops
    with Image.open(O / 'CARD.png') as f:
        old = f.convert('RGB')
    if old.size != im.size:
        return im.size[0] * im.size[1]
    r, g, b = ImageChops.difference(old, im).split()
    return im.size[0] * im.size[1] - ImageChops.lighter(ImageChops.lighter(r, g), b).histogram()[0]


if __name__ == '__main__':
    card = draw()
    if '--write' in sys.argv:
        card.save(O / 'CARD.png')
        print('card written', card.size)
    else:
        n = difference(card)
        print(n, 'pixels differ')
        print('card: FAIL' if n else 'card: PASS')
        sys.exit(1 if n else 0)
