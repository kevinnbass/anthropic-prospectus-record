"""Draws CARD.png and two previews: 36 promises of Anthropic, still standing, changed and open, and the two sentences on a pause cut from its policy."""
import collections
import csv
import datetime
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GREEN, SAND, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2f6b4a', '#e9b79f', '#ffe27a'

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

    T, C, Q, E = [table(n) for n in ('the_36_promises', 'the_14_changes', 'the_two_sentences', 'what_else_the_papers_say')]
    KEPT, OPEN = 'still stands', 'open'
    TOLD, LOG, NOT = 'changed, named by the company', 'changed, named in the change log only', 'changed, not named'
    c = collections.Counter(r['group'] for r in T)
    need(len(T) == 36 and (c[KEPT], c[TOLD], c[LOG], c[NOT], c[OPEN]) == (17, 7, 1, 6, 5) and len(C) == 14, 'the tables')
    COL = {KEPT: GREEN, TOLD: SAND, LOG: SAND, NOT: RUST, OPEN: '#b9b2a2'}
    MON = ('Jan.', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.')

    def day(s, year=True):
        a = s.split('-')
        return MON[int(a[1])-1]+' '+str(int(a[2]))+(', '+a[0] if year else '')

    A = {r['what']: r for r in E}

    t(L, 222, 'Anthropic promised to pause.', 242, 600, serif=True, width=RR-L)
    t(L, 470, 'Then it took the promise back.', 242, 600, RUST, serif=True, width=RR-L)
    t(L, 588, f'I checked {len(T)} of its promises: {c[KEPT]} still stand in its papers, {len(C)} changed, {c[OPEN]} are open. I didn’t check the practice.', 66, 520, SEC, width=RR-L)
    d.line((L, 634, RR, 634), fill=INK, width=4)

    # 1: the two sentences, cut from the policy, one above the other
    y = 722
    t(L, y, '1  The promise, and what stands there now', 66, 780)
    y += 44
    big = (['“We commit to', 'pause training”'], ['“we cannot commit', 'to following them', 'unilaterally”'])
    for i, q in enumerate(Q):
        cut = Image.open(ROOT/'build/crops'/(q['cut-out']+'.png')).convert('RGB')
        w = 2540
        cut = cut.resize((w, round(cut.height*w/cut.width)), Image.Resampling.LANCZOS)
        d.rectangle((L-3, y-3, L+w+3, y+cut.height+3), fill='#bdb6a6')
        im.paste(cut, (L, y))
        tx = L+w+60
        need(' '.join(big[i]).replace(' ', '') == ('“'+q['large on the card']+'”').replace(' ', ''), 'large words')
        step = 100 if i == 0 else 88
        z = y+(cut.height-(60+len(big[i])*step))/2+46
        t(tx, z, q['day in words'], 58, 740, RUST if i else INK)
        for k, s in enumerate(big[i]):
            t(tx, z+(k+1)*step+4, s, 108 if i == 0 else 94, 560, RUST if i else INK, serif=True, width=RR-tx)
        y += cut.height+36
    t(L, y+42, '“Them” is what it now recommends to the whole industry. Both from its safety policy, versions 1.0 and 3.0. ASL is its scale of safety levels.', 52, 480, SEC, width=RR-L)
    y += 82
    d.line((L, y, RR, y), fill=INK, width=4)

    # 2: every promise
    y += 84
    t(L, y, f'2  All {len(T)} promises', 66, 780)
    t(L+660, y, 'One square is one promise. The day is the day of the change.', 52, 480, SEC)
    top = y+34
    X = (L, 1180, 2580)
    sq, step = 52, 83
    drawn = 0

    def heading(x, y, n, s, col, more=''):
        a = t(x, y, str(n), 92, 640, col, serif=True)
        b = t(x+a+22, y, s, 58, 760, col)
        if more:
            t(x+a+22+b+18, y, more, 44, 500, SEC)

    def row(x, y, r, size=54, width=None):
        nonlocal drawn
        d.rectangle((x, y-43, x+sq, y-43+sq), fill=COL[r['group']])
        drawn += 1
        return t(x+sq+22, y, r['promise'], size, 800 if r['number'] == '1' else 560, width=width)

    # kept
    x, y = X[0], top+84
    heading(x, y, c[KEPT], 'still stand', GREEN)
    y += 92
    for r in T:
        if r['group'] == KEPT:
            row(x, y, r, width=X[1]-x-120)
            y += step
    low = y

    # changed
    x, y = X[1], top+84
    edge = X[2]-74
    heading(x, y, c[TOLD]+c[LOG], 'changed, and it said so', '#a4583a')
    y += 92
    by = sorted(T, key=lambda r: (r['day changed'], int(r['number'])))
    for r in by:
        if r['group'] in (TOLD, LOG):
            star = '*' if r['group'] == LOG else ''
            z = t(edge, y, day(r['day changed'])+star, 48, 500, SEC, a='r')
            row(x, y, r, width=edge-x-z-sq-44)
            if r['number'] == '1':
                y += 56
                t(x+sq+22, y, 'Its post doesn’t have the word “pause”.', 48, 480, SEC)
            y += step
    y += 40
    heading(x, y, c[NOT], 'changed, not named in its posts', RUST)
    y += 92
    for r in by:
        if r['group'] == NOT:
            z = t(edge, y, day(r['day changed']), 48, 500, SEC, a='r')
            row(x, y, r, width=edge-x-z-sq-44)
            y += step
    low = max(low, y)

    # open
    x, y = X[2], top+84
    heading(x, y, c[OPEN], 'open', '#77736a')
    y += 92
    for r in T:
        if r['group'] == OPEN:
            row(x, y, r, width=RR-x-sq-22)
            t(x+sq+22, y+58, r['why it is open'], 48, 480, SEC, width=RR-x-sq-22)
            y += 146
    # what speaks for the company
    y += 2
    d.line((x, y, RR, y), fill=GREEN, width=5)
    t(x, y+70, '3  It did hold back in 2026', 62, 780, GREEN, width=RR-x)
    y += 138
    for k, q, mk in (('It held back releases, too', 'we recently paused the general release of new frontier models (pushing back some model launches) until we can improve our misuse classifiers', 'recently paused'),
                     ('It held back in November 2026', 'We therefore delayed the pretraining of our next model by at least six weeks, from November to January', 'at least six weeks,')):
        need(q in A[k]['its words'] and A[k]['who and when'] == 'Dario Amodei, CEO, Nov. 30, 2026', 'words of the essay')
        y = para(x, y, '“'+q+'”', 54, RR-x, 480, mark=mk, lh=1.17)+14
    t(x, y-6, 'Dario Amodei, CEO, Nov. 30, 2026', 48, 500, SEC, width=RR-x)
    low = max(low, y+40)
    need(drawn == len(T), 'all drawn')
    for z in (X[1], X[2]):
        d.line((z-42, top+20, z-42, low-50), fill=RULE, width=4)

    # 4: the days
    y = low
    d.line((L, y, RR, y), fill=INK, width=4)
    days = collections.Counter(r['day'] for r in C)
    big, n = days.most_common(1)[0]
    need((big, n) == ('2026-02-24', 5), 'the big day')
    t(L, y+86, f'4  Five of the {len(C)} changed on one day, {day(big)}', 66, 780)
    a, b = datetime.date(2024, 9, 1), datetime.date(2026, 12, 1)
    base = y+352
    sq = 40
    pos = lambda s: L+(RR-L)*(datetime.date.fromisoformat(s)-a).days/(b-a).days
    d.line((L, base, RR, base), fill=INK, width=4)
    for yr in (2024, 2025, 2026):
        z = max(L, pos(f'{yr}-01-01'))
        d.line((z, base, z, base+66), fill=INK, width=4)
        t(z+18, base+58, str(yr), 52, 740)
    G = {r['number']: r['group'] for r in T}
    last = -999
    for s in sorted(days):
        x = pos(s)
        rs = sorted((r for r in C if r['day'] == s), key=lambda r: G[r['number']] == NOT, reverse=True)
        for k, r in enumerate(rs):
            d.rectangle((x-sq/2, base-8-(k+1)*(sq+6), x+sq/2, base-14-k*(sq+6)), fill=COL[G[r['number']]])
        lab = day(s, False)
        w = d.textlength(lab, font=font(50, 560))
        up = base-34-len(rs)*(sq+6)
        if x-w/2 < last+14:
            up -= 58
        else:
            last = x+w/2
        t(x, up, lab, 50, 560, a='m')
    y = base+96
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 6
    for s, col, n in (('These are the promises I could check, not all it ever made, and some are rules for customers. “Still stand”: the words or a report are still there. Seoul is a pledge that AI companies made in May 2024. '
                       'Since 2024 a footnote let Anthropic lower its safeguards if a rival raced ahead. Since 2026 it must delay only in two cases that depend on competitors, but it says that it’s free to pause anyway.', SEC, 56),
                      ('* Named only in the change log inside the PDF. “Not named”: not in its posts, its page of updates or that log. Some of the six live on in its other papers.', SEC, 56),
                      ('Sources: Anthropic’s safety policy 1.0 to 3.4, its posts, terms and usage rules; gov.uk; darioamodei.com. Each promise with its words and address is on the page.', MUTE, 47)):
        y = para(L, y+n*1.12, s, n, RR-L, 470, col, lh=1.2, serif=False)-n*1.2+14
    return im.crop((0, 0, W, int(y+52)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
