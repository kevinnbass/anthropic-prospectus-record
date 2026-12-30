"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and searches the five findings again."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = 'Claude flattered women three times as often as men'
WORDS = r'\b(wom[ae]n\w*|m[ae]n|gender\w*|sycophan\w*)\b'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()


def untag(s):
    s = re.sub(r'<(script|style)\b.*?</\1>', ' ', s, flags=re.S)
    return plain(html.unescape(re.sub('<[^>]+>', '', s)))


def check(args):
    S, Q, F, C = [draw_card.table(n) for n in ('shares', 'quotations', 'findings_at_the_top', 'counted')]
    v = {(r['when'], r['who']): r['percent of conversations with clearly sycophantic replies'] for r in S}
    said = ' '.join(r['exact words'] for r in Q)
    sp, se = (v['spring 2026', 'women'], v['spring 2026', 'men']), (v['September 2026', 'women'], v['September 2026', 'men'])
    need(f'({sp[0]}% vs. {sp[1]}% clearly sycophantic' in said, 'the numbers of spring, page 42')
    need(f"{sp[0]}% of women's conversations got clearly sycophantic replies, compared with {sp[1]}% of men's" in said, 'the numbers of spring, section 4')
    need(f"to {se[0]}% of women's conversations and {se[1]}% of men's" in said, 'the numbers of September')
    n = {r['what']: r['number'] for r in C}
    need(n['spring, women against men'] == f'{float(sp[0])/float(sp[1]):.2f} times', 'three times')
    need(n['September, women against men'] == f'{float(se[0])/float(se[1]):.0f} times', 'twice')
    need(n['findings under "We found:"'] == str(len(F)) == '5', 'five findings')
    gap = [n[k].split()[0] for k in n if k.startswith('gap in spring')]
    need(f'from {gap[0]} to {gap[1]} percentage points' in said, 'the gap')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and TITLE in alt and len(alt) < 1000, 'headline or ALT')
    need(all(f"| {r['when']} | {r['who']} | {v[r['when'], r['who']]}% |" in page for r in S), 'the table on the page')
    need(all(r['first sentence, word for word'] in page for r in F), 'the five findings on the page')
    need(not any(re.search(WORDS, r['first sentence, word for word'], re.I) for r in F), 'a finding speaks of women')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        text = {}
        for r in Q:
            k = (r['saved file'], r['place'] if r['saved file'].endswith('.pdf') else '')
            if k not in text:
                p = args.papers/k[0]
                text[k] = plain(subprocess.run(['pdftotext', '-f', k[1], '-l', k[1], str(p), '-'], check=True, capture_output=True, text=True).stdout) if k[1] else untag(p.read_text(encoding='utf-8'))
            need(r['exact words'] in text[k] and r['exact words']+'zz' not in text[k], 'quotation: '+r['exact words'][:60])
        s = (args.papers/'anth_r_wellbeing-ai-use.html').read_text(encoding='utf-8')
        i = s.index('We found:')
        items = [untag(x) for x in re.findall(r'<li\b.*?</li>', s[i:s.index('</ul>', i)], re.S)]
        need(len(items) == 5 and all(x.startswith(r['first sentence, word for word']) for x, r in zip(items, F)), 'the five findings, counted again')
        need(not re.search(WORDS, ' '.join(items), re.I), 'women in the five findings')
        need('capabilities' in ' '.join(items) and re.search(WORDS, untag(s), re.I), 'the control words')
        print(len(Q), 'quotations found, five findings searched again.')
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
        sys.exit('count: FAIL: '+str(exc))
