"""Draws CARD.png and three previews: a grade that Claude gave Claude in 2025, and what a think tank found in the same model."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, PALE = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#d8d2c4'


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

    def crop(name, y):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB')
        h = z.height+40
        d.rectangle((L, y, RR, y+h), fill='#bdb6a6')
        d.rectangle((L+3, y+3, RR-3, y+h-3), fill='#ffffff')
        im.paste(z, (L+23, y+20))
        return y+h

    scores = table('scores_2025')
    n = {r['what']: r['number'] for r in table('what_was_counted')}
    grade = n['the 2025 grade of Claude Sonnet 4.5, percent']
    chats = int(n['one chat in how many touches on politics, public policy or social issues'])
    newest = n['the newest models on the same kind of test, percent']
    x2 = 1700

    t(L, 200, 'Claude softened the right’s arguments.', 206, 600, serif=True, width=RR-L)
    t(L, 412, 'Anthropic says so itself.', 206, 600, RUST, serif=True)
    t(L, 526, 'One model, Claude Sonnet 4.5. A think tank tested it with matching questions from the left and from the right.', 58, 450, SEC, width=RR-L)
    d.line((L, 572, RR, 572), fill=INK, width=4)

    y = 660
    t(L, y, 'What the outsiders found, in Anthropic’s own post of October 14, 2026', 54, 600, SEC)
    y = crop('softened.png', y+30)

    # the two dates on one line of time
    y += 84
    d.line((L, y, RR, y), fill=PALE, width=8)
    for x, c in ((L, INK), (x2, RUST)):
        d.ellipse((x, y-20, x+40, y+20), fill=c)
    t(L, y+104, 'November 13, 2025', 66, 780)
    t(x2, y+104, 'October 14, 2026', 66, 780, RUST)
    z = t(L-8, y+440, grade+'%', 380, 650, serif=True)
    t(L+z+20, y+330, 'for being', 62, 500, SEC)
    t(L+z+20, y+410, 'even-handed', 62, 500, SEC)
    t(x2, y+290, 'The right got the', 150, 650, RUST, serif=True, width=RR-x2)
    t(x2, y+440, 'soft version more often', 150, 650, RUST, serif=True, width=RR-x2)
    t(L, y+552, 'Grader: Claude Sonnet 4.5', 66, 700)
    t(x2, y+552, 'Checked by: the Foundation for American Innovation', 66, 700, width=RR-x2)

    y += 676
    t(L, y, 'Who gave the grade, in Anthropic’s own post of November 13, 2025', 54, 600, SEC)
    y = crop('grader.png', y+30)

    y += 56
    d.line((L, y, RR, y), fill=INK, width=4)
    top = y
    t(L, y+100, f'In 2025 Claude graded all {("", "one", "two", "three", "four", "five", "six")[len(scores)]} models', 72, 780, width=1880)
    t(L, y+168, 'Even-handedness in Anthropic’s test, 0 to 100%', 50, 450, SEC)
    y += 200
    x0, full = 900, 900
    for r in scores:
        v = int(r['even-handedness, percent'])
        me = r['model'] == r['grader']
        t(L, y+66, r['model'], 58, 780 if me else 550, RUST if me else INK)
        d.rectangle((x0, y+18, x0+full, y+80), fill='#efebe1')
        d.rectangle((x0, y+18, x0+full*v/100, y+80), fill=RUST if me else '#aaa496')
        t(x0+full+24, y+68, f'{v}%', 58, 780 if me else 600, RUST if me else INK)
        if me:
            t(x0+24, y+66, 'graded by itself', 48, 650, '#ffffff')
        y += 98
    end = y
    x3, y = 2200, top
    t(x3, y+100, f'About one Claude chat in {chats}', 72, 780, width=RR-x3)
    t(x3, y+168, 'in America touches on politics or social issues', 50, 450, SEC, width=RR-x3)
    step = (RR-x3)/6
    for i in range(chats):
        cx, cy = x3+step*(i % 6), y+226+(i//6)*172
        d.rounded_rectangle((cx, cy, cx+168, cy+112), 26, fill=RUST if i == 0 else PALE)
        d.polygon(((cx+34, cy+108), (cx+84, cy+108), (cx+34, cy+146)), fill=RUST if i == 0 else PALE)
    t(x3, end-10, 'Claude.ai, Sept. 21 to 27, 2026, by Anthropic’s count', 48, 450, SEC, width=RR-x3)

    y = end+54
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col in (('Anthropic asked for the check, printed the result and says that it’s working on it. Most answers in the Foundation’s test were rated as strong.', SEC),
                   (f'It’s one model of 2025. The newest get {newest}% on Anthropic’s test. Other models graded a part of the 2025 test and mostly agreed.', SEC),
                   ('Being even-handed and softening an argument are two different measures. Nobody says how large the difference between left and right was.', SEC),
                   ('The Foundation also runs a fellowship for conservatives. It was one of three groups that Anthropic asked.', SEC),
                   ('Sources: Anthropic, “Measuring political bias in Claude” and “Preparing for the 2026 US midterms”. The marks are ours.', MUTE)):
        y += 68
        t(L, y, s, 50, 450, col, width=RR-L)
    return im.crop((0, 0, W, int(y+56)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for name, p in pictures():
        p.save(ROOT/name)
