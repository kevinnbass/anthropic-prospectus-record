"""Draws CARD.png out of the tables, the photographed passage and the fonts in build.
python3 -IB build/draw_card.py          draws the card again and compares every pixel with CARD.png, the last line is "card: PASS"
python3 -IB build/draw_card.py --write  writes CARD.png"""
import sys
from pathlib import Path
O = Path(__file__).resolve().parent.parent
PAPER, INK, SEC, MUT, HAIR = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0'
GREEN, RED = '#2f6b4a', '#9a3e20'
W, H = 3600, 4400
mx = 110
HEAD = ('Anthropic stock goes to charity.', 'The vote goes to Dario Amodei.')
FROM = ('72 contributors', 'not named in the tax return')
STOCK = 'in Anthropic stock, 2025'
FUND = ('Daffy', 'a charity fund')
MONEY = ('The money', 'to charities that the givers pick')
VOTE = ('The vote', 'Dario Amodei, CEO of Anthropic')
LABEL = 'The agreement of Anthropic and Daffy, October 6, 2025. The Proxyholder is Anthropic\u2019s CEO.'
FOOT = ("Not covered: stock from Amodei, Amodei\u2019s family and affiliates. With a second fund, Dechomai, it was {} shares, less than 1 percent of Anthropic. "
        'The company itself can give, too. No paper that we opened shows a vote cast.')
SOURCES = 'Sources: Daffy\u2019s IRS Form 990 for 2025; Irrevocable Proxy Agreement, Exhibit 10.12 to Anthropic\u2019s Form S-1; prospectus of November 2026.'


def table(name):
    lines = [x.split('\t') for x in (O / 'tables' / name).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    return [dict(zip(lines[0], x)) for x in lines[1:]]


def numbers():
    """the sums on the card, out of the tables"""
    r = next(x for x in table('private_stock_in_the_returns.tsv') if (x['fund'], x['year']) == ('Daffy Charitable Fund', '2025'))
    n = table('shares_under_the_proxies.tsv')[0]['shares']
    if r['contributors'] != FROM[0].split()[0] or 'Anthropic ' + r['private_stock_received'] not in r['private_stock_held_at_the_end']:
        raise ValueError('the numbers of the card')
    return r['private_stock_received'], n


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

    def para(x, y, t, f, width, fill, lh):
        cur = ''
        for z in t.split() + [None]:
            k = (cur + ' ' + z).strip() if z else None
            if k is None or D.textlength(k, font=f) > width:
                D.text((x, y), cur, font=f, fill=fill)
                y += lh
                cur = z
            else:
                cur = k
        return y

    dollars, shares = numbers()
    s = 270
    while max(D.textlength(t, font=serif(s)) for t in HEAD) > W - 2 * mx:
        s -= 2
    D.text((mx, 70), HEAD[0], font=serif(s), fill=GREEN)
    y = 70 + round(s * 1.12)
    D.text((mx, y), HEAD[1], font=serif(s), fill=RED)
    y += round(s * 1.12) + 90

    def box(x, yy, w, h, a, b, c, big=120):
        D.rounded_rectangle((x, yy, x + w, yy + h), 36, fill='#ffffff', outline=c, width=9)
        s = big
        while D.textlength(a, font=serif(s)) > w - 70:
            s -= 2
        D.text((x + w / 2, yy + h / 2 - 8), a, font=serif(s), fill=c, anchor='ms')
        s = 62
        while D.textlength(b, font=sans(s, 650)) > w - 50:
            s -= 1
        D.text((x + w / 2, yy + h / 2 + 46), b, font=sans(s, 650), fill=SEC, anchor='ma')

    def arrow(a, b, c, w):
        import math
        t = math.atan2(b[1] - a[1], b[0] - a[0])
        e = (b[0] - 70 * math.cos(t), b[1] - 70 * math.sin(t))
        D.line((*a, *e), fill=c, width=w)
        D.polygon([b, (e[0] - 60 * math.sin(t) - 20 * math.cos(t), e[1] + 60 * math.cos(t) - 20 * math.sin(t)), (e[0] + 60 * math.sin(t) - 20 * math.cos(t), e[1] - 60 * math.cos(t) - 20 * math.sin(t))], fill=c)

    # the stock goes to the fund, the money to charities, the vote to the CEO
    bh, bw, fw, rw = 420, 900, 640, 1010
    top = y
    midy = top + 510
    box(mx, midy - bh // 2, bw, bh, *FROM, INK)
    fx = mx + bw + 420
    arrow((mx + bw, midy), (fx, midy), INK, 26)
    box(fx, midy - bh // 2, fw, bh, *FUND, INK, 170)
    rx = W - mx - rw
    box(rx, top, rw, bh, *MONEY, GREEN, 150)
    box(rx, top + 600, rw, bh, *VOTE, RED, 150)
    arrow((fx + fw, midy - 90), (rx, top + bh // 2), GREEN, 20)
    arrow((fx + fw, midy + 90), (rx, top + 600 + bh // 2), RED, 34)
    D.text((mx, midy - bh // 2 - 330), dollars, font=serif(190), fill=INK)
    D.text((mx, midy - bh // 2 - 104), STOCK, font=sans(74, 700), fill=INK)
    y = top + 600 + bh + 100

    # the agreement
    D.line((mx, y, W - mx, y), fill=INK, width=5)
    y = para(mx, y + 34, LABEL, sans(60, 700), W - 2 * mx, INK, 78) + 24
    with Image.open(O / 'build/crops/agreement.png') as f:
        p = f.convert('RGB')
    w = W - 2 * mx - 100
    p = p.resize((w, round(w * p.size[1] / p.size[0])), Image.LANCZOS)
    D.rectangle((mx, y, W - mx, y + p.size[1] + 70), fill='#ffffff', outline=RED, width=6)
    im.paste(p, (mx + 50, y + 35))
    y += p.size[1] + 70 + 50
    y = para(mx, y, FOOT.format(shares), sans(58, 550), W - 2 * mx, SEC, 76) + 10
    y = para(mx, y, SOURCES, sans(44, 600), W - 2 * mx, MUT, 58)
    print('the last line ends at', round(y))
    if y + 50 > H:
        raise ValueError(f'the card is too long: {y}')
    return im.crop((0, 0, W, round(y) + 50))


def difference(im):
    """how many pixels of CARD.png are not as drawn"""
    from PIL import Image, ImageChops
    with Image.open(O / 'CARD.png') as f:
        old = f.convert('RGB')
    if old.size != im.size:
        return im.size[0] * im.size[1]
    d = ImageChops.difference(old, im)
    if not d.getbbox():
        return 0
    r, g, b = d.split()
    return im.size[0] * im.size[1] - ImageChops.lighter(ImageChops.lighter(r, g), b).histogram()[0]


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
