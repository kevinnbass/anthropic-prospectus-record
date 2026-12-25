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
README=["# Anthropic says that an AI inside the company has crossed its own line for AI that speeds up AI. Its rule makes it wait there in two cases, and both depend on the other companies. It says that it's in neither", 'Anthropic makes the AI Claude. It has a rule for itself, the [Responsible Scaling Policy', '. On December 10, 2026 it published [a report', 'on one line in that rule.', '## The line', '- **In the rule\'s words** (page 8): "', '". AI itself is one of these fields, and for now Anthropic only tests for that one.', '- **How much is that?** There are two ways to cross it (page 9). One is an AI that could stand in for all of Anthropic\'s researchers and research engineers at a fair price. The other is AI progress at about double the speed that is likely due to AI doing the research. The report, page 31: "', '- **The AI that crossed it** is called Model 7. Page 3: "', '" Page 33: "', '- **It\'s only used inside the company.** Page 35: "', '- **It doesn\'t build AI all by itself.** Page 3: "', '## From "low" to "uncertain"', 'Page 3 of the report: "', '" And: "', '## When does the rule make it wait?', 'The rule has a part called "Commitments Related to Competitors", on page 17. "Highly capable" means an AI that has crossed this line (page 14): "', '| Case | Does Anthropic have to wait? |', '| **If nobody else is close** | It has to wait. |', "| **If all the others can show they're safe** | It has to wait. |", "| **If one is close and can't show it's safe** | It doesn't have to. |", "The third line is what follows from the first two. The rule doesn't print it. These are the two cases, whole:", '- **Case one, Anthropic is ahead:** "', '" Then: "', '- **Case two, the others are safe:** "', '" Then: "', 'In both cases the wait ends once Anthropic has done what the case asks for. There\'s a third case, for a single safety measure that a competitor has and Anthropic could copy. It brings no duty to wait: "', '## "Either of these scenarios"', 'In the report Anthropic holds itself against the two cases. Before it prints them, it says (page 33): "', '" Then, on page 34:', "So the rule doesn't make it wait.", '## What the older rules said', '- **2023, on the others.** [The first version', ', page 5, note 5, is about how the safety levels (ASL) are set: "', '- **2023, on a pause.** Page 2: "', '- **2023 had a way out, too,** for an emergency. Page 10: "', '- **This line wasn\'t in it yet.** It came in October 2024. The list of changes, page 18 of today\'s rule: "', '- **May 2025.** [Version 2.2', 'has a way out if another company goes ahead without protection. Note 17, on page 17 of the PDF: "', '- **February 2026.** Version 3.0 was, in Anthropic\'s words (page 20 of today\'s rule), a big change: "', '" All versions are on [its page', '- **What changed,** page 3 of today\'s rule: "', '## The list for everybody', 'Anthropic also wrote down what the whole industry should be able to show at this line. Pages 30 and 31 of the report have the list:', 'On its own work it says (page 4): "', '" And on the others (page 31): "', '## The law it proposed', 'In October 2026 [Politico reported', 'that Anthropic had taken a draft for an AI law to Congress. A spokesperson said: "', '" and "', '" [The public copy', 'has 37 pages and says "', '". We have [a page on it', '## What speaks for Anthropic', '- **It put off its next big training run by itself.** Page 20: "', '" Smaller work goes on: "', '- **It moved people to safety work.** Page 20: "', '- **It let an even newer model wait.** Anthropic wrote about it [on December 21, 2026', '" In these 14 days: "', '" It worked for the most part: "', '". When the two weeks were over the limits were gone. On one of them it says: "', '- **On December 10 it had stopped widening the use of Model 7 inside the company.** Its [second report', 'of that day, page 63: "', '" And: "', '" The RSO is its Responsible Scaling Officer. We don\'t know how it stands today.', '- **Bigger steps need a yes.** Page 4: "', '- **The rule leaves room to stop anyway.** Page 17: "', '- **It says openly why it changed the rule.** Page 3 of the rule: "', '## Others have written about this', '- **April 3, 2026,** Zvi Mowshowitz on [the rule', ', eight months before the report: "', '- **December 10, 2026,** [Magica', '- **December 16, 2026.** Zvi Mowshowitz [printed a question', 'that Shakeel Hashim put to Jack Clark, a co-founder of Anthropic: "', '" Clark\'s answer: "', '" And: "', '- **December 18, 2026,** Shakeel Hashim in [Transformer', ': Anthropic "', '- **The tables:** [the three cases', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read the rule, its older versions and the reports and wrote this page. All of it is about Anthropic. Please read them yourself, the addresses are here.', '## Check it', 'python3 -IB build/count.py --check', 'It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. That needs the program `pdftotext`.']
LIMITS=['# What this page does not show', '- **That Anthropic broke its rule.** Nothing here says so.', '- **That the rule tells it to go on.** The rule says when it has to wait. It gives no order to go on, and it says that Anthropic may stop in other cases, too.', '- **That it stopped nothing.** It put off a big training run and stopped widening the use of the new model inside the company.', '- **That the older rules would have stopped it.** They had a way out for others, too: in 2023 for an "extreme emergency" (page 10), in version 2.2 in note 17. And the rule of 2023 didn\'t have this line yet.', "- **Which company is close, or which one can't show that its AI is safe.** Anthropic names none on page 34, and neither do we. It says that it can't directly verify its guess.", "- **That the AI builds AI by itself.** Anthropic says that this isn't the case.", '- **That the danger is high.** Anthropic says "uncertain" and calls "medium" and "high" an overstatement. The danger that its models of today work against people by themselves it still calls low (page 19 of the report).', "- **That the findings in the report are right.** Claude hasn't checked them. Anthropic says that much of its evidence is blacked out in the public copy.", '- **When the two cases first came into the rule.** We read them in version 3.4.', '- **That nobody else has said it.** Others have, and the page names four places.']
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'Anthropic', '8', '9f344588c988'), ('S2', 'Anthropic', '31', 'b189c84f145d'), ('S2', 'Anthropic', '3', 'c9de9ff358aa'), ('S2', 'Anthropic', '33', '7f2f3c9eb8a6'), ('S2', 'Anthropic', '35', '79974b941d96'), ('S2', 'Anthropic', '3', 'a3fcf08f6a6d'), ('S2', 'Anthropic', '3', '10765d068796'), ('S2', 'Anthropic', '3', 'b10f4d8f234c'), ('S1', 'Anthropic', '14', 'd341c4b05f9a'), ('S1', 'Anthropic', '17', 'c62f7df406c3'), ('S1', 'Anthropic', '17', '9a61d5829722'), ('S1', 'Anthropic', '17', '44b7d2850de2'), ('S1', 'Anthropic', '17', '5ac58146e334'), ('S1', 'Anthropic', '17', '7c0a20622be9'), ('S1', 'Anthropic', '17', 'd2733bfdbc10'), ('S2', 'Anthropic', '33', 'f785c2dd982e'), ('S2', 'Anthropic', '34', '43da4852d5fb'), ('S2', 'Anthropic', '34', 'd33f3d8f6b9a'), ('S2', 'Anthropic', '34', '63979e7f8bfd'), ('S2', 'Anthropic', '34', '782389eb65c9'), ('S4', 'Anthropic', '5', 'becf5b95febe'), ('S4', 'Anthropic', '5', 'ac60d63122b8'), ('S4', 'Anthropic', '2', '5b5439ba50cd'), ('S4', 'Anthropic', '2', '2f6ffdacb127'), ('S4', 'Anthropic', '10', '4e612cd5095f'), ('S1', 'Anthropic', '18', '105ff5b49881'), ('S5', 'Anthropic', '17', '7eaac4e93123'), ('S5', 'Anthropic', '17', 'ac7107cead53'), ('S1', 'Anthropic', '20', '8dcdca5253fa'), ('S1', 'Anthropic', '3', '36583ee8befc'), ('S2', 'Anthropic', '30', '47f297d0743d'), ('S2', 'Anthropic', '30', '89645c3d8ac5'), ('S2', 'Anthropic', '31', '5550a4fd5030'), ('S2', 'Anthropic', '4', 'ce18906830a3'), ('S2', 'Anthropic', '31', '7f2d9e3748f7'), ('S7', 'an Anthropic spokesperson, in Politico', '-', '393c497f8acd'), ('S7', 'an Anthropic spokesperson, in Politico', '-', '23f747b9db8a'), ('S8', 'the draft bill', '1', 'ac344c26e4f4'), ('S2', 'Anthropic', '20', '7c4da4535b02'), ('S2', 'Anthropic', '20', '48191e939719'), ('S2', 'Anthropic', '20', '2f2c5fe2ab77'), ('S3', 'Anthropic', '63', 'd980be09ce68'), ('S3', 'Anthropic', '63', '2a7286bef16a'), ('S2', 'Anthropic', '4', '4b0d693c70a4'), ('S1', 'Anthropic', '17', '5d59d10bb450'), ('S1', 'Anthropic', '3', '87e1d978f9fc'), ('S11', 'Zvi Mowshowitz', '-', 'cd6dd677dedd'), ('S9', 'Magica', '-', '6d17fac624ac'), ('S12', 'Shakeel Hashim, as Zvi Mowshowitz prints it', '-', 'e9b73c3c5e26'), ('S12', 'Jack Clark, as Zvi Mowshowitz prints it', '-', '7604520f105e'), ('S12', 'Jack Clark, as Zvi Mowshowitz prints it', '-', '4fb6415fb358'), ('S10', 'Shakeel Hashim', '-', '3d13221a1fdd'), ('S12', 'Jack Clark, as Zvi Mowshowitz prints it', '-', '23ec9955b364'), ('S13', 'Anthropic', '-', 'cf4a2a2e9521'), ('S13', 'Anthropic', '-', '4b6b9f419163'), ('S13', 'Anthropic', '-', '80fdcd4cad64'), ('S13', 'Anthropic', '-', '4d4626a1c38c'), ('S13', 'Anthropic', '-', 'ea481b9efb42')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_three_cases.tsv': [('If nobody else is close', 'It has to wait.', 'S1', '17', 'printed, the case "Anthropic in the lead"'), ("If all the others can show they're safe", 'It has to wait.', 'S1', '17', 'printed, the case "Competitors have strong safety measures"'), ("If one is close and can't show it's safe", "It doesn't have to.", 'S1', '17', 'what follows from the two cases, not printed')]}
SHOWN={'the_three_cases.tsv': ['case', 'does_anthropic_have_to_wait', 'page']}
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
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(13)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(58)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
        if a not in AD.values() and a not in ['https://github.com/kevinnbass/anthropic-political-money-and-network/tree/main/figures/what_the_37_pages_of_anthropics_own_ai_bill_say']: bad('address '+a)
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
