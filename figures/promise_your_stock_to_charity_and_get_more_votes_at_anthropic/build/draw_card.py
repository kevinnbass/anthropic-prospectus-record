"""Draws CARD.png and two previews. Every quoted word is looked up in tables/the_words.tsv first."""
import csv, sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
W, L, R = 3000, 130, 2870
PAPER, INK, GRAY, YELLOW = '#faf9f5', '#141413', '#55534c', '#ffe27a'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


class Card:
    def __init__(self):
        self.im = Image.new('RGB', (W, 3700), PAPER)
        self.g = ImageDraw.Draw(self.im)
        self.words = ' | '.join(r['words'] for r in table('the_words'))

    def text(self, x, y, s, n, w=500, c=INK, serif=False, wide=R-L, gap=1.3):
        """type in lines, y is the first base line; gives back the last one"""
        need(n >= 44, 'type too small: '+s[:30])
        f, line, first = font(n, w, serif), '', True
        for q in s.split(' ')+[None]:
            if q is not None and self.g.textlength((line+' '+q).strip(), font=f) <= wide:
                line = (line+' '+q).strip()
                continue
            if not first:
                y += round(n*gap)
            need(self.g.textlength(line, font=f) <= wide and x+wide <= W, 'too wide: '+line)
            self.g.text((x, y), line, font=f, anchor='ls', fill=c)
            first, line = False, q
        return y

    def quote(self, x, y, s, n, wide, mark, w=440, gap=1.36):
        """a passage word for word, the marked words on yellow"""
        need(s in self.words, 'not in the table: '+s[:60])
        f = font(n, w, True)
        need(all(s.count(m) == 1 for m in mark), 'a mark is not there once')
        hot = [(s.index(m), s.index(m)+len(m)) for m in mark]
        lines, cur, at = [[]], 0, 0
        for q in s.split(' '):
            i = s.index(q, at)
            at = i+len(q)
            z = self.g.textlength(q, font=f)
            if cur and cur+z > wide:
                lines.append([])
                cur = 0
            lines[-1].append((q, cur, z, any(a <= i < b for a, b in hot)))
            cur += z+self.g.textlength(' ', font=f)
        for k, l in enumerate(lines):
            yy = y+round(k*n*gap)
            for a, (q, xx, z, h) in enumerate(l):
                if h:
                    to = l[a+1][1] if a+1 < len(l) and l[a+1][3] else xx+z+8
                    self.g.rectangle((x+xx-8, yy-round(n*.84), x+to, yy+round(n*.3)), fill=YELLOW)
            for q, xx, z, h in l:
                self.g.text((x+xx, yy), q, font=f, anchor='ls', fill=INK)
        return y+round((len(lines)-1)*n*gap)


def draw():
    c = Card()
    ex = {r['who']: int(r['voting shares']) for r in table('the_example')}
    a, b = ex['ten years of work, nothing promised'], ex['starts today, promises 10,000 shares']
    y = c.text(L, 250, 'At Anthropic, one share promised to charity earns one voting share', 142, 650, serif=True, gap=1.1)
    y = c.text(L, y+124, 'The special shares are for employees only. Two examples by the rule below:', 58, 500, GRAY)
    accent, full = '#9a3e20', 1900
    y += 130
    c.text(L, y, 'Ten years of work, nothing promised', 58, 620)
    c.g.rectangle((L, y+36, L+max(4, round(full*a/b)), y+156), fill='#8d877a')
    c.text(L+60, y+130, f'{a:,} voting shares', 104, 650, serif=True)
    y += 270
    c.text(L, y, 'First day of work, 10,000 shares promised to charity', 58, 620)
    c.g.rectangle((L, y+36, L+full, y+156), fill=accent)
    c.text(L+full+50, y+130, f'{b:,}', 104, 650, accent, True, wide=600)
    y += 156+130
    c.text(L, y, 'The rule, in Anthropic’s prospectus of November 18, 2026, page 258', 58, 620)
    top = y+44
    e = c.quote(L+60, top+140, 'Class E common stock, which will be issued to our employees as follows: (i) one share of Class E common stock for each six months of employment completed with us and (ii) one share of Class E common stock for each share of Class A common stock that such employee has pledged to donate through our donation matching program, or any similar program we may establish in the future.', 101, R-L-110, ('one share of Class E common stock for each six months', 'one share of Class E common stock for each share', 'pledged to donate'))
    c.g.rectangle((L, top, R, e+86), outline='#a39c8c', width=4)
    y = c.text(L, e+86+110, 'These shares vote only on certain matters: one board seat, if a board committee objects to the trust’s choice, and some changes to that trust, which picks most of the board. The co-founders get none. None had been handed out by September 30, 2026.', 52, 480, GRAY, gap=1.36)
    y = c.text(L, y+74, 'The words of the rule are set in our type, the yellow is ours. The two employees are made up. Source: SEC, Form 424(b)(4).', 46, 480, GRAY, gap=1.36)
    need(y+90 <= 3600, 'too high')
    return c.im.crop((0, 0, W, y+90))


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    if '--write' in sys.argv:
        for n, i in pictures():
            i.save(ROOT/n)
            print(n, i.size)
