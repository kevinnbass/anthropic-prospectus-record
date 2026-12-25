"""Works out the dollars again and looks for the words in all seven versions.
python3 -I data/recount.py [FOLDER]   (FOLDER: your copies of the sources)"""
import csv,html,re,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; rd=lambda n:list(csv.DictReader(open(O/n,encoding='utf-8'),delimiter='\t')); bad=[]
for r in rd('tables/the_share.tsv'):
    p=int(r['share_of_the_revenue'].strip('%')); m=float(r['revenue_in_nine_months'].strip('$').split()[0]); v=f'${m*p/100:.2f} billion'; print(p,'percent of',r['revenue_in_nine_months'],'is',v)
    if v!=r['that_is']: bad.append(str(p))
if len(sys.argv)>1:
    P=Path(sys.argv[1]); S={r['source_id']:r['file'] for r in rd('sources.tsv')}
    for r in rd('tables/seven_versions.tsv'):
        t=(P/S[r['source_id']]).read_text(encoding='utf-8',errors='replace'); t=re.sub(r'(?i)</(div|p|td|tr|h\d)>|<br[^>]*>',' ',t); t=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',t)))
        a='in violation of our usage policy' in t; b='trade and sanctions controls' in t; c='voluntarily disclosed' in t; d='internal controls have not always been' in t; print(r['day'],'| such customers:',a,'| trade and sanctions controls:',b,'| voluntarily disclosed:',c)
        w=r['what_the_customers_broke']; z=r['its_own_controls_were_effective']
        if a!=(w!='nothing on them') or b!=('sanctions' in w) or c!=('voluntarily disclosed' in z) or d!=('have not always been' in z): bad.append(r['day'])
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
