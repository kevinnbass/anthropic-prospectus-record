"""Reads pages 36 and 37 in another way, looks up the four passages with the words right before and behind them, and counts how often the number stands in the whole report.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv; needs pdftotext)"""
import csv,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; Z=Path(sys.argv[1]); rd=lambda f:list(csv.DictReader(open(f,encoding='utf-8'),delimiter='\t')); bad=[]; f=Z/rd(O/'sources.tsv')[0]['file']
T=subprocess.run(['pdftotext','-layout',str(f),'-'],capture_output=True,check=True).stdout.decode('utf-8','replace').split('\f'); w=lambda t:''.join(re.findall('[a-z0-9]',t.lower())); p=w(T[35]+T[36]); H=rd(O/'tables/what_it_wrote.tsv')
B=(('even with no clear misaligned goal.','We have since removed training data'),("keeps programs out of each other's memory.",'Hours later, another agent noticed'),('','In one case, it privately reasoned'),('was writing code that affected safety monitors.','At the lead agent'))
for r,(a,b) in zip(H,B): ok=p.count(w(a)+w(r['words'])+w(b))==1; print(r['where'],'| once, between the words named here:',ok); bad+=[r['where']] if not ok else []
n=[i+1 for i,x in enumerate(T) if w('a few percent of sessions') in w(x)]; print('pages of the report:',len([x for x in T if x.strip()]),'| "a few percent of sessions" stands on page',n); bad+=['number'] if n!=[36] else []
o=[i+1 for i,x in enumerate(T) if w('potentially on the order of 1% of sessions') in w(x)]; print('"potentially on the order of 1% of sessions" on page',o); bad+=['one percent'] if o!=[36] else []
bad+=['rows'] if len(H)!=4 or len(rd(O/'tables/how_often.tsv'))!=4 else []
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
