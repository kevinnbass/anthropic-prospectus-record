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
README=["# Anthropic has a fund for the public good, worth about $133 billion. Four people are supposed to run it: the CEO, his sister, another founder, and the chair of the trust that's supposed to hold the company to account", "The chair is Dr. Neil Shah, called Buddy. The trust is the Long-Term Benefit Trust. Anthropic's own board picked its first members in 2023, and the CEO and his sister sat on that board.", '## The fund', '[The prospectus', ', page 149:', '| What | Number |', '| shares given to the fund | 846,840,960 |', '| price at the close of December 24, 2026 | $157.05 |', '| the fund on that day | $132,996,372,768 |', '| that is | $133.00 billion |', 'The price is from [companiesmarketcap.com', '. When Anthropic sold its first shares to the public in November, one cost $83.00. So the sum goes up and down with the price. More can come on top: "', '". The board decides on that each time.', '## Who decides where it goes', 'The same page:', 'Dario Amodei is the CEO, Daniela Amodei is the president and chairs the board, and Jack Clark is one of the founders. So for now the board decides. The four take over once the board has approved the rules for the fund.', '## Who picked the chair of the trust', '[Anthropic', 'on September 19, 2023, in the list of the first trustees: "', '" And under it:', 'The two Amodeis were on that board, page 262 and page 256 of the prospectus:', 'No paper says how each of them voted, or that the board made him the chair. And it isn\'t done that way any more: "', '" The prospectus, page 253:', '## What the trust is there for', 'It picks most of the board, page 252: "', '". The CEO and his sister aren\'t among those. The stockholders elect them. And for one of the trust\'s seats a committee of the board has a say.', 'In October 2026 Anthropic brought out its first [Public Benefit Report', '. It ends with two pages from the trust, 17 and 18. "', '", it says there. It calls itself "', '". And:', 'It\'s signed "', "## What the report doesn't say", 'That Shah is supposed to be one of the four managers. Claude searched the whole report, 20 pages:', '| Words | Times in the report |', '| Public Benefit Fund | 0 |', '| manager | 0 |', '| wholly owned | 0 |', '| Shah | 1 |', '| Benefit Trust | 6 |', 'The trust does say something about its own part, on another point: "', '## The days', '| Day | What |', '| June 2023 | Neil Shah becomes a trustee and the chair ([source', '| September 19, 2023 | Anthropic writes that its board chose the first trustees ([source', '| October 18, 2026 | Anthropic announces the fund, a "wholly owned entity" ([source', '| October 21, 2026 | the file of the report with the letter that Shah signed is made ([source', '| October 26, 2026 | the first public filing names the four managers ([source', '| November 18, 2026 | the prospectus has the same four names ([source', '[The filing of October 26', 'has the sentence already: "', '". So it came out about five days after the report. No paper says when he was asked.', 'On October 18 Anthropic called the fund "', '". The trust\'s letter calls it "a separate entity". The prospectus calls it "our wholly owned subsidiary".', "## Shah's work, and who pays him for this one", 'Page 253:', 'He runs the Clinton Health Access Initiative. "', 'Pages 254 and 255: "', '" On top of that he "', '". That\'s $425,000 a year. Anthropic pays for the trust:', '| Year | Anthropic paid the trust |', '| 2023 | $2,716,750 |', '| 2024 | $0 |', '| 2025 | $906,089 |', '| January to September 2026 | $8,425,213 |', '## What speaks for Anthropic and for Shah', '- **He can\'t own the stock,** and his pay doesn\'t hang on what he does. Page 255: "', '- **He knows how to give money away.** It was his job at GiveWell.', '- **The trust picks its own people today,** and three other trustees sit next to him.', '- **The board can still write strict rules for the fund.** Anthropic promised: "', '- **The letter isn\'t soft.** It says that the work "still lags behind the company\'s ambitions".', '- **None of it is for politics.** "', "- **Anthropic told all of this itself.** It's in its filing and on its website.", '- **Somebody has to pick the first members of a new trust.**', '- **The tables:** [the fund', ', [the days', ', [what the trust got', ', [the search', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this. The fund, the trust and Claude all belong to the same story. Please open page 149 and page 253 yourself.', '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py', 'The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one multiplies the shares by the price again. With the folder of your copies behind it, it also counts the words in the report. Its last line is `recount: PASS`.']
LIMITS=['# What this page does not show', '- **That Shah runs the fund already.** The board decides for now.', '- **That he gains anything from it.** His pay for the trust is a fixed sum, and he may not own the stock.', '- **That he kept it back,** or knew it when he signed the letter. No paper says when he was asked.', "- **That the CEO picked him.** The board did, and two of its members were the CEO and his sister. We don't know how each one voted.", '- **That the company picks the trustees alone.** The trustees vote. The prospectus says that both sides work together on it.', '- **That the trust controls the fund,** or picks the CEO.', "- **What the rules of the fund will be.** They weren't out on December 25, 2026, as far as we found.", '- **What the stock could be sold for.** The sum is shares times price. Selling that many would move the price.', '- **Where the money will go.** The prospectus names nonprofits, research and programs for poorer communities in general.', '- **That this is against a law.** We say nothing on that.']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'the prospectus', '149', '70a99fe2763e'), ('S1', 'the prospectus', '149', '6fed8eef16bf'), ('S1', 'the prospectus', '149', '5804bfc05de0'), ('S1', 'the prospectus', '149', 'b6b1e21479af'), ('S1', 'the prospectus', '252', 'd29961189c9a'), ('S1', 'the prospectus', '253', '472232625fd7'), ('S1', 'the prospectus', '253', '3ef19efacd5b'), ('S1', 'the prospectus', '253', '8b70bb4c87fd'), ('S1', 'the prospectus', '253', 'fcdcc633e050'), ('S1', 'the prospectus', '253', 'd9bfcfa65353'), ('S1', 'the prospectus', '254', 'f4302510c7f8'), ('S1', 'the prospectus', '255', '030b0f5e6aa4'), ('S1', 'the prospectus', '255', '24bbaa020362'), ('S1', 'the prospectus', '262', '727c15c97de7'), ('S1', 'the prospectus', '256', '7023ce90f734'), ('S2', 'the filing of October 26', '144', '64f3227bb49c'), ('S3', 'Anthropic in 2023', '-', 'b9b5dfaa5bd7'), ('S3', 'Anthropic in 2023', '-', 'a38aaa3f8ac7'), ('S3', 'Anthropic in 2023', '-', '33c4c9c841af'), ('S4', 'Anthropic, October 18', '-', 'd2de0089f81c'), ('S4', 'Anthropic, October 18', '-', 'd43ead3842ee'), ('S4', 'Anthropic, October 18', '-', 'ef316b0c974a'), ('S5', 'the trust, in the report', '17', 'cee3651356be'), ('S5', 'the trust, in the report', '17', 'deeded7a0c5b'), ('S5', 'the trust, in the report', '17', 'd440a1accbb5'), ('S5', 'the trust, in the report', '17', 'ef76b457403b'), ('S5', 'the trust, in the report', '17', '646fcff8e5da'), ('S5', 'the trust, in the report', '18', 'bee3102f1ec7'), ('S5', 'the trust, in the report', '18', '46920187d4e8')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'paid_to_the_trust.tsv': [('2023', '$2,716,750'), ('2024', '$0'), ('2025', '$906,089'), ('January to September 2026', '$8,425,213')], 'the_days.tsv': [('June 2023', 'Neil Shah becomes a trustee and the chair', 'S1'), ('September 19, 2023', 'Anthropic writes that its board chose the first trustees', 'S3'), ('October 18, 2026', 'Anthropic announces the fund, a "wholly owned entity"', 'S4'), ('October 21, 2026', 'the file of the report with the letter that Shah signed is made', 'S5'), ('October 26, 2026', 'the first public filing names the four managers', 'S2'), ('November 18, 2026', 'the prospectus has the same four names', 'S1')], 'the_fund.tsv': [('shares given to the fund', '846,840,960', 'S1'), ('price at the close of December 24, 2026', '$157.05', 'S6'), ('the fund on that day', '$132,996,372,768', 'our sum'), ('that is', '$133.00 billion', 'our sum')], 'the_search.tsv': [('Public Benefit Fund', '0'), ('manager', '0'), ('wholly owned', '0'), ('Shah', '1'), ('Benefit Trust', '6')]}
SHOWN={'paid_to_the_trust.tsv': ['year', 'dollars'], 'the_days.tsv': ['day', 'what'], 'the_fund.tsv': ['what', 'number'], 'the_search.tsv': ['words', 'times_in_the_report']}
# files with their hashes
DATA={'data/recount.py': 'd6e5d096e30b9dd1484e41fa66680a97a32757dbee8e676c830b4b665362a1f7'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(6)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(29)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
