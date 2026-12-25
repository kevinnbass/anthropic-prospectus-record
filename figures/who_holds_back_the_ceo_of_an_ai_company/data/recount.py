"""Looks up the four passages of the first table with what stands right before and behind them, and counts how often the word CEO stands on the page of the rule with the list.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv; needs pdftotext)"""
import csv,html,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; Z=Path(sys.argv[1]); rd=lambda f:list(csv.DictReader(open(f,encoding='utf-8'),delimiter='\t')); bad=[]; R=(O/'README.md').read_text(encoding='utf-8')
W=lambda t:''.join(re.findall('[a-z0-9]',t.lower())); raw=lambda p:subprocess.run(['pdftotext','-raw',str(p),'-'],capture_output=True,check=True).stdout.decode('utf-8','replace'); F={r['source_id']:Z/r['file'] for r in rd(O/'sources.tsv')}
text=lambda p:raw(p) if p.suffix=='.pdf' else html.unescape(re.sub('<[^>]+>',' ',re.sub('(?is)<(script|style|noscript)[^>]*>.*?</(script|style|noscript)>',' ',p.read_text(encoding='utf-8',errors='replace')))); H=rd(O/'tables/what_they_wrote.tsv'); bad+=['four rows'] if len(H)!=4 else []
B=(('the possibility of unauthorized modification of models.','AI models have not been deliberately or inadvertently trained'),('recommendations for industry-wide safety from our RSP.','They are goals for the ecosystem as a whole'),('to ensure safety across the industry.','However, these recommendations will drive important aspects'),('rule-of-law protections are less well-established. AI companies.','AI companies control large datacenters'))
for r,(x,y) in zip(H,B):
    n=W(text(F[r['source_id']])).count(W(x)+W(r['words'])+W(y)); ok=n==1 and r['words'] in R
    print(r['day'],'|',r['where'],'| found once, between the words named here:',ok); bad+=[r['where']] if not ok else []
for k in ('S1','S2'):
    p=[x for x in raw(F[k]).split('\f') if 'malicious employees' in re.sub('\\s+',' ',x)]; n=[len(re.findall('CEO',x)) for x in p]; print(F[k].name,'| pages with the list:',len(p),'| the word CEO on it:',n); bad+=[k] if n!=[1] else []
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
