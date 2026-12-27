"""Draws CARD.png out of tables/the_two_answers.tsv, tables/by_day.tsv and tables/the_days.tsv, the cut of the letter and the fonts in build.
python3 -IB build/draw_card.py          draws the card again and compares every pixel with CARD.png, the last line is "card: PASS"
python3 -IB build/draw_card.py --write  writes CARD.png"""
import sys
from pathlib import Path
O = Path(__file__).resolve().parent.parent
PAPER, INK, SEC, MUT, HAIR, ACC, ACCT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#cfc9ba'
W, H = 3600, 4190
mx = 110
MARK = (42, 21, 1088, 113)  # the first sentence in the cut, out of build/make_crop.py
SUB = 'What Anthropic wrote to a congressman, and what it wrote for everybody a week later.'
FOOT = "What is fair: Anthropic's article of Aug. 31 came out two days before Casar made Anthropic's letter public. On July 30 Anthropic had told everybody nearly the same as Congress. One of its researchers wrote of the letter's sentence: \"this was a mistake / based on outdated conclusions\". We don't know whether a second letter went to Casar. Between them, seven of the eight gave to 18 other campaigns that month, too. Six other people gave Casar the same sum on Aug. 21 and 22."
SOURCES = 'Sources: Anthropic, Aug. 31 and Sept. 9, 2026; letters of Casar, Aug. 10 and Sept. 2; posts on X, Sept. 4 and 7; FEC report 2022695 and the FEC\'s file of gifts.'
MON = ['', 'January', 'Feb.', 'March', 'April', 'May', 'June', 'July', 'Aug.', 'Sept.']


def table(name):
    lines = [x.split('\t') for x in (O / 'tables' / name).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    return [dict(zip(lines[0], x)) for x in lines[1:]]


def numbers():
    """the words of the two answers, the gifts by day, the seven days"""
    a = {r['day']: r['words'] for r in table('the_two_answers.tsv')}
    gifts = [(r['day'], int(r['gifts']), int(r['dollars'])) for r in table('by_day.tsv')]
    camp = table('campaigns_in_august_2026.tsv')
    many = [r for r in table('the_eight_by_campaigns.tsv') if int(r['campaigns_in_august_2026']) > 1]
    if [g[1] for g in gifts] != [1, 6, 1] or sum(g[2] for g in gifts) != 28000:
        raise ValueError('not eight gifts of $28,000 in all')
    if len(table('six_others_same_sum.tsv')) != 6:
        raise ValueError('not six other people')
    if len(camp) != 19 or len(many) != 7:
        raise ValueError('not seven of the eight with 18 other campaigns')
    return a, gifts, table('the_days.tsv')


def piece(whole, start, end):
    i = whole.index(start)
    return whole[i:whole.index(end, i) + len(end)]


def draw():
    from PIL import Image, ImageChops, ImageDraw, ImageFont
    words, gifts, days = numbers()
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
            if D.textlength(k, font=f) > width:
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

    D.text((mx, 85), "CLAUDE'S BREAK-INS, 2026", font=sans(58, 600), fill=MUT)
    D.line((mx, 180, W - mx, 180), fill=HAIR, width=4)
    D.text((mx, 207), 'Claude broke into real computers.', font=serif(170), fill=INK)
    D.text((mx, 395), 'Congress got one reason, you got another.', font=serif(170), fill=ACCT)
    D.text((mx, 634), SUB, font=sans(62, 400), fill=SEC)
    # ---- panel 1, the two answers
    top = 770
    D.line((mx, top, W - mx, top), fill=INK, width=5)
    D.text((mx, top + 28), '1  Two answers, one week apart', font=sans(66, 700), fill=INK)
    y0 = top + 150
    lx, rx, cw = mx + 52, 1900, 1540
    y = y0
    D.text((lx, y), 'To Congress, Aug. 24, 2026', font=sans(56, 700), fill=SEC)
    left = piece(words['2026-08-24'], 'these incidents', 'misaligned goals')
    y = para(lx, y + 92, '"' + left + '"', serif(122), 1620, INK, 134)
    endl = y
    y = y0
    D.text((rx, y), 'To everybody, Aug. 31', font=sans(56, 700), fill=ACCT)
    y = para(rx, y + 88, '"' + piece(words['2026-08-31'], 'a failure of', 'two alignment issues') + '"', serif(106), cw, INK, 118)
    y += 34
    D.text((rx, y), 'To everybody, Sept. 9', font=sans(56, 700), fill=ACCT)
    last = words['2026-09-09']
    y = para(rx, y + 88, '"' + piece(last, "while Claude's", 'misaligned,'), serif(106), cw, INK, 118)
    y = para(rx, y + 14, piece(last, 'they remained', 'narrow scope') + '\u2014' + piece(last, 'the models', 'stop the task.') + '"', sans(50, 400), cw, SEC, 64)
    end = max(endl, y)
    D.rectangle((mx, y0 + 8, mx + 16, end - 10), fill=SEC)
    D.rectangle((rx - 52, y0 + 8, rx - 36, end - 10), fill=ACC)
    # where the sentence comes from, under the left answer
    note = "The sentence as two people quote it on X. We haven't opened the letter."
    ny = end - 10 - 68 * len(lines(note, sans(50, 400), 1680))
    if ny < endl + 30:
        raise ValueError('the left column is full')
    para(lx, ny, note, sans(50, 400), 1680, SEC, 68)
    # ---- panel 2, the letter
    top = end + 50
    D.line((mx, top, W - mx, top), fill=INK, width=5)
    D.text((mx, top + 28), '2  The congressman was not satisfied', font=sans(66, 700), fill=INK)
    t = 'Greg Casar to Anthropic, Sept. 2, 2026'
    D.text((W - mx - D.textlength(t, font=sans(54, 700)), top + 38), t, font=sans(54, 700), fill=SEC)
    cut = Image.open(O / 'build' / 'letter_sept_2.png').convert('RGB')
    yellow = Image.new('RGB', cut.size, 'white')
    ImageDraw.Draw(yellow).rectangle(MARK, fill='#ffe27a')
    cut = ImageChops.multiply(cut, yellow)
    y = top + 140
    D.rectangle((mx, y, W - mx, y + cut.size[1] + 40), fill='white', outline=HAIR, width=3)
    im.paste(cut, ((W - cut.size[0]) // 2, y + 20))
    # ---- panel 3, the days
    top = y + cut.size[1] + 90
    D.line((mx, top, W - mx, top), fill=INK, width=5)
    D.text((mx, top + 28), '3  One month, day by day', font=sans(66, 700), fill=INK)
    ax = top + 520
    widths, gap = (440, 600, 570, 440, 440, 430, 460), 30
    D.line((mx, ax, W - mx, ax), fill=GREY, width=8)
    x, low = mx, 0
    for r, w in zip(days, widths, strict=True):
        gift = r['day'] != r['last_day']
        m, d = int(r['day'][5:7]), int(r['day'][8:])
        name = f'{MON[m]} {d}' + (f" to {int(r['last_day'][8:])}" if gift else '')
        hot = gift
        D.ellipse((x, ax - 17, x + 34, ax + 17), fill=ACC if hot else SEC)
        if gift:
            s, g = 38, 8
            for k, (day, n, usd) in enumerate(gifts):
                cx = x + k * 180
                for q in range(n):
                    yy = ax - 104 - q * (s + g)
                    D.rectangle((cx, yy - s, cx + s, yy), fill=ACC)
                D.text((cx, ax - 92), f'Aug. {int(day[8:])}', font=sans(46, 600), fill=ACCT)
        else:
            big = r['large']
            f = serif(58)
            t = '"' + big + '"' if r['large_is_a_quotation'] == 'yes' else big
            L = lines(t, f, w - 6)
            for k, line in enumerate(L):
                if D.textlength(line, font=f) > w - 6:
                    raise ValueError('too wide: ' + line)
                D.text((x, ax - 50 - 74 * (len(L) - k)), line, font=f, fill=INK)
        D.text((x, ax + 38), name, font=sans(54, 700), fill=ACCT if hot else INK)
        yy = para(x, ax + 112, r['what'], sans(48, 600 if gift else 400), w - gap, INK, 60)
        if gift:
            yy = para(x, yy, 'Their own money. No filing says why.', sans(48, 400), w - gap, SEC, 60)
        low = max(low, yy)
        x += w
    # ---- the foot
    y = low + 36
    D.line((mx, y, W - mx, y), fill=INK, width=5)
    y = para(mx, y + 28, FOOT, sans(46, 400), W - 2 * mx, MUT, 60) + 8
    y = para(mx, y, SOURCES, sans(46, 600), W - 2 * mx, SEC, 60)
    print('the last line ends at', round(y), 'of', H)
    if y >= H - 30:
        raise ValueError(f'the card is too long: {y}')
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
        card.save(O / 'CARD.png')
        print('card written')
    else:
        n = difference(card)
        print(n, 'pixels differ')
        print('card: FAIL' if n else 'card: PASS')
        sys.exit(1 if n else 0)
