"""Draws CARD.png and three previews: the marked sentence of page 215, the price, and the four steps from the user to the work."""
import csv
import re
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 4320, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#f6df8e'
BANDS = ('#d9775a', '#c85a38', '#b23a14', '#7d260b')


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
    q = {r['key']: r for r in table('quotations')}

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 46, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=480, lh=1.2, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, True), [], []
        m = mark.split()
        hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
        need(len(hits) == 1, 'mark: '+mark)
        a, b = hits[0], hits[0]+len(m)
        for i in range(len(words)):
            if line and d.textlength(' '.join(words[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        lines.append(line)
        y -= (len(lines)-1)*size*lh/2
        for line in lines:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.84, x2+8, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=INK, font=f, anchor='ls')
            y += size*lh

    # title
    t(L, 210, 'Pay for Claude and you’re Anthropic’s', 206, 600, serif=True, width=RR-L)
    t(L, 430, '“powerful top-of-funnel engine”', 226, 600, RUST, serif=True, width=RR-L)
    t(L, 546, 'That’s what Anthropic told its investors about people who pay for Claude and use it for work.', 62, 450, SEC, width=RR-L)
    d.line((L, 596, RR, 596), fill=INK, width=4)
    # the sentence and the price
    x2 = 2480
    t(L, 696, 'What the investors read', 80, 780)
    t(L, 768, 'Prospectus for Anthropic’s stock, November 18, 2026, '+q['engine']['place'], 52, 500, SEC)
    with Image.open(ROOT/'build/crops/engine.png') as z:
        z = z.convert('RGB')
    y0, y1 = 806, 806+z.height+52
    d.rectangle((L, y0, x2-90, y1), fill='#bdb6a6')
    d.rectangle((L+3, y0+3, x2-93, y1-3), fill='white')
    im.paste(z, (L+50, y0+26))
    m = re.fullmatch(r'\$(\d+) Per month with annual subscription discount .*\$(\d+) if billed monthly\.', q['price']['exact words'])
    need(m, 'the price')
    t(x2, 696, 'What you read', 80, 780)
    t(x2, 768, 'Claude’s price page, December 30, 2026', 52, 500, SEC, width=RR-x2)
    t(x2-16, y0+466, '$'+m[2], 540, 700, RUST, serif=True, width=RR-x2)
    t(x2, y0+640, 'a month for Claude Pro', 84, 780, width=RR-x2)
    t(x2, y0+800, 'What is it for?', 60, 500, SEC)
    a, b = q['everyday']['exact words'].rsplit(' ', 1)
    t(x2, y0+936, '“'+a, 150, 560, serif=True, width=RR-x2)
    t(x2, y0+1090, b+'”', 150, 560, serif=True)
    t(x2, y1-6, f'${m[1]} a month if you pay for the year', 52, 500, SEC, width=RR-x2)
    y = y1+66
    t(L, y, '“Prosumers” are people who pay for AI and use it for office work. We marked the words and set the sentence in shorter lines.', 50, 450, MUTE, width=RR-L)
    y += 46
    d.line((L, y, RR, y), fill=INK, width=4)
    # the funnel
    t(L, y+110, 'First you, then your team, then the whole company', 92, 780, width=RR-L)
    y += 160
    S, h, cx, top, step = table('the_funnel'), 232, 730, 630, 115
    marks = ('pull Claude into their organizations”', 'to team-wide”', 'the organization runs on”', 'next workflow worth automating”')
    for i, (r, col, mk) in enumerate(zip(S, BANDS, marks)):
        a, b, yb = top-i*step, top-(i+1)*step, y+h-12
        d.polygon(((cx-a, y), (cx+a, y), (cx+b, yb), (cx-b, yb)), fill=col)
        t(cx, (y+yb)/2+30, r['who or what'], 88 if i < 3 else 74, 780, 'white', a='m')
        x = 1480
        para(x, (y+yb)/2+24, '“'+r['words on the card']+'”', 82, 1640, mark=mk)
        t(RR, (y+yb)/2+22, r['place'], 50, 500, MUTE, a='r')
        if i < 3:
            d.line((x, y+h-6, RR, y+h-6), fill=RULE, width=3)
        y += h
    y += 30
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('Plenty of software gets into offices this way, one employee at a time. The drawing and its four steps are ours.', SEC),
                   ('The prospectus says that AI “will make humans far more capable”. Page 215 speaks of automating workflows, not people.', SEC),
                   ('Sources: Anthropic, Form 424(b)(4), Nov. 18, 2026; claude.com/pricing. Every quotation, with its address, is on the public page.', MUTE)):
        y += 72
        t(L, y, s, 54, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+60)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
