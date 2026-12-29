"""Draw the six dated cases, the Senate crop and the essay. All visible copy comes from the tables."""
from pathlib import Path
import sys,functools
from PIL import Image,ImageDraw,ImageFont,ImageChops
sys.path.insert(0,str(Path(__file__).resolve().parent))
from prepare import ROOT as O, T, read
BG,INK,SEC,MUT,RULE='#faf9f5','#141413','#4a4843','#706b61','#d8d3c8'
RUST,GREEN,YELLOW='#9a3e20','#2f6b4a','#ffe57b'
W,H,L,R=3000,3750,98,2902
FONTS={'serif':'newsreader.woff2','sans':'inter.woff2'}
@functools.lru_cache(None)
def font(size,weight=500,family='sans'):
    assert size>=40
    f=ImageFont.truetype(str(O/'build/fonts'/FONTS[family]),size)
    f.set_variation_by_axes([weight if 'eight' in str(a['name']) else a['maximum'] for a in f.get_variation_axes()])
    return f

def table(name): return read(T/name)
def data():
    return table('stations.tsv'),table('intervals.tsv'),table('passages.tsv'),{r['label']:r['text'] for r in table('copy.tsv')}

def places(rows):
    years=[int(r['year']) for r in rows]
    return [round(L+36+(R-L-334)*(x-years[0])/(years[-1]-years[0])) for x in years]

def draw(verbose=False):
    g,gaps,proof,c=data()
    im=Image.new('RGB',(W,H),BG)
    d=ImageDraw.Draw(im)
    def line(y,color=RULE,t=3):
        d.line((L,y,R,y),color,t)
    def tx(x,y,text,f,color=INK,anchor='ls'):
        box=d.textbbox((x,y),text,font=f,anchor=anchor)
        if box[0]<0 or box[2]>W or box[3]>H: raise ValueError((text,box))
        d.text((x,y),text,font=f,fill=color,anchor=anchor)
    def fit(t,width,size,w=600,fam='sans'):
        while font(size,w,fam).getlength(t)>width:size-=1
        return font(size,w,fam)
    def flow(x,y,w,t,size,weight,leading,color=INK,mark='',yellow=False,fam='sans',maxtop=None):
        f=font(size,weight,fam)
        fm=f if yellow else font(size,720,fam)
        ranges=[]
        for phrase in ([mark] if isinstance(mark,str) else mark):
            if phrase:ranges.append((t.index(phrase),t.index(phrase)+len(phrase)))
        tokens=t.split(' ')
        index=0
        rows=[[]]
        length=0
        for word in tokens:
            marked=any(a<index+len(word) and b>index for a,b in ranges)
            current=fm if marked else f
            width=current.getlength(word)
            if length+width>w:
                rows.append([])
                length=0
            assert width<=w,(word,w)
            rows[-1].append((length,word,current,marked,width))
            length+=width+f.getlength(' ')
            index+=len(word)+1
        if maxtop is not None and len(rows)>maxtop:
            if size>48:return flow(x,y,w,t,size-1,weight,leading,color,mark,yellow,fam,maxtop)
            raise ValueError((t,len(rows)))
        for row in rows:
            if yellow:
                for at,word,ft,yes,wide in row:
                    if yes:d.rectangle((x+at-6,y-int(size*.76),x+at+wide+12,y+int(size*.16)),YELLOW)
            for at,word,ft,yes,wide in row:
                tx(x+at,y,word,ft,RUST if yes and not yellow else color)
            y+=leading
        if verbose:print(size,len(rows),t[:32])
        return y-leading
    def head(y,num,label,note=''):
        line(y,INK,5)
        title=num+'   '+label
        f=font(65,735)
        tx(L,y+82,title,f)
        if note:
            tx(R,y+80,note,fit(note,R-L-f.getlength(title)-65,50,550),SEC,'rs')
    h=fit(c['title'],R-L,220,650,'serif')
    tx(L,197,c['title'],h)
    tx(L,395,c['verdict'],h,RUST)
    tx(L,500,c['deck'],fit(c['deck'],R-L,64,535),SEC)
    head(550,c['index'],c['panel'])
    y=777
    xs=places(g)
    d.line((xs[0],y,xs[-1],y),SEC,6)
    for i,(r,x) in enumerate(zip(g,xs)):
        if i>=4:
            dy=-1 if i==4 else 1
            d.line((x,y,x,y+dy*73,x+47,y+dy*73),INK,7)
            tx(R,y-45 if dy<0 else y+102,r['year'],font(80,665,'serif'),INK,'rs')
        else:
            d.ellipse((x-14,y-14,x+14,y+14),INK)
            tx(L if not i else x,y-43,r['year'],font(80,665,'serif'),INK,'ms' if i else 'ls')
    for i,gap in enumerate(gaps):
        if i==len(gaps)-1:
            tx(R-14,y+17,gap['label'],font(48,570),SEC,'rs')
        else:
            tx((xs[i]+xs[i+1])/2,y+74,gap['label'],font(48,540),MUT,'ms')
    x1,x2,x3,x4=L,666,1222,2375
    for x,t,col in zip([x1,x2,x3,x4],['What was at stake','Who wanted review','What could go wrong, in their words','Who could say no'],[SEC,SEC,RUST,GREEN]):
        tx(x,959,t,font(50,685),col)
    top=995
    for i,r in enumerate(g):
        line(top,SEC if not i else RULE,4 if not i else 3)
        tx(x1,top+78,r['year'],font(79,660,'serif'))
        tx(x1+237,top+70,r['kind'],fit(r['kind'],x2-x1-255,48,590),MUT)
        flow(x1,top+139,x2-x1-37,r['subject'],56,680,59,maxtop=2)
        base=flow(x2,top+66,x3-x2-48,r['asked'],58 if i>=4 else 55,685 if i>=4 else 585,62,maxtop=3)
        if r['note']:
            flow(x2,base+60,x3-x2-42,r['note'],48,475,54,SEC,maxtop=2)
        flow(x3,top+66,x4-x3-52,'“'+r['reason']+'”',55,450,60,mark=r['mark'],maxtop=3)
        b=flow(x4,top+65,R-x4,r['decider'],54,710,56,GREEN,maxtop=2)
        flow(x4,b+60,R-x4,r['action'],48,480,53,SEC,maxtop=2)
        top+=239
    a,b=proof
    head(top,a['panel'],a['heading'],a['author']+'  ·  '+a['citation'])
    senate=Image.open(O/'build/senate.png').convert('RGB')
    tint=Image.new('RGB',senate.size,'white')
    pen=ImageDraw.Draw(tint)
    for rect in [(14,100,1225,189),(575,199,1855,291)]:pen.rectangle(rect,YELLOW)
    senate=ImageChops.multiply(senate,tint)
    crop=senate.resize((R-L,round(senate.height*(R-L)/senate.width)),Image.Resampling.LANCZOS)
    im.paste(crop,(L,top+115))
    tx(L,top+540,c['senate'],fit(c['senate'],R-L,53,535),SEC)
    top+=589
    head(top,b['panel'],b['heading'],b['author']+'  ·  '+b['citation'])
    end=flow(L,top+177,R-L,'“'+b['passage']+'”',68,480,75,mark=['ability to block','unacceptable risk to the public'],yellow=True,maxtop=4)
    tx(L,top+490,c['essay'],fit(c['essay'],R-L,54,535),SEC)
    top+=535
    line(top,INK,4)
    tx(L,top+65,c['foot'],fit(c['foot'],R-L,53,680))
    tx(L,top+125,c['sources'],fit(c['sources'],R-L,44,490),SEC)
    return im

def difference(im):
    old=Image.open(O/'CARD.png').convert('RGB')
    return old.size!=im.size or ImageChops.difference(old,im).getbbox() is not None
if __name__=='__main__':
    im=draw('--debug' in sys.argv)
    if '--write' in sys.argv:
        im.save(O/'CARD.png')
        for width in (390,1000):
            im.resize((width,round(im.height*width/W)),Image.Resampling.LANCZOS).save(O/f'preview{width}.png')
    elif difference(im):sys.exit('card: FAIL')
    print('card: PASS')
