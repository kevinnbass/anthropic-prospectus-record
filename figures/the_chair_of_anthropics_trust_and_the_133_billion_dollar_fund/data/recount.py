"""Multiplies the shares by the price again and counts the words in the report again.
python3 -I data/recount.py [FOLDER]   (with the folder of your copies: needs pdftotext)"""
import csv,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; rd=lambda n:list(csv.DictReader(open(O/n,encoding='utf-8'),delimiter='\t')); bad=[]
F=[r['number'] for r in rd('tables/the_fund.tsv')]; n=int(F[0].replace(',','')); c=round(float(F[1].strip('$'))*100); v=n*c/100; print(f'{n:,} shares at ${c/100:.2f} are ${v:,.0f}')
if F[2]!=f'${v:,.0f}' or F[3]!=f'${v/1e9:.2f} billion': bad.append('the sum')
if len(sys.argv)>1:
    P=Path(sys.argv[1]); S={r['source_id']:r['file'] for r in rd('sources.tsv')}
    t=re.sub(r'\s+',' ',subprocess.run(['pdftotext',str(P/S['S5']),'-'],capture_output=True,check=True).stdout.decode('utf-8','replace'))
    for r in rd('tables/the_search.tsv'):
        k=t.count(r['words']); print(r['words'],k)
        if str(k)!=r['times_in_the_report']: bad.append(r['words'])
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
