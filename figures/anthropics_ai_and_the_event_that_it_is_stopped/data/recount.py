"""Reads page 28 of the report and the definition of an incident in the bill again.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv)"""
import csv,html,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; Z=Path(sys.argv[1]); H=list(csv.DictReader(open(O/'tables/what_they_wrote.tsv',encoding='utf-8'),delimiter='\t')); bad=[]; w=lambda s:''.join(re.findall('[a-z0-9]',s.lower().replace('\u2019','')))
R=subprocess.run(['pdftotext','-raw',str(Z/'risk_dec.pdf'),'-'],capture_output=True,check=True).stdout.decode('utf-8','replace').split('\f'); where=[i+1 for i,p in enumerate(R) if w(H[0]['words']) in w(p)]; print('the sentence stands on page',where); bad+=[] if where==[28] else ['page']
ok=w(H[0]['words'])+w(H[1]['words']) in w(R[27]); print('the one on ordinary work is the next sentence:',ok); bad+=[] if ok else ['next sentence']
n=len(re.findall(r'(?i)in the event that they\s+were stopped',' '.join(R))); print('in the whole report:',n); bad+=[] if n==1 else ['count']
b=w(html.unescape(re.sub(r'<[^>]+>',' ',(Z/'hr9917_ai_kill_switch_act.html').read_text(encoding='utf-8',errors='replace')))); i=b.index('coveredincidenttheterm'); ok=b.find('sabotageof',i)<b.find(w(H[3]['words']),i)<b.find('alossofcontrolscenario',i) and b.count(w(H[3]['words']))==1; print('(C) stands between (A) and (D):',ok); bad+=[] if ok else ['the bill']
print('recount: PASS' if not bad and len(H)==4 else 'recount: FAIL '+'; '.join(bad))
