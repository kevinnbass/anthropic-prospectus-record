"""Draws CARD.png and two previews: two passages, word for word from tables/quotations.tsv."""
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
    q = {r['id']: r['words'] for r in table('quotations')}
    k.text(L, 240, '28 million Anthropic shares for charity.', 148, 640, serif=True)
    k.text(L, 420, 'The prospectus doesn’t say to whom.', 148, 640, rust, True)
    k.text(L, 550, 'Anthropic is the company behind the AI Claude. It adds shares when its employees give stock.', 60, 480, sec)

    def box(y, label, words, n, mark):
        k.text(L, y, label, 60, 680)
        z = k.words(L+60, y+66+round(n*1.05), words, n, R-L-120, mark)
        end = z+round(n*.62)
        k.g.rectangle((L, y+40, R, end), outline=rule, width=5)
        return end

    y = box(710, 'The prospectus, November 18, 2026, page F-66', q['Q1'], 124, ('issued 28.0 million shares',))
    y = box(y+140, 'Who picks the receiver? Anthropic’s plan for such gifts, section 2(dd)', '... '+q['Q5'], 88, ('selected by the Administrator',))
    k.text(L, y+120, 'The Administrator is Anthropic’s board, or a committee of the board.', 72, 680)
    z = k.words(L, y+222, 'When a charity fund gets the shares, the employee generally says where they go next. The prospectus names two such funds that can take shares from the company, and it doesn’t say if these went there. Both passages are set in our type.', 56, R-L, w=450, serif=False, c=sec)
    return k.im.crop((0, 0, W, z+90))


def pictures():
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    if '--write' in sys.argv:
        for n, i in pictures():
            i.save(ROOT/n)
