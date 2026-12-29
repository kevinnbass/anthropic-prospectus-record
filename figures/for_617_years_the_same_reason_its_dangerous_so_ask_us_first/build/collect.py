"""Collect the additional passages and source locators from the original saved files."""
import sys,re,hashlib,datetime
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from prepare import read,write,T,ROOT,extract,norm

def collect(folder):
    s=read(ROOT/'sources.tsv')[:13]
    q=read(T/'quotations.tsv')[:24]
    for key,src,name,desc in [('S14',8,'CHRG-118shrg52706.pdf','printed record'),('S15',0,'johnson_p466.jpg','image of p. 466'),('S16',1,'w329.jpg','image of p. 312'),('S17',1,'wilkins_p317.jpg','image of p. 317'),('S18',2,'schroeder_p504.jpg','image of p. 504')]:
        r=s[src].copy()
        r.update(source_id=key,what=r['what']+', '+desc,file=name,sha256_of_the_saved_file=hashlib.sha256((folder/name).read_bytes()).hexdigest())
        if key=='S14':
            r['address']=r['address'].replace('/html/','/pdf/').replace('.htm','.pdf')
            r['saved']=s[11]['saved']
        s.append(r)
    paths={r['source_id']:folder/r['file'] for r in s}
    for r in s:
        if hashlib.sha256(paths[r['source_id']].read_bytes()).hexdigest()!=r['sha256_of_the_saved_file']:
            raise ValueError(r['source_id'])
    def take(src,start,end):
        t=norm(extract(paths[src]))
        i=t.index(start)
        return t[i:t.index(end,i)+len(end)]
    q.append(dict(q[7],id='Q25',words=take('S5',q[7]['words'],'His Government')))
    record=extract(paths['S12']).split('\f')
    pg=next(p for p in record if 'some policy is good' in p)
    q.append(dict(q[20],id='Q26',page=pg.strip().split()[0],words=take('S12','I think some policy','good.')))
    q.append(dict(q[3],id='Q27',words=take('S3','attacks on persons','and trust'),as_the_scan_reads='-'))
    q.append(dict(q[13],id='Q28',source_id='S14',words=take('S14','Thank you, Senator. Number one, I would form','safety standards.')))
    vote=take('S6','The Supreme Court held by a','either the Times or the Post.')
    oral=take('S8','an exhaustive declassification study','volumes.')
    elem=re.search(r'<time dateTime="([^"]+)">([^<]+)</time>',paths['S10'].read_text())
    date=datetime.date.fromisoformat(elem.group(1))
    assert date.strftime('%B %Y')==elem.group(2)
    detail=[('vote','S6','Chronology',vote,re.search(r'\d+–\d+',vote)[0]),
            ('review','S8','Griswold, oral argument',oral,oral.split('the ')[-1].rstrip('.')),
            ('minimum','S8','Griswold, oral argument',q[10]['words'],re.search(r'\d+ days',q[10]['words'])[0]),
            ('date','S10','HTML time element',elem.group(),date.strftime('%B %d, %Y')),
            ('role','S10','HTML description',re.search(r'Dario Amodei is the CEO of Anthropic',paths['S10'].read_text())[0],q[14]['who']),
            ('king','S5','Heading',take('S5','Charles II,','An Act'),norm(extract(paths['S5'])).split(',')[0])]
    return {'sources.tsv':s,'tables/quotations.tsv':q,'tables/details.tsv':[dict(zip(['label','source_id','location','extract','value'],a)) for a in detail]}
if __name__=='__main__':
    for path,rows in collect(Path(sys.argv[1])).items():write(ROOT/path,rows)
