"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up every quotation and count in its saved document."""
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
TITLE = "Anthropic: experts are in effect asked to build what could replace them"
WORDS = {'less': 'two-thirds', 'more': '10 companies', 'contractors': 'nine companies', 'refusers': 'five companies', 'position': 'only two'}
COUNTS = [('less', 'two-thirds', ''), ('more', '10', '10'), ('contractors', '9', '9'), ('refusers', '5', '5'), ('position', '2', '2')]


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^a-z0-9$%]', '', html.unescape(t).lower())


def check(args):
    S, C = draw_card.table('the_sentences'), draw_card.table('the_58_companies')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need((len(S), len(C)) == (38, 5), 'a row is missing')
    need([(r['key'], r['companies of 58'], r['number']) for r in C] == COUNTS, 'the counts of the companies')
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE+'.') and len(alt) <= 1000, 'headline or ALT')
    for r in C:
        need(f"| {r['companies of 58']} | {r['what people there said']} | {r['page']} |" in page, 'a count on the page: '+r['key'])
        need(WORDS[r['key']] in r['the words of the report'], 'a count and its words: '+r['key'])
        need(r['companies of 58'] in alt.lower(), 'a count in the description: '+r['key'])
    need(all(r['the words'] in page for r in S), 'a passage is wrong on the page')
    said = [flat(r['the words']) for r in S]+[flat(r['the words of the report']) for r in C]
    for name, words in (('the page', page), ('the limits', limits), ('the description', alt)):
        for quoted in re.findall(r'"([^"]+)"', words):
            need(any(flat(quoted) in w for w in said), name+' quotes what is in no table: '+quoted[:60])
        for bad in ('38 of', '39 of', 'he was fired', 'Mark uses Claude'):
            need(bad not in words, name+' says: '+bad)
        need('study' not in re.sub(r'"[^"]+"', '', words), name+' calls the report a study')
    for words in ('He was not fired', 'not his real name', "doesn't say which AI", 'as the better way', 'in the US'):
        need(words in limits, 'missing in the limits: '+words)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        text = {n: flat((args.papers/n).read_text(encoding='utf-8-sig', errors='replace')) for n in {r['saved file'] for r in S+C}}
        for r in S:
            need(flat(r['the words']) in text[r['saved file']], r['saved file']+': '+r['the words'][:60])
        for r in C:
            need(flat(r['the words of the report']) in text[r['saved file']], 'the count '+r['key'])
        need(flat('people at all of the companies we spoke to') not in text['working_with_ai.txt'], 'control')
        print(len(S+C), 'quotations and counts found in their documents.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for n, im in draw_card.pictures():
        with Image.open(ROOT/n) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+n)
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
