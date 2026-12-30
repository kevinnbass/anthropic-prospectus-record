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
README=['# Anthropic stock goes to charity. The vote goes to Dario Amodei.', "![A stream that divides in two, and a photographed passage, under the title: Anthropic stock goes to charity. The vote goes to Dario Amodei. $90,423,027 in Anthropic stock, 2025 goes from 72 contributors, not named in the tax return, to Daffy, a charity fund. There the stream parts. In gray, The money: to charities that the givers suggest. In orange, The vote: Dario Amodei, CEO of Anthropic. Below: The agreement of Anthropic and Daffy, October 6, 2025. The Proxyholder is Anthropic's CEO. The passage is 1.1.1 of it, with two parts marked in yellow: the sole right to vote the Shares, and for any reason or no reason. At the foot: Not covered: stock from Amodei, Amodei's family and affiliates. The CEO has to treat this stock like affiliates' stock of the same class. With a second fund, Dechomai, it was 4,621,120 shares, less than 1 percent of Anthropic. The company itself can give, too. No paper that we opened shows a vote cast.", "Daffy is a charity fund. People give it stock or money, take the tax deduction, and say later which charity should get it. In 2025 it took in $90,423,027 of Anthropic stock from 72 contributors. By an agreement with Anthropic, the company's CEO, Dario Amodei, has the right to vote the Anthropic stock that Daffy holds. **No paper that we opened shows a vote cast.**", '## The agreement', 'The [Irrevocable Proxy Agreement', "of October 6, 2025 is Exhibit 10.12 to Anthropic's Form S-1. The Stockholder is Daffy, the Proxyholder is Anthropic's CEO unless the board names another officer or director.", '- **The vote:** "the Proxyholder shall have the sole right to vote the Shares, as the Proxyholder determines in his or her sole and absolute discretion (including for any reason or no reason), on all matters submitted to a vote of stockholders"', '- **The fund\'s own vote:** "Stockholder shall abstain from voting any of the Shares"', '- **The condition:** Daffy signed it "as a condition to, and in consideration of," its rights and duties under the Master Donation Agreement of September 10, 2025, by which it may receive Anthropic stock.', '- **How long:** "the Proxy will survive indefinitely and not be subject to any limitation of time"', '- **What\'s left out:** stock that comes from the CEO, "or any of his family members or affiliates"', '- **What binds the CEO:** where affiliates of the CEO hold shares, the CEO "shall treat the Shares as it treats the Proxyholder Affiliate Shares of the same class and/or series of capital stock."', '- **When it ends:** when the donation agreement ends, or when Daffy sells or hands on the shares under the rules that bind it (section 3.1).', 'Anthropic\'s prospectus says the same: "he has the right to vote shares of our voting securities currently owned or subsequently acquired by the DAFs" ([pages 292 and 293', '). A second fund, Dechomai Asset Trust, has [an agreement of the same kind', 'of December 20, 2024.', '## How many shares', '| Shares under both proxies | Price of the offering | Dollars |', '| ---: | ---: | ---: |', '| 4,621,120 | $83.00 | $383,552,960 |', 'The first line is from the table of owners on page 298 of the [prospectus', ", for both funds together, multiplied by the price of the offering. The prospectus marks it as less than 1 percent of the shares. Nobody says there how many are Daffy's and who gave them.", '## What the tax returns say', '| Fund | Year | Private stock received | Contributors | Private stock held at the end of the year |', '| --- | --- | ---: | ---: | --- |', '| Daffy Charitable Fund | 2024 | $23,289,385 | 11 | Figma Private Stock $23,289,385 |', '| Daffy Charitable Fund | 2025 | $90,423,027 | 72 | Figma Common B $49,027,422, Anthropic $90,423,027 |', '| Dechomai Asset Trust | 2025 | $963,878,334 | 266 | no company named |', "- For 2025 [Daffy's return", 'lists "Anthropic" by name, for the same sum that it took in as private stock that year, from 72 contributors.', '- The private stock in [the return for 2024', "was Figma's.", "- [Dechomai's return", "names no company, so its $963,878,334 can't be called Anthropic's.", '## Where the stock comes from', 'Anthropic matches what its employees give. Of the program the prospectus says that the board changed it in May 2024 "to change the match for new employees, generally from a 3-for-1 basis for up to 50% of an employee\'s equity awards to a 1-for-1 basis for up to 25% of an employee\'s initial equity award." (page 25). Daffy "administers Anthropic\'s donation matching program", wrote [HR Brew', 'on November 6, 2026.', '| Shares, at most | Price of the offering | Dollars |', '| ---: | ---: | ---: |', '| 553,441,297 | $83.00 | $45,935,627,651 |', "That's the most that Anthropic can still have to add for pledges on stock that employees had earned by September 30, 2026 (pages 23 and 25). These shares are of a class without a vote. The program cost Anthropic $2.1 billion in the first nine months of 2026 (page 149).", "## Where Daffy's money goes", "Daffy paid out $126,223,187 in grants in 2025. A giver's name stands beside none of them, so nobody can see from outside which gift paid for what. The biggest went to The Infinite Node Foundation, $26,659,832. Seven groups of the AI safety world got $360,000:", '| Receiver | Dollars |', '| --- | ---: |', '| Center for AI Safety | $125,000 |', '| PauseAI US | $70,000 |', '| Machine Intelligence Research Institute | $51,000 |', '| METR | $50,750 |', '| Lightcone Infrastructure | $28,250 |', '| Epoch AI | $25,000 |', '| FAR.AI | $10,000 |', '## What speaks against a big reading', "- **It's less than 1 percent.** Amodei alone has 3.6 percent before the offering, and a fund like this hardly moves a vote.", "- **The CEO can't do as the CEO likes in every case.** The shares have to be treated like those of the CEO's own affiliates, and a voting agreement among Anthropic's stockholders goes first (sections 1.1.1 and 1.1.5).", "- **The company itself can give.** The donation agreement allows shares straight from Anthropic, so the 72 don't have to be employees.", "- **A fund like this has legal control of what it's given.** By the [IRS", 'the giver only "retains advisory privileges with respect to the distribution of funds and the investment of assets in the account." So a giver wouldn\'t vote the stock either way.', "- **Conditions on the vote aren't rare, says Daffy's chief.** Adam Nash told CNBC ([a reprint", ") that they are fairly common when private or restricted stock goes to charity. Nash wouldn't comment on Anthropic.", "- **Other companies use Daffy, too,** OpenAI among them by HR Brew. We didn't look for their agreements.", '- **AI safety is a small part of the grants,** and we picked these seven out of the whole list.', '## The tables and the sources', '- **The tables:** [private stock in the returns', ', [the shares under the proxies', ', [the match', ', [the seven grants', ', [every quotation', '- **The sources:** [sources.tsv', ', with addresses and SHA-256.', '- **What this page does not show:** [LIMITS.md', '## How to check it', '```sh', 'python3 -m pip install -r build/requirements.txt', 'python3 -IB build/count.py --check', '```', 'It draws the card again and compares every pixel, and holds the page against its tables. The last line is `count: PASS`. With copies of the sources in a folder, `python3 -IB build/count.py --papers FOLDER` looks up every quotation and makes the tables again with [this program']
LIMITS=['# What this page does not show', '- **That Amodei voted the shares.** Amodei has the right to. We found no paper on a vote.', "- **Who the 72 are.** The return doesn't name them. They can be employees, investors or the company.", '- **Whose the 4,621,120 shares are,** and how many of them each fund holds.', "- **That Dechomai's private stock is Anthropic's.** Its return names no company.", "- **That a gift of Anthropic stock paid for a grant to an AI safety group.** The return doesn't tie one to the other.", "- **Why Anthropic wants the proxy.** The papers that we opened don't say. Daffy's chief says only that such conditions are common.", '- **That a rule was broken.** Nothing here says so.', "- **2026.** Daffy's return for it isn't out yet."]
# who says each quotation, in which source, on which page, and the first 12 signs of the SHA-256 of its words
PLACES=[('S1', 'The agreement', '-', '20d85ef6f410'), ('S1', 'The agreement', '-', '7516d72dee56'), ('S1', 'The agreement', '-', '7490d2238e68'), ('S1', 'The agreement', '-', 'f4ad84c77d13'), ('S1', 'The agreement', '-', 'a7b4c46241c1'), ('S1', 'The agreement', '-', '79c94873d1ad'), ('S3', 'Anthropic', '293', '8341b805ee75'), ('S3', 'Anthropic', '25', '7511145bd2b4'), ('S7', 'HR Brew', '-', '328b3d6f1656'), ('S8', 'IRS', '-', 'd3bc20aa4612')]
# the other tables, cell by cell, and the columns that stand on the page
TABLES={'private_stock_in_the_returns.tsv': [('Daffy Charitable Fund', '2024', '$23,289,385', '11', 'Figma Private Stock $23,289,385'), ('Daffy Charitable Fund', '2025', '$90,423,027', '72', 'Figma Common B $49,027,422, Anthropic $90,423,027'), ('Dechomai Asset Trust', '2025', '$963,878,334', '266', 'no company named')], 'shares_that_the_match_can_still_take.tsv': [('553,441,297', '$83.00', '$45,935,627,651')], 'shares_under_the_proxies.tsv': [('4,621,120', '$83.00', '$383,552,960')], 'some_of_daffys_grants_2025.tsv': [('Center for AI Safety', '$125,000'), ('PauseAI US', '$70,000'), ('Machine Intelligence Research Institute', '$51,000'), ('METR', '$50,750'), ('Lightcone Infrastructure', '$28,250'), ('Epoch AI', '$25,000'), ('FAR.AI', '$10,000')]}
SHOWN={'private_stock_in_the_returns.tsv': ['fund', 'year', 'private_stock_received', 'contributors', 'private_stock_held_at_the_end'], 'shares_that_the_match_can_still_take.tsv': ['shares_at_most', 'price_of_the_offering', 'dollars'], 'shares_under_the_proxies.tsv': ['shares', 'price_of_the_offering', 'dollars'], 'some_of_daffys_grants_2025.tsv': ['receiver', 'dollars']}
# files with their hashes
DATA={'data/count_stock.py': '2829569cf17a41547d9c05785cd7f6c0a5484da736c04c2046ca6a9b004fb4ca'}
S=rows('sources.tsv'); Q=rows('tables/quotations.tsv'); T,LI=((O/n).read_text(encoding='utf-8') for n in('README.md','LIMITS.md')); Y=T+LI; AD={z['source_id']:z['address'] for z in S}
fix=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'}); norm=lambda t:re.sub(r'[\W_]+','',t.translate(fix)).lower()
for name,t,W in(('README.md',T,README),('LIMITS.md',LI,LIMITS)):
    p=0
    for w in W:
        q=t.find(w,p)
        if q<0: bad(name+': missing or out of order: '+w[:90])
        else: p=q+len(w)
try:
    if [z['source_id'] for z in S]!=[f'S{i+1}' for i in range(9)] or [z['id'] for z in Q]!=[f'Q{i+1}' for i in range(10)] or any(z['source_id'] not in AD for z in Q): bad('ids')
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
    # ---- the numbers of the page and of the card, worked out again
    ok=lambda x,w: None if x else bad(w); sys.path.insert(0,str(O/'build')); sys.path.insert(0,str(O/'data')); import draw_card,count_stock as c
    AL=(O/'ALT.txt').read_text(encoding='utf-8').strip(); v=lambda s:int(s.strip('$').replace(',','')); m,n=draw_card.numbers(); FT=draw_card.FOOT.format(n).translate(fix)
    ok(T.split('\n')[0]=='# '+'Anthropic stock goes to charity. The vote goes to Dario Amodei.' and T.split('\n')[2]=='!['+AL+'](CARD.png)' and ' '.join(draw_card.HEAD)=='Anthropic stock goes to charity. The vote goes to Dario Amodei.' and ('under the title: '+'Anthropic stock goes to charity. The vote goes to Dario Amodei.') in AL,'the title, the picture line or the words under the picture')
    ok(AL.endswith('At the foot: '+FT),'the foot of the card stands in other words under the picture')
    for n_,x in {'CARD.png': '82ea30a16729a21ba465673ae812399a3dae1540411a6f5424b17dc85c706103', 'build/crops/agreement.png': '0413e6a20198e1237b76e1020457c19615cfff2fc68464d7e14e04c7fef3ef8f', 'sources.tsv': 'b66b7abd9178413e97c3fcd55a015ffafab83a7265b850d220f7b050d998e598', 'ALT.txt': '609e77da7ba5fa143c5183f0b29e6a0c23645f934abac4fd4007139c2f29128c', 'build/draw_card.py': 'b3e89c26ae1e1bf9e2c0bf07dd3158af055ca8ac7e492b375ebb22abfde61838', 'build/requirements.txt': 'daa2f5551b1576335b6af9b067b957bbcc40c53e08c01447b4ebc19a0141db37'}.items(): ok(hashlib.sha256((O/n_).read_bytes()).hexdigest()==x,'changed: '+n_)
    PS,SH,MA,GR=(rows('tables/'+x+'.tsv') for x in ('private_stock_in_the_returns','shares_under_the_proxies','shares_that_the_match_can_still_take','some_of_daffys_grants_2025'))
    ok([(r['fund'],r['year'],r['private_stock_received'],r['contributors']) for r in PS]==[('Daffy Charitable Fund','2024','$23,289,385','11'),('Daffy Charitable Fund','2025','$90,423,027','72'),('Dechomai Asset Trust','2025','$963,878,334','266')],'the returns')
    ok('Anthropic $90,423,027' in PS[1]['private_stock_held_at_the_end'] and 'Anthropic' not in PS[0]['private_stock_held_at_the_end'] and PS[2]['private_stock_held_at_the_end']=='no company named','the stock by name')
    for r in SH+MA: ok(round(v(r[next(k for k in r if k.startswith('shares'))])*float(r['price_of_the_offering'][1:]))==v(r['dollars']),'shares times the price')
    ok((SH[0]['shares'],SH[0]['dollars'],MA[0]['shares_at_most'],MA[0]['dollars'])==('4,621,120','$383,552,960','553,441,297','$45,935,627,651'),'the two sums of shares')
    ok(len(GR)==7 and sum(v(r['dollars']) for r in GR)==360000 and 'got $360,000' in T,'the seven grants')
    ok(m=='$90,423,027' and m in AL and n=='4,621,120' and n in AL and draw_card.FROM[0]=='72 contributors' and 'took in $90,423,027 of Anthropic stock from 72 contributors' in T,'the numbers of the card')
    for r in PS+SH+MA+GR: ok('| '+' | '.join(r.values())+' |' in T,'a row of a table is not on the page: '+list(r.values())[0])
    # ---- the sentences of fairness
    for x in ('**No paper that we opened shows a vote cast.**','Nobody says there how many are Daffy\'s and who gave them.',"can't be called Anthropic's.",'These shares are of a class without a vote.',"nobody can see from outside which gift paid for what",'**It\'s less than 1 percent.**',"**The CEO can't do as the CEO likes in every case.**",'**The company itself can give.**',"**A fund like this has legal control of what it's given.**",'**Other companies use Daffy, too,**','**AI safety is a small part of the grants,**','**When it ends:**'): ok(x in T,'a sentence of fairness: '+x[:60])
    for x in ('That Amodei voted the shares.','Who the 72 are.','Whose the 4,621,120 shares are,',"That Dechomai's private stock is Anthropic's.",'That a gift of Anthropic stock paid for a grant to an AI safety group.','Why Anthropic wants the proxy.','That a rule was broken.','2026.'): ok('**'+x+'**' in LI,'a limit: '+x)
    for x in ('Not covered: stock from Amodei','less than 1 percent of Anthropic','The company itself can give, too.','No paper that we opened shows a vote cast.'): ok(x in FT,'the foot of the card: '+x)
    for z,k in zip(Q,[1, 1, 1, 1, 1, 1, 1, 1, 1, 1],strict=True): ok((Y+AL).count(z['words'])==k,'a quotation stands on the page less or more often than it was set: '+z['id'])
    # ---- words that must not stand
    ow=re.sub(r'\]\(http[^)]*\)',']',Y+AL)
    for z in sorted(Q,key=lambda z:-len(z['words'])): ow=ow.replace(z['words'],' ')
    w=re.search(r'\bAmodei votes\b|\bemployees gave\b|\bbought\b|\bcoordinat|\billegal|\bhid\b|\bsecret|\b(he|him|his|she|her|hers)\b',ow,re.I)
    if w: bad('a word that must not stand: '+w[0])
    k=draw_card.difference(draw_card.draw()); ok(k==0,f'the card: {k} pixels differ'); print(k,'pixels of the card differ')
    if '--papers' in sys.argv:
        PP=Path(sys.argv[sys.argv.index('--papers')+1]); have={hashlib.sha256(p.read_bytes()).hexdigest():p for p in PP.rglob('*') if p.is_file()}; X=have[next(z['sha256_of_the_saved_file'] for z in S if z['file']=='daffy_2025.xml')].parent
        for t_,(hd,L_) in c.tables(X).items(): ok([tuple(map(str,r)) for r in L_]==[tuple(r.values()) for r in rows('tables/'+t_)] and list(rows('tables/'+t_)[0])==hd,'made again: '+t_)
        tx=lambda f:re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',(X/f).read_text(encoding='utf-8',errors='replace')))).translate(fix)
        a=tx('proxy_daffy.html'); ok(all(x in a for x in ('entered into as of October 6, 2025','Master Donation Agreement dated as of September 10, 2025','the termination of the Master Agreement','one or more stockholders of the Corporation and or direct issuances of shares from the Corporation')),'the agreement')
        b=tx('prospectus.html'); ok(all(x in b for x in ('Neither of the DAFs holds 5% or more','expenses related to our donation matching program were $2.1 billion','shares of Class N common stock have no voting rights','employee pledges on vested equity awards outstanding as of September 30, 2026')),'the prospectus')
        d_=(X/'daffy_2025.xml').read_text(encoding='utf-8'); ok('<CYGrantsAndSimilarPaidAmt>126223187</CYGrantsAndSimilarPaidAmt>' in d_ and '26659832' in d_ and 'OpenAI also has an equity donation matching program, and is a Daffy customer' in tx('hr_brew_20261106.html'),'the grants or HR Brew')
        print('the papers read and the tables made again')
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
            if b[:2]==b'PK': return {'-':''}  # a zip, read by the page's own program
            if b[:4]==b'%PDF':
                r=subprocess.run(['pdftotext','-raw',str(G[i]),'-'],capture_output=True,check=True).stdout.decode('utf-8','replace').split('\f')
                d={str(k+1):norm(x) for k,x in enumerate(r)}; d['-']=norm(''.join(r)); return d
            t=b.decode('utf-8','replace')
            if b[:1]==b'{' and b[:5]!=b'{"y" ':
                out=[]
                def walk(o):
                    if isinstance(o,dict): [out.append(v) if k in('text','description','bio','action') and isinstance(v,str) else walk(v) for k,v in o.items()]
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
        if norm('fairly common for charitable gifts of private or restricted stock') not in R['S9']['-']: bad('the chief of Daffy')
        print(len(Q),'quotations looked up in',len(S),'papers')
     except (KeyError,ValueError,TypeError,IndexError,AttributeError,OSError,subprocess.SubprocessError) as x: bad('a paper: '+repr(x)[:120])
print(len(Q),'quotations,',len(TABLES),'other tables,',len(S),'sources')
for x in F[:30]: print('FAULT',x)
print('count: FAIL' if F else 'count: PASS'); sys.exit(1 if F else 0)
