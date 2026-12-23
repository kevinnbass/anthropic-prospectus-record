"""python3 -IB build/count.py --check   reads the world and the American pay out of data/ again, does every division, and holds README.md, LIMITS.md and the tables against it."""
import csv, json, re
from pathlib import Path
P = Path(__file__).resolve().parents[1]
def rd(n):
    with open(P / n, encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def ok(c, w):
    if not c: raise SystemExit('count: FAIL ' + w)
R, L = ((P / n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md')); A = R + L; js = lambda n: json.loads((P / 'data' / n).read_text(encoding='utf-8'))
ok('PICTURE LINE' not in R and R.splitlines()[2].startswith('![') and R.splitlines()[2].endswith('](CARD.png)'), 'the picture line')
# the world
il = [x for x in js('ilo_labour_share.json') if x['time'] == '2025']; wb = [x for x in js('wb_gdp_world.json')[1] if x['date'] == '2025']; ok(len(il) == len(wb) == 1 and il[0]['ref_area'] == 'X01' and wb[0]['countryiso3code'] == 'WLD', 'one row each for the world in 2025')
s, g = il[0]['obs_value'], wb[0]['value']; w = g * s / 100; sh = 100 * 40e12 / w; W = [r['value'] for r in rd('tables/world.tsv')]
ok(W == [str(g), str(s), str(round(w)), str(round(sh, 1))], 'the table of the world')
for t in ('a world GDP of ${:.1f} trillion'.format(g / 1e12), 'puts the share of labor at {} percent. That is ${:.1f} trillion for all the work on earth.'.format(s, w / 1e12), '**$40 trillion is {:.0f} percent of it, almost two of every three dollars.**'.format(sh), '{:.0f} percent of all American pay is in the number, too.'.format(sh)): ok(t in R, t)
ok('more than $118 trillion, and the same share of labor it would be {:.1f} percent'.format(100 * 40 / (118 * s / 100)) in L and '**The {:.0f} percent are ours.**'.format(sh) in L and sh < 200 / 3 and sh > 60, 'the other reading in LIMITS')
# pay in the United States, out of the answers of the open data service
D = {}
for n in ('bls_api_1.json', 'bls_api_2.json'):
    for x in js(n)['Results']['series']: D[x['seriesID']] = [y for y in x['data'] if y['year'] == '2025'][0]['value']
U = rd('tables/us_pay.tsv'); num = lambda c, k: int(D['OEUN0000000000000' + c[:2] + '0000' + k]); allpay = num('00', '01') * num('00', '04'); run = 0; PROF = '11 13 15 17 19 21 23 25 27 29'.split()
ok(len(U) == 23 and len({u['code'] for u in U}) == 23, 'all groups')
for u in U:
    c = u['code']; k = 'all' if c[:2] == '00' else 'professional' if c[:2] in PROF else 'office' if c[:2] == '43' else 'other'; p = num(c, '01') * num(c, '04'); run += 0 if k == 'all' else p
    ok((u['kind'], u['jobs'], u['yearly_mean_pay'], u['all_pay'], u['percent'], u['running_percent']) == (k, str(num(c, '01')), str(num(c, '04')), str(p), '%.2f' % (100 * p / allpay), '%.2f' % (100 * (allpay if k == 'all' else run) / allpay)), 'the row of ' + u['group'])
    if k in ('professional', 'office'): ok('| {} | {:,} | {:.1f}% | {:.1f}% |'.format(u['group'], int(u['jobs']), float(u['percent']), float(u['running_percent'])) in R, 'the line of ' + u['group'])
ok(abs(run / allpay - 1) < 0.001, 'the groups together are all pay'); T = lambda *k: 100 * sum(int(u['all_pay']) for u in U if u['kind'] in k) / allpay; J = sum(int(u['jobs']) for u in U if u['kind'] in ('professional', 'office'))
sec = R[R.index('## The same share'):R.index('## What was told')]; ok(len(re.findall(r'(?m)^\| [A-Z].*%', sec)) == 11, 'eleven lines')
ok('All ten professional groups together have {:.0f} percent of the pay. With every job in an office or in administration it is {:.1f} percent, {:.0f} million jobs, and that is still less than {:.0f}.'.format(T('professional'), T('professional', 'office'), J / 1e6, sh) in R and T('professional', 'office') < sh < T('professional', 'office') + T('other'), 'what it takes')
# the versions
V = rd('tables/versions.tsv'); MON = ' Jan. Feb. March April May June July Aug. Sept. Oct. Nov. Dec.'.split(' '); day = lambda d: '{} {}, {}'.format(MON[int(d[5:7])], int(d[8:]), d[:4])
ok([v['filed'] for v in V] == ['2026-06-01', '2026-07-13', '2026-08-10', '2026-09-04', '2026-10-01', '2026-10-09', '2026-10-26', '2026-11-02', '2026-11-10', '2026-11-17', '2026-11-19'], 'the days of the versions')
for v in V: ok('| [{}]({}) | {} | {} | {} |'.format(day(v['filed']), v['address'], v['form'], 'yes' if v['times_40_trillion'] != '0' else 'no', 'yes' if v['wages_paragraph'] != '0' else 'no') in R, 'the line of ' + v['filed'])
ok([v['filed'] for v in V if v['times_40_trillion'] == '0'] == [v['filed'] for v in V if v['wages_paragraph'] == '0'] == ['2026-06-01', '2026-07-13'] and 'The first two drafts have neither. The number and its explanation came in together, with the draft of August 10.' in R, 'when it came in')
# the words
Q = rd('tables/quotations.tsv'); K = {x['id']: x for x in Q}; ok(len(Q) == 13, 'thirteen passages'); rest = re.sub(r'!\[[^\]]*\]', '', A)
for x in sorted(Q, key=lambda x: -len(x['words'])): ok('"' + x['words'] + '"' in A, x['id'] + ' is not on the page'); rest = rest.replace('"' + x['words'] + '"', '')
for t in re.findall(r'"([^"]+)"', rest): ok(t in ('economic value', 'This value') or any(t in x['words'] for x in Q), 'words that the table has not: ' + t[:60])
PG = {'Q01': '8', 'Q02': '193', 'Q03': '127', 'Q04': '127', 'Q05': '127', 'Q06': '73', 'Q11': '8', 'Q12': '8', 'Q13': '193'}
for i, p in PG.items(): ok(re.search(r'page ' + p + r'\b', K[i]['where']), 'the page of ' + i)
for t in ('On page 8 of its [prospectus]', 'A footnote there leads to page 127', '**The prospectus, page 8:**', '"This value" is the $40 trillion of the same sentence, and page 127 says that this is wages. A few paragraphs further down on page 8:', 'the prospectus on page 193:', '**The prospectus, page 73, among the risks:**', 'an essay of January 2026', '**October 26, 2026:** Dario Amodei signs the [Form S-1]', '**It is no secret and no promise to take it.**', 'This division is ours and not in the prospectus.', 'The prospectus does not say which occupations it counted.', 'for May 2025'): ok(t in R, 'the words on the page: ' + t)
for t in ('**Nothing was hidden.**', '**Anthropic does not say that it will take these wages.**', 'Nothing here says that anybody will lose a job.', 'has the income of the self-employed in it', '**Which jobs were counted is not known.**', 'It does not say that nurses or teachers were in it.', 'on pages 57, 58 and 73', 'between 52 and 53 percent', 'leads to page 127'): ok(t in L, 'the words in LIMITS: ' + t)
ok(R.splitlines()[0] == '# Anthropic told its investors that knowledge work is worth more than $40 trillion a year in "economic value". Its prospectus says on page 127 that this is wages', 'the title')
ok(set(re.findall(r'\$([\d.]+) trillion', A)) == {'40', '118', '1.2', '4.3', '{:.1f}'.format(g / 1e12), '{:.1f}'.format(w / 1e12)}, 'a sum in trillions that no table has')
ok(set(re.findall(r'\b[Pp]age (\d+)', A)) == {'8', '127', '73', '193'} and 'For 2025 the [World Bank]' in R and '[Bureau of Labor Statistics, 1](data/bls_api_1.json) and [2](data/bls_api_2.json)' in R and 'addresses and SHA-256.' in R and 'needs Python 3 and' in R and 'python3 -IB' in R, 'the pages and the words around the links')
for z in rd('sources.tsv'): ok('](' + z['address'] + ')' in R, 'the address of ' + z['source_id'])
for x in re.findall(r'\]\((?!http)([^)#]+)\)', A): ok(x == 'CARD.png' or (P / x).exists(), 'link ' + x)
print('world pay ${:.1f} trillion, 40 of it {:.1f} percent; United States: professions {:.1f}, with office {:.1f} percent; {} versions, {} passages'.format(w / 1e12, sh, T('professional'), T('professional', 'office'), len(V), len(Q))); print('count: PASS')
