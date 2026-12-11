#!/usr/bin/env python3
"""Rebuild the night-work layer of the atlas from Eurostat's own file.

Source: Eurostat, lfsa_ewpnig (employed persons working at nights, % of total employment), downloaded as
JSON-stat from
  https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/lfsa_ewpnig?format=JSON&lang=EN
The download is not kept in the repository; pass its path.

The figure of the layer is "usually" plus "sometimes" for employed persons aged 15 to 64. A year enters only
when Eurostat gives both parts. Everything else in the layer file (title, bins, wording) is kept as it is.

Usage: python3 -I scripts/atlas/build_night_work.py <lfsa_ewpnig.json> --date YYYY-MM-DD [--check]
  --check   compare only, write nothing
"""
import argparse, json, sys
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'exposure-atlas' / 'data'
ISO = {'BE': 'BEL', 'BG': 'BGR', 'CZ': 'CZE', 'DK': 'DNK', 'DE': 'DEU', 'EE': 'EST', 'IE': 'IRL', 'EL': 'GRC',
       'ES': 'ESP', 'FR': 'FRA', 'HR': 'HRV', 'IT': 'ITA', 'CY': 'CYP', 'LV': 'LVA', 'LT': 'LTU', 'LU': 'LUX',
       'HU': 'HUN', 'MT': 'MLT', 'NL': 'NLD', 'AT': 'AUT', 'PL': 'POL', 'PT': 'PRT', 'RO': 'ROU', 'SI': 'SVN',
       'SK': 'SVK', 'FI': 'FIN', 'SE': 'SWE', 'IS': 'ISL', 'NO': 'NOR', 'CH': 'CHE', 'UK': 'GBR', 'BA': 'BIH',
       'ME': 'MNE', 'MK': 'MKD', 'RS': 'SRB', 'TR': 'TUR'}
SEX = {'both': 'T', 'men': 'M', 'women': 'F'}
BREAK = ('Eurostat marks a break in the series for every country in 2021, and gives no figures for 2022 and 2024: '
         'compare the years before and after 2021 with care.')


def median(v):
    v = sorted(v)
    n = len(v)
    return v[(n - 1) // 2] if n % 2 else float((Decimal(str(v[n // 2 - 1])) + Decimal(str(v[n // 2]))) / 2)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src')
    ap.add_argument('--date', required=True)
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    d = json.loads(Path(a.src).read_text())
    ids, size = d['id'], d['size']
    pos = {k: d['dimension'][k]['category']['index'] for k in ids}
    val = d['value']

    def get(**kw):
        n = 0
        for k, s in zip(ids, size):
            n = n * s + pos[k][kw[k]]
        return val.get(str(n))
    unknown = [g for g in pos['geo'] if g not in ISO and g not in ('EU27_2020', 'EA21')]
    if unknown:
        sys.exit(f'geo codes without a country code here: {unknown}')
    lp, ip = DATA / 'layers' / 'night_work.json', DATA / 'index.json'
    rawl, rawi = lp.read_text(), ip.read_text()
    L, I = json.loads(rawl), json.loads(rawi)
    old = L['data']
    data = {}
    for geo, iso in ISO.items():
        byvar = {}
        for var, sx in SEX.items():
            rows = []
            for y in pos['time']:
                q = dict(freq='A', unit='PC', sex=sx, age='Y15-64', wstatus='EMP', geo=geo, time=y)
                u, s = get(frequenc='USU', **q), get(frequenc='SMT', **q)
                if u is None or s is None:
                    continue
                rows.append([int(y), float(Decimal(str(u)) + Decimal(str(s)))])
            byvar[var] = rows
        if any(byvar.values()):
            data[iso] = byvar
    changed = []
    for iso in sorted(set(old) | set(data)):
        for var in SEX:
            o = {r[0]: r[1] for r in old.get(iso, {}).get(var, [])}
            n = {r[0]: r[1] for r in data.get(iso, {}).get(var, [])}
            for y in sorted(set(o) | set(n)):
                if o.get(y) != n.get(y):
                    changed.append(f'{iso} {var} {y}: {o.get(y)} -> {n.get(y)}')
    years = sorted({r[0] for dd in data.values() for rr in dd.values() for r in rr})
    who = {iso: c.get('who') for iso, c in I['countries'].items()}
    regions = {}
    for var in SEX:
        for y in years:
            by = {}
            for iso, dd in data.items():
                r = next((r for r in dd.get(var, []) if r[0] == y), None)
                if r and who.get(iso):
                    by.setdefault(who[iso], []).append(r[1])
                    by.setdefault('WORLD', []).append(r[1])
            for w, v in by.items():
                if len(v) >= 3:
                    regions.setdefault(w, {}).setdefault(var, []).append([y, median(v), min(v), max(v), len(v)])
    print(f'{len(data)} countries, years {years[0]} to {years[-1]}, {len(changed)} figures differ from the layer in the repository')
    for c in changed:
        print(' ', c)
    if a.check:
        return
    meta = next(m for m in I['layers'] if m['id'] == 'night_work')
    L['data'], L['regions'] = data, regions
    for o in (L, meta):
        o['years'], o['n_countries'] = years, len(data)
        o['source']['retrieved'] = a.date
        if BREAK not in o['caveats']:
            o['caveats'].append(BREAK)
    asc_l = json.dumps(json.loads(rawl), separators=(',', ':')) == rawl.rstrip('\n')
    asc_i = json.dumps(json.loads(rawi), indent=1) == rawi.rstrip('\n')
    lp.write_text(json.dumps(L, separators=(',', ':'), ensure_ascii=asc_l) + ('\n' if rawl.endswith('\n') else ''))
    ip.write_text(json.dumps(I, indent=1, ensure_ascii=asc_i) + ('\n' if rawi.endswith('\n') else ''))
    print('written')


if __name__ == '__main__':
    main()
