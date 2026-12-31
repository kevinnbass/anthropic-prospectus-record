"""Check the table, the page, the limits and all image pixels."""
import argparse, hashlib, re, sys
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def check():
    K = draw_card.table()
    need([(r['day'], r['juniors_percent']) for r in K] == [('May 2025', '27'), ('June 2026', '9'), ('June 2026', '6')], 'the three shares')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Anthropic on hiring beginners: do as we say\n') and len(alt) < 1000, 'headline or ALT')
    need(all(f"| {r['day']} | {r['juniors_percent']}% |" in page for r in K), 'the shares on the page')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, k = line.split('  ', 1)
        need(hashlib.sha256((ROOT/k).read_bytes()).hexdigest() == a, k)
    print('Three shares on the page. Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.parse_args()
    try:
        check()
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL: '+str(exc))
