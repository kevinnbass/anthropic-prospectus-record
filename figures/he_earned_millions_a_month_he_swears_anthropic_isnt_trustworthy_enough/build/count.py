"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up every passage on its page of the saved paper."""
import argparse
import csv
import hashlib
import html
import re
import sys
from datetime import date
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = "He earned millions a month. He swears Anthropic isn't trustworthy enough."


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^a-z0-9$]', '', html.unescape(t).replace('\ufb01', 'fi').lower())


def pages(p):
    t = p.read_text(encoding='utf-8', errors='replace')
    if p.suffix == '.html':
        return [re.sub(r'<[^>]+>', ' ', re.sub(r'(?s)<(script|style).*?</\1>', ' ', t))]
    return [re.sub(r'\n\s*\d+\s*$', '', x.rstrip()) for x in t.split('\f')]


def check(args):
    R, V, Y = [draw_card.table(n) for n in ('sharma_passages', 'the_rule_before_and_after', 'the_days')]
    K = {r['key']: r for r in R}
    need(len(K) == len(R) == 26 and len(V) == 2 and len(Y) == 6, 'number of rows')
    M = 'Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.'.split()
    for y in Y:
        a = [int(x) for x in y['day'].split('-')]
        need(y['day in words'] == (f'{M[a[1]-1]} {a[2]}, {a[0]}' if len(a) == 3 else f'{M[a[1]-1]} {a[0]}'), 'day in words: '+y['day'])
    need([y['day'] for y in Y] == sorted(y['day'] for y in Y), 'order of the days')
    need((date.fromisoformat(Y[1]['day'])-date.fromisoformat(Y[0]['day'])).days == 8, 'eight days')
    need('most insider risk' in V[0]['the whole sentence'] and 'basic insider risk' in V[1]['the whole sentence'] and V[1]['in force from'] == Y[0]['day in words'], 'the two rules')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and len(alt) < 1000, 'headline or ALT')
    need(all(r['the passage'] in page for r in R if r['key'] not in ('team', 'notice', 'commend')), 'passages on the page')
    strips = [r['key'] for r in R if r['on the card'] == 'a strip']
    need(sorted(strips) == ['adults', 'emojis', 'millions', 'silence', 'vibes', 'war'] and all((ROOT/'build/crops'/(k+'.png')).is_file() for k in strips), 'the six strips')
    need(all(v['the whole sentence'] in page and v['address'] in page for v in V), 'rules on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        listed = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    for r in listed:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        S, seen, n = 'sworn_statement.txt', {}, 0
        look = [(S, r['page of the PDF'], r['the passage'], r['key']) for r in R]
        look += [(f'safety_policy_{v["version"]}.txt', v['page of the PDF'], v['the whole sentence'], 'rule '+v['version']) for v in V]
        look += [(f'safety_policy_{v["version"]}.txt', '1', 'Effective '+v['in force from'], 'day of '+v['version']) for v in V]
        look += [('safety_policy_2.2.txt', '13', 'who has persistent access or can request time-limited access to systems that process model weights', 'sophisticated'),
                 ('safety_policy_2.2.txt', '23', 'the relatively small number of employees who might be capable of model theft does not significantly affect the risk level', 'the reason'),
                 ('safety_policy_2.2.txt', '23', re.search(r'> (The model capabilities.*)', page)[1], 'the whole reason'),
                 ('launch_notice.html', '1', re.search(r'"(To be clear.*?)"', page)[1], 'not yet determined'), ('launch_notice.html', '1', 'precautionary and provisional action', 'provisional'),
                 ('reuters.html', '1', re.search(r'"(broadly disputed.*?)"', page)[1], 'what Anthropic disputes'), ('reuters.html', '1', 'In a statement, Anthropic disputed employees’ assertions about rushed model development and security lapses', 'the statement'),
                 ('reuters.html', '1', 'independently verify the accuracy', 'not verified'), ('ppcland.html', '1', 'No hearing date has been published, and no defendant has filed a response', 'no hearing'),
                 (S, '13', 'without reasons and accountability', 'without reasons'), (S, '11', 'it is an open question whether they', 'open question'), ('cbs.html', '1', 'was brought by the AGs of Kentucky, New Hampshire, New Mexico and Rhode Island against Anthropic', 'four states'),
                 ('policy_updates.html', '1', K['minor']['the passage'], 'minor revision'), ('launch_notice.html', '1', 'Published May 22, 2025', 'day of the launch'),
                 ('launch_notice.html', '1', 'sophisticated insider risk are out of the scope of the ASL-3 Standard', 'footnote 6'),
                 (S, '18', 'my last day was February 9, 2026', 'last day'), (S, '21', 'Executed on November 12, 2026', 'sworn'), (S, '15', 'Filed 12/16/26', 'filed'),
                 (S, '17', 'internal memo that I shared around October 2025', 'memo'), (S, '14', 'It is my understanding and belief that Dario also stated on an internal Slack', 'belief'),
                 (S, '21', 'it could threaten all life on earth', 'all life'), (S, '21', 'I declare under penalty of perjury', 'perjury'), (S, '16', 'though I am not certain', 'not certain'),
                 ('reuters.html', '1', 'But we disagree with the claims in this lawsuit', 'the answer'), ('sharma_own_page.html', '1', 'Why I Believe Anthropic Is Not Trustworthy', 'own headline'),
                 ('officechai.html', '1', 'His 24-page declaration', 'the pronoun'), ('ppcland.html', '1', 'he writes', 'the pronoun, second paper')]
        for f, where, words, key in look:
            if f not in seen:
                seen[f] = [flat(x) for x in pages(args.papers/f)]
            if '-' in where:   # the passage runs over a page break: page number and court line between the two pages are taken out
                a, b = [pages(args.papers/f)[int(x)-1] for x in where.split('-')]
                text = flat(a+' '+re.sub(r'(?s)^\s*Case 1:26-cv-00944.*?#:\s*\d+', '', b))
            else:
                text = seen[f][int(where)-1]
            need(flat(words) in text and flat(words)+'zz' not in text, f+': '+key)
            n += 1
        notice = seen['launch_notice.html'][0]
        need('minorrevision' not in notice and 'version22' not in notice and 'rsp22' not in notice and 'amend' not in notice, 'the notice doesn’t tell of the change')
        need(all(seen[S][i-1].count(flat('April 1, 1900')) == 0 for i in range(1, 24)), 'control')
        print(n, 'passages found on their pages.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        if not link.startswith('../'):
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
    except (ValueError, KeyError, IndexError) as exc:
        sys.exit('count: FAIL: '+str(exc))
