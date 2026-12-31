"""make_crops.py POLICY_1.0.pdf [POLICY_3.0.pdf] : cuts the promise to pause out of Anthropic's policy of 2023 as printed (600 dpi), page 4.
The sentence stands on two long printed lines. They are cut into three pieces so that a phone can show them; the words, their order and their letters are the paper's, the line breaks are ours.
With the second file it also cuts the last sentence of a paragraph on page 3 of policy 3.0 (February 24, 2026), one printed line, for the second card. Needs pdftoppm."""
import subprocess, sys, tempfile
from pathlib import Path
from PIL import Image
OUT = Path(__file__).resolve().parent/'crops'
K = 600/72
CUTS = [(143.6, 130.8, 327.8, 145.2), (329.0, 130.8, 505.8, 145.2), (89.3, 145.35, 317.6, 159.75)]
with tempfile.TemporaryDirectory() as t:
    subprocess.run(['pdftoppm', '-r', '600', '-f', '4', '-l', '4', '-singlefile', '-png', sys.argv[1], f'{t}/p'], check=True)
    whole = Image.open(f'{t}/p.png').convert('RGB')
    ims = [whole.crop(tuple(round(v*K) for v in c)) for c in CUTS]
W, GAP, TOP = max(i.width for i in ims)+20, 36, 14
page = Image.new('RGB', (W, 2*TOP+sum(i.height for i in ims)+GAP*(len(ims)-1)), 'white')
y = TOP
for i in ims:
    page.paste(i, (10, y))
    print('at', y, i.size)
    y += i.height+GAP
page.save(OUT/'pause.png')
print(page.size)
if len(sys.argv) > 2:
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['pdftoppm', '-r', '600', '-f', '3', '-l', '3', '-singlefile', '-png', sys.argv[2], f'{t}/p'], check=True)
        line = Image.open(f'{t}/p.png').convert('RGB').crop(tuple(round(v*K) for v in (193.9, 421.6, 421.6, 433.0)))
    page = Image.new('RGB', (W, line.height+2*TOP), 'white')
    page.paste(line, (10, TOP))
    page.save(OUT/'unilaterally.png')
    print(page.size, line.size)
