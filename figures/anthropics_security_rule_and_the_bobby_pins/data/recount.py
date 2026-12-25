"""Looks up the four passages of the first table with what stands right before and behind them, counts the days between the change of the rule and the announcement, and looks for three words in the rule of today.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv; needs pdftotext)"""
import csv,datetime,html,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; Z=Path(sys.argv[1]); rd=lambda f:list(csv.DictReader(open(f,encoding='utf-8'),delimiter='\t')); bad=[]; R=(O/'README.md').read_text(encoding='utf-8')
W=lambda t:''.join(re.findall('[a-z0-9]',t.lower())); raw=lambda p:subprocess.run(['pdftotext','-raw',str(p),'-'],capture_output=True,check=True).stdout.decode('utf-8','replace')
F={r['source_id']:Z/r['file'] for r in rd(O/'sources.tsv')}; T={k:W(raw(p)) for k,p in F.items() if p.suffix=='.pdf'}; H=rd(O/'tables/what_they_wrote.tsv'); bad+=['four rows'] if len(H)!=4 else []
B=(('seemed to indicate this was the case in an internal email','Sharma CID Resp'),('SOC 2, NIST 800-53. 11','We are committed to further enhancing these protections'),('Deploying AI Systems Securely 11','We define basic insider risk as risk from an insider who does not have'),('cases of noncompliance and overall trends. 16','15 Cases deemed to present minimal additional risk'))
for r,(x,y) in zip(H,B):
    n=T[r['source_id']].count(W(x)+W(r['words'])+W(y)); ok=n==1 and r['words'] in R
    print(r['where'],'| found once, between the words named here:',ok); bad+=[r['where']] if not ok else []
day=lambda t:datetime.datetime.strptime(t,'%B %d, %Y').date(); a=re.search('Effective (May \\d+, 2025)',raw(F['S5']))[1]; p=html.unescape(re.sub('<[^>]+>',' ',F['S8'].read_text(encoding='utf-8',errors='replace'))); b=re.search('May \\d+, 2025',p)[0]
n=(day(b)-day(a)).days; print('rule changed',a,'| protection announced',b,'| days between:',n); bad+=['days'] if n!=8 else []
for w in ('ambiguous','most insider risk','basic insider risk'):
    n=T['S6'].count(W(w)); print('rule of today,',w+':',n,'| rules of 2025:',T['S4'].count(W(w)),'and',T['S5'].count(W(w))); bad+=[w] if n else []
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
