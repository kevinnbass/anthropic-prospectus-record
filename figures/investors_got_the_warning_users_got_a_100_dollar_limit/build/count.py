"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the words again."""
import argparse
import csv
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


def clean(p):
    """the text of a saved page; the prospectus breaks words over its tags, and its small raised note numbers are left out"""
    s, filing = p.read_text(encoding='utf-8', errors='replace'), p.suffix == '.htm'
    s = re.sub(r'<(script|style)\b[\s\S]*?</\1>', ' ', s)
    if filing:
        s = re.sub(r'vertical-align:super[^>]*>\d+</font>', '></font>', s)
    s = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '' if filing else ' ', s)))
    return s.replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').replace('\u2014 ', '\u2014')


def check(args):
    Q, G, C = [draw_card.table(n) for n in ('quotations', 'the_most_each_is_promised', 'words_counted')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith("# Investors got the warning. Claude's users got a $100 limit.\n") and len(alt) < 1000, 'headline or ALT')
    q = {r['key']: r['exact words'] for r in Q}
    need(len(q) == len(Q) == 18, 'the quotations')
    for k in ('mind', 'suicide', 'minors', 'steps', 'cap', 'testers'):
        need('> '+q[k]+'\n' in page, 'quotation on the page: '+k)
    limit, price = int(q['cap'].split('AND $')[1].strip('.')), int(re.match(r'\$(\d+) if billed monthly', q['price']).group(1))
    need([r['the most'] for r in G] == [f'${limit}', f'${max(limit, 6*price)}', '$200', re.search(r'\$\d+', q['google']).group(), 'without a cap'], 'the most each is promised')
    for r in G:
        need(f"| {r['who']} | {r['the most']} | {r['rule']} |" in page, 'row on the page: '+r['who'])
    n = {(r['document'], r['letters searched']): int(r['times']) for r in C}
    need(n['Consumer Terms, whole page', 'mental health'] == 0 and n['Consumer Terms, whole page', 'services'] > 100, 'mental health in the terms')
    for r in C:
        need(f"| {r['document']} | {r['letters searched']} | {r['times']} | {r['note']} |" in page, 'count on the page: '+r['letters searched'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t'))
    need({r['address'] for r in Q} <= {r['address'] for r in S}, 'addresses')
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {r['file']: clean(args.papers/r['file']) for r in S if not r['address'].startswith('tables/')}
        for r in Q:
            need(r['exact words'] in T[r['saved file']], 'not in its document: '+r['key'])
        for r in C:
            need(T[r['saved file']].lower().count(r['letters searched'].lower()) == int(r['times']), 'counted again: '+r['letters searched'])
        print(len(Q), 'quotations found,', len(C), 'words counted again.')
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
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL: '+str(exc))
