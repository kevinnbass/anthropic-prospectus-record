"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up every passage in its paper and reads the numbers again."""
import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = 'Anthropic wrote itself a blank check to call the police on you'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^\w$%]', '', t.replace('_', '').lower())


def check(args):
    Q, C, G = [draw_card.table(n) for n in ('the_passages', 'what_the_page_counts', 'requests_july_to_december_2025')]
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    q = {r['key']: r for r in Q}
    need((len(Q), len(q), len(C), len(G)) == (36, 36, 4, 4), 'a row is missing')
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE+'.') and len(alt) < 1000, 'headline or ALT')
    need([r['number'] for r in C] == ['11.4 million', '15,079', '22', 'No number'], 'the four counts')
    need(all(r['number'].lower() in page.lower() and r['number'].lower() in alt.lower() for r in C), 'a count on the page')
    asked, given = [sum(int(r[k]) for r in G[:2]) for k in ('requests', 'requests where data was provided')]
    need((asked, given) == (22, 9) and 'data was given in 9 of 22 requests' in page and str(asked) == C[2]['number'], 'the requests')
    for r in G:
        need('| '+' | '.join(r.values())+' |' in page, 'a request on the page: '+r['type of request'])
    said = [flat(r['the words']) for r in Q]
    for name, words in (('the page', page), ('the limits', limits), ('the description', alt)):
        for quoted in re.findall(r'"([^"]+)"', words):
            need(quoted.lower() in ('blank check', 'over 200') or any(flat(quoted) in w for w in said), name+' quotes what is in no table: '+quoted[:60])
    need(q['terms']['the words'] in page and q['terms']['the words'] in alt, 'the sentence of the terms')
    for words, where in (('typed a bomb threat', page), ('He was arrested a day later.', page), ('according to the San Francisco Standard', page),
                         ('In some cases', page), ('No source here tells of anybody reported for an opinion', page), ('in some cases', limits), ('San Antonio', alt), ('good-faith belief', alt), ('typed a bomb threat', limits),
                         ('ended the investigation at the scene', limits), ('law enforcement authorities or other relevant authorities', page), ('(0-99 for 2024)', page), ('ended in charges', page), ('Anthropic reportedly sent police', page), ('separate commercial terms', page)):
        need(words in where, 'missing: '+words)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        text = lambda n: (args.papers/n).read_text(encoding='utf-8')
        for r in Q:
            need(flat(r['the words']) in flat(text(r['saved file'])), r['saved file']+': '+r['the words'][:60])
        hub = text('hub_live.txt').split('\n')
        for r in C[:2]:
            i = hub.index(r['its heading there']) if r['number'] == '15,079' else hub.index('11.4 million')+1
            need(hub[i-1] == r['as printed'] and hub[i] == r['its heading there'] and hub[i+1] == 'January - June 2026', 'the transparency page: '+r['what'])
        # no count of reports to police over threats: every line that names police, law enforcement or a referral, read one by one; the child abuse reports are the control
        lines = [l for l in hub if re.search(r'police|law enforcement|referral|referred', l, re.I)]
        need(lines == [next(l for l in hub if l.startswith(q['hub_requests']['the words']))], 'the transparency page has a new line on the police')
        need(any('NCMEC' in l for l in hub), 'the control')
        need('Last updated July 23, 2026' in hub, 'the day of the transparency page')
        gov = text('gov2025h2_live.txt')
        need('July 2025 - December 2025' in gov, 'the period of the requests')
        for r in G:
            n = r['type of request'].replace('Preservation requests', 'Preservation')
            need(re.search(rf'(?m)^ *{n} +{r["requests"]} +{r["accounts"]} +{r["requests where data was provided"]} *$', gov), 'the report: '+n)
        print(len(Q), 'passages found in their papers, the counts and the requests read again.')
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
    except (ValueError, KeyError, StopIteration) as exc:
        sys.exit('count: FAIL: '+str(exc))
