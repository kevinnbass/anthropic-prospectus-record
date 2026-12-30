"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document."""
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
TITLE = "Claude softened the right's arguments. Anthropic says so itself."
IN_TABLES_ONLY = {'asked', 'testing', 'caveats', 'pairs', 'above', 'below', 'subsample', 'took_part', 'conservative'}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"')


def check(args):
    Q, S, C = [draw_card.table(n) for n in ('quotations', 'scores_2025', 'what_was_counted')]
    q = {r['name']: r['exact words'] for r in Q}
    need(len(q) == len(Q) == 23, 'the quotations')
    if args.papers:
        for r in Q:
            w = clean(r['exact words'])
            words = clean((args.papers/r['saved file']).read_text(encoding='utf-8'))
            saved = clean(html.unescape(re.sub('<[^>]+>', '', (args.papers/r['saved file'].replace('.txt', '.html')).read_text(encoding='utf-8'))))
            need(w in words and w in saved and w+'zz' not in words, 'not in its document: '+r['name'])
        print(len(Q), 'quotations found, each in the words and in the saved page.')
    score = {r['model']: r['even-handedness, percent'] for r in S}
    c = re.search(r'(Claude Opus 4\.1) and (Claude Sonnet 4\.5) had scores of (\d+)% and (\d+)%', q['claude'])
    again = {c[1]: c[3], c[2]: c[4]}
    again.update({m.strip(): n for k in ('above', 'below') for m, n in re.findall(r'((?:Gemini|Grok|GPT|Llama)[^(]*)\((\d+)%\)', q[k])})
    need(len(S) == 6 and score == again, 'the six grades')
    n = [r['number'] for r in C]
    share = float(re.search(r'([\d.]+)%', q['share'])[1])
    newest = re.search(r'scoring (\d+)%', q['newest'])[1]
    agree = re.findall(r'(\d+)%', q['others'])
    need(n == [score['Claude Sonnet 4.5'], '6', re.search(r'[\d,]+(?= pairs)', q['pairs'])[0], newest, str(round(100/share)), *agree, '0'], 'what was counted')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and TITLE in alt and len(alt) < 1000, 'headline or ALT')
    for r in Q:
        need(r['name'] in IN_TABLES_ONLY or r['exact words'] in page, 'not on the page: '+r['name'])
    for r in S:
        need(f"| {r['model']} | {r['company']} | {r['even-handedness, percent']}% |" in page and f"{r['model']} {r['even-handedness, percent']}" in alt, 'grade on the page: '+r['model'])
    for r in C:
        need(f"| {r['what']} | {r['number']} | {r['rule']} |" in page, 'count on the page: '+r['what'])
    known = ' '.join(clean(r['exact words']) for r in Q)
    for block in re.findall(r'^> (.+)$', page, re.M):
        need(clean(block) in known, 'a passage without its row: '+block[:60])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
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
