"""Cuts the paragraph "Claude Opus 4.7" out of page 3 of Anthropic's letter of August 24, 2026.
python3 -IB build/make_crop.py LETTER.pdf   (needs pdftoppm and pdftotext); writes build/letter_aug_24.png and, for the yellow, build/letter_aug_24_marks.tsv"""
import re,subprocess,sys
from io import BytesIO
from pathlib import Path
from PIL import Image
B=Path(__file__).resolve().parent; R=400; Z=R/72; PAGE='3'; MARK='believing this to be the intended target,'
def cut(pdf):
    t=subprocess.run(['pdftotext','-bbox','-f',PAGE,'-l',PAGE,str(pdf),'-'],capture_output=True,check=True).stdout.decode()
    W=[(float(a),float(b),float(c),float(d),w) for a,b,c,d,w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',t)]
    i=next(k for k in range(len(W)) if [w[4] for w in W[k:k+4]]==['Claude','Opus','4.7','\u2013']); j=next(k for k in range(i,len(W)) if W[k][4]=='data.')
    P=W[i:j+1]; box=[min(w[0] for w in P)-4,P[0][1]-2,max(w[2] for w in P)+4,P[-1][3]+1]
    im=Image.open(BytesIO(subprocess.run(['pdftoppm','-r',str(R),'-f',PAGE,'-l',PAGE,'-png',str(pdf)],capture_output=True,check=True).stdout)).convert('L').crop([round(v*Z) for v in box])
    M=MARK.split(); k=next(k for k in range(len(P)) if [w[4] for w in P[k:k+len(M)]]==M); lines={}
    for w in P[k:k+len(M)]: lines.setdefault(round(w[1]),[]).append(w)
    rows=[[round((min(w[0] for w in L)-box[0])*Z)-5,round((L[0][1]-box[1])*Z),round((max(w[2] for w in L)-box[0])*Z)+5,round((L[0][3]-box[1])*Z)] for L in lines.values()]
    return im,rows,' '.join(w[4] for w in P)
if __name__=='__main__':
    im,rows,words=cut(sys.argv[1]); im.save(B/'letter_aug_24.png',optimize=True)
    (B/'letter_aug_24_marks.tsv').write_text('left\ttop\tright\tbottom\n'+''.join('\t'.join(map(str,r))+'\n' for r in rows)); print(im.size,rows); print(words)
