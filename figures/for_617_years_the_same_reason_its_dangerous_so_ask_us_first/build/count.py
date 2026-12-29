"""Holds this page against its tables.  python3 -IB build/count.py --check
With copies of the sources in a folder: python3 -IB build/count.py --papers FOLDER  (needs pdftotext)"""
import hashlib, html, json, re, subprocess, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card as card
O = card.O
F = []


def ok(test, what):
    if not test:
        F.append(what)


def norm(t):
    t = t.translate(str.maketrans({'\u2018': "'", '\u2019': "'", '\u201c': '"', '\u201d': '"'}))
    return re.sub(r'\s+', ' ', re.sub(r'- ?\n\s*', '', t)).strip()


G, Q, S = card.table('gates.tsv'), card.table('quotations.tsv'), [dict(zip(('source_id', 'what', 'address', 'file', 'saved', 'sha'), l.split('\t')))
     for l in (O / 'sources.tsv').read_text(encoding='utf-8').rstrip('\n').split('\n')[1:]]
README, LIMITS, ALT = [(O / n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
q, s = {z['id']: z for z in Q}, {z['source_id']: z for z in S}
page = norm(README)

# the count: six gates, in order of time, and the years between the first and the last
years = [int(g['year']) for g in G]
span = years[-1] - years[0]
ok(len(G) == 6 and years == sorted(years), 'six gates in order')
for name, text in (('README', README), ('ALT', ALT)):
    ok(f'{span} years' in text, f'{name}: {span} years')
T = card.words()
n = sum(len(x.split()) for x in T)
ok(n <= 95, f'{n} words on the card')
for x in T:
    ok(norm(x) in norm(ALT), 'not in ALT.txt: ' + x)
ok(norm(README).startswith('# ' + norm(' '.join(T[:2]))), 'the title')

# every gate has a reason and a gate, both quoted, and the words on the card stand in the quoted reason
for g in G:
    ok(g['reason_on_the_card'] in q[g['reason_quotation']]['words'], g['year'] + ': the words on the card')
    ok(g['gate_quotation'] in q, g['year'] + ': the gate')
    ok(g['source_id'] == q[g['reason_quotation']]['source_id'] and g['address'] == s[g['source_id']]['address'], g['year'] + ': the source')
    ok(any(l.startswith('| ' + g['year'] + ' |') and g['reason_on_the_card'] in l for l in README.split('\n')), g['year'] + ': its line on the page')
for z in Q:
    ok(norm(z['words']) in page, z['id'] + ' does not stand on the page')
    ok(z['source_id'] in s, z['id'] + ': no source')
for z in S:
    ok('(' + z['address'] + ')' in README, 'source without a link: ' + z['source_id'])
    ok(re.fullmatch('[0-9a-f]{64}', z['sha']), 'hash of ' + z['source_id'])
for a in re.findall(r'\]\(([^)\s]+)\)', README + LIMITS):
    ok(a.startswith('https://') or (O / a).exists(), 'no file ' + a)
for p in O.rglob('*'):
    if p.suffix in ('.md', '.txt', '.tsv', '.py'):
        ok(not re.search('/' + r'(?:home|mnt|tmp|vault|staging)/', p.read_text(encoding='utf-8')), 'a path of a computer in ' + p.name)

d = card.difference(card.draw())
ok(d == 0, f'the card: {d} pixels differ')

if '--papers' in sys.argv:
    have = {hashlib.sha256(p.read_bytes()).hexdigest(): p for p in Path(sys.argv[sys.argv.index('--papers') + 1]).iterdir() if p.is_file()}
    pages = {}
    for z in S:
        p = have.get(z['sha'])
        ok(p, 'no copy of ' + z['source_id'])
        if not p:
            continue
        b = p.read_bytes()
        if b[:4] == b'%PDF':
            t = subprocess.run(['pdftotext', '-raw', str(p), '-'], capture_output=True, check=True).stdout.decode('utf-8', 'replace')
        elif z['file'].endswith('.json'):
            j = json.loads(b)
            t = j['tweet']['text'] if 'tweet' in j else ' '.join(b_['text'] for c in j['transcript']['sections'] for u in c['turns'] for b_ in u['text_blocks'])
        elif z['file'].endswith('.txt'):
            t = b.decode('utf-8', 'replace')
        else:
            t = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ', b.decode('utf-8', 'replace'))))
        pages[z['source_id']] = re.sub(r'\s+([.,;])', r'\1', norm(t)), re.sub(r'\s+([.,;])', r'\1', re.sub(r'\s+', ' ', t))
    found = 0
    for z in Q:
        w = norm(z['words'] if z['as_the_scan_reads'] == '-' else z['as_the_scan_reads'])
        hit = any(w in t for t in pages.get(z['source_id'], ()))
        ok(hit, z['id'] + ' is not in the copy of ' + z['source_id'])
        found += hit
    print(found, 'of', len(Q), 'quotations found in', len(pages), 'papers')

print(len(G), 'gates,', span, 'years,', n, 'words on the card,', len(Q), 'quotations,', len(S), 'sources')
for x in F:
    print('FAULT', x)
print('count: FAIL' if F else 'count: PASS')
sys.exit(1 if F else 0)
