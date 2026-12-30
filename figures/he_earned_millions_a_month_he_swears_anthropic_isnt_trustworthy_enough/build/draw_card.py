"""Draws CARD.png and three previews: six marked passages in the paper's own print, in five numbered parts."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5600, 110, 3490
PAPER, INK, SEC, MUTE, RUST = '#faf9f5', '#141413', '#4a4843', '#6f6b62', '#b23a14'
PX = 9.4  # card pixels for one point of the sworn statement, the same in all six strips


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
    P = {r['key']: r for r in table('sharma_passages')}
    T = {r['what happened'].lower(): r['day in words'] for r in table('the_days')}

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def strip(name, x, y, width, scale):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB').resize((round(z.width*scale/10), round(z.height*scale/10)), Image.Resampling.LANCZOS)
        need(z.width <= width-40, 'strip too wide: '+name)
        d.rectangle((x, y, x+width, y+z.height+24), fill='white', outline='#cfc8b9', width=3)
        im.paste(z, (x+24, y+12))
        return y+z.height+24

    def head(y, n, s, right=None):
        d.line((L, y, RR, y), fill=INK, width=4)
        z = t(L, y+92, n+'  '+s, 84, 780)
        if right:
            t(RR, y+92, right, 60, 480, SEC, a='r', width=RR-L-z-50)
        return y+118

    z = 226
    while d.textlength('He swears Anthropic isn’t trustworthy enough.', font=font(z, 600, True)) > RR-L:
        z -= 1
    t(L, 190, 'He earned millions a month.', z, 600, serif=True)
    t(L, 190+round(z*1.02), 'He swears Anthropic isn’t trustworthy enough.', z, 600, RUST, serif=True)
    y = 190+round(z*1.02)+126
    t(L, y, 'Mrinank Sharma led the team that built Claude’s filters against bioweapons.', 74, 560, SEC, width=RR-L)
    t(L, y+90, f'These are Sharma’s words under oath, sworn on {T["sworn"]}, filed in court on {T["filed in court"]}.', 74, 560, SEC, width=RR-L)
    y += 134

    def under(y, *lines):
        for s in lines:
            y += 74
            t(L, y, s, 66, 560, SEC, width=RR-L)
        return y+30

    y = head(y, '1', 'It isn’t a job. You’re volunteering for a war.', 'what leaders told staff, Sharma swears')
    y = strip('war.png', L, y, RR-L, PX)+30

    y = head(y, '2', 'No adults in the room, staff would remark', 'as Sharma tells it')
    y = strip('adults.png', L, y, RR-L, PX)+30

    y = head(y, '3', 'Are the filters good enough? It felt like “vibes”', 'a launch in May 2025')
    y = strip('vibes.png', L, y, RR-L, PX)
    y = under(y, 'Sharma thought then that the risk was low, raised no explicit concerns, and regrets that.')

    y = head(y, '4', 'The money: Sharma recalls no talk of what it does')
    y = strip('millions.png', L, y, RR-L, PX)
    y += 78
    t(L, y, 'Equity, not salary, at its value in November 2026', 70, 700, INK, width=RR-L)
    y += 26
    y = strip('silence.png', L, y, RR-L, PX)+30

    y = head(y, '5', 'A warning goes up. Emojis come back.', f'around {T["the memo"].replace("Oct.", "October")}')
    y = strip('emojis.png', L, y, RR-L, PX)
    y = under(y, 'It asked for a transparency officer, better records and safety experts on the board, among other things.',
              'Sharma also told executives in person when leaving in February 2026.')

    d.line((L, y, RR, y), fill=INK, width=4)
    for s, wt, c in (('Anthropic disagrees with the lawsuit and disputes, Reuters writes, that it failed to answer valid criticism from inside.', 640, INK),
                     ('Sharma is confident that the filters cut the risk, and knows of nobody whom an Anthropic model helped make a new bioweapon.', 640, INK),
                     ('Kentucky demanded the statement. The print is the paper’s own, its lines broken anew. Headings and marks are mine.', 480, SEC),
                     ('Source: Rhode Island v. OpenAI, 1:26-cv-00944, document 4-14, paragraphs 1, 8, 12, 22, 24, 40 to 42, 45, 47, 51 and 53.', 480, SEC)):
        y += 72
        t(L, y, s, 62, wt, c, width=RR-L)
    need(P['war']['paragraph'] == '40' and len(T) == 6, 'tables')
    return im.crop((0, 0, W, int(y+46)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size, round(p.height/p.width, 3))
