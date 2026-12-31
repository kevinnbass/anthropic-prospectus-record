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
    n = {r['what']: r['number'] for r in rows('tables/the_numbers.tsv')}
    need(round(whole(n['shares issued in October 2026, exact'])/1e6, 1) == float(n['shares issued in October 2026, millions']), 'October')
    both = float(n['shares issued in February 2026, millions'])+float(n['shares issued in October 2026, millions'])
    need(f'{both:.1f}' == '58.6' and '58.6 million' in page, 'both together')
    need(round(whole(n['shares issued in October 2026, exact'])*83/1e9, 1) == 2.3 and '$2.3 billion' in page, 'at the price of the offering')
    need(whole(n['most that can still be added'])*83 == 45935627651 and '$45.9 billion' in page, 'the ceiling')
    need(len(rows('tables/the_versions.tsv')) == 11 and all(r['names_who_received_them'] == 'no' for r in rows('tables/the_versions.tsv')), 'versions')
    print('30.6 + 28.0 = 58.6 million shares.')


def papers(folder):
    by = pages(folder/'prospectus.html')
    plan = plain(' '.join(lines(folder/'plan.html')))
    for r in rows('tables/quotations.tsv'):
        if r['file'] == 'plan.html':
            need(plain(r['words']) in plan, 'not in the plan: '+r['id'])
        else:
            need(any(p == r['page_or_section'] and plain(r['words']) in t for p, t in by), 'not on its page: '+r['id'])
    everything = ' '.join(t for _, t in by)
    need(everything.count('27,991,850') == 5, 'the exact number stands five times')
    print('Every quotation stands in its document.')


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
