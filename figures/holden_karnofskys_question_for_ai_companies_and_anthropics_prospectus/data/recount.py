"""Counts the names in the lobbying reports again, and looks up both sentences with the ones behind them.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv)"""
import csv,html,re,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; Z=Path(sys.argv[1]); rd=lambda f:list(csv.DictReader(open(f,encoding='utf-8'),delimiter='\t')); F={r['source_id']:Z/r['file'] for r in rd(O/'sources.tsv')}; bad=[]; R=(O/'README.md').read_text(encoding='utf-8')
names={}
for r in rd(F['S5']): names.setdefault(r['quarter'],set()).add(r['name'].upper())
T={r['quarter']:r['people_named'] for r in rd(O/'tables/the_count.tsv')}
for q,k in (('first quarter of 2025','2025 Q1'),('third quarter of 2026','2026 Q3')): print(q,len(names[k])); bad+=[q] if T.get(q)!=str(len(names[k])) or f'| {q} | {len(names[k])} |' not in R else []
bad+=['7 and 42 in the text'] if 'named 7 people' not in R or 'it was 42.' not in R else []
text=lambda p:re.sub(r'[^a-z0-9]','',html.unescape(re.sub('<[^>]+>',' ',re.sub('(?is)<(script|style|noscript)[^>]*>.*?</(script|style|noscript)>',' ',p.read_text(encoding='utf-8',errors='replace')))).lower()); w=lambda x:re.sub(r'[^a-z0-9]','',x.lower())
G=rd(O/'tables/quotations.tsv'); C={'S1':text(F['S1']),'S3':text(F['S3'])}; H=rd(O/'tables/the_question_and_the_answer.tsv')
for row,start in zip(H,('Forexample','Howeverasapbc')):
    a=w(row['words']); t=C[row['source_id']]; i=t.find(a); ok=i>=0 and t[i+len(a):].startswith(start.lower()) and any(q['words']==row['words'] for q in G); print(row['day'],row['who'],'found, and the next sentence is the one on the page:',ok); bad+=[row['day']] if not ok else []
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
