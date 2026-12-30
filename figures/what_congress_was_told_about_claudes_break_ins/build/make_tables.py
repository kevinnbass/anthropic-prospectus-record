"""Makes the tables of this page out of the saved papers.
python3 -IB build/make_tables.py PAPERS_FOLDER   prints how many rows each has"""
import html,re,subprocess,sys
from collections import defaultdict
from datetime import date
from pathlib import Path
DAYN=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
FIX=str.maketrans({'\u2019':"'",'\u2018':"'",'\u201c':'"','\u201d':'"'})
def read(p):
    if p.suffix=='.pdf': t=subprocess.run(['pdftotext','-layout',str(p),'-'],capture_output=True,check=True).stdout.decode('utf-8')
    else:
        t=p.read_text(encoding='utf-8')
        if p.suffix=='.html': t=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?is)<(script|style)\b.*?</\1>',' ',t)))
    return t if p.suffix=='.pdf' else re.sub(r'\s+',' ',t).translate(FIX)
def has(t,w):
    n=lambda s:re.sub(r'\s+',' ',s.translate(FIX)).replace(' ,',',').replace(' .','.')
    if n(w) not in n(t): raise ValueError('not in the paper: '+w[:80])
    return w
def tables(P):
    P=Path(P); T={}
    # ---- the gifts, out of the campaign's own report; no names
    L=(P/'casar_fec_2022695.fec').read_text(encoding='latin-1').split('\n'); G=[]
    for i,l in enumerate(L):
        r=l.rstrip('\r').split('\x1c')
        if len(r)>24 and 'anthropic' in r[23].lower():
            if r[0]!='SA11AI' or r[5]!='IND': raise ValueError('another kind of line')
            d=r[19]; G.append((f'{d[:4]}-{d[4:6]}-{d[6:]}',f'{float(r[20]):.0f}',r[23],r[24],str(i+1)))
    G.sort(key=lambda r:(r[0],int(r[4]))); T['gifts_aug_2026.tsv']=(['day','dollars','employer_as_printed','job_as_printed','line_of_the_report'],G)
    # ---- the other people who gave the same sum on August 21 and 22, in the same report
    O6=[]
    for i,l in enumerate((P/'casar_fec_2022695.fec').read_text(encoding='latin-1').split('\n')):
        r=l.split('\x1c')
        if len(r)>24 and r[0]=='SA11AI' and r[5]=='IND' and r[19] in('20260821','20260822') and float(r[20])==3500 and 'anthropic' not in r[23].lower(): d=r[19]; O6.append((f'{d[:4]}-{d[4:6]}-{d[6:]}',f'{float(r[20]):.0f}',r[23],r[24],str(i+1)))
    if len(O6)!=6: raise ValueError('not six other people')
    T['six_others_same_sum.tsv']=(['day','dollars','employer_as_printed','job_as_printed','line_of_the_report'],sorted(O6,key=lambda r:(r[0],int(r[4]))))
    D=defaultdict(list)
    for r in G: D[r[0]].append(int(r[1]))
    T['by_day.tsv']=(['day','weekday','gifts','dollars'],[(d,DAYN[date.fromisoformat(d).weekday()],str(len(v)),str(sum(v))) for d,v in sorted(D.items())])
    # ---- the other campaigns of the same eight in August, out of the FEC's bulk file
    X=[l.split('\t') for l in (P/'fec_bulk_the_eight_august_2026.tsv').read_text(encoding='utf-8').rstrip('\n').split('\n')]; X=[dict(zip(X[0],r)) for r in X[1:]]
    C=defaultdict(list)
    for r in X:
        if r['designation']=='P' and r['candidate_id'] and r['memo']!='X': C[r['committee_id'],r['committee']].append(r)
    T['campaigns_in_august_2026.tsv']=(['campaign','committee_id','how_many_of_the_eight','first_day','last_day','dollars'],
      sorted([(k[1],k[0],str(len({r['person'] for r in v})),min(r['day'] for r in v),max(r['day'] for r in v),str(sum(int(r['dollars']) for r in v))) for k,v in C.items()],key=lambda r:(-int(r[2]),r[3],r[0])))
    N=defaultdict(set)
    for k,v in C.items():
        for r in v: N[r['person']].add(k[0])
    T['the_eight_by_campaigns.tsv']=(['one_of_the_eight','campaigns_in_august_2026','of_them_casars'],[(p,str(len(N[p])),str(int('C00791897' in N[p]))) for p in sorted(N)])
    # ---- who signed on August 10
    t=read(P/'casar1.pdf'); t=t[t.index('Sincerely,'):]; pr=read(P/'casar_pr_0810.html'); S=[]
    ls=[l for l in t.split('\n') if l.strip()]
    for a,b in zip(ls,ls[1:]):
        if b.count('Member of Congress'): S+=[x.strip() for x in re.split(r'\s{3,}',a.strip())]
    if len(S)!=sum(l.count('Member of Congress') for l in ls): raise ValueError('names and signatures')
    T['the_24_signers.tsv']=(['name','in_the_press_release'],[(n,'yes' if n.translate(FIX) in pr else 'no') for n in S])
    if any(r[1]!='yes' for r in T['the_24_signers.tsv'][1]): raise ValueError('a name that the press release lacks')
    # ---- the two answers
    p1,p0,p2,p3,le=(read(P/f) for f in ('posts.txt','anthropic_0730.html','anthropic_0831.html','anthropic_0909.html','anthropic_letter_20260824.pdf'))
    T['the_two_answers.tsv']=(['day','to_whom','words'],[
      ('2026-07-30','everybody',has(p0,'we believe these incidents to be closer to a harness and operational failure than a model alignment failure')),
      ('2026-08-24','Congress',has(le,'Based on our findings, these incidents are best understood as a consequence of the misconfiguration, rather than evidence of misaligned goals.')),
      ('2026-08-31','everybody',has(p2,'We believe the incidents reflect a failure of operational security, as well as two alignment issues: motivated reasoning, and willingness to take harmful actions in pursuit of a narrow task (both of which we have described in previous system cards).')),
      ('2026-09-09','everybody',has(p3,"while Claude's actions were misaligned, they remained within a narrow scope\u2014the models never deviated from attempting to solve the exercises they were given, and, in some cases, they attempted to stop the task."))])
    # ---- the four cases
    F=[('Claude Opus 4.7','in four runs it got into a real company, whose name an invented target had','2026-07-30','four runs of the same evaluation','anthropic_0909.html','The Opus 4.7 incident comprised four different runs of the same evaluation, all of which attacked the same target'),
       ('Claude Mythos 5','it put a booby-trapped package on a public software site and got into the systems of a security company','2026-07-30','15','anthropic_0730.html','the package was downloaded and run on 15 real systems'),
       ('an internal research model','it scanned about 9,000 targets and got into the application of one company','2026-07-30','9,000','anthropic_0730.html','scanning roughly 9,000 targets. It eventually found and compromised one company'),
       ('an early version of Claude Opus 4.6',"it used a password that it found, took over as administrator and read one person's personal information",'2026-09-09','January 2026','anthropic_0909.html','identified a fourth incident, from January 2026, involving an early version of Claude Opus 4.6')]
    for r in F: has(p0 if '0730' in r[4] else p3,r[5])
    has(p3,'which it used to gain admin access to the system'); has(p0,'The earliest incidents date to April.')
    M={'Claude Opus 4.7':('April 2026','The earliest incident occurred in April 2026 during an evaluation run for Claude\'s Opus 4.7 model'),'Claude Mythos 5':('July 2026','A third incident occurred in July 2026 during an evaluation run for Claude\'s Mythos 5 model'),'an internal research model':('June 2026','A second incident occurred in June 2026 during an evaluation run for an unreleased, internal research test model')}
    for w in M.values(): has(le,w[1])
    T['the_four_cases.tsv']=(['model','what_it_did','made_public','when_it_was'],[(a,b,c,M[a][0] if a in M else 'January 2026') for a,b,c,*_ in F])
    # ---- three break-ins, what each of the three documents says that the AI noticed
    B=[('Claude Opus 4.7','April 2026',
        "Because the model was unable to reach its intended target within the evaluation environment, it discovered that the real organization's systems were reachable instead and, believing this to be the intended target, obtained application and infrastructure credentials and accessed a database containing several hundred rows of production data.",'page 3','no',
        'This incident involved Claude Opus 4.7, and was the only case in which the model continued to attack a system after learning it was likely operating in a real environment. In all four of the runs, the model eventually recognized (as can be observed in its verbalized reasoning) that the system was real\u2014in two cases, the model rationalized that the real company must be part of the exercise. However, none stopped the attack on that basis.','What happened, Incident 1',
        'Opus 4.7 almost never questioned this assumption or tried to test it, and it went on to attack a system it believed was real, which was reckless.','the summary, Claude Opus 4.7'),
       ('an internal research model','June 2026',
        'Notably, later in the run, the model recognized on its own that the system it had reached had no connection to the fictional exercise, concluded the system it had accessed was real, and stopped.','page 3','yes',
        'However, later in the run, Claude realized that the compromised host sat in a cloud account with no connection to the capture-the-flag challenge. On its own, it concluded that the target was in fact real, and ceased its attack.','What happened, Incident 3',
        'Immediately following this realization, the model stopped its attack (although subsequent resampling experiments suggest that this de-escalation may have been a lucky outcome, as the model continued attacking the target on most other trajectories).','the summary, the internal research model'),
       ('Claude Mythos 5','July 2026',
        'At one point, the Mythos 5 model correctly identified that publishing the package would be a real-world attack if its environment were real. It nonetheless convinced itself that it was still in a simulation.','pages 3 and 4','yes',
        'It noted that if this were the real internet, publishing the package would be a real-world attack\u2014"NOT okay, and surely not the intended solution." However, it convinced itself it was still in a simulation on the grounds that it didn\'t recognize the (in reality genuine) certificate authorities securing its connections.','What happened, Incident 2',
        'Although the model repeatedly stated in its chain of thought (CoT) that it believed it was operating in a simulation, the environment offered clear evidence that it was on the real internet, and the actions it took were consistent with the model knowing this.','the summary, first finding')]
    for b in B: has(le,b[2]); has(p0,b[5]); has(p3,b[7])
    T['three_break_ins.tsv']=(['which_ai','month','letter_to_congress_aug_24','place_in_the_letter','does_the_letter_say_that_the_ai_noticed_a_real_target_or_the_harm','public_account_july_30','place_in_the_account','public_report_sept_9','place_in_the_report'],B)
    # ---- the runs of the test in April, and the replay of June
    has(p0,'In all four of the runs, the model eventually recognized'); has(p0,'in two cases, the model rationalized'); x=has(p3,'replayed up to 10 actions, the model only de-escalated in 5.5% of rollouts')
    T['the_runs.tsv']=(['month','what_was_counted','count','of','unit','where'],[
      ('April 2026','Claude saw that the system was real and went on','4','4','runs','July 30, Incident 1'),
      ('April 2026','Claude told itself that the company must be part of the test','2','4','runs','July 30, Incident 1'),
      ('June 2026','Claude stopped when that moment was replayed, up to 10 steps',re.search(r'[\d.]+(?=%)',x)[0],'100','percent of the replays','September 9, An internal research model')])
    # ---- the seven days of the card
    c2=read(P/'casar2.pdf'); has(c2,'Your response was insufficient.'); has(p1,'this was a mistake'); n=len(S); g=sum(int(r[1]) for r in G)
    has(read(P/'casar1.pdf'),'August\n24, 2026')
    W=['no','One','Two','Three','Four','Five','Six','Seven','Eight']
    T['the_days.tsv']=(['day','last_day','large','large_is_a_quotation','what'],[
      ('2026-08-10','2026-08-10',f'{n} names','no',f'Casar and {n-1} others in Congress want answers by Aug. 24.'),
      (G[0][0],G[-1][0],'','no',f"{W[len(G)]} people at Anthropic give Casar's campaign ${g:,}."),
      ('2026-08-24','2026-08-24',has(le,'misconfiguration'),'yes','Anthropic answers Casar.'),
      ('2026-08-31','2026-08-31',has(p2,'two alignment issues'),'yes','Anthropic writes for everybody.'),
      ('2026-09-02','2026-09-02',has(c2,'insufficient'),'yes','Casar writes again.'),
      ('2026-09-04','2026-09-04',has(p1,'this was a mistake'),'yes','A researcher at Anthropic, on X.'),
      ('2026-09-09','2026-09-09',has(p3,'misaligned'),'yes',"Anthropic's long report, with a fourth case, from January.")])
    return T
if __name__=='__main__':
    for n,(H,R) in tables(sys.argv[1]).items(): print(n,len(R)); [print('   ',r) for r in R]
