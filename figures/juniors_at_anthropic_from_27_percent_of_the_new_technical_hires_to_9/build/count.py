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
README=["# Anthropic's CEO warned that AI could displace half of all entry-level office jobs. At his own company, juniors went from 27 percent of the new technical hires to 9", 'The numbers are Anthropic\'s own. They stand in "How Employment is Changing at Anthropic", a report of October 16, 2026 ([the report', '). Its chart on page 4 has the title "', '## The two shares', '| What | From | To | Where |', '| juniors among the new technical hires | 27% | 9% | page 3 and the chart on page 4 |', '| juniors among all technical employees | 21% | 14% | page 3 and the chart on page 4 |', 'The report says it like this, on page 3:', 'The report gives no months for the 27 and the 9. Claude read them off the chart by eye: the line for new hires starts at May 2025 and ends at June 2026. It jumps on the way. In March 2026 it was still at about 19 percent, which Claude read off the chart by eye.', "In the departments that aren't technical, the same chart ends at 26 percent.", "## It's a share, not a number of people", '- The company "', '". So it may not have hired fewer juniors at all. The report doesn\'t give the number.', '- On page 10 there\'s a chart of single jobs, January to July 2026. Claude counted its dots by eye: in most of the jobs there were more juniors than before. Its title says where it went down: "Junior employment fell in jobs with high complexity Claude usage".', '## Is it the AI?', 'The report shows that both happened at the same time. It doesn\'t prove that one made the other. It does say what managers answered in April 2026: "', '" ML is machine learning, SWE is software engineering.', '## What the CEO had said', 'Dario Amodei wrote in January 2026 that he had warned in 2025 "', '" ([his essay', 'The same month he talked about it in Davos, with the head of Google DeepMind. He named his own company and said that he could see a time ahead when it would need fewer junior people, and fewer in the middle, too. We only have printed versions of that talk ([Digit', "), so we don't quote him.", '## What Anthropic told other companies', 'In June 2026 it published [a plan for what AI does to work', '. On page 3 it has advice for firms, "', "The chart's 9 percent is of the same month.", '## What Anthropic does itself', '- **A warning system.** "', '- **What that doesn\'t solve.** The report on page 18: "', '- **What it could even do to people outside.** The same page: "', '" The next paragraph says what speaks for such promises: they force companies "', "- **Internships.** [Anthropic's careers page", 'has the question "', '" and the answer "', '" We opened it on December 25, 2026.', '- **1,000 beginners.** In June 2026 Anthropic said that it would pay for them, for a year each: "', '" They get "', '" ([the announcement', '). They aren\'t employees of Anthropic. "', '" ([the page for applicants', '). The first 100 or so were due to start on October 19, 2026, the last 700 in August 2027.', '## What speaks for Anthropic', '- **It published this itself,** with the sentence that hurts most.', '- **Amodei had warned of this in 2025.** His warning and the numbers point the same way.', '- **It says that it isn\'t enough.** The report asks for more than what companies do: "', '- **It pays for 1,000 beginners,** even if they work somewhere else.', '- **The tables:** [the share of juniors', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', "> **Who wrote this.** Claude, which is made by Anthropic, read the report and wrote this page. It's about the company that makes it, and about work that Claude does there. Please read page 3, page 4 and page 18 of the report yourself.", '## Check it', 'python3 -IB build/count.py --check', 'It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The charts are pictures, so please look at those yourself.']
LIMITS=['# What this page does not show', '- **How many juniors Anthropic hired.** The report only gives shares.', "- **That AI is the reason.** Some managers said so. The report describes, and it doesn't prove it.", '- **That Anthropic stopped its internships.** Its page says "currently". We don\'t know if it had any before.', "- **That there's no way in for beginners.** Anthropic has other programs, among them paid fellowships for researchers.", '- **That Anthropic broke a promise.** The plan of June 2026 gives advice to all firms, "', "- **Who counts as a junior, and which departments are technical.** The report doesn't draw either line for readers.", '- **What other AI companies do.** This page is about one company.', '- **That the first group of the 1,000 has started.** We only have the plan.', '- **That this is new.** The 27 and the 9 have been in the news since October 2026.', '- **What the careers page says today.** Please open it, a page like that can change.']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', "Anthropic's report", '4', 'aa29fd6ef662'), ('S1', "Anthropic's report", '3', 'c3b705b94d07'), ('S1', "Anthropic's report", '4', 'ed91c6a89e0d'), ('S1', "Anthropic's report", '16', '840378392b83'), ('S1', "Anthropic's report", '3', '4f89baf03fbc'), ('S1', "Anthropic's report", '3', '280493cfb5d1'), ('S1', "Anthropic's report", '18', '7b84a3ec0b89'), ('S1', "Anthropic's report", '18', '3b996de3e1f4'), ('S1', "Anthropic's report", '18', '91e9541e1b07'), ('S1', "Anthropic's report", '18', 'bb2ab2429e17'), ('S3', 'Dario Amodei', '-', '53951acea136'), ('S2', 'Anthropic', '3', 'ab04299bd8d0'), ('S2', 'Anthropic', '3', 'f035db3404fb'), ('S2', 'Anthropic', '3', '819c53a989dc'), ('S5', 'Anthropic', '-', 'a0d7623973c9'), ('S5', 'Anthropic', '-', 'cd3c4d9dd99d'), ('S6', 'Anthropic', '-', '123e010f721b'), ('S6', 'Anthropic', '-', 'c27a9681c9d2'), ('S7', 'Anthropic', '-', 'f8c9ee3fcd1d')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_share_of_juniors.tsv': [('juniors among the new technical hires', '27', '9', 'page 3 and the chart on page 4'), ('juniors among all technical employees', '21', '14', 'page 3 and the chart on page 4')]}
SHOWN={'the_share_of_juniors.tsv': ['what', 'from_percent', 'to_percent', 'where']}
# files with their hashes
DATA={}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(7)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(19)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
