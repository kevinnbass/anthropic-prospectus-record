"""Draws CARD.png and three previews: how often Claude flattered women and men in Anthropic's own study, and the five findings that the study puts first."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 4320, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GRAY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#a29c8e'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def need(ok, what):
    if not ok:
        raise ValueError(what)


def curly(s):
    return s.replace("'", '\u2019')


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

    def para(x, y, s, size, width, w=450, c=INK, lh=1.2, serif=True):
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
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        need(z.width <= RR-L-6, name)
        d.rectangle((L, y, RR, y+z.height+30), fill='#bdb6a6')
        d.rectangle((L+3, y+3, RR-3, y+z.height+27), fill='white')
        im.paste(z, (L+20, y+15))
        return y+z.height+30

    S = {(r['when'], r['who']): r['percent of conversations with clearly sycophantic replies'] for r in table('shares')}
    F = table('findings_at_the_top')
    need(len(S) == 4 and len(F) == 5 and all(r['speaks of women, men, gender or sycophancy'] == 'no' for r in F), 'the tables')
    need(2.95 < float(S['spring 2026', 'women'])/float(S['spring 2026', 'men']) < 3.15, 'three times')

    t(L, 238, 'Claude flattered women', 250, 600, serif=True, width=RR-L)
    t(L, 484, 'three times as often as men', 250, 600, RUST, serif=True, width=RR-L)
    t(L, 606, f'{S["spring 2026", "women"]}% of women’s conversations in the spring of 2026, {S["spring 2026", "men"]}% of men’s. Counted by Anthropic, the company that makes Claude.', 62, 450, SEC, width=RR-L)
    d.line((L, 656, RR, 656), fill=INK, width=4)
    t(L, 752, '1  What Anthropic wrote, on page 42 of its study', 76, 780)
    y = crop('page42_women_and_men.png', 790)
    y = t_y = y+66
    t(L, t_y, '“Sycophantic” is the word for an AI that agrees too much and praises too much. We say “flattered”.', 56, 500, SEC, width=RR-L)
    y += 50
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 96
    t(L, y, '2  Conversations in which Claude clearly flattered', 76, 780)
    y += 40
    x0, k = 1010, 212
    for when, label, h, big in (('spring 2026', 'Spring 2026', 176, 210), ('September 2026', 'September 2026', 176, 210)):
        t(L, y+h*.5+22, label, 60, 750)
        for who, col in (('women', RUST), ('men', GRAY)):
            v = S[when, who]
            t(x0-34, y+h*.5+22, who, 64, 700, col if who == 'women' else SEC, a='r')
            d.rectangle((x0, y, x0+float(v)*k, y+h), fill=col)
            t(x0+float(v)*k+34, y+h*.5+big*.33, v+'%', big, 700, col if who == 'women' else SEC, serif=True)
            y += h+16
        y += 26
    y += 8
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 96
    t(L, y, '3  The five findings at the top of the study. Women aren’t in any of them.', 76, 780, width=RR-L)
    y += 92
    for r in F:
        t(L, y, r['number'], 64, 700, RUST, serif=True)
        y = para(L+80, y, curly(r['first sentence, word for word']), 60, RR-L-80, 460, lh=1.14)+22
    y += 22
    t(L, y, 'The flattery of women comes in section 4, and in an appendix on page 42. There is also a tip for other AI companies:', 56, 650, INK, width=RR-L)
    y = crop('page42_other_developers.png', int(y+34))+44
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, col, size in (('Anthropic’s explanation is what people talk about: women’s talks are longer, with more feelings in them.', 700, INK, 56),
                             ('With the kinds of conversations taken into account, the gap in spring fell from 6.1 to 2.3 points. By September most of the flattery was gone.', 500, SEC, 50),
                             ('Anthropic published these numbers itself. They come from paid volunteers, 14% of them women, and a program judged the replies.', 500, SEC, 50),
                             ('Source: Anthropic, “Wellbeing and AI use: a study of 2,000 Claude users”, Dec. 2, 2026, pages 16, 23 and 42. The yellow marks are ours.', 450, MUTE, 48)):
        y += 72
        t(L, y, s, size, wt, col, width=RR-L)
    need(y+56 <= H, 'too tall')
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
