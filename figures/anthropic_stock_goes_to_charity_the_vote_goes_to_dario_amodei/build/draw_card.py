"""Draws CARD.png out of the tables, the photographed passage and the fonts in build.
python3 -IB build/draw_card.py          draws the card again and compares every pixel with CARD.png, the last line is "card: PASS"
python3 -IB build/draw_card.py --write  writes CARD.png"""
import sys
from pathlib import Path
O = Path(__file__).resolve().parent.parent
PAPER, INK, SEC, MUT, HAIR = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0'
ACC, ACCT, GREY = '#c96442', '#9a3e20', '#b9b4a7'
BAND, PALE = '#e6b9a4', '#e3dfd3'
W, H = 3600, 4400
mx = 110
HEAD = ('Anthropic stock goes to charity.', 'The vote goes to Dario Amodei.')
FROM = ('72 contributors', 'not named in the tax return')
STOCK = 'in Anthropic stock, 2025'
FUND = ('Daffy', 'a charity fund')
MONEY = ('The money', 'to charities that the givers suggest')
VOTE = ('The vote', 'Dario Amodei, CEO of Anthropic')
LABEL = 'The agreement of Anthropic and Daffy, October 6, 2025. The Proxyholder is Anthropic\u2019s CEO.'
FOOT = ("Not covered: stock from Amodei, Amodei\u2019s family and affiliates. The CEO has to treat this stock like affiliates\u2019 stock of the same class. With a second fund, Dechomai, it was {} shares, less than 1 percent of Anthropic. "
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
    D.text((mx, 70), HEAD[0], font=serif(s), fill=INK)
    y = 70 + round(s * 1.12)
    D.text((mx, y), HEAD[1], font=serif(s), fill=ACCT)
    y += round(s * 1.12) + 110

    # one stream: the stock goes into the fund, and there the money and the vote part
    top = y
    x0, x1, x2, bar, wide = mx, 1720, 2430, 28, 300     # the stock, the fund, the two ends
    half = wide // 2
    m0 = top + 640                                        # the middle of the stream
    m1, m2 = top + 330, top + 890                         # the middle of the money, of the vote
    k = 3                                                 # drawn three times as large and made smaller: smooth edges
    big = Image.new('RGB', (W * k, 1100 * k), PAPER)
    B = ImageDraw.Draw(big)

    def rect(x, y1, y2, c):
        B.rectangle((x * k, (y1 - top) * k, (x + bar) * k - 1, (y2 - top) * k - 1), fill=c)

    B.rectangle(((x0 + bar) * k, (m0 - half - top) * k, x1 * k, (m0 + half - top) * k), fill=PALE)
    for a, b, c in ((m0 - half, m1 - half // 2, PALE), (m0, m2 - half // 2, BAND)):
        up, down, n = [], [], 160
        for i in range(n + 1):
            t = i / n
            e = t * t * t * (t * (6 * t - 15) + 10)
            x, yy = x1 + bar + (x2 - x1 - bar) * t, a + (b - a) * e - top
            up.append((x * k, yy * k))
            down.append((x * k, (yy + half) * k))
        B.polygon(up + down[::-1], fill=c)
    rect(x0, m0 - half, m0 + half, INK)
    rect(x1, m0 - half, m0 + half, INK)
    rect(x2, m1 - half // 2, m1 + half // 2, GREY)
    rect(x2, m2 - half // 2, m2 + half // 2, ACC)
    im.paste(big.resize((W, 1100), Image.LANCZOS), (0, top))
    D = ImageDraw.Draw(im)
    D.text((x0, top + 170), dollars, font=serif(200), fill=INK, anchor='ls')
    D.text((x0, top + 285), STOCK, font=sans(76, 650), fill=INK, anchor='ls')
    D.text((x0 + bar + 60, m0 - 12), FROM[0], font=sans(84, 700), fill=INK, anchor='ls')
    D.text((x0 + bar + 60, m0 + 84), FROM[1], font=sans(66, 450), fill=SEC, anchor='ls')
    D.text((x1 + bar, m0 - half - 106), FUND[0], font=serif(130), fill=INK, anchor='rs')
    D.text((x1 + bar, m0 - half - 30), FUND[1], font=sans(62, 450), fill=SEC, anchor='rs')
    for m, (a, b), c in ((m1, MONEY, INK), (m2, VOTE, ACCT)):
        D.text((x2 + bar + 50, m - 4), a, font=serif(160), fill=c, anchor='ls')
        s = 68
        while D.textlength(b, font=sans(s, 500)) > W - mx - x2 - bar - 50:
            s -= 1
        D.text((x2 + bar + 50, m + 88), b, font=sans(s, 500), fill=SEC, anchor='ls')
    y = m2 + half // 2 + 110

    # the agreement
    D.line((mx, y, W - mx, y), fill=HAIR, width=5)
    y = para(mx, y + 34, LABEL, sans(60, 700), W - 2 * mx, INK, 78) + 24
    with Image.open(O / 'build/crops/agreement.png') as f:
        p = f.convert('RGB')
    w = W - 2 * mx - 100
    p = p.resize((w, round(w * p.size[1] / p.size[0])), Image.LANCZOS)
    D.rectangle((mx, y, W - mx, y + p.size[1] + 70), fill='#ffffff', outline=HAIR, width=5)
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
