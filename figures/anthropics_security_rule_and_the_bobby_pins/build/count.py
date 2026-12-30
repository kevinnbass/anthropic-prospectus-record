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
README=['# A man who led a safety team at Anthropic swears that its CEO wrote that its security "is being held together with bobby pins and duct tape"', '| Day | Who | Where | Words |', "| filed December 16, 2026 | Dario Amodei, as Mrinank Sharma swears | [the states' motion, page 46, footnote 242", '| even ASL-3 security is being held together with bobby pins and duct tape . . . we barely managed to achieve ASL-3 security under an interpretation that resolved a number of ambiguities in the ASL-3 standard in the direction of easier to meet. |', '| March 31, 2025 | Anthropic | [its rule, version 2.1, footnote 11, before the change', '| May 14, 2025 | Anthropic | [its rule, version 2.2, footnote 11, after the change', '| May 14, 2025 | Anthropic | [the same version, footnote 16, on unclear places', '## The sworn statement', 'Mrinank Sharma worked at Anthropic. [He writes', 'In [his letter to his colleagues', ', which he put online in February 2026:', 'In December 2026 he published parts of a sworn statement:', 'This is the part with the bobby pins, with the sentences around it:', 'The three dots in the middle are his. He gives no date for the document. The four states that sued have the same sentence in [their motion', ', in footnote 242 on its page 46. There it\'s an "internal email", with him it\'s an "internal document":', 'In the motion the statement is Exhibit 14. In the filed statement of 24 pages', '## The rule for the security, before and after', 'Anthropic calls its rule the Responsible Scaling Policy. ASL-3 is a level of protection in it. [Version 2.1', 'of March 31, 2025, footnote 11:', '[Version 2.2', 'of May 14, 2025, the same footnote:', '[On its website', 'Anthropic wrote:', 'And in the list of changes it gave the reason:', 'Eight days later, on May 22, 2025, [Anthropic told the world', 'that the protection was on:', '## Who decided what an unclear rule means', 'Both versions of 2025 have this footnote, number 16:', 'And on whether the protection is good enough, in version 2.2:', '## The rule of today', 'In February 2026 Anthropic wrote the rule new. [Version 3.4', 'of July 8, 2026 is the one of today. In its list of changes:', 'The two footnotes of 2025 aren\'t in it, and the words "ambiguous" and "basic insider risk" aren\'t, either. It has this among the duties of the Responsible Scaling Officer:', '## What speaks for Anthropic', '- **By its own reading it passed.** The sentence says "barely managed to achieve".', '- **It made the change public,** with a reason.', '- **It said in the announcement who isn\'t covered,** in footnote 6: "', '- **It wasn\'t sure yet that the new AI needed this protection.** "', '- **It named what it does:** "', '- **It disagrees with the lawsuit.** [CBS News', 'wrote on December 18, 2026: "', '" On the bobby pins Reuters wrote on December 28, 2026,', '- **In November 2026 it waited for better security.** Dario Amodei [wrote', '" And: "', '- **For AI that can do the work of whole research teams it recommends more to the whole industry today:** "', '" The people to be held back go "', '". For itself it says about these recommendations: "', '" Its own plan is to log all critical work on its AI and to have AI read the logs, for example for "', '## What Sharma says about himself', '## What the CEO wants from a law', 'On November 30, 2026 [he wrote', 'about one of two ways, the one he likes better:', '## The lawsuit', '[CBS News', 'on who sued whom:', '## What is in this folder', '- **The tables:** [the four passages', 'and [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this. Dario Amodei runs the company that made it. Please read the papers yourself.', '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py FOLDER', 'The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder, looks up the four passages with the words right before and behind them, counts the days between the change and the announcement, and looks for three words in the rule of today. Its last line is `recount: PASS`. Both need `pdftotext`.']
LIMITS=['# What this page does not show', "- **The document itself.** It isn't public. One man quotes it under oath, with a cut in the middle and without a date, and he says that it was a side note.", '- **The whole sworn statement.** We read the parts that Sharma put online and what the states quote.', '- **Who read the unclear places the easy way.** The sentence says "we". It doesn\'t say that Dario Amodei did it.', '- **That the change of May 14, 2025 is one of those unclear places.** Nobody says so.', '- **That Anthropic broke its rule.** Nobody with the power to decide that has said so.', '- **That anybody stole its AI.**', '- **That the change was a secret.** Anthropic put it on its website.', '- **How good the security is today.** The papers here are about 2025, apart from the rule of today.', '- **Who is right in the lawsuit.**']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S2', 'Mrinank Sharma', '-', 'bbf2eda34ae1'), ('S3', 'Mrinank Sharma', '-', 'c0cefe5fd7c8'), ('S2', 'Mrinank Sharma', '-', 'dbd9edf5a08b'), ('S2', 'Mrinank Sharma', '-', '372c6a99d557'), ('S2', 'Mrinank Sharma', '-', '7ec60a9b05ff'), ('S2', 'Mrinank Sharma', '-', 'e126a81ca6ac'), ('S2', 'Mrinank Sharma', '-', '67ac47d110c0'), ('S1', 'The four states', '50', '519dbb86a9dd'), ('S4', 'Anthropic', '13', 'a82cb5a57771'), ('S5', 'Anthropic', '13', '3386c1bc9b1b'), ('S5', 'Anthropic', '13', 'a980e01fabc6'), ('S5', 'Anthropic', '13', '10626b80f8d5'), ('S7', 'Anthropic', '-', '11c22a60eeb1'), ('S5', 'Anthropic', '23', 'e4da38d0bfd4'), ('S8', 'Anthropic', '-', '9bb17c1fb690'), ('S8', 'Anthropic', '-', '2f7c1c65b817'), ('S5', 'Anthropic', '16', '3074c4517b40'), ('S5', 'Anthropic', '14', '779e6ecb514b'), ('S6', 'Anthropic', '20', '8dcdca5253fa'), ('S6', 'Anthropic', '16', 'e756c1c319f5'), ('S6', 'Anthropic', '9', '89645c3d8ac5'), ('S6', 'Anthropic', '9', 'fb92c694df07'), ('S6', 'Anthropic', '4', 'e02e7f734d60'), ('S6', 'Anthropic', '9', '2c5046773c2c'), ('S8', 'Anthropic', '-', '6edb8b829f10'), ('S8', 'Anthropic', '-', 'e1cf4b55386e'), ('S8', 'Anthropic', '-', '823b3d822599'), ('S9', 'CBS News', '-', '6a3bf65dbcc9'), ('S10', 'Dario Amodei', '-', '54ae364b546c'), ('S10', 'Dario Amodei', '-', '7b1ef8a1fc66'), ('S2', 'Mrinank Sharma', '-', '2d18a24e083f'), ('S2', 'Mrinank Sharma', '-', '88a95e044b61'), ('S10', 'Dario Amodei', '-', '6f4b57408eee'), ('S9', 'CBS News', '-', '482a04eb270c')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'what_they_wrote.tsv': [('filed December 16, 2026', 'Dario Amodei, as Mrinank Sharma swears', "the states' motion, page 46, footnote 242", 'even ASL-3 security is being held together with bobby pins and duct tape . . . we barely managed to achieve ASL-3 security under an interpretation that resolved a number of ambiguities in the ASL-3 standard in the direction of easier to meet.', 'S1'), ('March 31, 2025', 'Anthropic', 'its rule, version 2.1, footnote 11, before the change', 'We will implement robust insider risk controls to mitigate most insider risk, but consider mitigating risks from highly sophisticated state-compromised insiders to be out of scope for ASL-3.', 'S4'), ('May 14, 2025', 'Anthropic', 'its rule, version 2.2, footnote 11, after the change', 'We will implement robust controls to mitigate basic insider risk, but consider mitigating risks from sophisticated or state-compromised insiders to be out of scope for ASL-3.', 'S5'), ('May 14, 2025', 'Anthropic', 'the same version, footnote 16, on unclear places', "In cases where this policy is unintentionally ambiguous, we will act in accordance with the Responsible Scaling Officer or CEO's judgment, and aim to clarify the ambiguity in the next policy update.", 'S5')]}
SHOWN={'what_they_wrote.tsv': ['day', 'who', 'where', 'words']}
# files with their hashes
DATA={'data/recount.py': '689c1c689e942d0d5ee61c594dcc4e0c5c518112a4d913efe7193f2484caa931'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(10)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(34)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
        if a not in AD.values() and a not in ['https://wtaq.com/2026/12/28/former-openai-anthropic-researchers-detail-effort-to-lower-safety-standards-court-documents-show/']: bad('address '+a)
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
