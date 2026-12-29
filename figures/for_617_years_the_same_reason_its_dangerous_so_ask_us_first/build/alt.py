"""Write the chart as text in reading order, including the words in the cropped record."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from draw_card import O,data

def alt():
    rows,gaps,proof,c=data()
    out=[c['title']+' '+c['verdict'],c['deck'],c['index']+'. '+c['panel']+'.',
         'A timeline runs to scale. The gaps are '+', '.join(r['label'] for r in gaps)+'. The last two labels sit above and below the line. Rust marks the stated danger. Green identifies who could say no.']
    for r in rows:
        note=' '+r['note']+'.' if r['note'] else ''
        stop='' if r['reason'].endswith('.') else '.'
        out.append(f"{r['year']}. {r['subject']}. {r['kind']}. {r['asked']}.{note} The warning reads “{r['reason']}”{stop} Decision maker — {r['decider']}. {r['action']}.")
    for a,label in zip(proof,['senate','essay']):
        out.append(f"{a['panel']}. {a['heading']}. {a['author']}, {a['citation']}.\n“{a['passage']}”\n"+c[label])
    out.extend([c['foot'],c['sources']])
    return '\n\n'.join(out)+'\n'
if __name__=='__main__':
    (O/'ALT.txt').write_text(alt(),encoding='utf-8')
