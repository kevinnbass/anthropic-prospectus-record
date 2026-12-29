"""Build the timeline and two enlargements. With --papers also verify the extracts against the saved editions."""
from pathlib import Path
import argparse, csv, hashlib, html, json, re, subprocess
ROOT=Path(__file__).resolve().parents[1]
T=ROOT/'tables'

def read(path):
    with path.open(encoding='utf-8') as f:
        return list(csv.DictReader(f,delimiter='\t'))

def write(path, rows):
    with path.open('w',encoding='utf-8') as f:
        w=csv.DictWriter(f,list(rows[0]),delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def norm(t):
    t=t.translate(str.maketrans('‘’“”','\'\'""'))
    return re.sub(r'\s+([.,;])',r'\1',re.sub(r'\s+',' ',re.sub(r'- ?\n\s*','',t))).strip()

def extract(p):
    if p.suffix=='.pdf':
        t=subprocess.check_output(['pdftotext','-raw',str(p),'-']).decode()
    elif p.suffix=='.json':
        j=json.loads(p.read_bytes())
        t=j['tweet']['text'] if 'tweet' in j else ' '.join(b['text'] for c in j['transcript']['sections'] for u in c['turns'] for b in u['text_blocks'])
    elif p.suffix=='.txt':
        t=p.read_text(encoding='utf-8')
    else:
        t=html.unescape(re.sub(r'<[^>]+>', ' ',re.sub(r'(?is)<(script|style)\b.*?</\1>', ' ',p.read_text(encoding='utf-8'))))
    return t

def verify(folder):
    raw={}
    for s in read(ROOT/'sources.tsv'):
        p=folder/s['file']
        if hashlib.sha256(p.read_bytes()).hexdigest()!=s['sha256_of_the_saved_file']:
            raise ValueError('Source changed: '+s['file'])
        if p.suffix!='.jpg':
            raw[s['source_id']]=extract(p)
    texts={k:(norm(t),norm(t.replace('\n',' '))) for k,t in raw.items()}
    for q in read(T/'quotations.tsv'):
        term=q['words'] if q['as_the_scan_reads']=='-' else q['as_the_scan_reads']
        if not any(norm(term) in t for t in texts[q['source_id']]):
            raise ValueError('Missing passage '+q['id'])
    for r in read(T/'evidence.tsv'):
        if not any(norm(r['needle']) in t for t in texts[r['source_id']]):
            raise ValueError('Missing evidence '+r['claim'])
    return raw

def build():
    g=read(T/'gates.tsv')
    qs={q['id']:q for q in read(T/'quotations.tsv')}
    s={r['source_id']:r['what'] for r in read(ROOT/'sources.tsv')}
    detail={a['label']:a['value'] for a in read(T/'details.tsv')}
    def q(k): return qs[k]['words']
    def words(k,start,end):
        v=q(k)
        i=v.index(start)
        return v[i:v.index(end,i)+len(end)]
    years=[int(a['year']) for a in g]
    count=len(g)
    year=str(years[-1]-years[0])
    num=('zero','one','two','three','four','five','six','seven')
    numeral=num[count]
    gov='The '+q('Q15').split()[1]
    sa,da=[v['label_on_the_card'].split(': ')[1] for v in g[-2:]]
    what=['New English Bible translations',g[1]['label_on_the_card'],'Books printed in England',g[3]['label_on_the_card'],'AI above a certain scale','Frontier AI models']
    request=[g[0]['who'],g[1]['who'].replace(', with the',' and the'),g[2]['who'].replace('The King',detail['king']),g[3]['who'].replace('The United States','U.S.'),sa,da]
    decide=['A bishop or a provincial council','Church examiners','Licensers by subject','Supreme Court','A new agency',gov]
    action=['Before reading','In Rome, the vicar and palace master','State affairs went to secretaries of state',f'Rejected the request to stop publication, {detail["vote"]}','Grant or revoke a license','Block training or release']
    why=[q('Q1').split('another is ')[1],q('Q4'),q('Q25').split(' and His Government')[0],q('Q9'),q('Q13'),words('Q15','if they','public')]
    highlight=[a['reason_on_the_card'] for a in g]
    highlight[4]=words('Q13','if this','quite wrong')
    kind=['Church rule','Papal decree','Printing act','Lawsuit','Proposal','Proposal']
    links=['S1, S2','S3','S5','S6, S7, S8','S9, S14','S10, S11']
    notes=['']*count
    notes[3]=f'Review of {detail["review"]}, at least {detail["minimum"]}'
    rows=[]
    for i,a in enumerate(g):
        rows.append(dict(year=a['year'],day=detail['date'] if i==count-1 else a['day'],subject=what[i],kind=kind[i],asked=request[i],note=notes[i],reason=why[i],mark=highlight[i],decider=decide[i],action=action[i],reason_id='Q25' if i==2 else a['reason_quotation'],rule_id=a['gate_quotation'],sources=links[i]))
    dates=[a['day'] for a in g]
    captions=[f"Senate hearing  ·  {dates[-2]}  ·  p. {qs['Q14']['page']}",s['S10'].split(', ',1)[1].split(', November')[0]+'  ·  '+detail['date']]
    labels=['An agency could revoke a license','Government could block a release']
    proof=[]
    for i,k in enumerate(('Q28','Q15')):
        proof.append(dict(panel=str(i+2),year=g[i-2]['year'],author=qs[k]['who'],heading=labels[i],citation=captions[i],quote_id=k,passage=q(k),source_id=['S14','S10'][i]))
    yr25=s['S12'].split()[-1]
    alt=qs['Q14']['who'].split()[-1]
    org=qs['Q16']['who']
    gaps=[dict(start=g[i]['year'],end=g[i+1]['year'],interval=str(b-a),label=f'{b-a} years') for i,(a,b) in enumerate(zip(years,years[1:]))]
    context=[
        dict(label='index',text=str(int(proof[0]['panel'])-1),source='Panel order'),
        dict(label='title',text=f'For {year} years, the same reason:',source='gates.tsv'),
        dict(label='verdict',text='It’s dangerous, so ask us first.',source='Editorial paraphrase'),
        dict(label='deck',text=f'{numeral.title()} calls for prior approval, from English Bible translations to frontier AI.',source='gates.tsv'),
        dict(label='panel',text=f'{num[kind.index("Lawsuit")].title()} rules, a court case and {num[kind.count("Proposal")]} AI proposals',source='gates.tsv'),
        dict(label='senate',text=f'{s["S12"].split(", ")[-2]}, {yr25}   ·   {alt} called “{words("Q20","heavy handed","approval")}” disastrous, and also said: “{q("Q26")}”',source='S12'),
        dict(label='essay',text=f'{s["S11"].split(", ",2)[2]}   ·   {org} backed laws that would apply to “{words("Q16","every","us")}”.',source='S11'),
        dict(label='foot',text=f'We picked these {numeral}. The U.S. government lost in {years[3]}. Both AI proposals leave the decision to government.',source='S7, S9, S10'),
        dict(label='sources',text='Sources   '+s['S1'].split(',')[0].split()[-1]+' pp. '+g[0]['page'].replace('-','–')+' · '+s['S3'].split(',')[0].split()[-1]+' p. '+g[1]['page']+' · '+s['S5'].split(',')[0]+' §§ I–II · FJC p. '+g[3]['page']+' · '+s['S7'].split(', ')[1]+' · Oyez · Senate hearings',source='sources.tsv')]
    return {'stations.tsv':rows,'passages.tsv':proof,'copy.tsv':context,'intervals.tsv':gaps}

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--papers',type=Path)
    a=p.parse_args()
    if a.papers: verify(a.papers)
    for name,rows in build().items(): write(T/name,rows)
