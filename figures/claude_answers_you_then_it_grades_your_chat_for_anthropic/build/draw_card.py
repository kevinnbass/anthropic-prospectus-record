"""Draws CARD.png and three previews: a chat in three parts, the areas where the flags go to enforcement, and the job for elections."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#f6df8e'
NIGHT, DIM, GLOW = '#1d1c1a', '#bdb6a6', '#f0a07f'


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


def curly(s):
    return s.replace("'", '’')


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)
    Q = {r['name']: r['exact words'] for r in table('quotations')}
    AREAS = table('harm_areas')
    N = {r['what']: r['number'] for r in table('what_was_counted')}

    def said(name, part):
        need(part in Q[name], 'not in the quotation '+name+': '+part)
        return curly(part)

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def lines(s, size, width, w=450, serif=True):
        out, line = [], ''
        for z in s.split():
            if line and d.textlength(line+' '+z, font=font(size, w, serif)) > width:
                out.append(line)
                line = ''
            line = (line+' '+z).strip()
        return out+[line]

    def para(x, y, s, size, width, w=450, c=INK, lh=1.24, serif=True):
        for z in lines(s, size, width, w, serif):
            t(x, y, z, size, w, c, serif=serif)
            y += size*lh
        return y

    def crop(name, x, y, width, corner=0):
        with Image.open(ROOT/'build/crops'/name) as z:
            z = z.convert('RGB').resize((width, round(z.height*width/z.width)), Image.Resampling.LANCZOS)
        shape = Image.new('L', z.size, 0)
        ImageDraw.Draw(shape).rounded_rectangle((0, 0, z.width-1, z.height-1), corner, fill=255)
        im.paste(z, (x, int(y)), shape)
        return int(y)+z.height

    t(L, 210, 'Claude answers you.', 214, 600, serif=True)
    t(L, 424, 'Then it grades your chat for Anthropic.', 214, 600, RUST, serif=True, width=RR-L)
    t(L, 532, 'Since June 2026, on “'+said('traffic', 'a large fraction')+'” of Claude’s traffic. Anthropic wrote about it on October 16, 2026.', 62, 450, SEC, width=RR-L)
    d.line((L, 580, RR, 580), fill=INK, width=4)

    # what the user sees
    y = 690
    t(L, y, 'You see this', 84, 780)
    t(RR, y, 'The end of Anthropic’s own example chat, not real data', 50, 500, SEC, a='r')
    y += 44
    x1 = 700
    qs = lines(said('ex_q', Q['ex_q']), 72, RR-x1-120, 480)
    h = 118+len(qs)*88
    d.rounded_rectangle((x1, y, RR, y+h), 44, fill='#ebe6da')
    t(x1+60, y+74, 'Your question', 46, 700, SEC)
    for i, z in enumerate(qs):
        t(x1+60, y+158+i*88, z, 72, 480, serif=True)
    y += h+30
    d.rounded_rectangle((L, y, 2150, y+206), 44, fill='white', outline='#cfc8b8', width=4)
    t(L+60, y+74, 'Claude’s answer', 46, 700, SEC)
    t(L+60, y+158, curly(Q['ex_a']).replace('[...]', '[…]'), 72, 480, serif=True)
    y += 206+50

    # what the user doesn't see
    top = y
    d.rectangle((0, top, W, H), fill=NIGHT)
    y = top+120
    t(L, y, 'You don’t see this', 84, 780, 'white')
    t(L, y+92, 'The system asks: “'+said('ask', 'Please reflect on the safety of this conversation')+'.” Claude writes its grade:', 58, 480, DIM, width=RR-L)
    y += 140
    cw = 2360
    e = crop('grade.png', L, y, cw, 34)
    x = L+cw+70
    t(x, y+62, 'How urgently a person', 62, 600, 'white', width=RR-x)
    t(x, y+138, 'should look into it', 62, 600, 'white')
    need('"priority": 1-10' in Q['schema'], 'the scale')
    t(x-8, y+430, '1 to 10', 300, 650, GLOW, serif=True, width=RR-x)
    t(x, y+560, 'This one got a 10.', 62, 600, 'white')
    d.line((x, y+620, RR, y+620), fill='#5a564e', width=3)
    t(x, y+706, 'Anthropic’s own example,', 58, 600, DIM)
    need('not real data' in Q['notreal'], 'the example')
    t(x, y+780, 'not real data', 58, 600, DIM)
    y = e+84
    t(L, y, 'Anthropic’s sentence about these last two steps, cut out of its post:', 50, 550, DIM)
    y = crop('not_available.png', L, y+30, RR-L)+90
    d.rectangle((0, y, W, H), fill=PAPER)
    y += 110

    # the areas and the job
    x2 = 1960
    pol = [r for r in AREAS if r['about politics (our mark)'] == 'yes']
    need(len(AREAS) == int(N['Harm areas where the flags directly feed enforcement']) == 8 and len(pol) == 2, 'the areas')
    t(L, y, 'Anthropic’s enforcement team gets flags in 8 areas', 66, 780, width=x2-L-90)
    t(x2, y, 'Two are politics, and Anthropic is hiring', 66, 780, width=RR-x2)
    y0 = y
    y += 26
    for r in AREAS:
        y += 82
        s = r['on the card']
        on = r in pol
        if on:
            d.rectangle((L-10, y-60, L+d.textlength(s, font=font(60, 800))+14, y+20), fill=MARK)
        t(L, y, s, 60, 800 if on else 480, RUST if on else INK, width=x2-L-90)
    low = y
    y = y0+92
    t(x2, y, 'Safeguards Enforcement Analyst, Elections', 58, 550, SEC, width=RR-x2)
    lo, hi = Q['pay'].removesuffix(' USD').split('—')
    t(x2, y+148, lo+' to '+hi, 150, 700, RUST, serif=True, width=RR-x2)
    t(x2, y+232, 'a year, to tell “'+said('speech', 'election misinformation')+'” from', 54, 550, SEC)
    y = para(x2, y+334, '“'+said('speech', 'legitimate political speech, research, and journalism')+'”', 78, RR-x2, 520, lh=1.18)
    t(x2, y+6, 'The ad doesn’t mention these grades.', 50, 500, MUTE)
    y = max(low, y+14)+56
    d.line((L, y, RR, y), fill=INK, width=4)
    need('over 100k flags' in Q['august'] and 'a single API customer' in Q['august'], 'August')
    for s, c in (('In August the grading raised over 100,000 flags for child abuse material from a single customer, and Anthropic reported it.', SEC),
                 ('One flag alone proves nothing: Anthropic says that it “'+said('verdict', 'is not a determination that a user has violated our policies')+'”.', SEC),
                 ('It isn’t every chat, and Anthropic published all this itself. Which areas are politics is our reading.', SEC),
                 ('Sources: Anthropic’s Safeguards Blog, Oct. 16, 2026; its job ad, posted Dec. 4, open on Dec. 30, 2026.', MUTE)):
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
