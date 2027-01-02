#!/usr/bin/env python3
"""Four statements beside the months in which chat titles went to Sift (Python 3 alone).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   makes them again and compares them with the tables and the page; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START, END = (2024, 6), (2026, 12)          # the months that the help page names, row h3
def rows():
    with open(f'{ROOT}/sources/quotations.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
Q = {r['id']: r for r in rows()}
def months(day):
    """calendar months from June 2024 to the month of the day"""
    y, m, _ = map(int, day.split('-')); return (y - START[0]) * 12 + m - START[1]
LAST = (END[0] - START[0]) * 12 + END[1] - START[1]
def tables():
    p = [['day', 'words', 'paper', 'address', 'months_after_june_2024']] + [[r['day'], r['words'], r['where'], r['address'], months(r['day'])] for r in Q.values() if r['kind'] in ('statement', 'law')]
    p[1:] = sorted(p[1:])
    w = [['what', 'from', 'to'], ['Claude on the web and Claude Desktop, all plans', '2024-06', '2026-12'], ['Claude Code on the web', '2026-01', '2026-05'], ['Claude Code on Claude Desktop', '2026-01', '2026-12'], ['Claude Duet on the web and in Claude Desktop', '2026-09', '2026-12'], ['location, where the mobile app had access, apps released', '2025-09', '2026-07']]
    return {'statements.tsv': p, 'what_was_sent_and_when.tsv': w}
def text(t): return '\n'.join('\t'.join(map(str, r)) for r in t) + '\n'
def check():
    bad = []
    def ok(what, good): print('OK ' if good else 'BAD', what); good or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == text(t))
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    for r in Q.values():
        ok(f"{r['id']} words stand in the passage", r['words'] in r['passage'])
        if r['on_card'] and r['id'] != 'p1': ok(f"{r['id']} words on the card stand in the passage", r['on_card'] in r['passage'])
    ok('p1 words on the card are the title of the section', r'"Commitment to safety and privacy"' in Q['p1']['where'])
    for k in ('p1', 'p2', 'p3', 'p4', 'l1'): ok(f'{k} day and words on the page', f"| {Q[k]['day']} | \"{Q[k]['words']}\" |" in page)
    ok('help page words name the months', Q['h3']['words'].endswith('June 2024 to December 2026') and LAST == 30)
    ok('every statement and the law lie between the first and the last month', all(0 <= months(r['day']) <= LAST for r in Q.values() if r['kind'] in ('statement', 'law')))
    ok('the law came 15 months after June 2024', months(Q['l1']['day']) == 15)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(text(t))
