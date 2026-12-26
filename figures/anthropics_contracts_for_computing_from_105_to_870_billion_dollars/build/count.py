"""Holds this page against its tables.  python3 -IB build/count.py --check
With copies of the sources in a folder: python3 -IB build/count.py --papers FOLDER  (needs pdftotext)"""
import hashlib,html,json,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    if any(len(r)!=len(L[0]) for r in L): bad(n+': a line with too few or too many cells'); return []
    return [dict(zip(L[0],r)) for r in L[1:]]
# the sentences of the page and of its limits, in their order
README=['# In 2026 Anthropic\'s contracts for computing went from about $105 billion to more than $870 billion. The last $106 billion came after its CEO wrote "We must slow the pace"', "| Day | Computing to be bought | Leases that haven't started | Signed after September 30 | Together |", '| December 31, 2025 | $54.6 billion | $50.2 billion |  | **$104.8 billion** |', '| June 30, 2026 | $265.6 billion | $321.4 billion |  | **$587.0 billion** |', '| September 30, 2026 | $313.8 billion | $451.2 billion |  | **$765.0 billion** |', '| November 18, 2026 | $313.8 billion | $451.2 billion | $105.7 billion | **$870.7 billion** |', "**It hasn't paid this money, it has signed for it.** The contracts run for years, some until 2045, and some of them can still be ended or fall through.", '## Where the numbers are from', "Anthropic went public in November 2026. The notes to its own financial statements have two big lines on contracts that lie ahead. One is for computing that it buys over the years, mostly from cloud companies. The other is for data centers and equipment that it has leased and that haven't started yet. We took the same two lines at every day and added them up.", '**December 31, 2025.** The [first draft of the prospectus', ', June 1, 2026, Note 13 and Note 7:', 'The last line of that table:', '**June 30, 2026.** The [Form S-1', 'of October 26, 2026:', 'The [draft of September 4', 'had $266.2 billion for the same leases on the same day:', "The later paper counts arrangements that hang on conditions, too, and so does the number for September 30. That's why we use the later one.", '**September 30, 2026.** The [prospectus', 'of November 18, 2026, pages F-60 and F-36:', '**After September 30, until November 18, 2026.** The prospectus, page 178, and Note 17 on page F-67:', "## The company's own total", "On page 39 of the prospectus Anthropic gives a sum of its own, and it's bigger than ours:", 'A few lines on, on the same page:', 'That sentence stands in the first draft of June 1, too. And this is what the total is made of, page 178:', '| What is in it | Billion dollars |', '| Purchase commitments of more than a year, September 30, 2026 | 313.8 |', '| Operating leases that run already | 4.2 |', '| Finance leases that run already | 2.0 |', '| Contracts of a year or less, or that can be cancelled within one | 17.4 |', "| Leases that haven't started yet | 451.2 |", '| Signed after September 30 | 105.7 |', '| Short contracts signed after September 30 | 6.6 |', '| **Together** | **900.9** |', "We can't take that total for the start of 2026 or for June, because the older papers don't have all of these lines. So the picture has only the two big ones.", 'And even the $900.9 billion leave something out, contracts without a fixed sum, page 177:', '## The essay', 'On September 12, 2026 Dario Amodei, the CEO of Anthropic, put out [We Must Pace the Frontier', 'In the same essay he counts computing among the brakes that one could use:', 'On [November 30', 'he wrote what he wants from Congress:', 'The (b) is blocking the training or the release of models that are too strong for their safety. And this is what his own company did:', '## Who gets the money', 'The biggest contracts that the prospectus names, pages 178 to 180.', "**This isn't a split of the $870 billion.** Google's $125 to $150 billion and AMD's contract have no fixed sum and aren't in it, and the prospectus doesn't say how much of SpaceXAI's $120.5 billion is. Some of the numbers are a least sum, some an upper limit and some are leases, so they don't add up to one number.", '| Who | Billion dollars |', "| Broadcom, leases for equipment with Google's chips | 161.2 without interest |", '| Google | at least 121.3 |', '| Google, more computing, as Anthropic estimates it | 125 to 150 |', "| SpaceXAI, Nvidia's chips | up to 120.5 |", '| Amazon | at least 110.0 |', '| Microsoft | 47.2 to 49.2 |', "| Nscale, Nvidia's chips | up to 44.6 |", "| Lambda, Nvidia's chips | 41.3 |", '| AMD, no fixed sum | more than 20.0 expected |', "On Google's bigger plans, page 179:", "On SpaceXAI, which belongs to Elon Musk's SpaceX, page 179:", '## How big is that?', 'For 2026 the [Senate Armed Services Committee', 'wrote on the defense bill:', "The bill itself is $890.6 billion, the rest stands outside of it. That's one year of the military. Anthropic's contracts run for many years, so the comparison only shows the size.", '## What speaks for Anthropic', '- **He never said that he\'d stop.** The essay of September 12: "', '" It\'s about how fast AI gets better, and the computers also run Claude for its customers. Page 7: "', '- **Most of it was there before the essay.** On June 30 it was already $587 billion, two thirds of it.', "- **He'd rather block models than limit computing.** On November 30 he wrote that he's open to both.", '- **It isn\'t all sure.** Page 177: "', '- **It isn\'t due now.** Page 39: "', '" and "', '- **It did wait with something.** The training of the next big model starts at least six weeks later.', '- **The law that he wants would hold for his own company, too.**', '## What is in this folder', '- **The tables:** [the sums, day by day', ", [the company's own total and its parts", ', [who gets the money', 'and [every quotation with its page', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', "> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this. It's about the company that made it. Please read the papers yourself.", '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py FOLDER', 'The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder, reads every sum out of the papers again and adds them up. Its last line is `recount: PASS`. The first one needs `pdftotext`.']
LIMITS=['# What this page does not show', '- **That Anthropic has paid $870 billion, or owes it today.** It has signed contracts that run for years.', '- **That all of it will be spent.** Contracts for about $186.2 billion can still be ended or hang on conditions.', "- **The company's own total.** That's about $900.9 billion. It has short contracts and leases that run already on top, and we don't have those for the start of 2026 and for June.", '- **What was paid between September 30 and November 18.** The last number is what stood in the papers on September 30 plus what was signed after that.', "- **How much of the growth came after the essay of September 12.** Only the $105.7 billion were surely signed after it. Of the growth from June to September we can't say on which day it came.", "- **Who gets how much of the $870 billion.** The table of the biggest contracts isn't a split of that sum. Google's $125 to $150 billion and AMD's contract have no fixed sum and aren't in it, and the prospectus doesn't say how much of SpaceXAI's $120.5 billion is.", '- **How fast the contracts grew from month to month.** For June 30 there are two numbers in the papers, and with one of them it got faster after the summer, with the other one slower.', '- **That the first line means exactly the same on every day.** For 2025 the note calls it "non-cancelable" commitments, for June and September "expected future fixed or minimum guaranteed commitments under these agreements".', '- **That the last $105.7 billion are all new contracts.** The prospectus says "new, and amended existing".', "- **What the computing is for.** The papers don't split it into building new AI and running Claude for customers.", "- **That Dario Amodei said that he'd buy less computing.** He didn't.", "- **That slowing down and buying computing can't go together.** That's for you to judge.", '- **That nobody wrote about it before.** The contrast was in the news in September with an older sum of $517 billion.']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S4', 'Anthropic', 'F-50', 'af253e4b1f52'), ('S4', 'Anthropic', 'F-50', '0f3922813e7a'), ('S4', 'Anthropic', '-', '6c77523a21f9'), ('S2', 'Anthropic', 'F-58', '34eefe7f58e0'), ('S2', 'Anthropic', 'F-35', 'effd055d522e'), ('S3', 'Anthropic', '-', '534a941f4612'), ('S1', 'Anthropic', 'F-60', '99a2fc8cfffe'), ('S1', 'Anthropic', 'F-36', '962a13a86277'), ('S1', 'Anthropic', '178', 'e396dfa8fea0'), ('S1', 'Anthropic', 'F-67', '0c5dc071a123'), ('S1', 'Anthropic', '39', '468b10f96530'), ('S1', 'Anthropic', '39', '1b8db1059125'), ('S1', 'Anthropic', '177', 'a732ca7cc660'), ('S5', 'Dario Amodei', '-', '473945eec4a7'), ('S5', 'Dario Amodei', '-', '9b8a7fbc7a69'), ('S6', 'Dario Amodei', '-', 'b311a2ad37ae'), ('S6', 'Dario Amodei', '-', '8c9117d5f15e'), ('S6', 'Dario Amodei', '-', '084fad06989a'), ('S5', 'Dario Amodei', '-', '503591332989'), ('S6', 'Dario Amodei', '-', 'bdb09ed29ae6'), ('S6', 'Dario Amodei', '-', '54ae364b546c'), ('S5', 'Dario Amodei', '-', '0816841ea2cd'), ('S1', 'Anthropic', '179', '34dbd014f21b'), ('S1', 'Anthropic', '179', '6de97f56b550'), ('S7', 'the committee', '3', 'd93891ad12fe'), ('S1', 'Anthropic', '7', '9bb0aaf10169'), ('S1', 'Anthropic', '179', 'e8c84fb3420f'), ('S1', 'Anthropic', '177', 'b3f15386b348'), ('S1', 'Anthropic', '39', '94dbe216c238'), ('S1', 'Anthropic', '39', 'c61305f35617')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_companys_own_total.tsv': [('Purchase commitments of more than a year, September 30, 2026', '313.8', '178', 'S1'), ('Operating leases that run already', '4.2', '178', 'S1'), ('Finance leases that run already', '2.0', '178', 'S1'), ('Contracts of a year or less, or that can be cancelled within one', '17.4', '178', 'S1'), ("Leases that haven't started yet", '451.2', '178', 'S1'), ('Signed after September 30', '105.7', '178', 'S1'), ('Short contracts signed after September 30', '6.6', '178', 'S1'), ('Together, as the prospectus gives it', '900.9', '39', 'S1')], 'the_contracts_by_day.tsv': [('December 31, 2025', '54.6', '50.2', '', '104.8', 'S4'), ('June 30, 2026', '265.6', '321.4', '', '587.0', 'S2'), ('September 30, 2026', '313.8', '451.2', '', '765.0', 'S1'), ('November 18, 2026', '313.8', '451.2', '105.7', '870.7', 'S1')], 'who_gets_the_money.tsv': [("Broadcom, leases for equipment with Google's chips", '161.2 without interest', 'lease', '180', 'S1'), ('Google', 'at least 121.3', 'least sum', '178', 'S1'), ('Google, more computing, as Anthropic estimates it', '125 to 150', 'estimate', '179', 'S1'), ("SpaceXAI, Nvidia's chips", 'up to 120.5', 'upper limit', '179', 'S1'), ('Amazon', 'at least 110.0', 'least sum', '179', 'S1'), ('Microsoft', '47.2 to 49.2', 'least sum and upper limit', '178', 'S1'), ("Nscale, Nvidia's chips", 'up to 44.6', 'upper limit', '179', 'S1'), ("Lambda, Nvidia's chips", '41.3', 'sum', '179', 'S1'), ('AMD, no fixed sum', 'more than 20.0 expected', 'estimate', '179', 'S1')]}
SHOWN={'the_companys_own_total.tsv': ['billion_dollars', 'page', 'source_id'], 'the_contracts_by_day.tsv': ['day', 'purchase_commitments_billion_dollars', 'leases_not_yet_started_billion_dollars', 'sum_billion_dollars'], 'who_gets_the_money.tsv': ['who', 'billion_dollars', 'page', 'source_id']}
# files with their hashes
DATA={'data/recount.py': '0b581f31f043bc0ba28af5df41397d653ca732be4c8df9379e4fb28e89552900'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(7)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(30)] or any(z['source_id'] not in AD for z in Q): bad('ids')
    if [(z['source_id'],z['who'],z['page'],hashlib.sha256(z['words'].encode()).hexdigest()[:12]) for z in Q]!=PLACES: bad('who, the page, or the words of a quotation')
    for n,W in TABLES.items():
        G=rows('tables/'+n)
        if [tuple(r.values()) for r in G]!=W: bad('tables/'+n)
        for r in G:
            for c in SHOWN[n]:
                if norm(r[c]) not in norm(Y): bad('tables/'+n+': not on the page: '+r[c][:60])
    if sorted(p.name for p in (O/'tables').iterdir())!=sorted(list(TABLES)+['quotations.tsv']): bad('the list of tables')
    for n,x in DATA.items():
        if hashlib.sha256((O/n).read_bytes()).hexdigest()!=x: bad('changed: '+n)
    pass
except (KeyError,ValueError,IndexError,TypeError,StopIteration,OSError) as x: bad('a cell: '+repr(x)[:90])
for z in Q:
    if z['words'] not in Y: bad(z['id']+' does not stand on the page')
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
        def read(i):  # {page: text}; '-' is the whole paper
            b=G[i].read_bytes()
            if b[:4]==b'%PDF':
                r=subprocess.run(['pdftotext','-raw',str(G[i]),'-'],capture_output=True,check=True).stdout.decode('utf-8','replace').split('\f')
                d={str(k+1):norm(x) for k,x in enumerate(r)}; d['-']=norm(''.join(r)); return d
            t=b.decode('utf-8','replace')
            if b[:1]==b'{':
                out=[]
                def walk(o):
                    if isinstance(o,dict): [out.append(v) if k=='text' and isinstance(v,str) else walk(v) for k,v in o.items()]
                    elif isinstance(o,list): [walk(v) for v in o]
                walk(json.loads(t)); return {'-':norm(' '.join(out))}
            s=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style)\b.*?</\1>',' ',t)))); d={'-':norm(s)}
            m=[(x.start(),x[1]) for x in re.finditer(r'(\d{1,3}) Table of Contents',s)]
            if len(m)>200:  # the prospectus: a page's number stands before the page
                for k,(a,q) in enumerate(m): d[q]=d.get(q,'')+norm(s[a:m[k+1][0] if k+1<len(m) else None])
            return d
        R={i:read(i) for i in G}
        for z in Q:
            d=R[z['source_id']]; a=z['page'].split('-') if z['page']!='-' else ['-']; where=''.join(d.get(str(k),'') for k in range(int(a[0]),int(a[-1])+1)) if a[0].isdigit() else d['-']
            if norm(z['words']) not in where: bad(z['id']+' is not in the copy of '+z['source_id']+' as the table says')
        print(len(Q),'quotations looked up in',len(S),'papers')
     except (KeyError,ValueError,TypeError,IndexError,AttributeError,OSError,subprocess.SubprocessError) as x: bad('a paper: '+repr(x)[:120])
print(len(Q),'quotations,',len(TABLES),'other tables,',len(S),'sources')
for x in F[:30]: print('FAULT',x)
print('count: FAIL' if F else 'count: PASS'); sys.exit(1 if F else 0)
