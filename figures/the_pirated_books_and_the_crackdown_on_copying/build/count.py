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
README=["# The head of Anthropic wants a crackdown on Chinese companies that copy his AI. When Anthropic took millions of books from a pirate library in 2021, he's the one who said yes", "This page puts three papers next to each other: a letter of Anthropic's to two senators, a ruling of a federal judge, and a filing of music publishers who are suing Anthropic and its CEO, Dario Amodei.", '## The crackdown', 'It\'s about distillation. Anthropic explains it like this: "', '" ([its page of February 2026', 'On June 10, 2026 Anthropic wrote to Senators Tim Scott and Elizabeth Warren ([the letter', '). It said that operators close to Alibaba had made "', '". And on page 2:', 'It asked Congress to "', 'On July 27, 2026 Dario Amodei wrote himself, in [a post on open models', 'The White House says the same thing. Its memorandum of April 23, 2026 calls such copying "unacceptable" ([the memorandum', ', a scan, which Claude read by eye).', '## The books', 'In June 2025 Judge William Alsup decided the first part of a case that three authors had brought ([his order', '). On pages 2 and 3 he tells how Anthropic got its books:', "Ben Mann is one of Anthropic's co-founders, the judge writes. A year later came another pirate library, with at least two million copies.", 'What the judge decided:', '- **Training was legal.** "', '- **The pirate library wasn\'t.** "', '- **Buying them later didn\'t make up for it.** Anthropic had later "', '". That Anthropic later "', '", he writes.', 'On the pirated copies the order "', '". There was to be a trial. Before it came to that, Anthropic settled for $1.5 billion, and a judge gave the final approval on July 20, 2026 ([the Authors Guild', '## Who said yes', 'Music publishers have a case of their own against Anthropic, Amodei and Mann. In [their filing of December 4, 2026', ', page 24, they quote an answer that Amodei had to give them:', 'Their footnote names the place, Request No. 13, November 2, 2026. That page of the filing is a picture without text. Claude read it by eye, and [TorrentFreak', 'prints the same sentence.', "The filing goes on that Mann had said it in public before, in his answer to the court of September 22, 2026. We haven't seen that paper, and we haven't seen Amodei's own answer sheet. We only have what the publishers quote.", '| When | Who | Paper | Page |', '| June 10, 2026 | Anthropic | letter to Senators Scott and Warren | 2 |', '| June 23, 2025 | Judge William Alsup | order on fair use, Bartz v. Anthropic | 2 |', '| June 23, 2025 | Judge William Alsup | order on fair use, Bartz v. Anthropic | 3 |', '| December 4, 2026 | Concord Music Group and others | third amended complaint against Anthropic, Amodei and Mann | 24 |', '## What speaks for Amodei and Anthropic', '- **No court has held Amodei himself responsible.** On November 4, 2026 Judge Eumi Lee threw out one claim against him. Her order says: "', '" ([the order', '). The filing of December 4 tries it again. They have until January 11, 2027 to answer.', '- **What he admitted is an approval.** It has no number of books in it, and the word "pirate" isn\'t in it. The five million copies and the words "he knew" are the judge\'s, about Mann.', '- **"Steal" is the judge\'s word,** and he uses it for the company.', '- **No Claude on sale was trained on those files,** says Anthropic: "', '- **Anthropic later bought millions of books,** and the judge had nothing against that.', '- **The two things aren\'t the same.** One is about fake accounts of a rival\'s companies, the other about a download by a young American company. Anthropic also calls distillation itself "', '- **On China the White House agrees with him.** He writes that he\'s worried about governments that would use AI "', '- **The tables:** [the papers', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', "> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this page. It's about the company that makes it and about its CEO. Please read page 2 of the order and page 24 of the filing yourself.", '## Check it', 'python3 -IB build/count.py --check', 'It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. Two of them are pictures in part, so please look at those yourself.']
LIMITS=['# What this page does not show', '- **That Amodei downloaded anything.** The papers say that Mann did it and that Amodei approved it.', '- **That he admitted taking five million pirated books.** His answer, as the publishers quote it, has neither the number nor the word.', '- **That Claude was trained on the pirated books.** Anthropic says that no model on sale was. Another part of the settlement makes it destroy the files.', '- **That a court found him guilty of anything.** None has.', "- **That the crackdown is wrong.** Copying a company's AI with fake accounts can be wrong, whatever that company did before.", '- **What he says about it himself.** We found no public word of his on that answer. After January 11, 2027 please read the answer to the filing first.', "- **That we're the first.** Others had put the two side by side before, and TorrentFreak wrote about his answer on December 9.", '- **How much of the $1.5 billion is paid.** This page only says that Anthropic settled for it.', "- **That the letter was written by Amodei.** Sarah Heck signed it, Anthropic's head of policy."]
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S7', 'Anthropic', '-', '7dc9b7573cca'), ('S1', 'Anthropic', '1', '1719271bfc59'), ('S1', 'Anthropic', '2', 'eaf401303037'), ('S1', 'Anthropic', '1', '1ec08d0b8e99'), ('S6', 'Dario Amodei', '-', 'c2d098956aa0'), ('S6', 'Dario Amodei', '-', 'fb8f17a332b1'), ('S2', 'Judge William Alsup', '2', '1dbf13576d50'), ('S2', 'Judge William Alsup', '3', '7e84200887c5'), ('S2', 'Judge William Alsup', '30', 'b068a41651f1'), ('S2', 'Judge William Alsup', '31', '0e5eeccf8689'), ('S2', 'Judge William Alsup', '4', 'dfd3ca19382a'), ('S2', 'Judge William Alsup', '32', '10df11349c3c'), ('S2', 'Judge William Alsup', '31', '09700d51047a'), ('S5', 'the music publishers in their filing', '-', '73ae56badcac'), ('S4', 'Judge Eumi Lee', '1', '09136fb956bc'), ('S8', 'the Authors Guild', '-', '744652e155eb'), ('S7', 'Anthropic', '-', '0c53a615fd57')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'the_papers.tsv': [('June 10, 2026', 'Anthropic', 'letter to Senators Scott and Warren', '2', 'When PRC labs distill these capabilities from US models, they capture the returns on American investments without bearing the costs or risks associated with training frontier AI models.'), ('June 23, 2025', 'Judge William Alsup', 'order on fair use, Bartz v. Anthropic', '2', 'From the start, Anthropic “ha[d] many places from which” it could have purchased books, but it preferred to steal them to avoid “legal/practice/business slog,” as cofounder and chief executive officer Dario Amodei put it (see Opp. Exh. 27).'), ('June 23, 2025', 'Judge William Alsup', 'order on fair use, Bartz v. Anthropic', '3', 'In June 2021, Mann downloaded in this way at least five million copies of books from Library Genesis, or LibGen, which he knew had been pirated.'), ('December 4, 2026', 'Concord Music Group and others', 'third amended complaint against Anthropic, Amodei and Mann', '24', 'In response to requests for admission in this case, Dr. Amodei and Mr. Mann both admitted that “[Dr. Amodei] had discussions with Benjamin Mann about obtaining LibGen by torrenting, in which Dr. Amodei approved obtaining LibGen by torrenting.”')]}
SHOWN={'the_papers.tsv': ['when', 'who', 'paper', 'page', 'words']}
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
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(9)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(17)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
