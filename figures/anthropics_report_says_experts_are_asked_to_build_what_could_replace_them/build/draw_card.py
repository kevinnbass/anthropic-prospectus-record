"""Draws CARD.png and three previews: the paralegal's no, the 58 companies, the report's sentence."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, TRACK, RUST, SAND, GREEN, MARK = '#faf9f5', '#141413', '#4a4843', '#6a665d', '#ece7db', '#b23a14', '#e0a184', '#2f6b4a', '#ffe27a'
# left, top and right edge of each crop in points of its page, and the marked words: x from, x to, top of the line
CROPS = {'no': (102, 524, 518, ((175.5, 297.3, 543.6), (408.2, 486.5, 561.6), (108, 208.2, 579.6))),
         'replace': (102, 477, 518, ((410.6, 467.8, 478.8), (108, 481.2, 496.8), (108, 177.7, 514.8)))}
# where the sentence begins (x) with the end of its first line (y), where it ends (x) with the top of its last line (y)
CUT = {'replace': (330.9, 494.9, 179.4, 513.0)}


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

    def para(x, y, s, size, width, w=450, c=INK, lh=1.28, serif=False):
        f, line = font(size, w, serif), ''
        for z in s.split():
            if line and d.textlength(line+' '+z, font=f) > width:
                d.text((x, y), line, fill=c, font=f, anchor='ls')
                y, line = y+size*lh, z
            else:
                line = (line+' '+z).strip()
        d.text((x, y), line, fill=c, font=f, anchor='ls')
        return y+size*lh

    def crop(name, y):
        """a cut-out of the report's page over the whole width, the marked words on yellow"""
        x0, y0, x1, marks = CROPS[name]
        with Image.open(ROOT/'build/crops'/(name+'.png')) as c:
            c = c.convert('RGB')
        k = (RR-L)/(x1-x0)
        c = c.resize((RR-L, round(c.height*(RR-L)/c.width)), Image.Resampling.LANCZOS)
        on = Image.new('RGB', c.size, 'white')
        p = ImageDraw.Draw(on)
        for a, b, top in marks:
            p.rectangle(((a-x0-1.5)*k, (top-y0-1.2)*k, (b-x0+1.5)*k, (top-y0+15.2)*k), fill=MARK)
        y = int(y)
        c = ImageChops.multiply(c, on)
        right, bottom = c.width-1, c.height-1
        edge = [(0, 0), (right, 0), (right, bottom), (0, bottom)]
        if name in CUT:  # cut along the sentence: its first line begins late, its last line ends early
            ax, ay, bx, by = CUT[name]
            ax, ay, bx, by = round((ax-x0)*k), round((ay-y0)*k), round((bx-x0)*k), round((by-y0)*k)
            edge = [(ax, 0), (right, 0), (right, by), (bx, by), (bx, bottom), (0, bottom), (0, ay), (ax, ay)]
        shape = Image.new('L', c.size, 0)
        ImageDraw.Draw(shape).polygon(edge, fill=255)
        im.paste(c, (L, y), shape)
        d.line([(L+a, y+b) for a, b in edge+edge[:2]], fill='#bdb6a6', width=4)
        return y+c.height

    q = {r['key']: r['the words'] for r in table('the_sentences')}
    C = table('the_58_companies')
    need([(r['key'], r['companies of 58']) for r in C] == [('less', 'two-thirds'), ('more', '10'), ('contractors', '9'), ('refusers', '5'), ('position', '2')], 'the companies')
    need('do not want to share with anyone' in q['no'] and 'effectively being asked to build and maintain' in q['replace'] and 'new responsibility' in q['yes'] and 'very few examples of domestic layoffs' in q['few_layoffs'], 'the words of the crops')

    t(L, 214, 'Anthropic: experts are in effect asked', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'to build what could replace them', 206, 600, RUST, serif=True, width=RR-L)
    y = para(L, 532, 'Anthropic interviewed people at 58 of its customers. One was a paralegal, and he kept his job.', 77, RR-L, 560, INK, 1.24)
    d.line((L, y-46, RR, y-46), fill=INK, width=4)

    y += 62
    t(L, y, '1  His bosses wanted his AI method. He said no, then agreed.', 104, 760, width=RR-L)
    y = crop('no', y+42)
    y = para(L, y+98, 'Mark is not his real name. In the end he agreed to share his method with the whole firm. He kept his job and got a new task: He helps the firm with its move to AI.', 80, RR-L, 560, INK, 1.22)
    d.line((L, y-40, RR, y-40), fill=INK, width=4)

    y += 72
    t(L, y, '2  Few layoffs in the US. But two-thirds of the companies hire less.', 104, 760, width=RR-L)
    y += 46
    unit = (RR-L)/58
    say = {'less': 'said they hire less because of AI', 'more': 'hired more because of AI, mostly to set up AI and for IT support',
           'contractors': 'cut outside contractors, many of them abroad', 'refusers': 'pushed out staff who would not use AI',
           'position': 'saw AI wipe out a position and cost somebody the job'}
    for r in C:
        big = r['key'] == 'less'
        h = 376 if big else 146
        n = 58*2/3 if big else int(r['number'])
        c = RUST if big else GREEN if r['key'] == 'more' else SAND
        d.rectangle((L, y, RR, y+h), fill=TRACK)
        d.rectangle((L, y, L+round(n*unit), y+h), fill=c)
        if big:
            t(L+50, y+186, 'Two-thirds', 196, 640, PAPER, serif=True)
            t(L+50, y+312, say['less'], 98, 640, PAPER)
            need('We may not be firing, but we’re not hiring.' in r['the words of the report'], 'the words on hiring')
            for j, s in enumerate(('“We may not be', 'firing, but we’re', 'not hiring.”')):
                t(L+round(n*unit)+50, y+116+j*106, s, 102, 580, INK, serif=True)
            y += h+26
        else:
            x = L+round(n*unit)+34
            x += t(x, y+117, r['companies of 58'], 136, 640, INK, serif=True)+34
            t(x, y+104, say[r['key']], 86, 620, INK, width=RR-x-20)
            y += h+22
    y = para(L, y+64, 'Full width: all 58 companies. One can be in more than one row. The report gives only “two-thirds”.', 72, RR-L, 540, SEC, 1.22)
    d.line((L, y-40, RR, y-40), fill=INK, width=4)

    y += 72
    t(L, y, '3  Who builds the AI that could replace experts? The experts.', 104, 760, width=RR-L)
    t(L, y+142, 'Page 12 of the report:', 80, 560, SEC)
    y = crop('replace', y+42)
    need('I’m essentially building my own coffin.' in q['coffin'] and q['coffin'].startswith('Another employee'), 'the words on the coffin')
    t(L, y+150, '“If I’m open to this, I’m essentially building my own coffin.”', 122, 640, RUST, serif=True, width=RR-L)
    y = para(L, y+270, 'Said by another employee, not by Mark. This panel is about companies that automate the work of experts. The report tells Mark’s story as the better way.', 80, RR-L, 560, INK, 1.22)
    d.line((L, y-40, RR, y-40), fill=INK, width=4)
    y = para(L, y+50, 'This is what people said, nobody counted jobs. The 58 were picked for variety, not as a sample. The report doesn’t say which AI Mark used.', 72, RR-L, 540, SEC, 1.22)
    y = para(L, y+4, 'Source: Anthropic, “Working with AI”, Nov. 23, 2026, pages 2, 4, 9, 10, 12, 13 and 18. The yellow is mine.', 62, RR-L, 480, MUTE, 1.22)
    return im.crop((0, 0, W, int(y+4)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
