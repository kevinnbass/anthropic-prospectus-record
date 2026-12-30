"""python3 -I draw.py CARD_FOLDER OUT.png [FONTS_FOLDER] [FOLDER_OF_THE_PRINT]
One tile a member, in the month of the first signature, from CARD_FOLDER/tables/members.tsv. The print of line (C) is page/CUT_bill.png of this public page, the same one as on the earlier card; the yellow is ours.
Needs pillow (drawn with 12.1.1). At the end it holds the new picture against CARD.png in the same folder."""
import sys,json,csv,re
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
def fonts(card):
    """the two fonts lie in build/fonts of the page; a third argument names another folder"""
    return Path(sys.argv[3]) if len(sys.argv)>3 else card.resolve().parent/'build/fonts'
CARD,OUT=Path(sys.argv[1]),Path(sys.argv[2]);F=fonts(CARD);CUT=Path(sys.argv[4]) if len(sys.argv)>4 else CARD.resolve().parent/'page'
L=[dict(last=re.match(r'(?:Rep|Del)\. ([^,]+),',r['name'])[1],party=r['party'],date=r['first_signed'],bills=r['bills'].split(' + ')) for r in csv.DictReader(open(CARD/'tables/members.tsv',encoding='utf-8',newline=''),delimiter='\t')]
L.sort(key=lambda m:(m['party'],m['date'],m['last']))
nd=sum(m['party']=='D' for m in L);nr=sum(m['party']=='R' for m in L);assert (len(L),nd,nr)==(28,19,9)
assert [sum(b in m['bills'] for m in L) for b in ('H.R. 9925','H.R. 9917')]==[13,17] and sum(len(m['bills'])==2 for m in L)==2
W=H=3000;X=135;im=Image.new('RGB',(W,H),'#faf9f5');d=ImageDraw.Draw(im)
def f(kind,size,wt):
    t=ImageFont.truetype(str(F/f'{kind}.woff2'),size);ax=t.get_variation_axes()
    t.set_variation_by_axes([wt if b'eight' in (a['name'] if isinstance(a['name'],bytes) else a['name'].encode()) else min(a['maximum'],max(a['minimum'],size)) for a in ax]);return t
def text(x,y,s,ft,c='#141413',anchor='la'):
    b=d.textbbox((x,y),s,font=ft,anchor=anchor);assert b[0]>=X-12 and b[2]<=W-X+12,(s,b);d.text((x,y),s,font=ft,fill=c,anchor=anchor)
h=f('newsreader',114,650);b=f('inter',74,400);bb=f('inter',74,650);sm=f('inter',70,400)
text(X,112,'28 members of Congress are on two House bills to',h);text(X,262,'let Washington order a company to stop its AI',h)
y=490;x=X
for c,s in(('#275a82',f'{nd} Democrats'),('#b04130',f'{nr} Republicans')):
    d.rectangle((x,y+10,x+64,y+74),fill=c);text(x+88,y,s,bb);x+=88+d.textlength(s,font=bb)+90
text(x,y,'One tile is one member',b,'#4a4843')
base=1800;th=102;gap=8;cw=(W-2*X)/6;tf=f('inter',66,600)
for i,(mo,lab) in enumerate((('07','July'),('08','August'),('09','September'),('10','October'),('11','November'),('12','December'))):
    ms=[m for m in L if m['date'][5:7]==mo];x0=X+i*cw
    for k,m in enumerate(ms):
        y1=base-k*(th+gap);d.rectangle((x0+4,y1-th,x0+cw-4,y1),fill='#275a82' if m['party']=='D' else '#b04130')
        assert d.textlength(m['last'],font=tf)<cw-20,m['last'];d.text((x0+cw/2,y1-th/2),m['last'],font=tf,fill='#ffffff',anchor='mm')
    d.text((x0+cw/2,base-len(ms)*(th+gap)-14),str(len(ms)),font=bb,fill='#141413',anchor='mb')
    d.text((x0+cw/2,base+24),lab,font=b,fill='#4a4843',anchor='ma')
d.rectangle((X,base+4,W-X,base+8),fill='#77736a')
text(X,1930,'The month each one signed on, 2026',sm,'#77736a')
d.rectangle((X,2045,W-X,2049),fill='#e1dcd0')
text(X,2085,"Can be enough for an order in Democrat Ted Lieu's bill, H.R. 9917:",bb)
cut=Image.open(CUT/'CUT_bill.png').convert('RGB');J=json.load(open(CUT/'CUT_bill.json'))
o=Image.new('RGB',cut.size,'white');od=ImageDraw.Draw(o)
for r in J['marks']:od.rectangle(r,fill='#ffe27a')
from PIL import ImageChops
cut=ImageChops.multiply(cut,o);cwid=W-2*X-110;cut=cut.resize((cwid,round(cut.height*cwid/cut.width)),Image.LANCZOS)
d.rectangle((X,2200,W-X,2200+cut.height+80),fill='#ffffff',outline='#e1dcd0',width=4);im.paste(cut,(X+55,2240))
fy=2200+cut.height+120
for s in('H.R. 9925 (13 names) and H.R. 9917 (17). Two members are on both, counted once.','For emergencies. An order can be less than a full stop. Neither bill is law.','Source: official status files, Dec. 12 and 15, 2026; text of H.R. 9917, line (C).'):
    text(X,fy,s,sm,'#4a4843');fy+=92
print('foot ends',fy);assert fy<=H-20
im.save(OUT)
old=CARD/'CARD.png'
if old.exists(): print('card: SAME, pixel by pixel' if Image.open(old).convert('RGB').tobytes()==im.tobytes() else 'card: DIFFERENT')
