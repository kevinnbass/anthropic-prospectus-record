"""count.py --check [--papers FOLDER] : counts the 30 subjects again and holds the page, the card and the files against them.
--papers FOLDER also looks up every quotation in your own copies of the sources (file names in sources.tsv), the prospectus's on its page. Last line: count: PASS."""
import csv, hashlib, html, json, re, sys
from collections import Counter
from pathlib import Path
G = Path(__file__).resolve().parent.parent
bad = []
def ok(c, what):
    if not c: bad.append(what); print('WRONG:', what)
def table(p): return list(csv.DictReader(open(G/p, encoding='utf-8', newline=''), delimiter='\t'))
def flat(s): return re.sub(r'\s+', '', html.unescape(s).replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"'))
def plain(s): return flat(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', s)) if '<' in s else s)
R, M, S = table('tables/the_30_subjects.tsv'), {r['what']: r['value'] for r in table('tables/the_money.tsv')}, table('sources.tsv')
page, alt = (G/'README.md').read_text(encoding='utf-8'), (G/'ALT.txt').read_text(encoding='utf-8')
n, h = Counter(r['reading'] for r in R), Counter(r['how_it_is_said'] for r in R)
ok([int(r['number']) for r in R] == list(range(1, 31)), 'the numbers run from 1 to 30')
for k, line in (('really different', 'Investors read something really different'), ('the same, or more for the public', 'Both got the same, or the public got more'), ('unclear', 'Unclear')):
    ok(f'| {line} | {n[k]} |' in page, f'{line}: {n[k]}')
ok(f'# On {n["really different"]} of {len(R)} subjects' in page, 'the first line')
ok(f"{h['said differently']} said differently, {h['said the same']} said the same, {h['in the prospectus only']} in the prospectus only, {h['in the public words only']} in the public words only, {h['contradict']} outright contradictions" in page, 'how it is said')
for r in R:
    for k in ('public_words', 'prospectus_words'): ok(r[k].replace('|', '\\|') in page, f"quotation {r['number']} {k} on the page")
    ok(f'(page {r["prospectus_page"]})' in page, f"page of {r['number']}")
rev = float(M['revenue in the nine months to Sept. 30, 2026'])/1000
for w in ('low', 'high'):
    v = f"{rev*float(M['share from customers who broke the rules, '+w])/100:.2f}"
    ok(v == M['that is, '+w] and v in page, f'the money, {w}: {v}')
row = R[14]; card = json.loads((G/'card.json').read_text(encoding='utf-8')); P = [p['text'].replace('==', '') for p in card['passage']]
ok(flat(row['public_words']) in flat(P[0]) and flat(row['public_words']) in flat(alt), 'the upper passage of the card')
ok(flat(row['prospectus_words']) == flat(P[1]) and flat(P[1]) in flat(alt), 'the lower passage of the card')
for l in (G/'MANIFEST.sha256').read_text().splitlines():
    a, f = l.split('  ', 1); ok(hashlib.sha256((G/f).read_bytes()).hexdigest() == a, 'hash of '+f)
print(len(R), 'subjects:', dict(n), dict(h))
if '--papers' in sys.argv:
    F = Path(sys.argv[sys.argv.index('--papers')+1]); T = {}
    for s in S:
        if s['file']:
            b = (F/s['file']).read_bytes(); ok(hashlib.sha256(b).hexdigest() == s['sha256_of_the_saved_file'], 'your copy differs from ours: '+s['file']); T[s['source_id']] = b.decode('utf-8', 'replace')
    # each printed page of the prospectus is one box; its number is the first block in the box
    PG = []
    for b in re.split(r'(?=<div style="--justify:justify;--position:absolute;background-color:#FFFFFF;border:1px solid)', T['S1'])[1:]:
        m = re.match(r'<div style="[^"]*height:\d+pt[^"]*"><div style="position:absolute;top:\d+pt">(?:<div[^>]*>)*<font[^>]*>(\d{1,3}|[ivx]+|F-\d+)</font>', b)
        PG.append((m[1] if m else '', plain(b[m.end():] if m else b)))
    # the first page of a chapter prints no number: it gets one only if the pages around it leave exactly that one open
    num = lambda q: int(q.replace('F-', '')) if re.fullmatch(r'(F-)?\d+', q) else None
    for i in range(1, len(PG)):
        if not PG[i][0] and num(PG[i-1][0]) is not None:
            j = next((k for k in range(i, len(PG)) if PG[k][0]), None)
            if j and num(PG[j][0]) is not None and PG[i-1][0].startswith('F-') == PG[j][0].startswith('F-') and num(PG[j][0])-num(PG[i-1][0]) == j-i+1:
                PG[i] = (('F-' if PG[j][0].startswith('F-') else '')+str(num(PG[i-1][0])+1), PG[i][1])
    X = {k: plain(v) for k, v in T.items() if k != 'S1'}; found = 0
    for r in R:
        a = flat(r['public_words']) in X.get(r['public_source'], ''); ok(a, f"public words {r['number']} in {r['public_source']}")
        b = any(q == r['prospectus_page'] and flat(r['prospectus_words']) in t for q, t in PG); ok(b, f"prospectus words {r['number']} on page {r['prospectus_page']}"); found += a+b
    ok(any(q == '154' and '33,242' in t for q, t in PG), 'the revenue on page 154')
    ok(any(q == '57' and flat('may be used against us in litigation, regulatory proceedings, or public controversies') in t for q, t in PG), 'the words on page 57')
    ok(not any(flat('a sentence that stands nowhere in this paper') in t for _, t in PG), 'the control')
    law = {s['address']: X.get(s['source_id'], '') for s in S}
    ok(flat('contained an untrue statement of a material fact or omitted to state a material fact required to be stated therein') in law['https://www.law.cornell.edu/uscode/text/15/77k'], '15 U.S.C. 77k')
    ok(flat('the material factors that make an investment in the registrant or offering speculative or risky') in law['https://www.law.cornell.edu/cfr/text/17/229.105'], '17 CFR 229.105')
    print(found, 'of', 2*len(R), 'quotations found')
print('count: '+('FAIL' if bad else 'PASS')); sys.exit(bool(bad))
