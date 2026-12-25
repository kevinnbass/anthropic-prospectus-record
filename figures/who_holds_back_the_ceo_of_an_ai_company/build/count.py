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
README=["# Anthropic wrote that an AI company this far along should have controls that hold back even its CEO. It says that it doesn't meet its own list yet", '| Day | Who | Where | Words |', '| July 8, 2026 | Anthropic | [its rule for dangerous AI, version 3.4, page 9, for the whole industry', '| December 10, 2026 | Anthropic | [its report on Model 7, page 4, on the whole list', '| July 8, 2026 | Anthropic | [its rule, version 3.4, page 4', '| January 2026 | Dario Amodei | [his essay The Adolescence of Technology', '## The list', "Anthropic's rule for dangerous AI is called the Responsible Scaling Policy. [Version 3.4", ', in force since July 8, 2026, has a table with two columns: what Anthropic plans for itself, and what it recommends to the whole industry. One line of it is about an AI that speeds up the building of the next AI a lot. In the second column stands for that line (page 9):', 'The same sentences stood already in [version 3.0', 'of February 24, 2026, when Anthropic wrote the rule new.', '## The day when it said that its AI is that strong', 'On December 10, 2026 Anthropic published [a report on a model', 'that it calls Model 7. By the report it "', '". And:', 'About the list for the industry it says on page 4:', 'And on page 31:', 'The model isn\'t for sale (page 35): "', '## What Anthropic promises about the list', 'In version 3.4, page 4:', '## What it plans for itself on insiders', 'In the first column, for the same line (pages 8 and 9), it says that it will collect the logs of all critical work on its AI and have an AI look through them, among other things for:', 'By the report of December the part of this plan about security is done. Of the part about the AI itself it says: "', '" Inside the company Model 7 now runs only on specially secured computers:', 'In August 2026 Anthropic had written [in its big risk report', ', on the protection against theft (page 177), that "', '" and "', 'By its note 90 on that page such insiders are people "', '## Who decides', 'In version 3.4, page 13, on the risk reports:', "There's an exception (page 14). When a decision rests in large part on the argument that there's other dangerous AI out there anyway, more people have to say yes:", '"LTBT" is the Long-Term Benefit Trust, "RSO" is the Responsible Scaling Officer.', '## What the CEO wrote', 'In January 2026 Dario Amodei wrote [an essay', 'on the dangers of AI. In the part on who could use AI to grab power he names China first, then democracies, then other countries, and then:', 'And one of his ideas against it:', '## What speaks for Anthropic', "- **It wrote the list itself,** and it says openly that it isn't there yet.", "- **The list is for everybody.** It guesses that the others don't meet it, either.", '- **It says that the new AI can\'t build AI all by itself:** "', '- **It has a board,** and the board hears about each risk report.', '- **It waited.** Dario Amodei wrote in November 2026: "', '" ([his essay', '- **It teaches Claude to say no to a grab for power, its own included.** [The rules for Claude', 'say: "', '- **Amodei wrote the warning himself,** and he wants AI companies to get a lot of scrutiny.', '## What is in this folder', '- **The tables:** [the four passages', 'and [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this. Dario Amodei runs the company that made it. Please read the papers yourself.', '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py FOLDER', 'The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder, looks up the four passages with the words right before and behind them, and counts how often the word CEO stands on the page with the list. Its last line is `recount: PASS`. Both need `pdftotext`.']
LIMITS=['# What this page does not show', '- **That Dario Amodei did anything wrong or plans to.**', "- **That nothing holds him back.** There's a board, there's the trust, and there's the law.", "- **That Anthropic says it of this one point.** It says that it doesn't meet the recommendations as a whole. It doesn't go through them one by one.", '- **That the rule forbids controls on the CEO,** or that Anthropic has none. We found no word on it in the parts on its own plans.', "- **That Anthropic broke its rule.** The list is a recommendation, and it writes that it can't commit to it alone.", '- **That other AI companies are further.**', "- **That the sentence of August 2026 is about the new AI.** It's about the protection against theft, and it's older than the report on Model 7."]
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'Anthropic', '9', '89645c3d8ac5'), ('S1', 'Anthropic', '9', 'f2be37370231'), ('S1', 'Anthropic', '9', 'c5308a02edab'), ('S3', 'Anthropic', '3', 'bfcdfb6b013f'), ('S3', 'Anthropic', '3', 'e08c3611bc37'), ('S3', 'Anthropic', '4', '6f6573d38f2c'), ('S3', 'Anthropic', '4', '35ede0e32605'), ('S3', 'Anthropic', '31', '3fcaf0867a01'), ('S3', 'Anthropic', '31', '7f2d9e3748f7'), ('S3', 'Anthropic', '35', 'd2cdd99579b7'), ('S1', 'Anthropic', '4', '2677f859531d'), ('S1', 'Anthropic', '4', '233e54ccfaa7'), ('S1', 'Anthropic', '9', '2c5046773c2c'), ('S3', 'Anthropic', '26', '8ab9449f6653'), ('S3', 'Anthropic', '21', 'ba83ceb23bbe'), ('S4', 'Anthropic', '177', 'b0f8d05574cf'), ('S4', 'Anthropic', '177', '02768d8436b3'), ('S4', 'Anthropic', '177', '4c345ce95381'), ('S4', 'Anthropic', '177', '3c820a9468e9'), ('S1', 'Anthropic', '13', 'e96842230eb0'), ('S1', 'Anthropic', '13', '6b90178761af'), ('S1', 'Anthropic', '14', '5570d64eda65'), ('S5', 'Dario Amodei', '-', '8d0e75bf7b5f'), ('S5', 'Dario Amodei', '-', '4f4e9b289596'), ('S5', 'Dario Amodei', '-', 'ec86e8097ff7'), ('S3', 'Anthropic', '3', 'a3fcf08f6a6d'), ('S6', 'Dario Amodei', '-', '54ae364b546c'), ('S7', 'Anthropic', '-', '20a6f6543039')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'what_they_wrote.tsv': [('July 8, 2026', 'Anthropic', 'its rule for dangerous AI, version 3.4, page 9, for the whole industry', "This will likely require an internal Usage Policy and strong internal compartmentalization, controls and/or monitoring to restrict the ability of employees and contractors (up to and including the company's CEO as well as its most privileged technical employees) to circumvent the Usage Policy.", 'S1'), ('December 10, 2026', 'Anthropic', 'its report on Model 7, page 4, on the whole list', 'We do not yet meet these recommendations.', 'S3'), ('July 8, 2026', 'Anthropic', 'its rule, version 3.4, page 4', 'In particular, we cannot unilaterally and unconditionally commit to staying in line with the industry-wide recommendations in the right column.', 'S1'), ('January 2026', 'Dario Amodei', 'his essay The Adolescence of Technology', 'It is somewhat awkward to say this as the CEO of an AI company, but I think the next tier of risk is actually AI companies themselves.', 'S5')]}
SHOWN={'what_they_wrote.tsv': ['day', 'who', 'where', 'words']}
# files with their hashes
DATA={'data/recount.py': 'b92223936c41f2ac43c6e97a002e33960268125f490cbaf1377cb657190601e8'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(7)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(28)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
