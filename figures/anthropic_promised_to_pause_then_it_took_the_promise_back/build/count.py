"""Check the tables, the page, the card and all pixels. --papers FOLDER looks up every quotation in its saved paper and counts the words again."""
import argparse
import collections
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
TOLD, LOG, NOT = 'changed, named by the company', 'changed, named in the change log only', 'changed, not named'
FILES = {'policy before (2.0)': 'safety_policy_2.0.txt', 'policy before (1.0)': 'safety_policy_1.0.txt', 'policy, version 3.0': 'safety_policy_3.0.txt', 'policy today, version 3.4': 'safety_policy_3.4.txt',
         'post of Feb. 24, 2026': 'post_on_policy_3.0.txt', 'page of updates': 'safety_policy_page_of_updates.txt', 'post of Oct. 15, 2024': 'post_on_policy_2.0.txt'}
OFF = 'not on our list: weights deleted'
GONE = '(gone: no such words)'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^a-z0-9]', '', html.unescape(t).lower().replace('\ufb01', 'fi').replace('\ufb02', 'fl'))


def check(args):
    T, C, Q, E, S = [draw_card.table(n) for n in ('the_36_promises', 'the_14_changes', 'the_two_sentences', 'what_else_the_papers_say', 'the_word_search')]
    need([r['number'] for r in T] == [str(i) for i in range(1, 37)] and len({r['promise'] for r in T}) == 36, '36 promises')
    c = collections.Counter(r['group'] for r in T)
    need((c['still stands'], c[TOLD], c[LOG], c[NOT], c['open']) == (17, 7, 1, 6, 5), '17, 7, 1, 6 and 5')
    a = {(r['number'], r['promise'], r['day changed'], r['group'].replace('changed, ', '')) for r in T if r['day changed']}
    need(a == {(r['number'], r['promise'], r['day'], r['how told']) for r in C} and len(C) == 14, 'the 14 changes')
    need(all((r['group'].startswith('changed')) == bool(r['day changed']) and bool(r['why it is open']) == (r['group'] == 'open') for r in T), 'days and reasons')
    need(sum(r['day'] == '2026-02-24' for r in C) == 5 and sum(r['day'] == '2026-02-24' and r['how told'] == 'not named' for r in C) == 4, 'five on one day, four of them not named')
    need(sum(r['day'] == '2024-10-15' and r['how told'] == 'not named' for r in C) == 2, 'two not named on Oct. 15, 2024')
    need(all(3 <= len(r['promise'].split()) <= 6 for r in T), 'short labels')
    names = {r['promise'] for r in T if r['group'] == NOT}
    need({r['promise'] for r in S} == names | {'Pause if safety falls behind', 'control', OFF}, 'the word search')
    for r in S:
        n = {k: int(r[k]) for k in FILES}
        if r['promise'] == 'control':
            need(all(n.values()), 'the control word')
        elif r['promise'] == OFF:
            need(n['policy before (2.0)'] == 1 and sum(n.values()) == 1, 'the deleted weights')
        else:
            need(n['policy before (1.0)']+n['policy before (2.0)'] > 0 and n['post of Feb. 24, 2026'] == 0, 'search '+r['promise'])
            need(r['promise'].startswith('Pause') or n['policy, version 3.0'] == n['policy today, version 3.4'] == 0, 'still in the policy: '+r['promise'])
    page, limits = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md')]
    need(page.startswith('# Anthropic promised to pause. Then it took the promise back.\n') and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    need(all(r['address'] in page and r['promise'] in page for r in T) and all(r['its words'] in page for r in Q), 'a promise is missing on the page')
    alt = (ROOT/'ALT.txt').read_text(encoding='utf-8')
    a = f"{len(T)} promises checked: {c['still stands']} still stand in its papers, {len(C)} changed, {c['open']} are open"
    need(a in alt, 'the sums in ALT')
    need(f"{c['still stands']} still stand in its papers, {len(C)} were changed, {c['open']} can't be settled from outside" in page, 'the sums on the page')
    need(all(x in page for x in (f"named {c[TOLD]} of the {len(C)} changes", f"## {c[NOT]} changes that its posts don't name", f"## {c[TOLD]+c[LOG]} changes that it named", f"## {c['still stands']} still stand", f"## {c['open']} open")), 'a sum on the page')
    need('For most of the '+str(c['still stands']) in limits and f'These are {len(T)} ' in limits, 'a sum in LIMITS')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        seen, n = {}, 0

        def text(name):
            if name not in seen:
                seen[name] = (args.papers/name).read_text(encoding='utf-8', errors='replace')
            return seen[name]
        for r in T:
            for q, f in ((r['its words'], r['saved file']), (r['words today or of the change'], r['saved file today'])):
                if q == GONE:
                    need(flat(r['its words']) not in flat(text(f)), 'not gone: '+r['promise'])
                else:
                    need(flat(q) in flat(text(f)) and flat(q)+'zz' not in flat(text(f)), f+': '+q[:60])
                    n += 1
        for r in Q+E:
            need(flat(r['its words']) in flat(text(r['saved file'])), r['saved file']+': '+r['its words'][:60])
            n += 1
        for r in S:
            for k, f in FILES.items():
                again = len(re.findall(re.escape(r['word searched'].lower()), ' '.join(text(f).replace('\u200b', ' ').lower().split())))
                need(again == int(r[k]), 'word search '+r['promise']+', '+k)
        print(n, 'quotations found in their papers, the words counted again.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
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
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL — '+str(exc))
