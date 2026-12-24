"""Counts every sum of this page again.  python3 -IB build/count.py --check   holds the page against its tables;   --price 120   shows the sums at another share price"""
import re,sys
from datetime import date
from decimal import Decimal as D,ROUND_HALF_UP
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F=[]; bad=F.append
def rows(n):
    L=[l.split('\t') for l in (O/n).read_text().rstrip('\n').split('\n')]
    for i,r in enumerate(L):
        if len(r)!=len(L[0]): bad(f'{n} line {i+1}: {len(r)} cells')
    return [dict(zip(L[0],r)) for r in L[1:]]
P=rows('tables/the_price.tsv'); H=rows('tables/founders_shares.tsv'); W={r['what']:r for r in rows('tables/the_sums.tsv')}; V={k:D(r['value']) for k,r in W.items()}
bn=lambda x,n=1:str((D(x)/10**9).quantize(D(1).scaleb(-n),ROUND_HALF_UP)); shares=sum(int(r['shares']) for r in H)
def sums(p): return shares*V['pledge']/100*p, V['fund_shares']*p, V['gates_endowment']
if '--price' in sys.argv:
    p=D(sys.argv[sys.argv.index('--price')+1]); a,b,g=sums(p)
    print(f'At ${p} a share: the seven founders ${bn(a)} billion, Anthropic\'s own fund ${bn(b)} billion, the Gates Foundation ${bn(g)} billion. The founders\' promise is {(a/g).quantize(D("0.01"),ROUND_HALF_UP)} times the endowment.'); sys.exit()
if len(P)!=1: bad('there has to be one price')
c=D(P[0]['close']); d=date.fromisoformat(P[0]['day']); day=f'{d:%B} {d.day}, {d.year}'; a,b,g=sums(c); a0,b0,_=sums(V['offering_price'])
Q=rows('tables/quotations.tsv'); S={r['source_id']:r for r in rows('sources.tsv')}; R=(O/'README.md').read_text(); LM=(O/'LIMITS.md').read_text(); ALL=R+LM; q={r['id']:r['words'] for r in Q}
if [r['who'] for r in H]!=['Dario Amodei','Daniela Amodei','Tom Brown','Jack Clark','Jared Kaplan','Sam McCandlish','Christopher Olah'] or shares!=1673460594: bad('the seven and their shares')
if (V['pledge'],V['fund_shares'],V['gates_endowment'],V['offering_price'])!=(80,846840960,92*10**9,83): bad('a number that comes from a document')
if {r['sold_in_the_offering'] for r in H}!={'3378378'}: bad('the shares sold in the offering')
if not D('1.75')<=a/g<=D('2.5'): bad('there is no word for that')
W_='almost twice' if a/g<D('1.9') else 'more than twice' if a/g>D('2.1') else 'twice'
def need(w,n=1,t=R,name='README'):
    if t.count(w)!=n: bad(f'{name}: {t.count(w)} times and not {n}: {w[:90]}')
need(f"# Anthropic's seven founders have promised to give away stock worth about ${bn(a,0)} billion, {W_} what the Gates Foundation has\n")
need(f'At ${c} a share, the closing price of {day}, that is ${bn(a)} billion. The Gates Foundation\'s endowment was ${bn(g,0)} billion on June 30, 2026')
need(f'| | What is counted | At ${c}, the close of {day} | At ${V["offering_price"]}.00, the price of the offering |')
need(f"| Anthropic's seven founders | {V['pledge']}% of {shares:,} shares | ${bn(a)} billion | ${bn(a0)} billion |")
need(f"| Anthropic's own fund | {int(V['fund_shares']):,} shares, 5% of the company | ${bn(b)} billion | ${bn(b0)} billion |")
need(f'| The Gates Foundation | its endowment on June 30, 2026 | ${bn(g,0)} billion | ${bn(g,0)} billion |')
need(f'| Founder | Shares after the offering | 80% of them at ${c} |')
for r in H: need(f"| {r['who']} | {int(r['shares']):,} | ${bn(int(r['shares'])*V['pledge']/100*c)} billion |")
need(f'| Together | {shares:,} | ${bn(a)} billion |'); need(f"sold {int(H[0]['sold_in_the_offering']):,} shares in the offering"); need('table of owners on page 298')
need(f"is at most ${bn(V['brown_gift']*c,2)} billion at ${c}.")
need(f"has {V['chai_grants']} grants to it, ${(V['chai_committed']/10**6).quantize(D(1),ROUND_HALF_UP)} million committed since 2009, ${(V['chai_committed_since_june_2022']/10**6).quantize(D(1),ROUND_HALF_UP)} million of that since June 2022.")
need(f"${int(V['media_committed']):,} committed to 184 media organizations up to December 1, 2026"); need('184 media organizations',1,W['media_committed']['unit'],'the_sums')
need(f"are at most ${bn(V['options_and_units']*V['pledge']/100*c)} billion of the ${bn(a)} billion",1,LM,'LIMITS'); need(f'about {round(V["options_and_units"]/10**6)} million stock options',1,LM,'LIMITS'); need(f"promise was worth ${bn(a0)} billion",1,LM,'LIMITS')
if set(V)!={'pledge','fund_shares','gates_endowment','offering_price','brown_gift','options_and_units','chai_grants','chai_committed','chai_committed_since_june_2022','media_committed'}: bad('the rows of the_sums')
if (V['brown_gift'],V['options_and_units'],V['chai_grants'],V['chai_committed'],V['chai_committed_since_june_2022'],V['media_committed'])!=(20000000,20038800,213,859442279,287542273,574119441): bad('a number of a second table')
# the words
if len(q)!=len(Q) or len(Q)!=28: bad(f'{len(Q)} quotations')
for r in Q:
    if r['source_id'] not in S: bad(r['id']+' has no source')
    need(r['words'],1,LM if r['id']=='P6' else R,r['id']) if r['id'] not in('G1','K2') else None
if f"${bn(g,0)} billion" not in q.get('G1','') or 'June 30, 2026' not in q.get('G1',''): bad('the endowment and its day')
if '846,840,960' not in q.get('P2','') or '80%' not in q.get('P1',''): bad('the prospectus on shares and pledge')
inner=lambda t:t.replace('"','').replace("'",''); words=inner(' '.join(q.values())).lower()
for name,t in (('README',R),('LIMITS',LM)):
    t=re.sub(r'\]\([^)]*\)',']',t)
    for w in re.findall(r'(?<![\w("])"([^"\n]{3,}?)[.,?]?"(?![\w])',t):
        if inner(w).lower().strip(' .,?') not in words and w not in ('About','Class A','Who elected you'): bad(f'{name}: not among the quotations: {w[:70]}')
for w,i,s in (('Page 123, among the risks','P1','page 123'),('Page 13: "we contributed','P2','page 13'),('Page 149 says who decides','P3','page 149'),('and page 14 says that "the LTBT','P5','page 14'),('Page 253:\n\n> Dr. Neil','P4','page 253'),('Page 123, a few lines further down:\n\n> As such','P7','page 123'),('and page 14 says what this share can do:\n\n> Our Class F','P9','page 14'),('The condition stands on page 256.','P8','page 256'),("He isn't just anybody there. Page 293 of the prospectus: \"Holden Karnofsky, the spouse of Daniela Amodei",'P11','page 293'),('Page 113 says how much the seven have together after the offering:\n\n> our co-founders','P10','page 113')):
    need(w)
    if next((r['place'] for r in Q if r['id']==i),'')!=s: bad(f'{i} is not on {s}')
people=re.findall(r'^> \*\*(.+?):\*\* (.+)$',R,re.M)
if people!=[('Anderson Cooper',q.get('E1')),('Dario Amodei',q.get('E2')),('Anderson Cooper',q.get('E3')),('Dario Amodei',q.get('E4'))]: bad('the exchange on 60 Minutes')
pic=[l for l in R.split('\n') if l.startswith('![')]
need(q.get('K2','?'),1,R,'K2'); CUT='their personal economic interests in us will decrease while their voting control through the Founder LLC will remain unchanged'; need(CUT,1+len(pic),R,'the cut of the card')
if CUT not in q.get('P7',''): bad('the cut is not in P7')
if pic:
    if len(pic)!=1 or not pic[0].endswith('](CARD.png)'): bad('the picture line')
    for w in (f"{bn(a,0)}: what Anthropic's seven founders promised to give away, 80% of their shares at ${c}, the close of {day}",f'{bn(g,0)}: the endowment of the Gates Foundation on June 30, 2026',f'{bn(b,0)}: a fund that Anthropic owns, 5% of its stock','"'+CUT+'"','page 123 of','as long as each of them holds at least 2% of the shares they had at the offering.'): need(w,1,pic[0],'the picture line')
days={day,'June 30, 2026','December 11, 2026','December 13, 2026','October 18, 2026','November 16, 2025','February 24, 2026','December 1, 2026','May 14, 2026','November 23, 2026'}
for x in re.findall(r'(?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, 20\d\d',ALL):
    if x not in days: bad('date '+x)
for w,i in (('October 18, 2026','S2'),('May 14, 2026','S3'),('January 2026','S4'),('December 11, 2026','S5'),('June 30, 2026','S6'),('December 1, 2026','S7'),('February 24, 2026','S9'),('November 16, 2025','S11'),('December 13, 2026','S12')):
    if w not in S.get(i,{}).get('what',''): bad(i+' '+w)
for w in ('On December 13, 2026 CBS put a [long','On December 11, 2026 Tom Brown','on October 18, 2026, it wrote','on November 16, 2025. It was about the decisions on AI','February 24, 2026, about who','[Anthropic, May 14, 2026]','In January 2026 Dario','$113 billion on November 23, 2026','## They can give away the money and keep most of the votes','The 11.0% are the votes of their own shares','the trust, not the founders, picks most of the directors (page 14)','stay far above it','one of the seven founders and one of the first managers of the fund'): need(w)
need('signed the votes of their shares over to Dario Amodei (page 293), but not for shares that came from Amodei or family',1,LM,'LIMITS')
A={s['address'] for s in S.values()}; press={'https://github.com/kevinnbass/gates-foundation-media-grants','https://github.com/kevinnbass/chip-rules-record/tree/main/figures/anthropic_holders_votes_beside_shares','https://www.cbsnews.com/video/extended-interview-anthropic-ceo-dario-amodei/','https://sfstandard.com/2026/11/23/anthropic-founders-pledge-sf-philanthropy/','https://www.philanthropy.com/news/anthropics-300-billion-promise-leaves-nonprofit-leaders-asking-who-decides-and-when/'}
for u in re.findall(r'\]\(([^)]+)\)',ALL):
    if u.startswith('http'):
        if u not in A|press: bad('address '+u)
    elif u!='CARD.png' and not (O/u).exists(): bad('no file '+u)
for s in S.values():
    if s['address'] not in ALL: bad('source without a link '+s['source_id'])
    if not re.fullmatch(r'[0-9a-f]{64}',s['sha256_of_the_saved_file']): bad('hash of '+s['source_id'])
for m in F: print(m)
print(f'{bn(a)}, {bn(b)} and {bn(g)} billion dollars,',len(Q),'passages'); print('count:','FAIL' if F else 'PASS'); sys.exit(bool(F))
