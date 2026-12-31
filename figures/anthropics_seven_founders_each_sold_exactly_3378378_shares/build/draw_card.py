"""Draws CARD.png and two previews: seven equal bars, from tables/the_seven.tsv."""
import csv, sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, R = 3000, 3600, 110, 2890
paper, ink, sec, rule = '#faf9f5', '#141413', '#4a4843', '#a39b8b'
rust, yellow = '#b5321a', '#ffe27a'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(n, w, serif):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


class Card:
    def __init__(self):
        self.im = Image.new('RGB', (W, H), paper)
        self.g = ImageDraw.Draw(self.im)

    def text(self, x, y, s, n, w=500, c=ink, serif=False, align='l'):
        f = font(n, w, serif)
        b = self.g.textbbox((x, y), s, font=f, anchor=align+'s')
        need(n >= 44 and b[0] >= 0 and b[2] <= R+40, 'text runs out: '+s+' '+str(b))
        self.g.text((x, y), s, font=f, anchor=align+'s', fill=c)
        return b

    def words(self, x, y, s, n, wide, mark=(), w=480, serif=True, c=ink, gap=1.36):
        """sets a passage word by word, the marked part on yellow; gives the last baseline"""
        f = font(n, w, serif)
        hot = [(s.index(m), s.index(m)+len(m)) for m in mark]
        lines, cur, at = [[]], 0, 0
        for word in s.split(' '):
            i = s.index(word, at)
            at = i+len(word)
            z = self.g.textlength(word, font=f)
            if cur and cur+z > wide:
                lines.append([])
                cur = 0
            lines[-1].append((word, cur, z, any(a <= i < b for a, b in hot)))
            cur += z+self.g.textlength(' ', font=f)
        for k, line in enumerate(lines):
            yy = y+round(k*n*gap)
            for a, (word, xx, z, h) in enumerate(line):
                if h:
                    to = line[a+1][1] if a+1 < len(line) and line[a+1][3] else xx+z+8
                    self.g.rectangle((x+xx-8, yy-round(n*.86), x+to, yy+round(n*.3)), fill=yellow)
            for word, xx, z, h in line:
                self.g.text((x+xx, yy), word, font=f, anchor='ls', fill=c)
        return y+round((len(lines)-1)*n*gap)


def draw():
    k = Card()
    rows = table('the_seven')
    sold = {int(r['sold'].replace(',', '')) for r in rows}
    need(len(rows) == 7 and len(sold) == 1, 'seven equal rows')
    n = f'{sold.pop():,}'
    k.text(L, 250, 'Anthropic’s seven founders', 170, 640, serif=True)
    k.text(L, 450, 'each sold exactly '+n+' shares', 170, 640, rust, True)
    k.text(L, 588, 'Shares sold by each stockholder in Anthropic’s public offering, November 2026', 64, 480, sec)
    k.g.line((L, 656, R, 656), fill=ink, width=5)
    y, x0, x1 = 716, 1010, 2300
    for r in rows:
        k.text(x0-50, y+104, r['founder'], 80, 560, align='r')
        k.g.rectangle((x0, y+14, x1, y+138), fill=rust)
        k.text(x1+44, y+106, n, 92, 720)
        y += 172
    k.text(x0-50, y+104, 'Other stockholders', 80, 560, align='r')
    k.g.line((x0+3, y+14, x0+3, y+138), fill=ink, width=6)
    k.text(x0+50, y+106, '0', 92, 720)
    y += 190
    k.g.line((L, y, R, y), fill=ink, width=5)
    total = next(r['number'] for r in table('the_sum') if r['what'] == 'proceeds to the selling stockholders, before expenses')
    need(total == '$1,949,565,525', 'total')
    k.text(L, y+124, 'Together: $1.95 billion, before expenses. None of it went to the company.', 76, 680)
    k.text(L, y+222, 'Each sold about 1.4% of the shares that the prospectus counts for that founder.', 56, 450, sec)
    k.text(L, y+300, 'Source: Anthropic’s prospectus of November 18, 2026, cover and page 298.', 56, 450, sec)
    return k.im.crop((0, 0, W, y+380))


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    if '--write' in sys.argv:
        for n, i in pictures():
            i.save(ROOT/n)
