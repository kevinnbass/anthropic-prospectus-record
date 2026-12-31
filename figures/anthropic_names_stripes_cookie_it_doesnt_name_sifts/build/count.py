"""Counts both tables again, holds the page and the card against them, and draws the card again. --papers FOLDER also reads the saved pages."""
import argparse
import csv
import hashlib
import re
import sys
from collections import Counter
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
T = ROOT/'tables'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def rows(p):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(s):
    return ' '.join(s.replace('(more info)', ' ').split())


def check(args):
    cookies, suppliers = rows(T/'the_47_cookies.tsv'), rows(T/'the_22_suppliers.tsv')
    maker = {r['cookie']: r['first_or_third_party'] for r in cookies}
    c = Counter(r['outside_maker_named'] for r in cookies)
    need(len(cookies) == 47 and c == {'yes': 35, 'no': 12}, 'cookies '+str(c))
    need(all((r['first_or_third_party'] == 'First') == (r['outside_maker_named'] == 'no') for r in cookies), 'the last column')
    need(maker['ajs_anonymous_id, ajs_user_id'] == 'First', 'Segment')
    fraud = [r['supplier'] for r in suppliers if 'fraud' in r['purpose'].lower()]
    need(len(suppliers) == 22 and len(fraud) == 5, 'suppliers '+str(fraud))
    need([(r['purpose'], r['products']) for r in suppliers if r['supplier'] == 'Sift'] == [('Fraud and abuse detection', 'All products except Claude for Government')], 'Sift')
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    for name, word in (('__stripe_mid', 'Stripe'), ('_ttclid', 'TikTok'), ('__ssid', 'First')):
        r = next(r for r in cookies if r['cookie'] == name)
        need(maker[name] == word, name)
        need(f"| `{name}` | {r['purpose']} | {r['domain']} | **{word}** | {r['lifespan']} |" in page, 'row on the page: '+name)
        need(f'"{word}"' in alt, 'card in words: '+word)
    for s in ('lists 47 cookies', 'For 35 of them', 'The other 12', 'The list has 22 suppliers', 'Five of them'):
        need(s in page, s)
    if args.papers:
        read = lambda n: flat((args.papers/n).read_text(encoding='utf-8', errors='replace'))
        table, trust, cert = read('cookies_again.txt'), read('subprocessors_again.txt'), read('certificate_again.txt')
        for r in cookies:
            need(r['cookie'] in table and r['lifespan'] in table, 'not on the saved page: '+r['cookie'])
        need(re.search(r'__ssid Security \.anthropic\.com, \.claude\.ai First 13 months', table), 'the row __ssid')
        need(re.search(r'__stripe_mid Security \.anthropic\.com, \.claude\.ai Stripe 1 year', table), 'the row __stripe_mid')
        need(re.search(r'_ttclid Targeted Marketing \.anthropic\.com, claude\.ai TikTok 90 days', table), 'the row _ttclid')
        for r in suppliers:
            need(r['supplier'] in trust and r['purpose'] in trust, 'not on the saved list: '+r['supplier'])
        need('of 22 results' in trust and 'We believe deeply in transparency and the need for secure practices' in trust, 'the list')
        need('O=Sift Science, Inc.' in cert and 's-cdn.anthropic.com' in cert, 'the certificate')
        need('"__ssid"' in (args.papers/'s-cdn_s.js').read_text(encoding='utf-8', errors='replace'), '__ssid in the script')
        policy, cookie_policy = read('privacy_again.txt'), read('cookie_policy_again.txt')
        need('preventing and investigating fraud' in policy and 'fraudulent usage' in cookie_policy, 'control words of the policies')
        for n, s in (('privacy policy', policy), ('cookie policy', cookie_policy), ('cookie table', table)):
            need(not re.search(r'\bsift\b', s, re.I), 'Sift stands in the '+n)
        need(re.search(r'\bSift\b', trust), 'Sift on the list')
        for r in rows(ROOT/'sources.tsv'):
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
        print('Every row stands on its saved page.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    import draw_card
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, n = line.split('  ', 1)
        need(digest(ROOT/n) == h, n)
    print('47 cookies: 35 with an outside company named, 12 marked First. 22 suppliers, 5 for fraud.')
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError, StopIteration) as exc:
        sys.exit('count: FAIL: '+str(exc))
