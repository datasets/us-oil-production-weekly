#!/usr/bin/env python3
"""US oil production, trade, refining and stocks, every week, from the US Energy Information Administration.

python3 scripts/build.py            fetch the EIA's history pages, save them in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
"""
import csv, datetime, gzip, html, re, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
PAGE = 'https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s={}&f=W'
# column: (EIA series, words the page title must have, factor to the unit in the column)
SERIES = {
    'crude_production': ('WCRFPUS2', 'Field Production of Crude Oil (Thousand Barrels per Day)'),
    'crude_imports': ('WCRIMUS2', 'Imports of Crude Oil (Thousand Barrels per Day)'),
    'crude_exports': ('WCREXUS2', 'Exports of Crude Oil (Thousand Barrels per Day)'),
    'net_imports_crude_and_products': ('WTTNTUS2', 'Net Imports of Crude Oil and Petroleum Products (Thousand Barrels per Day)'),
    'refinery_crude_input': ('WCRRIUS2', 'Refiner Net Input of Crude Oil (Thousand Barrels per Day)'),
    'refinery_use_pct': ('WPULEUS3', 'Percent Utilization of Refinery Operable Capacity (Percent)'),
    'commercial_crude_stocks': ('WCESTUS1', 'Ending Stocks excluding SPR of Crude Oil (Thousand Barrels)'),
    'gasoline_stocks': ('WGTSTUS1', 'Ending Stocks of Total Gasoline (Thousand Barrels)'),
    'distillate_stocks': ('WDISTUS1', 'Ending Stocks of Distillate Fuel Oil (Thousand Barrels)'),
    'cushing_crude_stocks': ('W_EPC0_SAX_YCUOK_MBBL', 'Cushing, OK Ending Stocks excluding SPR of Crude Oil (Thousand Barrels)'),
    'all_oil_stocks': ('WTTSTUS1', 'Ending Stocks of Crude Oil and Petroleum Products (Thousand Barrels)'),
}

def page(sid):
    f = ROOT / 'archive' / f'{sid}.html.gz'
    if '--offline' not in sys.argv:
        req = urllib.request.Request(PAGE.format(sid), headers={'User-Agent': 'DataHub (+https://datahub.io)'})
        for i in range(5):
            try: body = urllib.request.urlopen(req, timeout=120).read(); break
            except OSError as e:
                if i == 4 or 400 <= getattr(e, 'code', 500) < 500: raise
                time.sleep(10 * (i + 1))
        f.write_bytes(gzip.compress(body, mtime=0)); time.sleep(1)
    return gzip.decompress(f.read_bytes()).decode('utf-8', 'replace')

def series(sid, words):
    t, out = page(sid), {}
    title = ' '.join(html.unescape(re.search(r'<title>(.*?)</title>', t, re.S).group(1)).split())
    assert title.endswith(words), (sid, title)
    for tr in re.findall(r'<tr[^>]*>(.*?)</tr>', t, re.S):
        c = [html.unescape(re.sub(r'<[^>]+>', '', x)).strip() for x in re.findall(r'<td[^>]*>(.*?)</td>', tr, re.S)]
        if not (c and re.fullmatch(r'\d{4}-[A-Z][a-z]{2}', c[0])): continue
        for d, v in zip(c[1::2], c[2::2]):
            if not d: continue
            day = datetime.date(int(c[0][:4]), *map(int, d.split('/')))
            assert day.weekday() == 4 and day not in out, (sid, day)
            v = v.replace(',', '')
            assert v in ('', 'NA', '-', '--') or re.fullmatch(r'-?\d+(\.\d+)?', v), (sid, day, v)
            out[day] = v if re.fullmatch(r'-?\d+(\.\d+)?', v) else ''
    return out

got = {col: series(*s) for col, s in SERIES.items()}
# a hole in a page must stop the build: no series may have fewer weeks than when first published, or a blank or missing week after 1990
LEAST = {'crude_production': 2291, 'crude_imports': 1929, 'crude_exports': 1872, 'net_imports_crude_and_products': 1872, 'refinery_crude_input': 2308, 'refinery_use_pct': 1886, 'commercial_crude_stocks': 2308, 'gasoline_stocks': 1929, 'distillate_stocks': 2308, 'cushing_crude_stocks': 1185, 'all_oil_stocks': 1929}
for col, s in got.items():
    late = sorted(d for d in s if d.year > 1990)
    assert sum(v != '' for v in s.values()) >= LEAST[col] and all(s[d] for d in late) and all((b - a).days == 7 for a, b in zip(late, late[1:])), (col, len(s))
start = min(got['crude_production'])          # output starts in January 1983; stocks from August 1982 are left out
days = sorted(d for d in set().union(*got.values()) if d >= start)
assert len(days) >= 2291 and all(max(s) == days[-1] for s in got.values()), (len(days), {c: max(s) for c, s in got.items()})
with open(ROOT / 'data' / 'weekly.csv', 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['week_ending', *SERIES])
    for d in days: w.writerow([d, *[got[c].get(d, '') for c in SERIES]])
print('weekly.csv', len(days), days[0], days[-1])
