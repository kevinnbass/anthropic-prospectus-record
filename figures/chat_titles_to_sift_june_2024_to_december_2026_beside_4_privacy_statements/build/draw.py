#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/quotations.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, Q, LAST
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
MON = 'January February March April May June July August September October November December'.split()
def day(d): y, m, n = map(int, d.split('-')); return f'{MON[m - 1]} {n}, {y}'
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.04)
        return y + 50
    def wrap(s, txt, f, w):
        o = ['']
        for x in txt.split(' '):
            n = (o[-1] + ' ' + x).strip()
            if s.d.textlength(n, font=f) > w and o[-1]: o.append(x)
            else: o[-1] = n
        return o
    def marked(s, y, text, mark, size, x0, x1=R, line=False):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); rows = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: rows.append([]); x = x0
            rows[-1].append((x, w, n, hot)); x += n + sp
        for r in rows:
            h = [q for q in r if q[3]]
            if h:
                s.d.rectangle([h[0][0] - 8, y - size * .02, h[-1][0] + h[-1][2] + 8, y + size * 1.1], fill=MARK)
                if line: s.d.rectangle([h[0][0], y + size * 1.1, h[-1][0] + h[-1][2], y + size * 1.1 + 10], fill=ACCT)
            for x, w, n, hot in r: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.34)
        return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 34
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 30)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card1():
    c = Card(); y = c.title(75, ['Anthropic promised privacy while', "Claude sent out people's chat titles"], 236)
    X = lambda d: L + (R - L) * (((int(d[:4]) - 2024) * 12 + int(d[5:7]) - 6) + (int(d[8:]) - 1) / 31) / (LAST + 1)   # June 1, 2024 to December 31, 2026
    top, bar = y + 20, y + 1465; z = 112; q = font('n', z, 600)
    for k, down, side, wide in (('p1', 0, 'l', 2100), ('p4', 245, 'r', 2050), ('p3', 600, 'r', 1500), ('p2', 955, 'l', 1120)):
        r = Q[k]; x = X(r['day']); yy = top + down; tx = x + 42 if side == 'l' else x - 42; a = 'la' if side == 'l' else 'ra'
        c.d.rectangle([x - 4, yy + 12, x + 4, bar], fill=INK2); c.t(tx, yy, day(r['day']), 88, MUTE, 600, a=a)
        for j, l in enumerate(c.wrap(('"' + r['on_card'] + '"'), q, wide)): c.t(tx, yy + 106 + j * 116, l, z, INK, 600, 'n', a)
    c.d.rectangle([L, bar, R, bar + 250], fill=ACCT)
    for k in ('p1', 'p2', 'p3', 'p4'): x = X(Q[k]['day']); c.d.ellipse([x - 32, bar - 32, x + 32, bar + 32], fill=INK, outline=PAPER, width=8)
    c.t((L + R) / 2, bar + 140, 'Claude sends chat titles to Sift, an outside company', 100, PAPER, 700, a='mm')
    y = bar + 275; c.t(L, y, 'June 2024', 100, ACCT, 700); c.t(R, y, 'December 2026', 100, ACCT, 700, a='ra'); y += 205
    c.t(L, y, "Anthropic's help page:", 92, INK, 650); y += 130; top = y
    y = c.marked(y, '"' + Q['h1']['passage'] + '"', Q['h1']['on_card'], 108, L + 60, line=True); c.d.rectangle([L, top + 8, L + 16, y - 20], fill=ACC)
    c.foot(y + 25, ['Full conversations were not shared, the help page says. June 21, 2024 is the title of a', 'section. February 4, 2026 is about some chats, July 8, 2026 about a new privacy policy.', 'Sources: Anthropic; Claude Help Center, as of January 1, 2027.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ['Anthropic asked for mandatory disclosure', 'while Claude sent out chat titles'], 236) + 20
    def said(y, head, txt, mark, size):
        c.t(L, y, head, 100, INK, 650); y += 150; top = y; y = c.marked(y, '"' + txt + '"', mark, size, L + 60); c.d.rectangle([L, top + 8, L + 16, y - 25], fill=ACC); return y + 70
    y = said(y, 'Anthropic on a California AI bill, ' + day(Q['l1']['day']), Q['l1']['passage'], 'disclosure is mandatory, not optional', 124)
    y = said(y, "Anthropic's help page, as of " + day(Q['h1']['day']), Q['h1']['words'], 'recently discovered', 124)
    c.t(L, y, 'The titles went out from June 2024 to December 2026.', 100, ACCT, 700); y += 175
    c.foot(y, ['The bill, SB 53, covers catastrophic risks from AI, not chat data. Full conversations', 'were not shared, the help page says. Sources: Anthropic; Claude Help Center.'], 'CARD_2.png')
card1(); card2()
