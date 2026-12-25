"""Holds this page against its tables.  python3 -IB build/count.py --check
With copies of the sources in a folder: python3 -IB build/count.py --papers FOLDER  (needs pdftotext)"""
import hashlib,html,json,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(n+': a line with too few or too many cells'); return []
    return [dict(zip(L[0],r)) for r in L[1:]]
Q,D=(rows('tables/'+n+'.tsv') for n in('quotations','the_votes')); S=rows('sources.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
# the sentences of the page and of its limits, in their order
README=["# One share of Anthropic has more votes than 7.7 billion others put together. You can't buy it, it belongs to a company of the seven founders", 'Anthropic makes the AI Claude. It went public in November 2026. The numbers stand in its [prospectus', '## The votes', '- **The one share,** page 14: "', '" And: "', '- **It\'s fixed,** page 298: "', '" And: "', '- **The other shares with a vote.** The prospectus has two numbers for them, page 19: "', '" The banks did take them all. Anthropic wrote on November 20, 2026 that the sale is closed, "', '" ([announcement', '). So it\'s 7,730,103,996. And page 298: "', 'So whoever had all of these 7.7 billion shares would still have fewer votes than the one.', '- **It can\'t be bought,** page 303: "', '- **The founders can give almost all of their other stock away,** and the one share keeps its 50.1 percent. To stay in the founders\' company each of them has to keep a number of shares, page 259, "', '- **With their other stock they had more.** When Anthropic went public the founders held, page 113, "', '" That was for the case that the banks take nothing on top. With the banks\' shares it\'s a little less, about 61 percent.', '- **Amazon and Google** own billions of shares without a vote. Page 121: they "', '" That\'s the stock, page 298, "', "## What the share can do, and what it can't", '- **It decides when the stockholders vote,** page 112: "', '" Page 259 says what\'s in that: "', '- **It doesn\'t pick most of the board.** A trust, page 264, "', '". That\'s four of seven seats. For one of the four a committee of the board has to agree, or else the employees vote (page 252). We have [a page on the trust\'s seats', '- **The founders have to agree.** Page 112: the others can\'t change the outcome "', '- **It doesn\'t last forever.** The founders\' company loses the share after a time, page 304, "', '## 60 Minutes, November 16, 2025', 'Dario Amodei, the CEO, is one of the seven. On [60 Minutes', 'the talk was about who decides on AI, and not about votes in the company:', '> **Anderson Cooper:**', '> **Dario Amodei:**', '> **Anderson Cooper:**', '> **Dario Amodei:**', '## What speaks for Anthropic', '- **Many founders do it like that.** Shares with more votes are common in technology.', "- **The founders can't pick most of the board,** the trust does that.", "- **It's all in the filing.**", '- **The founders have promised to give away 80 percent** of what they own in Anthropic (page 257).', 'We have [an older page', 'with all five kinds of shares.', '- **The tables:** [the votes', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read the filing and wrote this page. Please read page 298 yourself, the address is here.', '## Check it', 'python3 -IB build/count.py --check', 'It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources, the prospectus by its page.']
LIMITS=['# What this page does not show', '- **That the founders run the board.** The trust picks four of the seven directors.', "- **That it's hidden or against the law.** It's printed in the filing.", "- **That these are all shares.** The shares of Amazon and Google aren't in the 7.7 billion, they have no vote.", '- **That the founders own half of the company.** The one share is about votes. It has nothing to do with how much of the company they own.', '- **How the founders vote among themselves.**', "- **The numbers of today.** They're those right after the offering, from the prospectus and from Anthropic's announcement of November 20, 2026.", '- **That you should buy or sell the stock.** This is no advice.']
# the two kinds of shares, cell by cell
COLUMNS=['class', 'shares', 'votes_percent', 'who', 'page', 'source_id']
VOTES=[('Class F', '1', '50.1', 'the company of the seven founders', '14, 298', 'S1'), ('Class A', '7730103996', '49.9', 'everybody who has a share with one vote', '19, 298', 'S1')]
PLACES=[('S1', 'the prospectus', '298', '530c729e8a80'), ('S1', 'the prospectus', '298', 'a82759f175ef'), ('S1', 'the prospectus', '298', '8718fcb85b09'), ('S1', 'the prospectus', '19', 'd7cbe3f09b16'), ('S3', 'Anthropic', '-', '224f17ae092d'), ('S1', 'the prospectus', '14', 'b17fd161e854'), ('S1', 'the prospectus', '14', '265077012719'), ('S1', 'the prospectus', '303', '8d174d234c01'), ('S1', 'the prospectus', '259', 'd1a76d5d8896'), ('S1', 'the prospectus', '113', 'e457bbe6605b'), ('S1', 'the prospectus', '121', '659e0a87acc4'), ('S1', 'the prospectus', '298', '67b7c1164c8f'), ('S1', 'the prospectus', '112', '4678641c1fe0'), ('S1', 'the prospectus', '259', '223f6416a97b'), ('S1', 'the prospectus', '264', 'e148e517f9da'), ('S1', 'the prospectus', '112', 'b6664d83c870'), ('S1', 'the prospectus', '304', 'e61377e2674b'), ('S2', 'Anderson Cooper', '-', '2b36948b7b5a'), ('S2', 'Dario Amodei', '-', 'f4a5922a26d0'), ('S2', 'Anderson Cooper', '-', '92a279cf5981'), ('S2', 'Dario Amodei', '-', 'bb37163eb7cd')]
def table(R): return '\n'.join(['| | Shares | Part of the votes | Who has them |','|---|---|---|---|']+[f"| {r['class']} | {int(r['shares']):,} | **{r['votes_percent']} percent** | {r['who']} |" for r in R])
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(3)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(21)] or any(z['source_id'] not in AD for z in Q): bad('ids')
    if [(z['source_id'],z['who'],z['page'],hashlib.sha256(z['words'].encode()).hexdigest()[:12]) for z in Q]!=PLACES: bad('who, the page or the words')
    if list(D[0])!=COLUMNS or [tuple(r.values()) for r in D]!=VOTES: bad('the votes')
    one,many=D
    if int(one['shares'])!=1 or round(float(one['votes_percent'])+float(many['votes_percent']),1)!=100 or float(one['votes_percent'])<=float(many['votes_percent']): bad('one share against the others')
    if f"{int(many['shares'])/1e9:.1f} billion others" not in T.split('\n')[0] or f"So it's {int(many['shares']):,}." not in T or 7583103996+147000000!=int(many['shares']): bad('the number of shares on the page')
    if T.count(table(D))!=1 or len(re.findall(r'(?m)^\|.*\|$',T))!=4: bad('the table on the page')
except (KeyError,ValueError,IndexError,TypeError,StopIteration) as x: bad('a cell: '+repr(x)[:90])
for z in Q:
    if z['words'] not in T: bad(z['id']+' does not stand on the page')
for z in S:
    if z['address']!='-' and '('+z['address']+')' not in Y: bad('source without a link: '+z['source_id'])
    if not re.fullmatch('[0-9a-f]{64}',z['sha256_of_the_saved_file']): bad('hash of '+z['source_id'])
for a in re.findall(r'\]\(([^)\s]+)\)',Y):
    if a.startswith('http'):
        if a not in AD.values() and a not in ['https://github.com/kevinnbass/chip-rules-record/tree/main/figures/who_holds_the_votes_at_anthropic_beside_the_shares', 'https://github.com/kevinnbass/anthropic-prospectus-record/tree/main/figures/who_was_the_fourth_trust_appointed_director']: bad('address '+a)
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
        for n,w in(('19','7,583,103,996 shares (or 7,730,103,996 shares if the underwriters exercise their option'),('257','our co-founders have each pledged to dedicate 80% of their personal equity in Anthropic to philanthropic causes'),('120','Amazon and Google will hold'),('264','our board of directors will consist of seven authorized directors')):
            m+=1
            if norm(w) not in page(n): bad(f'page {n} does not say: '+w[:80])
        print(len(Q),'quotations,',m,'look-ups in the papers')
     except (KeyError,ValueError,TypeError,IndexError,AttributeError,StopIteration,OSError,subprocess.SubprocessError) as x: bad('a paper: '+repr(x)[:120])
print(len(D),'kinds of shares,',len(Q),'quotations,',len(S),'sources')
for x in F[:30]: print('FAULT',x)
print('count: FAIL' if F else 'count: PASS'); sys.exit(1 if F else 0)
