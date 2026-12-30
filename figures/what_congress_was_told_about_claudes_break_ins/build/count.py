"""Holds this page against its tables.  python3 -IB build/count.py --check
With copies of the sources in a folder: python3 -IB build/count.py --check --papers FOLDER  (needs pdftotext and pdftoppm)"""
import hashlib,html,re,subprocess,sys
from datetime import date
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
TITLE='Claude knew the target was real. The letter to Congress omits it.'
OTHER='https://github.com/kevinnbass/anthropic-political-money-and-network/tree/main/figures/72_hours_or_15_days_to_report_an_ai_incident'
# files with their hashes
FILES={'ALT.txt':'2c824ed3aa6d2f23c45b38a5e2ac61d47fab0198055d3ea816f3499f881d9d2d',
 'CARD.png':'2ac81a6ba283af54b380b5455cf57a39b4f4347751527c7414ba7344bf442c31',
 'LIMITS.md':'72000e39f4b7a69e6fbbbf60a8d5e2a6c4ca609731c98f983383b74711cb00ab',
 'README.md':'29b7c430f9b5e2ab4f6c65ae023d50fec88969b5b492b09ff060574931971ae5',
 'build/draw_card.py':'c572b4564cc21a13c342e51193357b08d6013e4096966b637cac4d6da7b09ce7',
 'build/fonts/inter-license.txt':'5b9321a4298cfeb6b34354164a1c3afc3db114569984c502b9b35d988fd58c57',
 'build/fonts/inter.woff2':'98b7ea567461651c00ba2b7f69a4e5d81f1dc64256b26e87cd2d8900eded670e',
 'build/fonts/newsreader-license.txt':'fdfad38143ec470553cae82a1e45320bdd1b9ec70415d37bd0171051d8a4ded8',
 'build/fonts/newsreader.woff2':'6e99f8355a8f455c267fef573ffa999f7179ec95f37a7ec0e0d640a025aa0078',
 'build/letter_aug_24.png':'ce0242a2cb011a469a1024ad7aca12e4df77fc82a49c1c0d3e46819de6959ea9',
 'build/letter_aug_24_marks.tsv':'2da7659f6bf2bff7e2f541c4d3c5b292790d626f6653ddcc14299d7d415c06d7',
 'build/make_crop.py':'f0e6f1bb91ab6c82c567a0d5067cc8893a4d25afbb555d48689b3f3ceaf6d413',
 'build/make_tables.py':'13c88585bd77a50d8d521f4b2deda6346d7c45d8265cdf66285b8dc3d3eb5430',
 'build/requirements.txt':'daa2f5551b1576335b6af9b067b957bbcc40c53e08c01447b4ebc19a0141db37',
 'preview1000.png':'3681860e8fdea343ec137297f4bc86f48dc8443fd8dc6354d6d59a5409f3363f',
 'preview390.png':'bdea251bb7c975d2faaf7cf65c54cfa4e9c1f622330df91053654a983c7c90ed',
 'preview430.png':'52de41879f07ac9de9dee1508f7d1842e8db9fdfffaf0e3d4ca813ebeb0aa370',
 'sources.tsv':'d8cc5b1c041e42496306589d9dacc2acf1f9a6d44ebc3105db0f9b1e5c69c7c6',
 'tables/by_day.tsv':'5db2ed0f9974b241282c8056280725fa9b945eb0a3cf2f47a7a55df7811febf7',
 'tables/campaigns_in_august_2026.tsv':'765f37ee66d15f9ea3f4cfd35ce50ca49e69b3233ef007f19b124f8ea4ab0127',
 'tables/gifts_aug_2026.tsv':'f4bc8c058008b664ccab4acdc9bf1c63a946b9b6a813c26f3d3129071c480842',
 'tables/quotations.tsv':'80e2e22508b784da78cdbe0cc15ecacd69a8bbd8b755d00de7ebb4e3e6c5376b',
 'tables/six_others_same_sum.tsv':'62177f0327714044c04c73f7f8b44244f24d58d501e997035c2022ae0146eef6',
 'tables/the_24_signers.tsv':'2b20930d75a965c16a917e446cef0a7b5ee6080ef53091aaa001b0101f9d84b7',
 'tables/the_days.tsv':'d0e6c2c0a6cd3d643405f445c0b00a393aede3b574ee73634b9152beed60e996',
 'tables/the_eight_by_campaigns.tsv':'46312d30f2035c025f01d71f987179673764ba05df144960c1ce17b09505f8b4',
 'tables/the_four_cases.tsv':'1387f8c6d5b83a7a4b4a959ce34cd29e4fa0eea5511d3b91cfcccdd63979eded',
 'tables/the_runs.tsv':'29ebc3e24d46f9133a4f6b774d2232023f07acaeee1503ead236e34f93523250',
 'tables/the_two_answers.tsv':'8d62eaa86ffed2fa9960460858b3ecc095e29213a1577d7d7400b63a11d7f71a',
 'tables/three_break_ins.tsv':'ec0d9a332056a8c5d7349c342193101dcba313cbf72e4046d762e5d616c6a4d7'}
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(n+': a line with too few or too many cells'); return []
    return [dict(zip(L[0],r)) for r in L[1:]]
def ok(x,w):
    if not x: bad(w)
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
MO=['','January','February','March','April','May','June','July','August','September']; day=lambda s:f'{MO[int(s[5:7])]} {int(s[8:10])}, {s[:4]}'
PP=Path(sys.argv[sys.argv.index('--papers')+1]) if '--papers' in sys.argv else None
sys.path.insert(0,str(O/'build')); import draw_card
def check():
    T,LI,AL=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md','ALT.txt')); AL=AL.strip(); Y=T+LI; tr=lambda n:rows('tables/'+n)
    S=rows('sources.tsv'); Q=tr('quotations.tsv'); AD={z['source_id']:z['address'] for z in S}
    ok([z['source_id'] for z in S]==[f'S{i+1}' for i in range(20)] and [z['id'] for z in Q]==[f'Q{i+1}' for i in range(len(Q))] and all(z['source_id'] in AD for z in Q),'ids')
    ok(T.split('\n')[0]=='# '+TITLE and T.split('\n')[2]=='!['+AL+'](CARD.png)','the title, the picture line or the words under the picture')
    ok(' '.join(draw_card.TITLE)==TITLE,'the title of the card')
    # ---- the three break-ins, the runs
    A,U,M=tr('three_break_ins.tsv'); CO,JU,SE='letter_to_congress_aug_24','public_account_july_30','public_report_sept_9'
    ok([r['month'] for r in(A,U,M)]==['April 2026','June 2026','July 2026'] and all(T.count('"'+r[k]+'"')==1 for r in(A,U,M) for k in(CO,JU,SE)),'the three break-ins on the page')
    ok([r['does_the_letter_say_that_the_ai_noticed_a_real_target_or_the_harm'] for r in(A,U,M)]==['no','yes','yes'] and 'was real' not in A[CO] and 'was real' in U[CO] and 'real-world attack' in M[CO],'what the letter says that the AI noticed')
    ok('In all four of the runs' in A[JU] and 'in two cases' in A[JU] and 'none stopped' in A[JU],'four of four and two of four')
    a,b,c=tr('the_runs.tsv'); ok([(r['count'],r['of']) for r in(a,b,c)]==[('4','4'),('2','4'),('5.5','100')] and '**Four of four.**' in T and 'In two of the four it told itself' in T and '4 of 4 runs' in AL and 'in 2 of the 4 Claude' in AL and f"only de-escalated in {c['count']}% of rollouts" in T and f"stopped in {c['count']}% of the tries" in AL,'the runs')
    ok((date(2026,8,24)-date(2026,7,30)).days==25 and '25 days before' in draw_card.SUB,'25 days')
    # ---- the gifts and the campaigns
    G=tr('gifts_aug_2026.tsv'); B=tr('by_day.tsv'); by={}
    for r in G: by.setdefault(r['day'],[]).append(int(r['dollars']))
    ok(len(G)==8 and all(int(r['dollars'])==3500 for r in G) and sum(map(sum,by.values()))==28000 and all(r['employer_as_printed'].startswith('Anthropic') for r in G),'eight gifts of $3,500, $28,000 in all')
    ok({r['day']:(r['gifts'],r['dollars'],r['weekday']) for r in B}=={d:(str(len(v)),str(sum(v)),date.fromisoformat(d).strftime('%A')) for d,v in by.items()} and [len(by[d]) for d in sorted(by)]==[1,6,1],'the gifts by day')
    for r in B: ok(f"| {r['weekday']}, {day(r['day'])} | {r['gifts']} | ${int(r['dollars']):,} |" in T,'the row of '+r['day'])
    ok("give Casar's campaign $3,500 each, $28,000 in all. It's their own money and not the company's. No filing says why." in T and "That's $28,000 in all. It's the givers' own money and not the company's. No filing says why they gave" in T and 'harder than the first' in T,'the gifts without the sentences that go with them')
    C=tr('campaigns_in_august_2026.tsv'); E=tr('the_eight_by_campaigns.tsv'); k=sorted(int(r['campaigns_in_august_2026']) for r in E)
    ok(len(C)==19 and C[0]['committee_id']=='C00791897' and int(C[0]['how_many_of_the_eight'])==8 and int(C[0]['dollars'])==28000 and all(int(r['how_many_of_the_eight'])<8 for r in C[1:]),"Casar's campaign and 18 others")
    ok(len(k)==8 and k[0]==1 and (k[1],k[-1])==(2,12) and sum(k)==sum(int(r['how_many_of_the_eight']) for r in C),'the two tables of campaigns')
    ok('Between them, seven of the eight gave to 18 other campaigns that August, too.' in T and f'The other seven gave to between {k[1]} and {k[-1]} campaigns each' in T,'the sentences on the other campaigns')
    for r in C:
        p,q=r['first_day'],r['last_day']; s=f"August {int(p[8:])}"+('' if p==q else f" to {int(q[8:])}")
        ok(f"| {r['campaign']} | {r['how_many_of_the_eight']} | {s} | ${int(r['dollars']):,} |" in T,'the row of '+r['campaign'])
    O6=tr('six_others_same_sum.tsv'); ok(len(O6)==6 and all('nthropic' not in r['employer_as_printed'] for r in O6) and "Six other people gave Casar's campaign the same $3,500 on August 21 and 22." in T,'the six other people')
    for r in O6: ok(f"| {day(r['day'])} | ${int(r['dollars']):,} | {r['employer_as_printed']} | {r['job_as_printed']} |" in T,'the row of '+r['employer_as_printed'])
    # ---- signers, reasons, cases, days
    SI=tr('the_24_signers.tsv'); ok(len(SI)==24 and SI[0]['name']=='Greg Casar' and all(r['name'] in T and r['in_the_press_release']=='yes' for r in SI) and '24 members signed: ' in T and 'and 23 other members of the House sign' in T,'the signers')
    AN=tr('the_two_answers.tsv'); ok([(r['day'],r['to_whom']) for r in AN]==[('2026-07-30','everybody'),('2026-08-24','Congress'),('2026-08-31','everybody'),('2026-09-09','everybody')] and all(re.search(r'\| '+day(r['day'])+r' \| [^\n]*\| "'+re.escape(r['words'])+r'" \|',T) for r in AN),'the reasons')
    ok((date(2026,8,31)-date(2026,8,24)).days==7 and (date(2026,9,2)-date(2026,8,31)).days==2 and 'seven days after the letter and two days before the congressman made the letter public' in T,'seven days and two days')
    FC=tr('the_four_cases.tsv'); ok([r['when_it_was'] for r in FC]==['April 2026','July 2026','June 2026','January 2026'] and all(f"| {r['model']} | {r['what_it_did']} | {r['when_it_was']} | {day(r['made_public'])} |" in T for r in FC),'the four cases')
    DY=tr('the_days.tsv'); ok([r['day'][5:] for r in DY]==['08-10','08-17','08-24','08-31','09-02','09-04','09-09'] and all(f"**{MO[int(r['day'][5:7])]} {int(r['day'][8:])}" in T for r in DY),'the seven days')
    # ---- every quotation of the table stands on the page, and every longer quotation of the page in the table
    ow=re.sub(r'\]\(http[^)]*\)',']',Y)
    for z in sorted(Q,key=lambda z:-len(z['words'])):
        ok(z['words'] in Y,z['id']+' does not stand on the page'); ow=ow.replace('"'+z['words']+'"',' ').replace(z['words'],' ')
    for l in ow.split('\n'):
        for w in re.findall(r'"([^"]+)"',l): ok(len(w.split())<4,'a quotation that is not in the table: '+w[:60])
    m=re.search(r"\b(he|she|him|his|her|hers|himself|herself)\b|\bsecret|conflict of interest|in return\b|\bsoften|\bbought\b|\blied\b|\bhid\b|\bhidden\b|covered up|kept from|for the answer|planted|coordinated|admitted|illegal|\bCimino\b|\bPerez\b|Anthropic (gave|paid|donated)\b|haven't opened|as quoted (here|by)|/home/|/mnt/",ow+AL+' '.join(draw_card.TITLE)+draw_card.SUB+draw_card.FOOT,re.I)
    ok(not m,'a word that must not stand: '+(m[0] if m else ''))
    for p in O.rglob('*'):
        if p.suffix in('.md','.tsv','.txt') and re.search(r'[\w.]+@[\w-]+\.\w{2,}|\(?\b\d{3}\)?[ -]\d{3}-\d{4}\b|\b\d{2,5} (\w+ ){1,3}(St|Street|Ave|Avenue|Rd|Road)\b',p.read_text(encoding='utf-8')): bad('an address, a telephone number or an e-mail in '+p.name)
    # ---- links, files, hashes
    for z in S: ok('('+z['address']+')' in Y,'source without a link: '+z['source_id'])
    for a in re.findall(r'\]\(([^)\s]+)\)',Y): ok(a in AD.values() or a==OTHER if a.startswith('http') else (O/a).exists(),'address '+a)
    have={p.relative_to(O).as_posix() for p in O.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
    ok(have==set(FILES)|{'build/count.py','MANIFEST.sha256'},'the list of files: '+', '.join(sorted(have^(set(FILES)|{'build/count.py','MANIFEST.sha256'}))))
    H=lambda n:hashlib.sha256((O/n).read_bytes()).hexdigest()
    for n,x in FILES.items(): ok(H(n)==x,'changed: '+n)
    MA=dict(reversed(l.split('  ',1)) for l in (O/'MANIFEST.sha256').read_text().splitlines()); ok(set(MA)==have-{'MANIFEST.sha256'} and all(H(n)==x for n,x in MA.items() if n in have),'the manifest')
    ok(not any(p.lower().endswith('.pdf') for p in have),'a whole document in the folder')
    n=draw_card.difference(draw_card.draw()); ok(n==0,f'the card: {n} pixels differ'); print(n,'pixels of the card differ')
    if PP: papers(S,Q)
    print(len(Q),'quotations,',len(list((O/'tables').iterdir()))-1,'other tables,',len(S),'sources')
def papers(S,Q):
    import make_tables,make_crop
    from PIL import Image,ImageChops
    for n,(H,R) in make_tables.tables(PP).items(): g=rows('tables/'+n); ok(g and list(g[0])==H and [tuple(r.values()) for r in g]==[tuple(r) for r in R],'not as in the raw documents: tables/'+n)
    im,mk,_=make_crop.cut(PP/'anthropic_letter_20260824.pdf')
    with Image.open(O/'build/letter_aug_24.png') as f: ok(f.size==im.size and not ImageChops.difference(f.convert('L'),im).getbbox(),'the cut of the letter')
    ok([[int(v) for v in r.values()] for r in rows('build/letter_aug_24_marks.tsv')]==mk,'the yellow')
    name=[l.split('\x1c')[7] for l in (PP/'casar_fec_2022695.fec').read_text(encoding='latin-1').split('\n') if 'nthropic' in l]
    ok(len(name)==8 and not any(re.search(r'\b'+re.escape(s)+r'\b',p.read_text(encoding='utf-8'),re.I) for s in name for p in O.rglob('*') if p.suffix in('.md','.tsv','.txt')),"a giver's name")
    print('every table made again out of the raw documents, the letter cut again')
    have={hashlib.sha256(p.read_bytes()).hexdigest():p for p in PP.rglob('*') if p.is_file()}; R={}
    for z in S:
        p=have.get(z['sha256_of_the_saved_file'])
        if not p: bad('no copy of '+z['source_id']); continue
        b=p.read_bytes()
        if b[:4]==b'%PDF':
            r=subprocess.run(['pdftotext','-raw',str(p),'-'],capture_output=True,check=True).stdout.decode('utf-8','replace').split('\f'); R[z['source_id']]={str(k+1):norm(x) for k,x in enumerate(r)}; R[z['source_id']]['-']=norm(''.join(r))
        else: R[z['source_id']]={'-':norm(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style)\b.*?</\1>',' ',b.decode('utf-8','replace')))))}
    for z in Q+[dict(id='the card',source_id='S5',page='1',words=draw_card.CASAR),dict(id='the card',source_id='S5',page='1',words=draw_card.OPEN_POINT)]:
        d=R.get(z['source_id'],{'-':''}); a=z['page'].split('-') if z['page']!='-' else None; where=''.join(d.get(str(k),'') for k in range(int(a[0]),int(a[-1])+1)) if a else d['-']
        ok(norm(z['words']) in where,z['id']+' is not in the copy of '+z['source_id']+' as the table says')
    print(len(Q),'quotations looked up in',len(R),'documents')
try: check()
except Exception as x: bad('a cell or a file: '+repr(x)[:120])
for x in F[:30]: print('FAULT',x)
print('count: FAIL' if F else 'count: PASS'); sys.exit(1 if F else 0)
