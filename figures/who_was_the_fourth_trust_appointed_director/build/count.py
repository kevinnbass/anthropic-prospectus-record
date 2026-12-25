"""Holds this page against its tables.  python3 -IB build/count.py --check
With copies of the sources in a folder: python3 -IB build/count.py --papers FOLDER  (needs pdftotext)"""
import hashlib,html,json,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(n+': a line with too few or too many cells'); return []
    return [dict(zip(L[0],r)) for r in L[1:]]
Q,D,E=(rows('tables/'+n+'.tsv') for n in('quotations','the_seats_in_april','the_seats_today')); S=rows('sources.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
# the sentences of the page and of its limits, in their order
README=["# In April 2026 Anthropic said that an independent trust had appointed most of its board. One of the four that it counted was Daniela Amodei, its president, a co-founder and the CEO's sister", 'Anthropic makes the AI Claude. It has a trust, the Long-Term Benefit Trust, that picks some of its directors, so that somebody without money in the company has a say. The prospectus calls the trust LTBT.', '## April 14, 2026', '[Anthropic wrote', '" And on the trust: "', '". The head of the trust says in it what the directors are for: "', '" The page names all seven directors. It doesn\'t say which four it counts.', '[R&D World', 'noticed on the same day: "', '## The seven seats in April', '- **The four, by name:** "', '" That\'s [a paper', 'by two authors at Harvard, May 2026, note 291, page 72 (PDF page 76). They were the first, as far as we can find.', '- **The other three:** the seat of the preferred stock, "', '", and the two of the common stock, "', '" (note 294)', '- **Three of the four stand in Anthropic\'s own news:** Hastings "', '" ([2025', '" ([2024', '" ([2026', ') On the page about Chris Liddell it only says: "', '" ([2026', ") By whom isn't in it.", '- **The filing confirms Daniela Amodei.** [Prospectus', ', page 264, on the board before the stock offering: "', '" The same stood in the [first draft', 'of June 1, 2026: "', '" By then Jay Kreps was gone: "', '" (page 269)', '- **Brother and sister:** Dario Amodei, the CEO, and Daniela Amodei, the president, "', '" (page 263)', '- **She was on the board before there was a trust.** Page 262: "', '" And the notes to the accounts: "', '## The seven seats today', 'Since the stock offering of November 2026:', '- **The trust\'s four:** "', '" (page 264)', '- **The other three:** "', '" (page 264) Dr. Amodei is Dario Amodei.', '- **The seat that needs a yes.** For one of the four, Chris Liddell\'s, the committee has to agree. Page 264: "', '" Page 252: "', '" NGC is the nominating and governance committee. If it says no, "', '" That\'s the stock "', '" (page 112)', '- **Who sits on that committee,** page 268: "', '- **Who chairs the whole board,** page 265: "', '## What speaks for Anthropic', '- **The sentence of April was true.** Four of seven is a majority.', '- **It said "independent" of the trust** and not of each director.', '- **The plan was public.** [Vox', 'wrote in July 2023: "', '- **The trust could have replaced her.** It has "', '" ([Anthropic, 2023', '- **The filing prints it openly,** in the first draft and in the final one.', '- **No founder holds a seat of the trust today,** and the trust wants to fill the empty one: "', '" (page 264).', '- **On the committee she has one vote of three.** Hastings, one of the other two, is the trust\'s director. And, page 265: "', '- **The tables:** [the seats in April', ', [the seats today', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read the announcement, the paper and the filing and wrote this page. Please read page 264 yourself, the address is here.', '## Check it', 'python3 -IB build/count.py --check', 'It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources, the prospectus and the paper by the page. That needs the program `pdftotext`.']
LIMITS=['# What this page does not show', "- **That Anthropic lied or hid something.** It didn't say which four it counted, and later its filing did.", "- **That Anthropic itself ever named the four of April.** We haven't found that. The names come from the paper, and the filing has three of them.", '- **That the trust chose Daniela Amodei for the board.** She has been a director since 2021. The filing says "elected as the designees nominated by the LTBT".', '- **On which day her seat went over to the trust.** We found no paper that says it.', "- **That she holds a seat of the trust today.** She doesn't.", '- **What the trust has said to Anthropic,** or whether it ever voted against it.', "- **That the filing calls her not independent.** It lists four directors who are, and she isn't on that list.", '- **Who will get the empty seat.**', "- **That we were the first.** We weren't."]
# the seven seats, in April and today
APRIL=[('1', 'Reed Hastings', 'the trust', 'S2'), ('2', 'Jay Kreps', 'the trust', 'S2'), ('3', 'Vas Narasimhan', 'the trust', 'S2'), ('4', 'Daniela Amodei', 'the trust', 'S2'), ('5', 'Dario Amodei', 'the common stock', 'S2'), ('6', 'Yasmin Razavi', 'the preferred stock', 'S2'), ('7', 'Chris Liddell', 'the common stock', 'S2')]
TODAY=[('1', 'Reed Hastings', 'the trust', '264', 'S1'), ('2', 'Vas Narasimhan', 'the trust', '264', 'S1'), ('3', 'Chris Liddell', 'the trust, if the committee agrees, else the employees vote', '252, 264', 'S1'), ('4', 'nobody, the seat is empty', 'the trust', '264', 'S1'), ('5', 'Dario Amodei', 'Class A and Class F stock', '264', 'S1'), ('6', 'Daniela Amodei', 'Class A and Class F stock', '264', 'S1'), ('7', 'Yasmin Razavi', 'Class A and Class F stock', '264', 'S1')]
PLACES=[('S3', 'Anthropic', '-'), ('S3', 'Anthropic', '-'), ('S3', 'Anthropic', '-'), ('S3', 'Anthropic', '-'), ('S4', 'Anthropic', '-'), ('S5', 'Anthropic', '-'), ('S6', 'Anthropic', '-'), ('S8', 'R&D World', '-'), ('S2', 'Fried and Reiter, note 291', '76'), ('S2', 'Fried and Reiter, note 294', '76'), ('S2', 'Fried and Reiter, note 294', '76'), ('S1', 'the prospectus', '264'), ('S10', 'the first draft', '-'), ('S1', 'the prospectus', '263'), ('S1', 'the prospectus', '262'), ('S1', 'the prospectus', '-'), ('S1', 'the prospectus', '269'), ('S1', 'the prospectus', '264'), ('S1', 'the prospectus', '264'), ('S1', 'the prospectus', '252'), ('S1', 'the prospectus', '252'), ('S1', 'the prospectus', '112'), ('S1', 'the prospectus', '268'), ('S1', 'the prospectus', '265'), ('S1', 'the prospectus', '265'), ('S1', 'the prospectus', '264'), ('S9', 'Vox', '-'), ('S7', 'Anthropic', '-'), ('S1', 'the prospectus', '264')]
def april(R): return '\n'.join(['| Seat | Director in April 2026 | Counted for |','|---|---|---|']+[f"| {r['seat']} | {'**'+r['director']+'**' if r['director']=='Daniela Amodei' else r['director']} | {r['elected_by']} |" for r in R])
def today(R): return '\n'.join(['| Seat | Director since the stock offering | Who fills the seat |','|---|---|---|']+[f"| {r['seat']} | {'**'+r['director']+'**' if r['director']=='Daniela Amodei' else r['director']} | {r['who_fills_the_seat']} |" for r in R])
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(10)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(29)] or any(z['source_id'] not in AD for z in Q): bad('ids')
    if [(z['source_id'],z['who'],z['page']) for z in Q]!=PLACES: bad('who, or the page')
    if [tuple(r.values()) for r in D]!=APRIL or [tuple(r.values()) for r in E]!=TODAY: bad('the seats')
    four=[r['director'] for r in D if r['elected_by']=='the trust']; note=next(z['words'] for z in Q if z['words'].startswith('The four Trustee-appointed'))
    if len(four)!=4 or len(D)!=7 or len(E)!=7 or any(n not in note for n in four): bad('the four')
    if sum(r['who_fills_the_seat'].startswith('the trust') for r in E)!=4 or {r['director'] for r in E if not r['director'].startswith('nobody')}!={r['director'] for r in D}-{'Jay Kreps'}: bad('the seats of today')
    if T.count(april(D))!=1 or T.count(today(E))!=1 or len(re.findall(r'(?m)^\|.*\|$',T))!=18: bad('a table on the page')
except (KeyError,ValueError,IndexError,TypeError,StopIteration) as x: bad('a cell: '+repr(x)[:90])
for z in Q:
    if z['words'] not in T: bad(z['id']+' does not stand on the page')
for z in S:
    if z['address']!='-' and '('+z['address']+')' not in Y: bad('source without a link: '+z['source_id'])
    if not re.fullmatch('[0-9a-f]{64}',z['sha256_of_the_saved_file']): bad('hash of '+z['source_id'])
for a in re.findall(r'\]\(([^)\s]+)\)',Y):
    if a.startswith('http'):
        if a not in AD.values() and a not in []: bad('address '+a)
    elif a!='CARD.png' and not (O/a).exists(): bad('no file '+a)
if '--papers' in sys.argv:
    have={hashlib.sha256(p.read_bytes()).hexdigest():p for p in Path(sys.argv[sys.argv.index('--papers')+1]).rglob('*') if p.is_file()}; G={z['source_id']:have.get(z['sha256_of_the_saved_file']) for z in S}
    for i,p in G.items():
        if not p: bad('no copy of '+i)
    if all(G.values()):
     try:
        def read(i):  # one text a page
            p=G[i]; b=p.read_bytes()
            if b[:4]==b'%PDF':
                r=subprocess.run(['pdftotext','-raw',str(p),'-'],capture_output=True,check=True).stdout.decode('utf-8','replace').split('\f')
                return [norm(x) for x in r]
            t=b.decode('utf-8','replace')
            if b[:1]==b'{':
                out=[]
                def walk(o):
                    if isinstance(o,dict): [out.append(v) if k=='text' and isinstance(v,str) else walk(v) for k,v in o.items()]
                    elif isinstance(o,list): [walk(v) for v in o]
                walk(json.loads(t)); return [norm(' '.join(out))]
            return [norm(html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style)\b.*?</\1>',' ',t))))]
        R={i:read(i) for i in G}; m=0
        pro=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style)\b.*?</\1>',' ',G['S1'].read_text(encoding='utf-8',errors='replace'))))); marks=[(x.start(),x[1]) for x in re.finditer(r'(\d{1,3}) Table of Contents',pro)]  # a page's number stands before the page
        def page(n): return ''.join(norm(pro[marks[k][0]:marks[k+1][0] if k+1<len(marks) else None]) for k,(p,q) in enumerate(marks) if q==n)
        for z in Q:
            w,pg=norm(z['words']),R[z['source_id']]; m+=1
            if z['source_id']=='S1' and z['page']!='-': where=page(z['page'])
            elif z['page']=='-': where=''.join(pg)
            else: a=[int(x) for x in z['page'].split('-')]; where=''.join(pg[a[0]-1:a[-1]])
            if w not in where: bad(z['id']+' is not in the copy of '+z['source_id']+' as the table says')
            if '-' in z['page'][1:] and any(w in x for x in pg): bad(z['id']+' stands on one page')
        for i,w in(('S3','Narasimhan joins Dario Amodei, Daniela Amodei, Yasmin Razavi , Jay Kreps , Reed Hastings , and Chris Liddell on the Board of Directors.'),('S3','Apr 14, 2026'),('S4','May 28, 2025'),('S6','Feb 13, 2026'),('S8','April 14, 2026'),('S9','2023-07-17'),('S1','(the "LTBT")'),('S1','Dario Amodei, our Chief Executive Officer and a member of our board of directors, and Daniela Amodei, our President and Chairperson of our board of directors, are siblings.')):
            m+=1
            if norm(w) not in ''.join(R[i]): bad(i+' does not say: '+w[:80])
        m+=2
        if norm('Dario Amodei, our Chief Executive Officer') not in page('263') or norm('Our board of directors currently consists of six directors.') not in page('264'): bad('page 263 or 264')
        if 'whichfour' in R['S3'][0]: bad('the page of April')
        print(len(Q),'quotations,',m,'look-ups in the papers')
     except (KeyError,ValueError,TypeError,IndexError,AttributeError,StopIteration,OSError,subprocess.SubprocessError) as x: bad('a paper: '+repr(x)[:120])
print(len(D),'seats,',len(Q),'quotations,',len(S),'sources')
for x in F[:30]: print('FAULT',x)
print('count: FAIL' if F else 'count: PASS'); sys.exit(1 if F else 0)
