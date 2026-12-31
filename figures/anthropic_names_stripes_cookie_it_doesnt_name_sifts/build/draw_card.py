"""Draws the card: three rows cut out of Anthropic's own cookie table, and one line with the certificate. python3 -IB build/draw_card.py"""
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, YELLOW = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ffe27a'
TITLE = [[('Anthropic names Stripe\u2019s cookie.', INK)], [('It doesn\u2019t name Sift\u2019s.', RUST)]]
SUB = 'Three rows of Anthropic\u2019s own cookie tables, December 31, 2026'
ROWS = [('Stripe\u2019s cookie', INK, 'stripe.png', 'Stripe'), ('TikTok\u2019s cookie', INK, 'tiktok.png', 'TikTok'), ('Sift\u2019s cookie', RUST, 'sift.png', 'First')]
STRIP = [('The Claude app sends device details to ', INK), ('s-cdn.anthropic.com', RUST)], [('Its certificate, seen Dec. 31, 2026, is made out to ', INK), ('\u201cSift Science, Inc.\u201d', RUST)]
FOOT = ['Sift is a fraud detection company. It stands on Anthropic\u2019s public list of subprocessors. \u201cFirst\u201d is also the',
        'technical word for a cookie set under the site\u2019s own name. Sources: Anthropic, \u201cWhat Cookies Does Anthropic Use?\u201d',
        'and Trust Center, both Dec. 31, 2026; Sift\u2019s script on that address (it names __ssid); Kaamel, Oct. 30, 2026. Yellow is ours.']


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def word_box(im):
    """where the first line of the fourth column stands: found from the picture itself, so no number is typed"""
    g = im.convert('L')
    w, h = g.size
    y = h//2
    cols = [x for x in range(w) if all(g.getpixel((x, k)) < 225 for k in range(30, h-30, 7))]
    edges = [x for i, x in enumerate(cols) if i == 0 or x-cols[i-1] > 5]
    edges = [x for x in edges if 20 < x < w-20]
    a, b = edges[2]+12, edges[3]-6
    band = g.crop((a, 40, b, h//2-14)).point(lambda v: 255 if v < 140 else 0)
    x0, y0, x1, y1 = band.getbbox()
    return a+x0-22, 40+y0-18, a+x1+22, 40+y1+20


def card():
    im = Image.new('RGB', (W, 3600), PAPER)
    g = ImageDraw.Draw(im)
    y = 60
    for row in TITLE:
        y += 196
        x = L
        for t, c in row:
            f = font(184, 650, True)
            assert x+f.getlength(t) <= R, 'the title is too wide'
            g.text((x, y), t, font=f, fill=c, anchor='ls')
            x += f.getlength(t)
    y += 122
    g.text((L, y), SUB, font=font(68, 520), fill=SEC, anchor='ls')
    y += 64

    def cut(name, y):
        p = Image.open(HERE/'crops'/name).convert('RGB')
        if name != 'head.png':
            b = word_box(p)
            p.paste(ImageChops.multiply(p.crop(b), Image.new('RGB', (b[2]-b[0], b[3]-b[1]), YELLOW)), b)
        p = p.resize((R-L, round(p.height*(R-L)/p.width)), Image.Resampling.LANCZOS)
        im.paste(p, (L, y))
        g.rectangle((L, y, R-1, y+p.height-1), outline=RULE, width=4)
        return y+p.height
    y = cut('head.png', y)
    for label, c, name, _ in ROWS:
        y += 92
        g.text((L, y), label, font=font(70, 650), fill=c, anchor='ls')
        y = cut(name, y+30)
    y += 60
    g.line((L, y, R, y), fill=RULE, width=4)
    for row in STRIP:
        y += 104
        x = L
        for t, c in row:
            f = font(74, 620)
            g.text((x, y), t, font=f, fill=c, anchor='ls')
            x += f.getlength(t)
        assert x <= R, x
    y += 46
    g.line((L, y, R, y), fill=RULE, width=4)
    y += 24
    for t in FOOT:
        y += 64
        f = font(48, 500)
        assert L+f.getlength(t) <= R, (t, f.getlength(t))
        g.text((L, y), t, font=f, fill=SEC, anchor='ls')
    return im.crop((0, 0, W, y+74))


def pictures():
    c = card()
    yield 'CARD.png', c
    for n in (390, 1000):
        yield f'preview{n}.png', c.resize((n, round(c.height*n/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    for name, im in pictures():
        im.save(HERE.parent/name)
        print(name, im.size)
