"""Draws CARD.png and two previews: Anthropic's advice to companies on beginners, and the share of juniors in its own hiring."""
import csv
import json
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, R = 3000, 3400, 90, 2910
PAPER, INK, SEC, MUTE, RUST, BAR, YELLOW = '#faf9f5', '#141413', '#4a4843', '#77736a', '#b23a14', '#c9c2b2', (255, 226, 120)


def table():
    with (ROOT/'tables/the_three_shares.tsv').open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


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
        if size < 40:
            raise ValueError('too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')

    def crop(name, y, marks, width):
        z = Image.open(ROOT/'pages'/name).convert('RGB')
        for m in marks:
            q = z.crop(m)
            z.paste(ImageChops.multiply(q, Image.new('RGB', q.size, YELLOW)), m[:2])
        k = (width-50)/z.width
        z = z.resize((width-50, round(z.height*k)), Image.Resampling.LANCZOS)
        d.rectangle((L, y, L+width, y+z.height+40), fill='#bdb6a6')
        d.rectangle((L+3, y+3, L+width-3, y+z.height+37), fill='white')
        im.paste(z, (L+25, y+20))
        return y+z.height+40

    K = table()
    t(L, 200, 'Anthropic on hiring beginners:', 214, 620, serif=True, width=R-L)
    t(L, 430, 'do as we say', 250, 640, RUST, serif=True)
    d.line((L, 490, R, 490), fill=INK, width=4)
    t(L, 590, 'What it tells other companies', 84, 780)
    t(L, 660, 'Anthropic’s plan for AI and jobs, June 2026, page 3', 52, 480, SEC)
    y = crop('plan_page_3.png', 694, [tuple(m) for m in json.loads((ROOT/'pages/marks.json').read_text())], R-L)+50
    d.line((L, y, R, y), fill=INK, width=4)
    t(L, y+100, 'What it did itself, down to that same month', 84, 780, width=R-L)
    t(L, y+170, 'Juniors in Anthropic’s technical departments, from its own report', 52, 480, SEC, width=R-L)
    y += 215
    x0, top = 1130, max(int(r['juniors_percent']) for r in K)
    for r, lab in zip(K, ('New hires, May 2025', 'New hires, June 2026', 'Open jobs, June 2026')):
        v = int(r['juniors_percent'])
        c = BAR if v == top else RUST
        t(x0-40, y+118, lab, 74, 620, INK, 'r', width=x0-40-L)
        x1 = x0+round(v/top*(R-x0-400))
        d.rectangle((x0, y+18, x1, y+168), fill=c)
        t(x1+34, y+146, f'{v}%', 150, 780, INK if v == top else RUST)
        y += 194
    y += 26
    d.line((L, y, R, y), fill=INK, width=4)
    t(L, y+100, 'So could your kid start there as an intern?', 84, 780)
    t(L, y+170, 'Anthropic’s careers page', 52, 480, SEC)
    y = crop('careers_page.png', y+204, [], 2000)+50
    d.line((L, y, R, y), fill=INK, width=4)
    for s, c in (('These are shares, not numbers of people. Anthropic is growing, so it may not have hired fewer juniors.', SEC),
                 ('Its report can’t prove that AI is the reason. In its other departments juniors are 26% of the new hires.', SEC),
                 ('Sources: Anthropic, “How Employment is Changing at Anthropic”, October 2026, pages 3 and 4; policy framework, June 2026; careers page.', MUTE)):
        y += 72
        t(L, y, s, 52, 480, c, width=R-L)
    return im.crop((0, 0, W, y+56))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for name, p in pictures():
        p.save(ROOT/name)
        print(name, p.size)
