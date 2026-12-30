"""Draws CARD.png out of tables/: a time line with two bands, eight statements, one rule."""
import csv
import datetime as dt
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, BLUE, GREEN, GRAY, YEL, TINT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#1d4e6b', '#2f6b4a', '#6b675d', '#f5dd8a', '#f3e6dc'
WHO = {'outsiders': RUST, 'users': BLUE, 'a leak': GRAY, 'Anthropic itself': GREEN}
F = str(ROOT/'build/fonts')+'/'


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(F+('newsreader.woff2' if serif else 'inter.woff2'), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def day(s):
    return dt.date.fromisoformat(s).toordinal()


# one line of time, cut twice; December is drawn wider
PARTS = (('2024-07-01', '2024-07-08', 100, 330), ('2026-03-01', '2026-07-10', 420, 2060), ('2026-12-13', '2027-01-01', 2150, 3500))


def place(s):
    for a, b, x1, x2 in PARTS:
        if day(a) <= day(s) <= day(b):
            return x1+(x2-x1)*(day(s)-day(a))/(day(b)-day(a))
    raise ValueError('no place on the line for '+s)


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def tl(s, z, w=550, serif=False):
        return d.textlength(s, font=font(z, w, serif))

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        if width and tl(s, size, w, serif) > width:
            raise ValueError('too wide: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return tl(s, size, w, serif)

    def dash(x, y1, y2, c=INK):
        y = y1
        while y < y2:
            d.line((x, y, x, min(y+22, y2)), fill=c, width=7)
            y += 38

    def dot(x, y, c, r=34, edge=PAPER):
        d.ellipse((x-r, y-r, x+r, y+r), fill=c, outline=edge, width=6)

    S, B, E = table('the_eight_statements'), table('the_two_overlaps'), {r['what']: r for r in table('what_else_the_papers_say')}
    if len(S) != 8 or len(B) != 2 or [r['day'] for r in S] != sorted(r['day'] for r in S):
        raise ValueError('eight statements, two overlaps')
    for b in B:
        if not (b['from'] <= b['earliest version outsiders found'] <= b['day of the statement'] <= b['until']) or b['day of the statement'] not in {r['day'] for r in S}:
            raise ValueError('no overlap: '+b['what was running'])

    t(L, 185, 'Three times in 2026, Anthropic did', 172, 600, serif=True, width=RR-L)
    t(L, 372, 'something to users without telling them.', 172, 600, RUST, serif=True, width=RR-L)
    t(L, 474, 'Eight times Anthropic or its people took something back or explained it, July 2024 to December 2026.', 66, 480, SEC, width=RR-L)
    d.line((L, 520, RR, 520), fill=INK, width=4)

    # 1: the line and the bands
    t(L, 616, '1  Twice it said users should know, while another thing went on untold', 78, 720)
    y = 1235
    for b, x, lines, head in ((B[0], place(B[0]['day of the statement']), ('“You should have visibility into', 'the safeguards we have in place,', 'and why.”'), 'June 11: its new AI had given weaker answers'),
                              (B[1], place(B[1]['day of the statement']), ('“triggering the', 'safeguard invisibly was', 'the wrong choice”'), 'Dec. 18, on those weaker answers')):
        if ' '.join(lines).strip('“”') != b['the statement']:
            raise ValueError('the words over the line')
        right = b is B[0]
        xq = x-40-max(tl(s, 90, 560, True) for s in lines) if right else x+40
        t(xq, 736, head, 60, 720, SEC)
        for i, s in enumerate(lines):
            w = tl(s, 90, 560, True)
            d.rectangle((xq-6, 836+i*100-74, xq+w+6, 836+i*100+24), fill=YEL)
            t(xq, 836+i*100, s, 90, 560, serif=True)
        dash(x, 690, y+92)
    for a, b, x1, x2 in PARTS:
        d.line((x1, y, x2, y), fill=INK, width=8)
    for x in (375, 2105):
        for k in (-14, 14):
            d.line((x+k-12, y+34, x+k+12, y-34), fill=MUTE, width=6)
    t(L, y-56, '2024', 60, 700)
    for m, s in (('2026-03-01', 'March 2026'), ('2026-04-01', 'April'), ('2026-05-01', 'May')):
        d.line((place(m), y-20, place(m), y+20), fill=INK, width=6)
    t(place('2026-03-01'), y-56, 'March 2026', 60, 700)
    t(place('2026-04-01')+20, y-56, 'April', 60, 700)
    t(place('2026-05-01'), y-56, 'May', 60, 700)
    t(place('2026-06-01')-40, y-56, 'June', 60, 700)
    t(place('2026-07-01'), y-56, 'July', 60, 700)
    t(2150, y-56, 'Dec.', 60, 700)
    t(place('2026-12-29'), y-56, 'Dec. 29', 60, 700, a='m')
    for m in ('2026-06-01', '2026-07-01'):
        d.line((place(m), y-20, place(m), y+20), fill=INK, width=6)
    for r in S:
        dot(place(r['day']), y, WHO[r['who brought it up']], 36)
    by = y+92
    for b, words, u1, u2 in ((B[0], 'Claude Code tags some people’s requests', 'March to July 1.', 'An outside developer finds it on June 30.'), (B[1], 'The app checks|people’s computers', 'December 15 to 27.', 'People outside find it.')):
        x1, x2 = place(b['from']), place(b['until'])
        d.rectangle((x1, by, x2, by+178), fill=RUST)
        xs = place(b['day of the statement'])
        z, x0, room = (62, x1+34, xs-x1-50) if b is B[0] else (60, xs+30, x2-xs-40)
        ws = words.split('|')
        for i, s in enumerate(ws):
            t(x0, by+(114 if len(ws) == 1 else 78+i*68), s, z, 720, '#ffffff', width=room)
        w = t(x1, by+262, u1, 58, 720)
        t(x1+w+18, by+262, u2, 58, 500, SEC, width=RR-x1-w)
        dash(xs, by, by+178, YEL)
    y = by+320
    d.line((L, y, RR, y), fill=INK, width=4)

    # 2: the eight
    t(L, y+98, '2  All eight, and who brought each one up', 78, 720)
    y += 190
    x = L
    n = {k: sum(r['who brought it up'] == k for r in S) for k in WHO}
    for k, s in (('outsiders', 'outside developers and critics'), ('users', 'users and readers'), ('a leak', 'a leak'), ('Anthropic itself', 'Anthropic itself')):
        dot(x+30, y-20, WHO[k], 34)
        x += 82+t(x+82, y, f'{n[k]}', 64, 760, WHO[k])+16
        x += t(x, y, s, 60, 560, SEC)+74
    d.rectangle((x, y-52, x+62, y+10), fill=TINT, outline=MUTE, width=3)
    t(x+82, y, 'the two above', 60, 560, SEC, width=RR-x-82)
    y += 44
    rh = 192
    for r in S:
        hit = r['day'] in {b['day of the statement'] for b in B}
        if hit:
            d.rectangle((L-40, y+3, RR+40, y+rh), fill=TINT)
        d.line((L, y, RR, y), fill=RULE, width=3)
        c = WHO[r['who brought it up']]
        dot(L+30, y+72, c, 34, TINT if hit else PAPER)
        t(L+90, y+92, r['day in words'], 62, 720)
        q = r['its words']
        t(720, y+92, q, 75, 520, serif=True, width=RR-720)
        t(720, y+162, r['about'][0].upper()+r['about'][1:]+'.', 56, 500, SEC)
        w = tl(r['about']+'.', 56, 500)
        t(RR, y+162, r['in more detail'], 56, 640, c, 'r', width=RR-720-w-60)
        y += rh
    d.line((L, y, RR, y), fill=INK, width=4)

    # 3 and what speaks against it
    mid = 1720
    t(L, y+98, '3  Its rule for its customers', 78, 720)
    t(L, y+176, 'October 8, 2026, on what stays allowed', 58, 500, SEC)
    q = E['The rule for customers']['its words']
    ls = ('“including tracking that people', 'have agreed to (such as', 'fraud monitoring)”')
    if ' '.join(ls).strip('“”') != q:
        raise ValueError('the rule')
    for i, s in enumerate(ls):
        w = tl(s, 90, 560, True)
        if i == 1:
            k = tl('have agreed to', 90, 560, True)
            d.rectangle((L-6, y+284+i*102-74, L+k+6, y+284+i*102+24), fill=YEL)
        t(L, y+284+i*102, s, 90, 560, serif=True)
    t(L, y+572, 'It binds customers, not Anthropic itself.', 58, 500, SEC)
    d.line((mid-70, y+40, mid-70, y+590), fill=RULE, width=3)
    t(mid, y+98, 'What speaks against it', 78, 720, GREEN)
    for i, s in enumerate(('No paper shows that those who said it knew of the other thing.',
                           'June’s limit stood in Anthropic’s own 319-page system card.',
                           'The tag touched only some users: Chinese time zones and',
                           'certain proxy addresses. It was aimed at resellers and copying.',
                           'The app’s check ran on fewer than 10% of personal accounts in',
                           'the desktop app and read no chats, says Anthropic. It’s off now.',
                           'Its privacy policy names device data and fraud in general words.')):
        t(mid, y+178+i*70, s, 58, 520, SEC, width=RR-mid)
    y += 630
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+76, 'The eight are the ones I found, not a full count. December is drawn wider than spring, and August to November is cut out.', 54, 500, SEC, width=RR-L)
    t(L, y+146, 'The posts on X of April, June and July are quoted from pages that print them. “March” is an engineer’s word. Outsiders found it in versions from April 2 on.', 48, 500, SEC, width=RR-L)
    t(L, y+214, 'Sources: Anthropic; its help page; LessWrong; Simon Willison; Decrypt; Fortune; The Next Web; thereallo.dev; CyberScoop; Gizmodo.', 48, 450, MUTE, width=RR-L)
    return im.crop((0, 0, W, y+255))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)
