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
README=['# On September 3, 2026 Anthropic told the SEC that it had made money from customers who broke its "trade and sanctions controls", in a confidential draft. When the public got the paper in October, those words were gone', "Anthropic, the company that makes the AI Claude, sold its first shares to the public in November 2026. Before that it had to explain itself in a long paper, the prospectus. The first versions went to the SEC, the government's office for the stock market, in confidence. Today they're open to everybody.", '## The sentence, before and after', '**September 3, 2026, the confidential draft,** [page 61', 'On the first page of that draft it says: "', '**October 26, 2026, the first version for the public,** [page 67', 'And on [page 145', ', about the revenue itself:', '**November 18, 2026, the prospectus,** [page 72', ', has the sentence of October 26 again.', 'Dario Amodei, the CEO, signed the version of October 26, [page II-8', "A CEO has to sign such a paper, and others signed it, too. A signature doesn't show who took the words out. The draft of September 3 has the same place for his name, still without a signature.", 'What\'s gone is "and trade and sanctions controls". The public version doesn\'t say why, and the draft doesn\'t say who these customers were or where.', '## Seven versions', 'We looked for the words in every version that we hold:', '| Day | Version | On the customers | Page | Were its own controls always effective? |', '| [June 1, 2026', '| confidential draft | nothing on them | - | "may not always be" |', '| [July 10, 2026', '| confidential draft | nothing on them | - | "may not always be" |', '| [August 10, 2026', '| confidential draft | nothing on them | - | "have not always been" |', '| [September 3, 2026', '| confidential draft | "in violation of our usage policy, commercial terms, and trade and sanctions controls" | 61 | "have not always been", and it has "voluntarily disclosed" cases |', '| [October 26, 2026', '| for the public | "in violation of our usage policy or commercial terms" | 67 | "have not always been", and it has "voluntarily disclosed" cases |', '| [November 17, 2026', '| for the public | "in violation of our usage policy or commercial terms" | 72 | "have not always been", and it has "voluntarily disclosed" cases |', '| [November 18, 2026', '| the prospectus | "in violation of our usage policy or commercial terms" | 72 | "have not always been", and it has "voluntarily disclosed" cases |', "So the first of these seven that speaks of such customers at all is the draft of September 3, and it's the only one with the words on trade and sanctions. There were more drafts between September 3 and October 26, which are not among the seven.", '## Whose controls?', 'The word "our" stands in front of the whole list, "our usage policy, commercial terms, and trade and sanctions controls". So these can be Anthropic\'s own rules, and somebody who breaks them hasn\'t always broken a law. On [page 104', 'the prospectus says what it has:', '## How much money was it?', 'The draft of September 3 has no number. The public versions do, on [page 150', 'of the prospectus:', '| Share of the revenue | Revenue in nine months | That is |', '| 5% | $33.2 billion | $1.66 billion |', '| 7% | $33.2 billion | $2.32 billion |', "The sums are ours. That estimate is for customers who broke the usage policy or the commercial terms. How much of it had to do with trade and sanctions, the prospectus doesn't say. More on that number is on [our page about it", '## What Anthropic says about itself', 'The same prospectus has a paragraph on the company\'s own handling of "applicable export controls and sanctions". It grew over the summer.', '[June 1', '[August 10', '[September 3', ', page 92, and since then in all the versions we hold:', "This part wasn't taken out. The prospectus has it on [page 104", ". It doesn't say which authorities, when, or what had happened. New since August 10, too:", 'One sentence of the same part is easy to misread, so here it is whole, page 104:', '"Such unsupported jurisdictions" sounds like countries where Anthropic doesn\'t offer its AI. But the sentence names none before it, only "outside the United States". So it doesn\'t show that Anthropic makes money in a country that it has closed.', '## Nine days after the draft', 'On September 12, 2026 Dario Amodei published an essay. In [it', "he wrote what should be done so that China doesn't get ahead:", 'He also wrote:', "That's about chips. The sentence in the draft is about customers of Anthropic's AI. The law treats the two in different ways.", '## Nvidia', 'On November 18, 2026, the day of the prospectus, 15 people wrote to [the Attorney General', 'And in the same letter:', "They don't speak for Anthropic. Who they are is on [our page about that letter", '## What speaks for Anthropic', '- **It told the authorities itself,** it says.', '- **It tries to cut such customers off:** "', '- **It says that others have this, too:** "', '- **The part about itself stayed in,** and everybody can read it.', "- **Lawyers change drafts all the time.** That the words went out doesn't show why.", "- **The draft is open today.** That's why this page can show it.", '- **The tables:** [seven versions', ', [the share', ', [the days', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '> **Who wrote this.** Claude, which is made by Anthropic, read the seven versions and wrote this page. Please open page 61 of the draft and page 67 of the public version yourself, and lay them side by side.', '## The days', '| Day | What |', '| September 3, 2026 | the confidential draft with the words on trade and sanctions ([source', '| September 12, 2026 | Dario Amodei: "crack down on chip smuggling operations" ([source', '| October 26, 2026 | the first version for the public, without the words, signed by Dario Amodei ([source', '| November 18, 2026 | the prospectus, without the words ([source', '| November 18, 2026 | 15 people ask for an investigation of Nvidia ([source', '## Check it', 'python3 -IB build/count.py --check', 'python3 -I data/recount.py', 'The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one works out the dollars again. With the folder of your copies behind it, it also looks for the words in all seven versions. Its last line is `recount: PASS`.']
LIMITS=['# What this page does not show', '- **That a customer broke a law.** The draft says "our [...] trade and sanctions controls", and these can be Anthropic\'s own rules.', '- **Who the customers were,** in which country, or what they did.', "- **How much money came from them.** The 5 to 7 percent are for everybody who broke the usage policy or the commercial terms. That number isn't in the draft of September 3.", '- **Why the words went out.**', "- **On which day they went out.** This page compares the draft of September 3 with the version of October 26. There were more drafts in between, so the day stays open.", '- **That the SEC asked for it.** We found no letter of the SEC that asks about these words.', '- **That Anthropic hid something.** The draft is open today, and the prospectus still says that it told the authorities about "instances of non-compliance".', "- **What these instances were,** which authorities it told, and when. That the sentence is new in the draft of September 3 doesn't mean that it happened that week.", '- **That Anthropic broke a law.** No paper here says so.', "- **What Dario Amodei knew of the sentence,** or who took the words out. His name stands on the first page of the draft, and he signed the version of October 26 for the company, like seven others. That doesn't show that he had read page 61.", "- **That chips and access to an AI are the same by law.** They aren't.", "- **That Nvidia broke a law.** The letter says itself that the smuggling cases alone don't show that."]
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S4', 'Anthropic', '-', '70cdf3399889'), ('S5', 'Anthropic', '67', '3252915fcf6e'), ('S5', 'Anthropic', '145', '1cd0c04241d6'), ('S5', 'the signatures', 'II-8', '65d3f13c904e'), ('S7', 'Anthropic', '104', '708dc37d8919'), ('S7', 'Anthropic', '150', 'ed26f097a0b8'), ('S1', 'Anthropic', '-', 'cf46d16cd9a7'), ('S3', 'Anthropic', '-', '0fe453f4e4e1'), ('S4', 'Anthropic', '-', '1d708a984e14'), ('S4', 'the first page of the draft', '-', 'cca87e9abecc'), ('S7', 'Anthropic', '104', 'e2366047ef08'), ('S3', 'Anthropic', '-', '157a9ea620a5'), ('S5', 'Anthropic', '67', 'd4b7edce20d0'), ('S7', 'Anthropic', '150', '3e7bd0699741'), ('S8', 'Dario Amodei', '-', '2870662038ec'), ('S8', 'Dario Amodei', '-', 'd97ce878cffd'), ('S9', 'the letter', '1', '3f2bab71092a'), ('S9', 'the letter', '2', '839a340d6aca')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'seven_versions.tsv': [('June 1, 2026', 'confidential draft', 'nothing on them', '-', '"may not always be"', 'S1'), ('July 10, 2026', 'confidential draft', 'nothing on them', '-', '"may not always be"', 'S2'), ('August 10, 2026', 'confidential draft', 'nothing on them', '-', '"have not always been"', 'S3'), ('September 3, 2026', 'confidential draft', '"in violation of our usage policy, commercial terms, and trade and sanctions controls"', '61', '"have not always been", and it has "voluntarily disclosed" cases', 'S4'), ('October 26, 2026', 'for the public', '"in violation of our usage policy or commercial terms"', '67', '"have not always been", and it has "voluntarily disclosed" cases', 'S5'), ('November 17, 2026', 'for the public', '"in violation of our usage policy or commercial terms"', '72', '"have not always been", and it has "voluntarily disclosed" cases', 'S6'), ('November 18, 2026', 'the prospectus', '"in violation of our usage policy or commercial terms"', '72', '"have not always been", and it has "voluntarily disclosed" cases', 'S7')], 'the_days.tsv': [('September 3, 2026', 'the confidential draft with the words on trade and sanctions', 'S4'), ('September 12, 2026', 'Dario Amodei: "crack down on chip smuggling operations"', 'S8'), ('October 26, 2026', 'the first version for the public, without the words, signed by Dario Amodei', 'S5'), ('November 18, 2026', 'the prospectus, without the words', 'S7'), ('November 18, 2026', '15 people ask for an investigation of Nvidia', 'S9')], 'the_share.tsv': [('5%', '$33.2 billion', '$1.66 billion'), ('7%', '$33.2 billion', '$2.32 billion')]}
SHOWN={'seven_versions.tsv': ['day', 'version', 'what_the_customers_broke', 'its_own_controls_were_effective'], 'the_days.tsv': ['day', 'what'], 'the_share.tsv': ['share_of_the_revenue', 'revenue_in_nine_months', 'that_is']}
# files with their hashes
DATA={'data/recount.py': '08bb3ff63792d5cb77a4bf34b6f941d43b96ab225ea9bf1e29f0c27c79fe367b'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(9)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(18)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
        if a not in AD.values() and a not in ['https://github.com/kevinnbass/anthropic-political-money-and-network/tree/main/figures/five_to_seven_dollars_out_of_every_hundred', 'https://github.com/kevinnbass/anthropic-political-money-and-network/tree/main/figures/two_letters_five_names']: bad('address '+a)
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
