"""Checks the tables, the page, the card and all pixels. --papers FOLDER looks up every quotation in its saved paper."""
import argparse
import collections
import csv
import datetime as dt
import hashlib
import html
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub('[^a-z0-9]', '', html.unescape(t).lower())


def check(args):
    S, B, E = [draw_card.table(n) for n in ('the_eight_statements', 'the_two_overlaps', 'what_else_the_papers_say')]
    c = collections.Counter(r['who brought it up'] for r in S)
    need(c == {'outsiders': 3, 'users': 3, 'a leak': 1, 'Anthropic itself': 1}, 'three, three, one and one')
    need([(b['day of the statement'], b['until']) for b in B] == [('2026-06-11', '2026-07-01'), ('2026-12-18', '2026-12-27')], 'the days of the overlaps')
    need([b['earliest version outsiders found'] for b in B] == ['2026-04-02', '2026-12-15'], 'the first days')
    need((dt.date(2026, 12, 18)-dt.date.fromisoformat(B[1]['from'])).days+1 == 4, 'day four')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Twice Anthropic said users should be told. Twice something else was running.\n') and len(alt) < 1200, 'headline or ALT')
    need(all(r['its words'] in page and r['address'] in page for r in S), 'a statement is missing on the page')
    need(all(b['the statement'] in page for b in B), 'an overlap is missing on the page')
    need('3 by outsiders, 3 by users and readers, 1 by a leak and 1 by Anthropic itself' in page and '3 by outsiders, 3 by users and readers, 1 by a leak, 1 by Anthropic itself' in alt, 'the sums')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        Q = [(r['its words'], r['paper']) for r in S+E]+[(b['words for '+k], b['paper for '+k]) for b in B for k in ('the start', 'that version', 'the end')]+[(b['the statement'], b['paper for the statement']) for b in B]
        for q, f in Q:
            t = flat((args.papers/f).read_text(encoding='utf-8', errors='replace'))
            need(flat(q) in t and flat(q)+'zz' not in t, f+': '+q[:60])
        print(len(Q), 'quotations found in their papers.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, n = line.split('  ', 1)
        need(digest(ROOT/n) == a, n)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL — '+str(exc))
