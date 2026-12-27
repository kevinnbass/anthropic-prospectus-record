"""Cuts the paragraph that begins "Your response was insufficient." out of page 1 of the letter of September 2, 2026.
python3 -IB build/make_crop.py LETTER.pdf OUT.png   (needs pdftoppm and pdftotext); prints the place of the first sentence in the cut"""
import re,subprocess,sys
from io import BytesIO
from PIL import Image
pdf,out=sys.argv[1:]; Z=500/72
t=subprocess.run(['pdftotext','-bbox','-f','1','-l','1',pdf,'-'],capture_output=True,check=True).stdout.decode()
W=[(float(a),float(b),float(c),float(d),w) for a,b,c,d,w in re.findall(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',t)]
i=next(k for k in range(len(W)) if [w[4] for w in W[k:k+4]]==['Your','response','was','insufficient.']); j=next(k for k in range(i,len(W)) if W[k][4]=='include:')
P=W[i:j+1]; box=(min(w[0] for w in P)-6,W[i][1]-3,max(w[2] for w in P)+6,P[-1][3]+3)
im=Image.open(BytesIO(subprocess.run(['pdftoppm','-r','500','-f','1','-l','1','-png',pdf],capture_output=True,check=True).stdout)).convert('L')
im.crop([round(v*Z) for v in box]).save(out,optimize=True)
f=(W[i][0],W[i][1],W[i+3][2],W[i+3][3]); print([round((f[k]-box[k%2])*Z) for k in range(4)],' '.join(w[4] for w in P))
