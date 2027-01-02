"""Draws CARD__v3.png again: python3 -IB build/card_v3/draw.py OUT.png
The words are in SPEC.json beside this file, the three counts in build/card_v2/tables/three_pirate_libraries.tsv."""
import csv, json, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

if len(sys.argv) != 2 or sys.argv[1].startswith('-'): sys.exit(__doc__)
HERE = Path(__file__).resolve().parent
ENTRY = HERE.parents[1]
PAPER, INK, INK2, MUTED, LINE, BAR, LABEL = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
WIDE, EDGE, ROOM = 2000, 90, 1820

def font(name, size, *axes):
    f = ImageFont.truetype(str(ENTRY / 'build/fonts' / name), size)
    f.set_variation_by_axes(list(axes))
    return f
def inter(size, weight=400): return font('inter.woff2', size, min(32, max(14, size)), weight)
def serif(size, weight=650): return font('newsreader.woff2', size, weight, 72)

def wrap(text, f, width):
    out = []
    for part in text.split('\n'):
        line = ''
        for word in part.split():
            longer = (line + ' ' + word).strip()
            if f.getlength(longer) <= width: line = longer
            else: out.append(line); line = word
        out.append(line)
    return out
def even(text, f):
    """as few lines as fit, as even as they get"""
    best = wrap(text, f, ROOM)
    if len(best) > 1 and '\n' not in text:
        low, high = ROOM * .5, ROOM
        for _ in range(10):
            middle = (low + high) / 2
            lines = wrap(text, f, middle)
            if len(lines) <= len(best) and max(f.getlength(l) for l in lines) <= middle: high, best = middle, lines
            else: low = middle
    return best

spec = json.loads((HERE / 'SPEC.json').read_text(encoding='utf-8'))
with open(ENTRY / spec['table'], encoding='utf-8', newline='') as t: counts = {r['library']: int(r['copies']) for r in csv.DictReader(t, delimiter='\t')}
if sorted(counts) != sorted(b['library'] for b in spec['bars']): sys.exit('the table has other libraries than the card')
image = Image.new('RGB', (WIDE, 2500), PAPER)
draw = ImageDraw.Draw(image)
y = 78
def text(words, f, colour, leading):
    global y
    for line in even(words, f):
        draw.text((EDGE, y), line, font=f, fill=colour)
        y += round(f.size * leading)
def rule():
    global y
    draw.rectangle([EDGE, y, WIDE - EDGE, y + 3], fill=LINE)
    y += 4

text(spec['title'], serif(104), INK, 1.08)
y += 16
text(spec['below'], inter(50), INK2, 1.3)
y += 24
rule()
y += 28
bold = inter(58, 700)
room = max(bold.getlength(b['shown']) for b in spec['bars']) + 30
for b in spec['bars']:
    n = counts[b['library']]
    text(b['label'], inter(54, 600), LABEL, 1.25)
    y += 4
    length = (ROOM - room) * n / max(counts.values())
    draw.rectangle([EDGE, y, EDGE + length, y + 74], fill=BAR)
    draw.text((EDGE + length + 22, y + 37), b['shown'], font=bold, fill=INK, anchor='lm')
    y += 108
rule()
y += 22
text(spec['foot'], inter(48), MUTED, 1.32)
card = image.crop((0, 0, WIDE, y + 66))
card.save(sys.argv[1])
with Image.open(ENTRY / 'CARD__v3.png') as known: same = known.size == card.size and ImageChops.difference(known.convert('RGB'), card).getbbox() is None
print('card_v3: PASS, every pixel as in CARD__v3.png' if same else 'card_v3: DIFFERENT from CARD__v3.png')
sys.exit(not same)
