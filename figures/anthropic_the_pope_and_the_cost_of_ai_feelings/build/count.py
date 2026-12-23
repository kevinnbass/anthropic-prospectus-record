"""Holds every line of this page against its tables.  python3 -IB build/count.py --check   (--web also asks the pages)"""
import datetime,html,re,sys,urllib.request
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text().rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(n+': a line with too few or too many cells'); return []
    return [dict(zip(L[0],r)) for r in L[1:]]
D=rows('tables/the_days.tsv'); V=rows('tables/versions.tsv'); Q=rows('tables/quotations.tsv'); S=rows('sources.tsv')
RAW=(O/'README.md').read_text(); PIC='\n'.join(re.findall(r'^!\[.*$',RAW,re.M)); R=re.sub(r'^!\[.*$','',RAW,flags=re.M); X=(O/'LIMITS.md').read_text(); A=R+X
def need(w,t=R,n=1):
    if t.count(w)!=n: bad(f'{t.count(w)} times and not {n}: {w[:90]}')
q={x['id']:x['words'] for x in Q}; ad={s['source_id']:s['address'] for s in S}
if [d['day'] for d in D]!=['2026-03-31','2026-04','2026-05-15','2026-05-25','2026-06-01','2026-11-19'] or [d['source_id'] for d in D]!=['S13','S7','S3','S4','S2','S1']: bad('the days')
else:
    if (datetime.date.fromisoformat(D[4]['day'])-datetime.date.fromisoformat(D[3]['day'])).days!=7: bad('not seven days')
for a,b in (('March 31, 2026','A priest in Silicon Valley tells the Observer'),('April 2026','A dinner in San Francisco.'),('May 15, 2026','The pope signs the letter'),('May 25, 2026','Olah speaks at the presentation'),('June 1, 2026',"The first draft of Anthropic's paper"),('November 19, 2026','The prospectus is filed')): need(f'| {a} | {b}')
i=[R.find('| '+a+' |') for a in ('March 31, 2026','April 2026','May 15, 2026','May 25, 2026','June 1, 2026','November 19, 2026')]
if i!=sorted(i): bad('the order of the days')
if [v['filed'] for v in V]!=['2026-06-01','2026-07-13','2026-08-10','2026-09-04','2026-10-01','2026-10-09','2026-10-26','2026-11-02','2026-11-10','2026-11-17','2026-11-19'] or any((v['warns_of_the_debate'],v['warns_of_its_own_approach'],v['times_vatican'])!=('yes','yes','0') for v in V): bad('the versions')
if V and (V[0]['address'],V[-1]['address'],V[0]['sha256_of_the_saved_copy'],V[-1]['sha256_of_the_saved_copy'])!=(ad.get('S2'),ad.get('S1'),S[1]['sha256_of_the_saved_file'],S[0]['sha256_of_the_saved_file']): bad('first and last version are not S2 and S1')
if [s['source_id'] for s in S]!=[f'S{i}' for i in range(1,18)] or [x['id'] for x in Q]!=[f'Q{i}' for i in range(1,29)]: bad('ids of the sources or passages')
for s in S:
    if '('+s['address']+')' not in A: bad('source without a link: '+s['source_id'])
    if not re.fullmatch('[0-9a-f]{64}',s['sha256_of_the_saved_file']): bad('hash of '+s['source_id'])
if [x['source_id'] for x in Q]!='S3 S3 S3 S3 S3 S4 S5 S7 S7 S7 S7 S7 S7 S1 S1 S1 S2 S8 S8 S8 S9 S10 S11 S12 S13 S13 S14 S15'.split(): bad('a passage with another source')
if [x['place'] for x in Q][:7]!=['number 99']*2+['number 107']*3+['page 2']*2 or [x['place'] for x in Q][13:16]!=['page 75','page 75','page 36']: bad('the place of a passage')
for k,w in q.items(): need('"'+w,A)
B=A
for w in sorted(q.values(),key=lambda w:-len(w)): B=B.replace(w,'@')
B=re.sub(r'"@[.]?"','',B)
OK=('develop, train, deploy, or modify our models','frontier AI','frontier intelligence')
if OK[0] not in q.get('Q14',''): bad('the words of the filing')
for x in re.findall(r'"([^"\n]*)"',B):
    if x not in OK: bad('a passage that is in no table: '+x[:80])
for w in ("# Anthropic's co-founder took the question of conscious AI to the pope's advisers. Seven days after the speech at the Vatican, Anthropic's first draft",'could raise its costs\n','Pope Leo XIV wrote in May 2026 that AI does not feel joy or pain.','The New York Times reports that Olah and his team lobbied',' On June 1, 2026 Anthropic sent the American stock market regulator the first draft','and so does the final prospectus, on page 75.','number 99, in [the Vatican\'s PDF](','on pages 18 and 19: "','Number 107 is about the people who build and control AI, and names no company','page 2 of the Vatican\'s PDF','in a reprint of The Philadelphia Inquirer','The institute that McGuire helped to found works with','writes about the time before Claude\'s constitution of January 2026: "Then, Chris Olah','And it quotes the priest: "They basically','also has it that Anthropic "reached out','The Vatican then invited the company to speak','It first asked Dario Amodei, says the New York Times','in the version of December 21, 2026: "','On December 21, 2026 the company [wrote about the new version]','The next lines say that Olah wanted to support the event','Rabbi Mois Navon, an Orthodox scholar from Israel','), page 75: "','Page 36 has the word welfare','That is seven days after the presentation.','all eleven versions, and the paragraph is in each of them.','The Vatican is in none of them.','retired in January 2026','on October 26, 2026','We found no story that puts the warning next to','were read by Claude, an AI model made by Anthropic.','[number 99 of the letter](https://www.vatican.va/','[page 75 of the prospectus](https://www.sec.gov/'): need(w)
for w in ('**Why Anthropic does both.**','and neither do we','**The lobbying is the word of the New York Times.**','two people who took part','**The talks did not change the letter.**','signed it on May 15, before','**The Vatican had invited Anthropic to the stage.**','is not known to the day.** EWTN News puts','about help with ethics, not about consciousness','**Anthropic does not say that Claude is conscious.**','**Others talked with the Vatican, too.**','**A list of risks is a list of everything that could go wrong.**','**A rule on AI\'s feelings would also reach a model on your own computer.** This is our own conclusion.','Nothing here says that the speech led to the warning.','lifted over the summer','We searched the web, not X'): need(w,X)
if re.search(r'(?i)admitted|secret|\blied\b|caught|brib|bought|fooled|cult\b|heres|blasphem|Claude is alive',A+PIC): bad('a word that does not belong here')
QP=PIC
if not PIC or not all(w in PIC for w in ('Does AI feel joy? Three answers in seventeen days of 2026','May 15, Pope Leo in number 99 of the letter on AI: No, with','New York Times from the Philadelphia Inquirer',"May 25, Olah on the Vatican's stage, unsure what it means","June 1, Anthropic's first draft for investors: the debate could raise its costs",'four lines of page 75 of the final prospectus','](CARD.png)')): bad('the line under the picture')
if D and (datetime.date.fromisoformat(D[4]['day'])-datetime.date.fromisoformat(D[2]['day'])).days!=17: bad('not seventeen days')
for x in re.findall(r'"([^"\n]+)"',QP):
    if not any(x.rstrip('.,') in w for w in q.values()): bad('a passage under the picture that is in no table: '+x[:80])
for d in re.findall(r'(?:January|February|March|April|May|June|July|August|September|October|November|December) \d+(?:, 20\d\d)?',PIC):
    if d.split(',')[0] not in ('March 31','May 15','May 25','June 1'): bad('a day under the picture: '+d)
for n in re.findall(r'(?:page|number) (\d+)',PIC):
    if n not in ('99','75','2'): bad('a page under the picture: '+n)
if '--web' in sys.argv:
    from concurrent.futures import ThreadPoolExecutor
    nm=lambda t:re.sub(r' ([,.;:)])',r'\1',re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'<(script|style)[^>]*>.*?</\1>',' ',t,flags=re.S))).replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('\xa0',' ').replace('\u200b','')))
    get=lambda k:nm(urllib.request.urlopen(urllib.request.Request(ad[k],headers={'User-Agent':'Mozilla/5.0'}),timeout=50).read().decode('utf8','replace'))
    K=['S3','S8','S9','S10','S15']
    with ThreadPoolExecutor(5) as ex: T=dict(zip(K,ex.map(get,K)))
    for x in Q:
        if x['source_id'] in T and x['words'] not in T[x['source_id']]: bad('not on the page today: '+x['id'])
    print("asked the Vatican's letter and Anthropic's four pages")
print('\n'.join('WRONG '+f for f in F) if F else f'{len(D)} days, {len(V)} versions, {len(Q)} passages, {len(S)} sources'); print('count: FAIL' if F else 'count: PASS'); sys.exit(bool(F))
