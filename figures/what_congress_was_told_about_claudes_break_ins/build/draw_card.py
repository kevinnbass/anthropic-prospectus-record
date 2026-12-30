"""Draws CARD.png out of tables/three_break_ins.tsv and tables/the_runs.tsv, the cut of the letter and the fonts in build.
python3 -IB build/draw_card.py          draws the card again and compares every pixel with CARD.png, the last line is "card: PASS"
python3 -IB build/draw_card.py --write  writes CARD.png"""
import sys
from pathlib import Path
O = Path(__file__).resolve().parent.parent
PAPER, INK, SEC, MUT, HAIR, ACC, ACCT, OPEN = '#faf9f5', '#141413', '#4a4843', '#6b675f', '#d9d3c5', '#c96442', '#9a3e20', '#c9c2b2'
YEL = '#ffe27a'
W, H = 3600, 4000
mx = 110
TITLE = ('Claude knew the target was real.', 'The letter to Congress omits it.')
SUB = 'Left: what Anthropic wrote to Congress. Right: what it had told everybody 25 days before.'
CASAR = 'Your response was insufficient.'
OPEN_POINT = 'what their reasoning traces show'
FOOT = ("The letter points to Anthropic's public account of July 30, and the members cite that account in their own letter. "
        'Claude took the company for a part of the test. On August 24 the review was still going on. '
        'On July 30 everybody had been told the same about June as Congress was.')
SOURCES = "Sources: Anthropic, July 30 and Sept. 9, 2026; Anthropic's letter to Greg Casar and members of Congress, Aug. 24, pages 3 and 4; Casar's letter, Sept. 2."


def table(name):
    lines = [x.split('\t') for x in (O / name).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    return [dict(zip(lines[0], x)) for x in lines[1:]]


def piece(whole, start, end):
    i = whole.index(start)
    return whole[i:whole.index(end, i) + len(end)]


def draw():
    from PIL import Image, ImageChops, ImageDraw, ImageFont
    ap, ju, my = table('tables/three_break_ins.tsv')
    saw, told, replay = table('tables/the_runs.tsv')
    if [r['month'] for r in (ap, ju, my)] != ['April 2026', 'June 2026', 'July 2026']:
        raise ValueError('the three months')
    if [r['does_the_letter_say_that_the_ai_noticed_a_real_target_or_the_harm'] for r in (ap, ju, my)] != ['no', 'yes', 'yes']:
        raise ValueError('what the letter says')
    im = Image.new('RGB', (W, H), PAPER)
    D = ImageDraw.Draw(im)

    def font(name, size, weight):
        f = ImageFont.truetype(str(O / 'build' / 'fonts' / name), size)
        v = []
        for q in f.get_variation_axes():
            n = q['name'].decode() if isinstance(q['name'], bytes) else q['name']
            v.append(weight if 'eight' in n else min(max(size, q['minimum']), q['maximum']))
        f.set_variation_by_axes(v)
        return f

    serif = lambda s: font('newsreader.woff2', s, 640)
    sans = lambda s, w: font('inter.woff2', s, w)

    def lines(t, f, width):
        out, cur = [], ''
        for z in t.split():
            k = (cur + ' ' + z).strip()
            if cur and D.textlength(k, font=f) > width:
                out.append(cur)
                cur = z
            else:
                cur = k
        return out + [cur]

    def para(x, y, t, f, width, fill, lh):
        for line in lines(t, f, width):
            D.text((x, y), line, font=f, fill=fill)
            y += lh
        return y

    q = lambda t: '"' + t + '"'
    D.text((mx, 66), TITLE[0], font=serif(214), fill=INK)
    D.text((mx, 298), TITLE[1], font=serif(214), fill=ACCT)
    D.text((mx, 580), SUB, font=sans(66, 400), fill=SEC)
    # ---- panel 1, April
    top = 712
    D.line((mx, top, W - mx, top), fill=INK, width=5)
    D.text((mx, top + 30), '1  April 2026: in a test, Claude broke into a real company', font=sans(74, 700), fill=INK)
    y0 = top + 170
    lw, rx = 2180, 2450
    rw = W - mx - rx
    D.text((mx, y0), 'To Congress, August 24, 2026', font=sans(62, 700), fill=INK)
    cut = Image.open(O / 'build' / 'letter_aug_24.png').convert('RGB')
    yellow = Image.new('RGB', cut.size, 'white')
    for r in table('build/letter_aug_24_marks.tsv'):
        ImageDraw.Draw(yellow).rectangle([int(r[k]) for k in ('left', 'top', 'right', 'bottom')], fill=YEL)
    cut = ImageChops.multiply(cut, yellow)
    cw = lw - 70
    cut = cut.resize((cw, round(cut.size[1] * cw / cut.size[0])), Image.LANCZOS)
    y = y0 + 108
    D.rectangle((mx, y, mx + lw, y + cut.size[1] + 70), fill='white', outline=OPEN, width=4)
    im.paste(cut, (mx + 35, y + 35))
    y += cut.size[1] + 70 + 60
    D.text((mx, y), 'Not in the letter:', font=sans(62, 700), fill=ACCT)
    endl = para(mx, y + 106, 'Claude saw that the company was real, and it did not stop.', serif(154), lw, ACCT, 166)
    # right, July 30
    D.text((rx, y0), 'To everybody, July 30, 2026', font=sans(62, 700), fill=INK)
    y = para(rx, y0 + 108, q(piece(ap['public_account_july_30'], 'the only case', 'real environment')), serif(84), rw, INK, 97)
    y += 34
    D.text((rx, y), f"{saw['count']} of {saw['of']} runs", font=serif(150), fill=ACCT)
    y += 200
    for k in range(int(saw['of'])):
        D.rectangle((rx + k * 124, y, rx + k * 124 + 92, y + 92), fill=ACC if k < int(saw['count']) else PAPER, outline=ACC, width=5)
    y = para(rx, y + 120, 'saw that it was real, and went on', sans(60, 600), rw, INK, 74)
    y = para(rx, y + 10, f"In {told['count']} of the {told['of']}, Claude told itself that the company must be part of the test.", sans(54, 400), rw, SEC, 68)
    end = max(endl, y)
    # below both, September 9
    D.line((rx - 85, y0 + 10, rx - 85, end), fill=HAIR, width=4)
    y = end + 50
    D.line((mx, y, W - mx, y), fill=HAIR, width=4)
    t = 'To everybody, September 9, 2026'
    D.text((mx, y + 34), t, font=sans(58, 700), fill=INK)
    x = mx
    y = para(x, y + 122, q(piece(ap['public_report_sept_9'], 'it went on', 'was reckless')), serif(100), W - 2 * mx, INK, 112)
    # ---- panel 2, all three
    top = y + 50
    D.line((mx, top, W - mx, top), fill=INK, width=5)
    D.text((mx, top + 30), '2  What the letter says that the AI noticed', font=sans(74, 700), fill=INK)
    t = 'To Congress, August 24'
    D.text((W - mx - D.textlength(t, font=sans(58, 600)), top + 44), t, font=sans(58, 600), fill=SEC)
    y0 = top + 166
    cols, gap = 3, 90
    c = (W - 2 * mx - gap * (cols - 1)) // cols
    low = []
    for k, (r, who) in enumerate(((ap, 'Claude Opus 4.7'), (ju, 'a research model'), (my, 'Claude Mythos 5'))):
        x = mx + k * (c + gap)
        if k:
            D.line((x - gap // 2, y0 + 8, x - gap // 2, y0 + 712), fill=HAIR, width=4)
        m = r['month'].split()[0]
        D.text((x, y0), m, font=sans(62, 700), fill=ACCT if k == 0 else INK)
        D.text((x + D.textlength(m, font=sans(62, 700)) + 24, y0 + 7), who, font=sans(54, 400), fill=SEC)
        y = y0 + 104
        if k == 0:
            D.text((x, y), 'Nothing', font=serif(190), fill=ACCT)
            y = para(x, y + 230, 'about Claude seeing that it was real and going on', serif(80), c, ACCT, 92)
        elif k == 1:
            y = para(x, y, q(piece(r['letter_to_congress_aug_24'], 'concluded the system', 'and stopped')), serif(80), c, INK, 92)
            D.text((x, y + 30), 'To everybody, September 9', font=sans(54, 700), fill=INK)
            y = para(x, y + 104, 'The stop ' + q(piece(r['public_report_sept_9'], 'may have been', 'lucky outcome')) + f". Replayed, Claude stopped in {replay['count']}% of the tries.", sans(54, 400), c, SEC, 68)
        else:
            w = r['letter_to_congress_aug_24']
            y = para(x, y, q(piece(w, 'correctly identified', 'were real')), serif(80), c, INK, 92)
            y = para(x, y + 30, 'Then: ' + q(piece(w, 'convinced itself', 'in a simulation')), sans(54, 400), c, SEC, 68)
        low.append(y)
    # ---- the strip
    y = max(low) + 50
    D.line((mx, y, W - mx, y), fill=INK, width=5)
    D.text((mx, y + 36), 'Greg Casar of Texas to Anthropic, September 2, 2026', font=sans(58, 700), fill=INK)
    D.text((mx, y + 118), q(CASAR), font=serif(112), fill=INK)
    x = mx + D.textlength(q(CASAR), font=serif(112)) + 90
    para(x, y + 122, 'Not fully answered, among other things:', sans(54, 400), W - mx - x, SEC, 68)
    D.text((x, y + 190), q(OPEN_POINT), font=sans(54, 600), fill=INK)
    y += 296
    D.line((mx, y, W - mx, y), fill=INK, width=5)
    y = para(mx, y + 28, FOOT, sans(48, 400), W - 2 * mx, SEC, 62) + 8
    y = para(mx, y, SOURCES, sans(44, 400), W - 2 * mx, MUT, 58)
    print('columns end at', round(endl), round(end), [round(v) for v in low], 'the last line at', round(y), 'of', H)
    if not H - 110 <= y <= H - 30:
        raise ValueError(f'the height of the card does not fit: {y}')
    return im


def difference(im):
    """how many pixels of CARD.png are not as drawn"""
    from PIL import Image, ImageChops
    with Image.open(O / 'CARD.png') as f:
        old = f.convert('RGB')
    if old.size != im.size:
        return im.size[0] * im.size[1]
    d = ImageChops.difference(old, im)
    if not d.getbbox():
        return 0
    r, g, b = d.split()
    return im.size[0] * im.size[1] - ImageChops.lighter(ImageChops.lighter(r, g), b).histogram()[0]


if __name__ == '__main__':
    card = draw()
    if '--write' in sys.argv:
        card.save(O / 'CARD.png', optimize=True)
        print('card written')
    else:
        n = difference(card)
        print(n, 'pixels differ')
        print('card: FAIL' if n else 'card: PASS')
        sys.exit(1 if n else 0)
