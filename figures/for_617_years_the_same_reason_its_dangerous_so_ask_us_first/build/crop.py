"""Extract the Senate answer from the printed record. The bounds are in tenths of PDF points."""
from PIL import Image
from pathlib import Path
import io, subprocess
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from prepare import read, ROOT
import hashlib

def crop(folder):
    s=next(r for r in read(ROOT/'sources.tsv') if r['source_id']=='S14')
    pdf=folder/s['file']
    if hashlib.sha256(pdf.read_bytes()).hexdigest()!=s['sha256_of_the_saved_file']:
        raise ValueError('Wrong Senate PDF')
    data=subprocess.check_output(['pdftoppm','-f','38','-l','38','-singlefile','-r','720','-x','1450','-y','5932','-W','3220','-H','401','-png',str(pdf)])
    im=Image.open(io.BytesIO(data)).convert('RGB')
    # The fourth line turns into the next item. Stop at the period.
    im.paste('white',(842,300,im.width,im.height))
    return im

if __name__=='__main__':
    import sys
    crop(Path(sys.argv[1])).save(ROOT/'build/senate.png')
