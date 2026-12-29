"""The private stock in the tax returns, some of the grants and the shares under the proxies.  python3 -IB data/count_stock.py FOLDER"""
import html
import re
import sys
from pathlib import Path

GROUPS = ('Center for AI Safety Inc', 'PauseAI US', 'Machine Intelligence Research Institute Inc', 'Model Evaluation And Threat Research', 'Lightcone Infrastructure Inc', 'Epoch Artificial Intelligence Inc', 'Far Ai Inc')
NAMES = {'Center for AI Safety Inc': 'Center for AI Safety', 'Machine Intelligence Research Institute Inc': 'Machine Intelligence Research Institute', 'Model Evaluation And Threat Research': 'METR', 'Lightcone Infrastructure Inc': 'Lightcone Infrastructure', 'Epoch Artificial Intelligence Inc': 'Epoch AI', 'Far Ai Inc': 'FAR.AI'}


def one(tag, t):
    m = re.search(rf'<{tag}>([^<]*)</{tag}>', t)
    return m[1] if m else ''


def money(x):
    return f'${int(x):,}'


def tables(folder):
    F = Path(folder)
    stock = []
    for f, fund, year in (('daffy_2024.xml', 'Daffy Charitable Fund', '2024'), ('daffy_2025.xml', 'Daffy Charitable Fund', '2025'), ('dechomai_2025.xml', 'Dechomai Asset Trust', '2025')):
        t = (F / f).read_text(encoding='utf-8')
        if one('TaxPeriodEndDt', t) != year + '-12-31':
            raise ValueError((f, 'the year'))
        g = re.search(r'<SecuritiesCloselyHeldStockGrp>.*?</SecuritiesCloselyHeldStockGrp>', t, re.S)[0]
        held = [(one('Desc', x), one('BookValueAmt', x)) for x in re.findall(r'<OtherSecuritiesGrp>.*?</OtherSecuritiesGrp>', t, re.S)]
        names = ', '.join(f'{d} {money(b)}' for d, b in held if b) or 'no company named'
        stock.append((fund, year, money(one('NoncashContributionsRptF990Amt', g)), one('ContributionCnt', g), names))
    t = (F / 'daffy_2025.xml').read_text(encoding='utf-8')
    paid = {html.unescape(' '.join(re.findall(r'<BusinessNameLine[12]Txt>([^<]*)', x))): int(one('CashGrantAmt', x)) for x in re.findall(r'<RecipientTable>.*?</RecipientTable>', t, re.S)}
    grants = [(NAMES.get(g, g), money(paid[g])) for g in GROUPS]
    p = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', (F / 'prospectus.html').read_text(encoding='utf-8', errors='replace'))))
    n = int(re.search(r'Shares subject to voting proxies \(2\) ([\d,]+) \*', p)[1].replace(',', ''))
    price = re.search(r'The initial public offering price per share is \$([\d.]+)', p)[1]
    m = int(re.search(r'of which ([\d,]+) shares represent the maximum number of shares issuable as matching contributions', p)[1].replace(',', ''))
    return {'private_stock_in_the_returns.tsv': (['fund', 'year', 'private_stock_received', 'contributors', 'private_stock_held_at_the_end'], stock),
            'some_of_daffys_grants_2025.tsv': (['receiver', 'dollars'], grants),
            'shares_under_the_proxies.tsv': (['shares', 'price_of_the_offering', 'dollars'], [(f'{n:,}', '$' + price, money(round(n * float(price))))]),
            'shares_that_the_match_can_still_take.tsv': (['shares_at_most', 'price_of_the_offering', 'dollars'], [(f'{m:,}', '$' + price, money(round(m * float(price))))])}


if __name__ == '__main__':
    for n, (h, L) in tables(sys.argv[1]).items():
        print(n, h, *L, sep='\n  ')
