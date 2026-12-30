"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document, on its printed page, and counts the words again."""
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
BOX = '<div style="--justify:justify;--position:absolute;background-color:#FFFFFF;border:1px solid'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s, filing):
    s = re.sub(r'<(script|style)\b[\s\S]*?</\1>', ' ', s)
    s = re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '' if filing else ' ', s)))
    return s.replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').replace('\u2014 ', '\u2014')


def clean(p):
    return plain(p.read_text(encoding='utf-8', errors='replace'), p.suffix == '.htm')


def printed_pages(p):
    """{printed page: its text}; each page of the filing is one box with its number in it, the few without one are counted on from the last"""
    out, last = {}, 0
    for b in p.read_text(encoding='utf-8', errors='replace').split(BOX)[1:]:
        m = re.match(r'[^>]*><div style="position:absolute;top:\d+pt">(?:<div[^>]*>)*<font[^>]*>(\d{1,3}|F-\d+|[ivx]+)</font>', b)
        if m and m[1].startswith('F-'):
            break
        if m and m[1].isdigit():
            need(last == 0 or int(m[1]) == last+1, 'page numbers run on: '+m[1])
            last = int(m[1])
        elif last:
            last += 1
        if last:
            out[last] = plain(BOX+b, True)
    return out


def check(args):
    Q, G, C = [draw_card.table(n) for n in ('quotations', 'the_funnel', 'words_counted')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Pay for Claude and you\'re Anthropic\'s "powerful top-of-funnel engine"\n') and len(alt) < 1000, 'headline or ALT')
    q = {r['key']: r for r in Q}
    need(len(q) == len(Q) == 20 and len(G) == 4, 'the quotations')
    for k in ('engine', 'sales', 'runs_on', 'data', 'professional'):
        need('> '+q[k]['exact words']+'\n' in page, 'quotation on the page: '+k)
    for r in G:
        need(r['words on the card'] in q[r['quotation']]['exact words'] and r['place'] == q[r['quotation']]['place'], 'step '+r['step'])
        need(f"| {r['step']} | {r['who or what']} | \"{r['words on the card']}\" | {r['place']} |" in page, 'step on the page: '+r['step'])
    for r in C:
        need(f"| {r['letters searched']} | {r['times']} | {r['note']} |" in page, 'count on the page: '+r['letters searched'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        S = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    need({r['address'] for r in Q} <= {r['address'] for r in S}, 'addresses')
    for r in S:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {r['file']: clean(args.papers/r['file']) for r in S if not r['address'].startswith('tables/')}
        pages = printed_pages(args.papers/'anthropicpbc-424b4.htm')
        for r in Q:
            need(r['exact words'] in T[r['saved file']], 'not in its document: '+r['key'])
            if r['place'].startswith('page '):
                need(r['exact words'] in pages[int(r['place'][5:])], 'not on its page: '+r['key'])
        for r in C:
            need(T[r['saved file']].lower().count(r['letters searched'].lower()) == int(r['times']), 'counted again: '+r['letters searched'])
        need(sorted(n for n, s in pages.items() if 'top-of-funnel' in s) == [144, 210, 215], 'the pages of the funnel')
        print(len(Q), 'quotations found, each on its page,', len(C), 'words counted again.')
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
