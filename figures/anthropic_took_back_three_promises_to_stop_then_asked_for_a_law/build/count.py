"""count.py [--check] [--papers FOLDER] : counts the two tables again. --check fails when a number in README.md differs; --papers looks the quotations up in saved copies."""
import csv, html, re, sys
from collections import Counter
from pathlib import Path
P = Path(__file__).resolve().parent.parent
rows = lambda n: list(csv.DictReader(open(P/'tables'/n, encoding='utf-8'), delimiter='\t'))
A, B, Q = rows('the_93_promises.tsv'), rows('what_it_asked_of_lawmakers.tsv'), rows('the_quotations.tsv')
UP, DOWN, OPEN = ('stands', 'stricter'), ('loosened', 'taken back'), ('open', 'unclear')


def split(rs):
    c = Counter(r['what became of it'] for r in rs)
    return (len(rs), sum(c[k] for k in UP), sum(c[k] for k in DOWN), sum(c[k] for k in OPEN))


S = [r for r in A if r['topic'] == 'safety']
O = [r for r in S if r['day'] < '2026']
stop = [r for r in O if r['kind'] == 'stopping']
rep = [r for r in O if r['kind'] in ('reporting', 'supervision')]
second = Counter(r['second reading, blind'] or 'not judged' for r in rep)
P36 = [r for r in A if re.fullmatch(r'P\d\d', r['id'])]
got = {
    'all': split(A), 'safety': split(S), 'safety before 2026': split(O), 'stopping': split(stop), 'reporting': split(rep),
    'tests and guards': split([r for r in O if r['kind'] in ('tests', 'locks and guards')]), 'made in 2026': split([r for r in S if r['day'] >= '2026']),
    'stopping, second reading': Counter(r['second reading, blind'] for r in stop),
    'reporting, second reading': second, 'P W A U': tuple(sum(r['id'][0] == k for r in A) for k in 'PWAU'), 'P rows': split(P36),
    'asked': {y: tuple(sum(r['year'] == y and r['kind'] == k for r in B) for k in ('asked for a rule', 'backed a law or rule', 'asked for less', 'objected')) for y in ('2023', '2024', '2025', '2026')},
    'loosened by year': {y: sum(r['what became of it'] in DOWN and r['day of the change'][:4] == y for r in S) for y in ('2023', '2024', '2025', '2026')},
}
want = {
    'all': (93, 48, 28, 17), 'safety': (76, 39, 24, 13), 'safety before 2026': (51, 22, 21, 8), 'stopping': (7, 0, 6, 1), 'reporting': (19, 14, 3, 2),
    'tests and guards': (25, 8, 12, 5), 'made in 2026': (25, 17, 3, 5), 'stopping, second reading': {'gone': 6, 'open': 1},
    'reporting, second reading': {'stands': 11, 'gone': 1, 'weaker': 3, 'open': 3, 'not judged': 1}, 'P W A U': (35, 7, 45, 6), 'P rows': (35, 16, 13, 6),
    'asked': {'2023': (16, 1, 0, 0), '2024': (6, 0, 15, 0), '2025': (16, 4, 3, 2), '2026': (5, 7, 0, 4)},
    'loosened by year': {'2023': 0, '2024': 7, '2025': 2, '2026': 15},
}
bad = 0
for k in want:
    ok = got[k] == want[k]
    bad += not ok
    print('ok   ' if ok else 'WRONG', k, dict(got[k]) if isinstance(got[k], dict) else got[k])
if '--check' in sys.argv:
    t = (P/'README.md').read_text(encoding='utf-8')
    for g in ('all', 'safety', 'safety before 2026', 'stopping', 'reporting', 'tests and guards', 'made in 2026'):
        if '| '+' | '.join(map(str, got[g]))+' |' not in t:
            bad += 1
            print('WRONG: not in README', g, got[g])
    for y, v in got['asked'].items():
        if f"| {y} | {got['loosened by year'][y]} | "+' | '.join(map(str, v))+' |' not in t:
            bad += 1
            print('WRONG: not in README', y, v)
    for r in A+B:
        if r['in plain words' if 'year' in r else 'promise in plain words'] not in t:
            bad += 1
            print('WRONG: a row is not in README', r['id'])
if '--papers' in sys.argv:
    D = Path(sys.argv[sys.argv.index('--papers')+1])
    flat = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
    for r in Q:
        s = (D/r['saved file']).read_text(encoding='utf-8', errors='replace')
        if r['saved file'].endswith('.html'):
            s = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', '', s)))
        n = flat(s).count(flat(r['its words']))
        bad += not n
        print('ok   ' if n else 'WRONG', r['what'], n)
    today = flat((D/'safety_policy_3.4.txt').read_text(encoding='utf-8'))
    for w, zero in (('delete model weights', True), ('de-deploy', True), ('commit to pause training', True), ('we will pause training', True), ('Risk Report', False)):
        n = today.count(flat(w))
        ok = (n == 0) == zero
        bad += not ok
        print('ok   ' if ok else 'WRONG', 'policy 3.4 has', n, 'times:', w)
print('FAILED' if bad else 'ALL RIGHT', bad)
sys.exit(bool(bad))
