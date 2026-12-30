"""Draws CARD.png and three previews: what Anthropic told its investors, what a user accepts, and the cover of some outside testers."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST = '#faf9f5', '#141413', '#4a4843', '#77736a', '#cfc8b8', '#b23a14'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 44, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor='ls')
        return d.textlength(s, font=font(size, w, serif))

    def crop(name, x, y, x2, low=0):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        if z.width > x2-x-46:
            z = z.resize((x2-x-46, round(z.height*(x2-x-46)/z.width)), Image.Resampling.LANCZOS)
        h = max(z.height+44, low-y)
        d.rectangle((x, y, x2, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x2-3, y+h-3), fill='white')
        im.paste(z, (x+23, y+(h-z.height)//2))
        return y+h

    Q = {r['key']: r for r in table('quotations')}
    M = [r['the most'] for r in table('the_most_each_is_promised')]
    big = '$'+Q['cap']['exact words'].split('AND $')[1].strip('.')
    need(M[0] == big and M[1] == '$120', 'the limit')
    google = Q['google']['exact words'].split('(1) ')[1].split(' or')[0]
    need(M[3] == google, 'the limit of Google')
    need('without a cap on our liability' in Q['testers']['exact words'], 'the testers')

    t(L, 210, 'Investors got the warning.', 226, 600, serif=True)
    t(L, 436, f'Claude’s users got a {big} limit.', 226, 600, RUST, serif=True, width=RR-L)
    t(L, 548, 'Two documents of Anthropic’s: the prospectus for its stock, and the consumer terms that you accept when you use Claude.', 62, 450, SEC, width=RR-L)
    d.line((L, 594, RR, 594), fill=INK, width=4)
    c1, x2 = 1770, 1850
    t(L, 700, 'What Anthropic told its investors', 86, 780, width=c1-L)
    t(L, 772, 'Prospectus, November 18, 2026, page 31', 54, 500, SEC)
    t(x2, 700, 'What you accept as a user', 86, 780, width=RR-x2)
    t(x2, 772, 'Consumer Terms, section 11, read December 30, 2026', 54, 500, SEC, width=RR-x2)
    end = crop('mind.png', L, 814, c1)
    t(x2-22, 1336, big, 650, 650, RUST, serif=True)
    t(x2, 1488, 'or what you paid in six months, if that is more', 80, 700, width=RR-x2)
    t(x2, 1572, 'That is the most that Anthropic says it would owe you.', 60, 500, SEC, width=RR-x2)
    with Image.open(ROOT/'build/crops/cap.png') as z:
        top = end-44-z.height
    t(x2, top-28, f'If you pay $20 a month, that is {M[1]}.', 60, 500, SEC)
    need(crop('cap.png', x2, top, RR) == end, 'the two columns end together')
    y = end+66
    t(L, y, 'In this prospectus, “super intelligence” is another word for AI. We set the sentence in shorter lines.', 54, 450, MUTE, width=RR-L)
    y += 44
    d.line((L, y, RR, y), fill=INK, width=4)
    a = t(L, y+104, 'Some outside testers of Claude: ', 86, 780)
    t(L+a, y+104, '“without a cap”', 86, 780, RUST)
    t(L, y+176, 'Prospectus, page 54. If outsiders sue them over certain things, Anthropic has to pay.', 58, 500, SEC, width=RR-L)
    y = crop('testers.png', L, y+214, RR)+50
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, c in ((f'Google limits what it owes, too: {google}, or 12 months of fees if that is more. Anthropic’s terms say that some places don’t allow such limits.', SEC),
                 ('The testers’ cover is for claims of outsiders against them, your limit is for your own claims. These agreements generally have a limit, too, but some don’t.', SEC),
                 ('Anthropic studies the question. In its survey of about 2,000 users, published in December, how much they used Claude had almost no link', SEC),
                 ('with how well they were doing. The study says that it can’t tell what causes what, and that six months may be too short to see it.', SEC),
                 ('Sources: Anthropic, Form 424(b)(4), Nov. 18, 2026; Consumer Terms, in effect since Oct. 8, 2025; study of Dec. 2, 2026. Google, Terms of Service.', MUTE)):
        y += 70
        t(L, y, s, 52, 450, c, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
