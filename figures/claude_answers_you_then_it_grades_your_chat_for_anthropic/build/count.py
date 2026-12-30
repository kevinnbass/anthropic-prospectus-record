"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the areas again."""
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
TITLE = 'Claude answers you. Then it grades your chat for Anthropic.'
IN_TABLES_ONLY = {'traffic', 'june', 'five', 'schema', 'nothing', 'notreal', 'ex_q', 'ex_a', 'ex_s', 'areas', 'rate', 'judge', 'benign', 'zdr', 'ncmec', 'review', 'pay', 'consumer'}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')


def check(args):
    Q, A, C = [draw_card.table(n) for n in ('quotations', 'harm_areas', 'what_was_counted')]
    q = {r['name']: r['exact words'] for r in Q}
    need(len(q) == len(Q) == 34, 'the quotations')
    parts = [x.removeprefix('and ') for x in q['areas'].split(' include ')[1].rstrip('.').split('; ')]
    need(parts == [r['words of note 7'] for r in A], 'the areas are not the list of note 7')
    political = [r['words of note 7'] for r in A if r['about politics (our mark)'] == 'yes']
    need(political == ['influence operations', 'election integrity'], 'the areas about politics')
    fields = re.findall(r'"(\w+)":', q['schema'])
    need('1% false-positive rate' in q['rate'], 'the rate')
    need([r['number'] for r in C] == [str(len(parts)), str(len(political)), str(len(fields)), f'{1000000//100:,}'], 'what was counted')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and TITLE in alt and len(alt) < 1000, 'headline or ALT')
    pay = q['pay'].removesuffix(' USD').replace('\u2014', ' to ')
    need(pay in page and pay in alt and '10,000' in page, 'the numbers on the page')
    for r in Q:
        need(r['name'] in IN_TABLES_ONLY or r['exact words'] in page, 'not on the page: '+r['name'])
    known = ' '.join(clean(r['exact words']) for r in Q)
    for block in re.findall(r'^> (.+)$', page, re.M):
        need(clean(block) in known, 'a passage without its row: '+block[:60])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {n: clean(html.unescape((args.papers/n).read_text(encoding='utf-8'))) for n in {r['saved file'] for r in Q}}
        for r in Q:
            w = clean(r['exact words'])
            need(w in T[r['saved file']] and w+'zz' not in T[r['saved file']], 'not in its document: '+r['name'])
        live = clean(html.unescape(html.unescape((args.papers/'ad_live_20261230.html').read_text(encoding='utf-8'))))
        need(all(clean(q[k]) in live for k in ('review', 'speech')) and '$245,000' in live and '$285,000' in live, 'the ad as it was open on Dec. 30')
        need('self-assess' not in T['ad_5503213008_elections.txt'].lower() and 'self-assess' in T['self_assessment.txt'].lower(), 'the ad and the grades')
        note = re.search(r'directly feeds enforcement include (.+?)\. \[', T['self_assessment.txt'])
        need(note and note.group(1).count(';')+1 == len(A), 'the areas, counted again')
        print(len(Q), 'quotations found,', len(A), 'areas counted again.')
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
        sys.exit('count: FAIL — '+str(exc))
