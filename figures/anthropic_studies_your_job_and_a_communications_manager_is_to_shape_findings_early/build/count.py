"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the 735 ads again."""
import argparse
import csv
import hashlib
import html
import json
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
AD = '5461534008'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', ' ', s))).replace('\u2019', "'")


def check(args):
    A, B, Q = [draw_card.table(n) for n in ('all_735_ads', 'counted', 'quotations')]
    need(len(A) == 735 and len({r['id'] for r in A}) == 735, '735 ads')
    need([r['id'] for r in A if r['shape findings'] == 'yes'] == [AD], 'the one ad')
    n = {r['words']: int(r['ads that have them']) for r in B}
    need(n['shape findings'] == 1 and n['findings'] == sum(r['findings'] == 'yes' for r in A) == 55, 'the counts')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    title = 'Anthropic studies your job. Its press manager will "shape findings early".'
    need(page.startswith('# '+title+'\n') and title in alt and len(alt) < 1000, 'headline or ALT')
    need(all('"'+r['exact words']+'"' in page and r['address'] in page for r in Q), 'a quotation is missing on the page')
    need('| findings, anywhere in the ad | %d |' % n['findings'] in page and '| shape, anywhere in the ad | %d |' % n['shape'] in page, 'the counts on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        text = {}
        for r in Q:
            f = r['saved file']
            if f not in text:
                text[f] = clean((args.papers/f).read_text(encoding='utf-8'))
            need(r['exact words'] in text[f] and r['exact words']+'zz' not in text[f], 'not in its document: '+r['exact words'][:60])
            if r['pay a year']:
                need('Annual Salary: '+r['pay a year'].replace(' to ', ' - ') in text[f], 'the pay: '+r['document'])
        J = json.loads((args.papers/'anthropic_735_ads_20261230.json').read_text(encoding='utf-8'))['jobs']
        T = {str(j['id']): clean(html.unescape(j['content'])).lower() for j in J}
        need(set(T) == {r['id'] for r in A}, 'the board')
        need({r['id']: r['first published'] for r in A} == {str(j['id']): j['first_published'][:10] for j in J}, 'the days')
        need([i for i, s in T.items() if 'shape findings' in s] == [AD], 'shape findings, counted again')
        for w in ('findings', 'shape'):
            m = sum(w in re.findall('[a-z0-9_]+', s) for s in T.values())
            need(m == n[w], f'{w}, counted again: {m}, table {n[w]}')
        print('735 ads counted again,', len(Q), 'quotations found.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, k = line.split('  ', 1)
        need(digest(ROOT/k) == a, k)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL: '+str(exc))
