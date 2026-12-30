"""Draws CARD.png and the previews: one task out of a job ad of Anthropic's beside the ad for outside safety testers."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, PALE, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2b4a6f', '#d8d2c4', '#f6df8e'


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

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=450, c=INK, lh=1.28, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
        for i, z in enumerate(words):
            if line and d.textlength(' '.join(words[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    Q = {r['what']: r for r in table('quotations')}
    N = {r['words']: r for r in table('counted')}
    need(N['shape findings']['ads that have them'] == '1' and N['shape findings']['of ads'] == '735', 'one of 735')
    lo, hi = Q['the task']['pay a year'].split(' to ')

    def crop(name, x, y, w, pad=26):
        """a cut-out of the saved page in a frame w wide; returns its lower edge"""
        y = int(y)
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
            k = (w-2*pad)/z.width
            z = z.resize((round(z.width*k), round(z.height*k)), Image.Resampling.LANCZOS)
        h = z.height+2*pad
        d.rectangle((x, y, x+w, y+h), fill='#bdb6a6')
        d.rectangle((x+3, y+3, x+w-3, y+h-3), fill=z.getpixel((2, 2)))
        im.paste(z, (x+pad, y+pad))
        return y+h

    t(L, 196, 'Anthropic studies your job. Its press manager', 172, 600, serif=True, width=RR-L)
    t(L, 392, 'will “shape findings early”.', 200, 600, RUST, serif=True)
    t(L, 506, 'Job ad: Communications Manager, The Anthropic Institute. Up since October 22, 2026. The only one of 735 ads that says it.', 62, 450, SEC, width=RR-L)
    d.line((L, 552, RR, 552), fill=INK, width=4)
    t(L, 652, '1  One of the tasks, cut out of the ad', 72, 780)
    low = crop('shape.png', L, 700, 2330)
    x = 2520
    t(x, 748, 'It pays', 62, 600, SEC)
    t(x, 946, lo, 190, 700, serif=True, width=RR-x)
    t(x, 1036, 'to', 62, 600, SEC)
    t(x, 1234, hi, 190, 700, serif=True, width=RR-x)
    t(x, 1326, 'a year', 62, 600, SEC)
    y = max(low, 1330)+108
    t(L, y, 'One team studies “AI’s effect on jobs, wages, and the broader economy”. The other studies how people use Claude.', 62, 520, SEC, width=RR-L)
    y += 60
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+102, '2  Safety tests of the AI get a different sentence', 72, 780)
    y += 150
    x2, w1 = 1860, 1640
    d.rectangle((L, y, L+w1, y+14), fill=RUST)
    d.rectangle((x2, y, RR, y+14), fill=BLUE)
    t(L, y+110, 'Research on your job', 84, 800, RUST)
    t(x2, y+110, 'Safety tests of the AI', 84, 800, BLUE)
    y += 200
    for lab, a, b in (('Who does it', 'Anthropic’s economists', 'Evaluators from outside'),
                      ('Who is being hired', 'A communications manager', 'A program manager who works with them')):
        for x, s in ((L, a), (x2, b)):
            t(x, y, lab, 50, 500, MUTE)
            t(x, y+82, s, 70, 600, width=w1)
        y += 186
    t(L, y, 'What the ad wants', 50, 500, MUTE)
    t(x2, y, 'What the ad wants', 50, 500, MUTE)
    a = para(L, y+118, '“shape findings early”', 104, w1, 560, lh=1.16, mark='“shape findings early”')
    b = para(x2, y+118, '“protecting evaluators’ ability to publish their own conclusions”', 104, w1, 560, lh=1.16, mark='publish their own conclusions”')
    y = max(a, b)-10
    t(L, y, 'On who has the last word', 50, 500, MUTE)
    t(x2, y, 'On who has the last word', 50, 500, MUTE)
    a = para(L, y+88, 'The ad says nothing.', 70, w1, 480, lh=1.2)
    b = para(x2, y+88, 'CEO Dario Amodei wants them to publish “without editorial control by Anthropic”.', 70, w1, 480, lh=1.2)
    y = max(a, b)-14
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+102, '3  Two more lines of the ad for the communications manager', 72, 780, width=RR-L)
    y += 196
    t(L, y, 'A task', 54, 600, SEC)
    y = crop('press.png', L, y+28, RR-L)+80
    t(L, y, 'And what “strong candidates may also have”', 54, 600, SEC)
    y = crop('say.png', L, y+28, RR-L)+56
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('It may only mean how a finding is told. No document here shows a finding that was changed.', SEC),
                   ('In December the same economists reported that “AI has not visibly affected unemployment or wages”. That doesn’t help the CEO’s warning, and Anthropic published it.', SEC),
                   ('The testers are for safety, not for jobs, and Anthropic can black out security and business secrets in their reports.', SEC),
                   ('Sources: Anthropic’s job board, all 735 ads searched on Dec. 30, 2026, when this one was open; Amodei’s essay of September 2026. Addresses on the page.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
