"""Compare source records, computed labels, summary, rendering, and optionally the underlying papers."""
import argparse, hashlib, re, sys
from pathlib import Path
from PIL import Image,ImageChops
sys.path.insert(0,str(Path(__file__).resolve().parent))
from prepare import ROOT as O, T, read, build, verify, norm
import draw_card as card
from alt import alt
from collect import collect
from crop import crop

def check(test,reason):
    if not test: raise ValueError(reason)

def run(folder):
    g=read(T/'gates.tsv')
    q={a['id']:a for a in read(T/'quotations.tsv')}
    s={a['source_id']:a for a in read(O/'sources.tsv')}
    rows,gaps,proof,c=card.data()
    year=[int(r['year']) for r in rows]
    check(year==sorted(set(year)) and len(year)==len(g)==6,'Expected six distinct chronological years')
    span=year[-1]-year[0]
    intervals=[int(r['interval']) for r in gaps]
    check(intervals==[b-a for a,b in zip(year,year[1:])],'Gaps disagree with years')
    check(sum(intervals)==span and str(span) in c['title'],'Headline and timeline disagree')
    print(' + '.join(map(str,intervals)),'=',span,'years')
    x=card.places(rows)
    check(all(abs((b-a)-(x[-1]-x[0])*n/span)<1 for a,b,n in zip(x,x[1:],intervals)),'Marks off scale')
    for name,expected in build().items():
        check(read(T/name)==expected,'Derived data changed in '+name)
    page=norm((O/'README.md').read_text())
    check(page.startswith('# '+norm(c['title']+' '+c['verdict'])),'Title')
    check((O/'ALT.txt').read_text()==alt(),'ALT differs')
    for a,r in zip(g,rows):
        check(a['year']==r['year'] and a['year'] in a['day'],'Dates disagree')
        check(a['address']==s[a['source_id']]['address'],'Address')
        check(a['reason_on_the_card'] in q[a['reason_quotation']]['words'],'Missing original risk')
        check(r['reason'] in q[r['reason_id']]['words'] and r['mark'] in r['reason'],'Changed quotation')
        check(r['rule_id'] in q and q[r['reason_id']]['source_id'] in r['sources'].split(', '),'Citation')
        check('| '+r['year']+' |' in page,'Missing date in README')
    for a in proof:
        check(a['passage']==q[a['quote_id']]['words'],'Proof passage')
    for k,a in q.items():
        check(a['source_id'] in s and norm(a['words']) in page,'Unlinked quotation '+k)
    for k,a in s.items():
        check(a['address'] in page and re.fullmatch('[0-9a-f]{64}',a['sha256_of_the_saved_file']),'Source '+k)
    for link in re.findall(r'\]\(([^)\s]+)\)',page):
        check(link.startswith('https://') or (O/link).is_file(),'Missing link '+link)
    if folder:
        verify(folder)
        for path,expected in collect(folder).items():
            check(read(O/path)==expected,'Source extraction changed in '+path)
        check(not ImageChops.difference(crop(folder),Image.open(O/'build/senate.png')).getbbox(),'Senate image differs')
        print(len(s),'source files matched.',len(q),'quotes or OCR anchors, supporting passages, metadata and Senate crop verified.')
    im=card.draw()
    check(im.size==(3000,3750) and not card.difference(im),'Card pixels differ')
    for width in (390,1000):
        small=im.resize((width,round(width*im.height/im.width)),Image.Resampling.LANCZOS)
        old=Image.open(O/f'preview{width}.png')
        check(small.size==old.size and not ImageChops.difference(small,old).getbbox(),'Preview differs')
    for p in O.rglob('*'):
        if p.suffix in ('.txt','.md','.py','.tsv'):
            check(not re.search('/'+r'(?:mnt|home|tmp|vault|staging)/',p.read_text()),'Local path in '+p.name)
    for line in (O/'MANIFEST.sha256').read_text().splitlines():
        digest,path=line.split('  ',1)
        check(hashlib.sha256((O/path).read_bytes()).hexdigest()==digest,'Digest differs for '+path)
    print(len(rows),'cases, two proposals, exact full-size and preview pixels.')
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--papers',type=Path)
    try:
        run(parser.parse_args().papers)
    except Exception as e:
        print('FAULT',e)
        sys.exit('count: FAIL')
    print('count: PASS')
