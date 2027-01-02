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
README=['# In 2023 Holden Karnofsky wrote down a question for AI companies that say they act for humanity. He works at Anthropic now, and this is what its prospectus says about safety and commercial success', '| Day | Who | Where | Words |', '| February 20, 2023 | Holden Karnofsky | [his blog', '| November 18, 2026 | Anthropic | [its prospectus, page 251', '## The question', "Holden Karnofsky was the head of Open Philanthropy, a big donor of AI safety that's called Coefficient Giving now. [He writes", 'about himself:', 'On February 20, 2023 he published [a post on his blog', ', "What AI companies can do today to help with the most important century". Near the end he writes:', "His next sentence is an example, and it's about safety:", 'He told his readers in the first footnote what he had to do with these companies:', 'Since January 2025 he works at Anthropic himself. [Its prospectus', 'says so on page 293:', '## What the prospectus says', "On November 18, 2026 Anthropic's prospectus came out, the paper for the people who buy its stock. On page 251 it speaks of what Anthropic does as a public benefit corporation, a PBC:", 'And this is the next sentence:', "The prospectus doesn't speak of his question. Whether it fits is for the reader.", '## What Anthropic says in public', 'On February 12, 2026 [Anthropic wrote', 'about the rules for AI that it wants:', '## In January 2023', 'A month before the question, on January 25, 2023, Karnofsky wrote [another post', '. In it he says how he feels about people from AI companies who think that both goals are the same:', 'What he wants from AI companies stands in brackets behind it:', '## Governments and lobbyists', 'In the post of February he also writes:', "This page rests on that sentence, not on the future piece.", 'In the reports to Congress for the first quarter of 2025, when he started there, Anthropic and the firms it hired named 7 people as its lobbyists. In those for the third quarter of 2026 it was 42. [Here is every name', ', and [here are all quarters', '| Reports for the | People named |', '| first quarter of 2025 | 7 |', '| third quarter of 2026 | 42 |', 'These are people named in the reports, at Anthropic and at the firms it hired.', '## What speaks for Karnofsky and Anthropic', '- **He told his readers about his wife himself,** in the post with the question.', "- **In that post he doesn't say that a company shouldn't earn money.** He writes there:", '- **Anthropic is built the way that he recommended.** In the post he says that a company can become a public benefit corporation, and Anthropic is one:', '- **Anthropic says "to date" and "generally",** and that it may decide against its own profit.', "- **Anthropic gives a reason why its rules aren't for itself:** they bring more scrutiny.", "- **Safety that's also good business is still safety.**", "- **He asked people not to simply trust him.** That's on [another page of ours", '## What is in this folder', '- **The tables:** [the question and the prospectus', ', [the count', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this. Please read them yourself.', '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py FOLDER', 'The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder, counts the names in the lobbying reports again and looks up both sentences with the ones behind them. Its last line is `recount: PASS`.']
LIMITS=['# What this page does not show', "- **That the prospectus answers his question.** It doesn't mention it. We put the two next to each other.", "- **That Karnofsky changed his mind.** We don't know what he thinks about it today.", '- **That he took the job for the money.**', '- **That Anthropic says safety and profit are the same.** It says that they have generally gone together so far.', "- **That Anthropic's safety work is only for sale.**", "- **What his wife's shares are worth.** That's on another page.", '- **That he has anything to do with the lobbyists.**', "- **How many people work for Anthropic in Washington.** The count is of people named in federal reports. Lobbyists in the states aren't in it.", "- **What the future piece on governments says.** This page has only its announcement."]
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'Holden Karnofsky', '-', '003e7ae8902a'), ('S1', 'Holden Karnofsky', '-', '46f9893a7a97'), ('S1', 'Holden Karnofsky', '-', 'c9c062662b19'), ('S3', 'Anthropic', '293', '672b751a1416'), ('S3', 'Anthropic', '251', '7606041d946c'), ('S3', 'Anthropic', '251', '0ade5e1a4f0b'), ('S4', 'Anthropic', '-', 'f210c6a5574d'), ('S4', 'Anthropic', '-', '75f92580f989'), ('S2', 'Holden Karnofsky', '-', 'dbf6dd13009b'), ('S2', 'Holden Karnofsky', '-', 'c6fcb79e2401'), ('S1', 'Holden Karnofsky', '-', 'f284645f77d5'), ('S1', 'Holden Karnofsky', '-', 'a9d0e4d5777d'), ('S1', 'Holden Karnofsky', '-', 'e3b51e70dceb'), ('S7', 'Holden Karnofsky', '-', 'ab00c8838a6f')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_count.tsv': [('first quarter of 2025', '7', 'S5'), ('third quarter of 2026', '42', 'S5')], 'the_question_and_the_answer.tsv': [('February 20, 2023', 'Holden Karnofsky', 'his blog', 'When an AI company presents some decision as being for the benefit of humanity, I often ask myself, "Could this same decision be justified by just wanting to commercialize successfully?"', 'S1'), ('November 18, 2026', 'Anthropic', 'its prospectus, page 251', "To date, we have found that the safety and societal benefit of AI and consideration of the best interests of all key stakeholder groups have generally aligned with our long-term commercial success and stockholders' long-term monetary interests.", 'S3')]}
SHOWN={'the_count.tsv': ['quarter', 'people_named'], 'the_question_and_the_answer.tsv': ['day', 'who', 'where', 'words']}
# files with their hashes
DATA={'data/recount.py': '7fea80805ba5bd0e364e7ae78dc200a82e2a19733dce6eb0c9cd8890d9864922'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(7)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(14)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
        if a not in AD.values() and a not in ['https://github.com/kevinnbass/ai-safety-nonprofits-funding-record/tree/main/figures/holden_karnofsky_on_trusting_ai_companies']: bad('address '+a)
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
