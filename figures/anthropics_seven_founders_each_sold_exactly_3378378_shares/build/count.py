"""Checks the tables, the page, the pictures and the list of files. With --papers FOLDER every quotation is looked up in its paper."""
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
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def whole(s):
    return int(s.replace(',', ''))


def plain(s):
    s = s.replace('’', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', ' ', s).strip()


def lines(p):
    """the saved filing as lines of text"""
    h = p.read_text(encoding='utf-8', errors='replace')
    h = re.sub(r'(?is)<(script|style|ix:header).*?</\1>', ' ', h)
    h = re.sub(r'(?i)</(p|div|tr|td|th|li|h\d)>|<br[^>]*>', '\n', h)
    return html.unescape(re.sub(r'<[^>]+>', '', h)).replace('\xa0', ' ').split('\n')


def pages(p):
    """the prospectus by its printed pages; in the saved file the number of a page stands in front of its text, as its own table of contents shows"""
    all_, buf, cur = [], [], 'cover'
    text = [x.strip() for x in lines(p) if x.strip()]
    for j, s in enumerate(text):
        if re.fullmatch(r'F-\d{1,3}|\d{1,3}', s) and 'Table of Contents' in text[j+1:j+3]:
            all_.append((cur, plain(' '.join(buf))))
            buf, cur = [], s
        else:
            buf.append(s)
    return all_+[(cur, plain(' '.join(buf)))]


def numbers(page):
    seven = rows('tables/the_seven.tsv')
    s = {r['what']: r['number'] for r in rows('tables/the_sum.tsv')}
    sold = [whole(r['sold']) for r in seven]
    need(len(seven) == 7 and set(sold) == {3378378}, 'seven equal numbers')
    need(sum(sold) == whole(s['shares sold by the selling stockholders']), 'the seven are not all sellers')
    for r in seven:
        need(whole(r['before'])-whole(r['sold']) == whole(r['after']), 'before and after: '+r['founder'])
        need(round(100*whole(r['sold'])/whole(r['before']), 1) == 1.4, 'the share sold: '+r['founder'])
        need('| '+' | '.join((r['founder'], r['before'], '**'+r['sold']+'**', r['after']))+' |' in page, 'row on the page: '+r['founder'])
    money = float(s['proceeds per share, before expenses'][1:])*sum(sold)
    need(abs(money-whole(s['proceeds to the selling stockholders, before expenses'][1:])) < 1, 'the money')
    need(all(r['sold'] == 'none' for r in rows('tables/the_others_in_the_table.tsv')), 'the others')
    print('7 x 3,378,378 = 23,648,646, all shares that stockholders sold in the offering.')


def papers(folder):
    by = pages(folder/'prospectus.html')
    for r in rows('tables/quotations.tsv'):
        need(any(p == r['page'] and plain(r['words']) in t for p, t in by), 'not on its page: '+r['id'])
    table = next(t for p, t in by if p == '298')
    for r in rows('tables/the_seven.tsv'):
        i = table.index(r['founder'], table.index('Name of Beneficial Owner'))
        got = re.findall(r'\d{1,3}(?:,\d{3}){2}', table[i:i+240])[:3]
        need(got == [r['before'], r['sold'], r['after']], 'row of the filing: '+r['founder']+str(got))
    need(table.count('3,378,378') == 8, 'the number stands seven times and once more in a sum under Dario Amodei')
    for r in rows('tables/the_sum.tsv'):
        need(r['number'].lstrip('$') in by[0][1], 'cover: '+r['what'])
    print('Every number and quotation stands on its page of the prospectus.')


def check(args):
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(len(alt) < 1000 and alt.strip().replace('\n', ' ') in page, 'the words for the card')
    numbers(page)
    for r in rows('tables/quotations.tsv'):
        need(plain(r['words']) in plain(page.replace('> ', '')), 'not on the page: '+r['id'])
    for link in re.findall(r'\]\((?!https:)([^)#]+)\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    if args.papers:
        for r in rows('sources.tsv'):
            need(digest(args.papers/r['file']) == r['sha256'], 'another copy of '+r['file'])
        papers(args.papers)
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'picture differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, 'changed file: '+n)
    print('Card, previews and list of files match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL, '+str(exc))
