"""Holds this page against its tables and draws the card again.  python3 -IB build/count.py --check
With copies of the pages in a folder: python3 -IB build/count.py --check --papers FOLDER"""
import hashlib, re, sys
from pathlib import Path
O = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(O / 'build'), str(O / 'data')]
import count_words as c, draw_card as d
F = []
ok = lambda x, w: None if x else F.append(w)
read = lambda n: (O / n).read_text(encoding='utf-8')
fix = str.maketrans({'\u2019': "'", '\u2018': "'", '\u201c': '"', '\u201d': '"'})


def rows(n):
    L = [x.split('\t') for x in read(n).rstrip('\n').split('\n')]
    ok(all(len(r) == len(L[0]) for r in L), n + ': a line with too few or too many cells')
    return [dict(zip(L[0], r)) for r in L[1:]]


T, LI, AL = read('README.md'), read('LIMITS.md'), read('ALT.txt').strip()
S, Q, two, use, grp = (rows(n) for n in ('sources.tsv', 'tables/quotations.tsv', 'tables/the_two_words.tsv', 'tables/every_use.tsv', 'tables/word_groups.tsv'))
title = ' '.join(t for t, _ in d.HEAD).translate(fix)
ok(T.startswith('# ' + title + '\n\n![' + AL + '](CARD.png)\n'), 'the title or the words under the picture')
ok(title in AL and d.SUB.translate(fix) in AL and d.SOURCE in AL and all(x in AL or x.replace('An', 'an', 1).replace('A ', 'a ', 1) in AL for e in d.ENDS for x in (e[0], e[1].translate(fix))), 'words of the card that are missing under it')
# every use is in the list, every rate follows from its count
for r in two:
    n = int(r['words'])
    for w in ('disease', 'risk'):
        ok(int(r[w]) == sum(u['source_id'] == r['source_id'] and u['word'] == w for u in use), f"{r['title']}: {w}")
        ok(r[w + '_per_10000_words'] == c.rate(int(r[w]), n), f"{r['title']}: {w}, the rate")
        g = next(x for x in grp if x['word'] == w)
        ok(g['count_' + r['source_id']] == r[w], f"{r['title']}: {w}, the groups")
    ok(f"| {r['day']} | [{r['title']}]({r['address']}) | {n:,} | {r['disease']} | {r['risk']} | {r['disease_per_10000_words']} | {r['risk_per_10000_words']} |" in T, 'the row of ' + r['title'])
a, z, late = two[0], two[-1], two[1:]
f = lambda r, w: int(r[w]) / int(r['words'])
W, D, R = (sum(int(r[k]) for r in late) for k in ('words', 'disease', 'risk'))
ok(8 <= f(z, 'risk') / f(a, 'risk') < 9 and f"{f(z, 'risk') / f(a, 'risk'):.1f} times as often" in T, 'eight times')
ok(f(z, 'disease') / f(a, 'disease') < .1, 'nearly vanished')
ok(3 * int(z['words']) < int(a['words']), 'less than a third as long')
ok(f'together have {W:,} words' in T and f'in them {D} times and "risk" {R} times, which is {c.rate(R, W)} per 10,000 words' in T and 2.8 < W / int(a['words']) < 3.2, 'the six later texts')
ra = next(x for x in grp if x['word'] == 'risk assessment')
k = int(z['risk']) - int(ra['count_S7'])
ok(ra['count_S1'] == '0' and f"{ra['count_S7']} of the {z['risk']} uses" in T and f"to {c.rate(k, int(z['words']))} per 10,000 words, {k / int(z['words']) / f(a, 'risk'):.1f} times" in T, 'risk assessment')
# the rule for the two words: the most frequent of its group
for g, w in (('medicine', 'disease'), ('danger', 'risk')):
    s = {x['word']: sum(int(x[f'count_S{i}']) for i in range(1, 8)) for x in grp if x['group'] == g}
    ok(sum(v for q, v in s.items() if q != 'all of them') == s.pop('all of them') and max(s, key=s.get) == w and len(s) == 7, 'the most frequent word of ' + g)
for name, w, g in (('All medical words', 'all of them', 'medicine'), ('All danger words', 'all of them', 'danger'), ('"cure"', 'cure', None), ('"safety"', 'safety, the word alone', None),
                   ('"biology"', 'biology', None), ('"hope"', 'hope', None), ('"benefit"', 'benefit', None), ('"medical", "medicine"', 'medical, medicine', None)):
    x = next(x for x in grp if x['word'] == w and g in (None, x['group']))
    ok(f"| {name} | {x['count_S1']} | {x['count_S7']} | {x['per_10000_S1']} | {x['per_10000_S7']} |" in T, 'the row of ' + name)
    if w in ('hope', 'benefit', 'medical, medicine'):
        ok(float(x['per_10000_S7']) > float(x['per_10000_S1']), 'a word that points the other way: ' + w)
# the card
P = d.points()
ok([f'{x:.0f}' for x in (P[0][1], P[0][2], P[-1][1], P[-1][2])] == ['29', '8', '2', '69'] and 'goes from 8 in' in AL and 'to 69 in' in AL and 'goes from 29 to 2.' in AL, 'the four numbers')
mid = [[f'{p[i]:.0f}' for p in P[1:-1]] for i in (2, 1)]
ok(all(', '.join(m[:-1]) + ' and ' + m[-1] in AL for m in mid), 'the numbers in between')
n = d.difference(d.draw())
print(n, 'pixels of the card differ')
ok(n == 0, 'the card is not as drawn')
# quotations, addresses, links
AD = {s['source_id']: s['address'] for s in S}
for q in Q:
    ok(q['address'] == AD[q['source_id']], q['id'] + ': the address')
for x in S:
    ok('(' + x['address'] + ')' in T and re.fullmatch('[0-9a-f]{64}', x['sha256_of_the_saved_file']), 'source ' + x['source_id'])
for x in re.findall(r'\]\(([^)\s]+)\)', T + LI):
    ok(x in AD.values() if x.startswith('http') else (O / x).is_file(), 'a link: ' + x)
ow = re.sub(r'\bhis(?=tor)', '', T + LI + AL)
ok(not re.search(r'\b(he|him|his|bought|coordinated|hid|lied)\b', ow, re.I), 'a word that must not stand')
if '--papers' in sys.argv:
    X = Path(sys.argv[sys.argv.index('--papers') + 1])
    for s in S:
        ok(hashlib.sha256((X / s['file']).read_bytes()).hexdigest() == s['sha256_of_the_saved_file'], 'another copy: ' + s['file'])
    for name, L in c.tables(X).items():
        ok('\n'.join('\t'.join(r) for r in L) + '\n' == read('tables/' + name), 'counted again: ' + name)
    full = {s['source_id']: c.text(X / s['file']).translate(fix) for s in S[:7]}
    for q in Q:
        ok(q['words'] in full[q['source_id']], q['id'] + ' is not in the paper')
    for *_, name in c.TEXTS:
        for n, _, k in c.footnotes(X / name):
            ok(set(k) == {1}, f'{name}: footnote {n}, its lines are counted {k} times')
    home = (X / 'home.html').read_text(encoding='utf-8')
    links = set(re.findall(r'href="/((?:essay|post)/[^"]+)"', home))
    ok(links == {t[3] for t in c.TEXTS}, 'the list of texts on the front page')
    print(len(Q), 'quotations looked up,', len(links), 'texts on the front page')
print(len(two), 'texts,', len(use), 'uses,', len(S), 'sources')
for x in F:
    print('FAULT', x)
print('count: FAIL' if F else 'count: PASS')
sys.exit(1 if F else 0)
