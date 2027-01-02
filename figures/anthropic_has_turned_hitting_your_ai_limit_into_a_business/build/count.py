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
TITLE = 'Anthropic has turned hitting your AI limit into a business'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^\w$%]', '', t.replace('_', '').lower())


def check(args):
    Q, T, V = [draw_card.table(n) for n in ('the_passages', 'times_pro', 'revenue')]
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    q = {r['key']: r for r in Q}
    need((len(Q), len(q), len(T), len(V)) == (52, 52, 4, 5), 'a row is missing')
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE+'.') and len(alt) < 1000, 'headline or ALT')
    need(' '.join(draw_card.TITLE) == TITLE, 'the title of the card')
    times = {r['key']: int(r['times the Pro plan']) for r in T}
    need(times == {'pro': 1, 'five_hours': 20, 'week_anthropic': 10, 'week_customers': 6}, 'the four bars')
    need(f"includes {times['week_anthropic']} times the Pro plan" in q['ten']['the words'] and f"set them to {times['week_anthropic']}x" in q['set_to_10']['the words'], 'the 10')
    need(f"Max 20x users get {times['week_customers']}x more" in q['count_6']['the words'] and f"or {times['five_hours']}x more usage per five-hour session" in q['session']['the words'], 'the 6 or the 20')
    need(all(f"{n}x" in alt for n in times.values()), 'a bar in the description')
    for r in V:
        s, c, a = [int(r[k]) for k in ('subscriptions, million dollars', 'pay by use, million dollars', 'all revenue, million dollars')]
        need(s+c == a and f'{100*s/a:.1f}%' == r['share of subscriptions'], 'the sum of '+r['period'])
        need('| '+' | '.join([r['period'], f'{s:,}', f'{c:,}', f'{a:,}', r['share of subscriptions']])+' |' in page, 'revenue on the page: '+r['period'])
    said = [flat(r['the words']) for r in Q]
    for name, words in (('the page', page), ('the limits', limits), ('the description', alt)):
        for quoted in re.findall(r'"([^"]+)"', words):
            parts = [flat(quoted)] if flat(quoted) not in flat(q['balance']['the words']+q['no_bait']['the words']) else []
            need(all(any(p in w for w in said) for p in parts), name+' quotes what is in no table: '+quoted[:60])
    for words, where in (('Nothing is decided', page), ('per session', page), ('per 5-hour session', page), ('per 5-hour session', alt), ('per 5-hour session', limits), ('Part of the suit was thrown out', page), ('bait-and-switch', limits), ('all subscriptions', limits),
                         ('for one version of Claude', limits), ('for one version of Claude', page), ('for all versions together', limits), ('for all versions together', page), (q['all_models']['the words'], page), ('no separate figure', limits), ('no separate figure', page), (q['price_max']['the words'], page), (re.search(r'Max 5x users get ([\d.]+)x', q['count_6']['the words'])[1]+' times', page), ('nothing is decided', alt), ('disputes the suits', alt), ('names no plan', limits)):
        need(words in where, 'missing: '+words)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        def text(n):
            t = (args.papers/n).read_text(encoding='utf-8')
            if n.startswith('kahn'):      # the order as text: headers and page numbers stand between its lines
                t = '\n'.join(s for s in t.replace('\f', '\n').split('\n') if not re.search(r'Case 3:26-cv-05763-AGT|<pageID>', s) and not re.fullmatch(r'\s*\d{1,2}\s*', s))
            return t
        for r in Q:
            need(flat(r['the words']) in flat(text(r['saved file'])), r['saved file']+': '+r['the words'][:60])
        need(flat('a seamless bridge to higher profits') not in flat(text(q['bridge']['saved file'])), 'the control')
        last = V[-1]
        pro = text('prospectus_printed_pages.txt')
        need(re.search(r'Consumption-based[ $0-9,]*'+f"{int(last['pay by use, million dollars']):,}"+r' Subscription-based[ $0-9,]*'+f"{int(last['subscriptions, million dollars']):,}"+r' Total[ $0-9,]*'+f"{int(last['all revenue, million dollars']):,}", pro), 'page F-26')
        print(len(Q), 'passages found in their papers, the control is not, page F-26 read again.')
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
