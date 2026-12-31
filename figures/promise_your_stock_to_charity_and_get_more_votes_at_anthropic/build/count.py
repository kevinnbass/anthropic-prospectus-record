"""Check the example, the quotations, the page and all image pixels."""
import argparse, csv, hashlib, html, re, sys
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def plain(s):
    """without tags and spaces, one kind of quotation mark"""
    s = html.unescape(re.sub('<[^>]*>', ' ', s))
    for a, b in (('’', "'"), ('‘', "'"), ('“', '"'), ('”', '"')):
        s = s.replace(a, b)
    return re.sub(r'\s+', '', s)


def quoted(page):
    """every quotation of the page: what stands in quotation marks or behind >"""
    page = re.sub(r'!\[.*?\]\(CARD\.png\)', '', page)
    found = [m for m in re.findall(r'"([^"\n]+)"', page)]
    return found+[l[2:] for l in page.splitlines() if l.startswith('> ')]


def pages(raw):
    """the filing's boxes, one a page, with the number printed at the foot, which stands first in the file"""
    out = {}
    for b in re.split(r'(?=<div style="--justify:justify;--position:absolute;background-color:#FFFFFF;border:1px solid)', raw)[1:]:
        m = re.match(r'<div style="[^"]*height:\d+pt[^"]*"><div style="position:absolute;top:\d+pt">(?:<div[^>]*>)*<font[^>]*>(\d{1,3})</font>', b)
        if m:
            out[m[1]] = plain(b[m.end():])
    return out


def check(args):
    words = rows(ROOT/'tables/the_words.tsv')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    pool = ' '.join(plain(r['words']) for r in words)
    for q in quoted(page):
        need(plain(q).rstrip('.') in pool, 'not in the table: '+q[:60])
    ex = rows(ROOT/'tables/the_example.tsv')
    got = [int(r['six months of work completed'])+int(r['shares promised to charity']) for r in ex]
    need(got == [int(r['voting shares']) for r in ex] == [20, 10000], 'the example '+str(got))
    need(got[1]//got[0] == 500 and got[1] % got[0] == 0 and '500 to 1' in page, '500 to 1')
    print('The rule, counted again: 20 and 10,000 voting shares, 500 to 1.')
    if args.papers:
        p = pages((args.papers/'prospectus.html').read_text(encoding='utf-8', errors='replace'))
        for r in words:
            need(plain(r['words']) in p.get(r['page'], ''), 'not on page '+r['page']+': '+r['words'][:50])
        print(len(words), 'quotations, each found on its page of the prospectus.')
    for r in rows(ROOT/'sources.tsv'):
        if args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], 'another file: '+r['file'])
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, 'manifest: '+n)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL: '+str(exc))
