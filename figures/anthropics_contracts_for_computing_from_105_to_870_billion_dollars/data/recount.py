"""Reads every sum of this page out of the papers again and adds them up.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv)"""
import csv,html,re,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; Z=Path(sys.argv[1]); bad=[]
L={r['source_id']:r['file'] for r in csv.DictReader(open(O/'sources.tsv',encoding='utf-8'),delimiter='\t')}
def rd(i): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',(Z/L[i]).read_text(encoding='utf-8',errors='replace'))).replace('\xa0',' '))
R=list(csv.DictReader(open(O/'tables/the_contracts_by_day.tsv',encoding='utf-8'),delimiter='\t')); T={r['source_id']:rd(r['source_id']) for r in R}
lease=r'not yet commenced ?, with total estimated .{0,120}?lease obligations of approximately ((?:\$[\d.]+ billion ?(?:and )?)+)'
def last(t): return re.findall(r'[\d.]+(?= billion)',re.search(lease,t)[1])
for r in R:
    t=T[r['source_id']]; first=r['day']=='December 31, 2025'
    buy=round(int(re.search(r'Total non-cancelable contractual commitments \$ ?([\d,]+)',t)[1].replace(',',''))/1000,1) if first else float(re.search(r'minimum guaranteed commitments under these agreements were approximately \$([\d.]+) billion',t)[1])
    rent=[float(x) for x in re.findall(r'([\d.]+) billion',' '.join(m[0] if isinstance(m,tuple) else m for m in re.findall(r'(?:compute and infrastructure[^$]{0,420}?lease obligations of approximately )((?:\$[\d.]+ billion ?(?:and )?)+)',t)))]
    rent=rent[0] if first else rent[1]; new=float(re.search(r'after September 30, 2026 ?, with aggregate future minimum payment obligations of approximately \$([\d.]+) billion',t)[1]) if r['signed_after_september_30_billion_dollars'] else 0
    s=round(buy+rent+new,1); ok=(f'{buy:.1f}',f'{rent:.1f}',f'{s:.1f}')==(r['purchase_commitments_billion_dollars'],r['leases_not_yet_started_billion_dollars'],r['sum_billion_dollars']) and new==float(r['signed_after_september_30_billion_dollars'] or 0)
    print(r['day'],buy,'+',rent,'+',new,'=',s,ok); bad+=[] if ok else [r['day']]
O_=list(csv.DictReader(open(O/'tables/the_companys_own_total.tsv',encoding='utf-8'),delimiter='\t')); k=round(sum(float(x['billion_dollars']) for x in O_[:-1]),1); print("the company's own total:",k,O_[-1]['billion_dollars']); bad+=[] if f'{k:.1f}'==O_[-1]['billion_dollars'] else ['total']
print('recount: PASS' if not bad and len(R)==4 else 'recount: FAIL '+'; '.join(bad))
