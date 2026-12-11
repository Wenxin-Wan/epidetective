#!/usr/bin/env python3
"""Check the atlas map layers and recompute the headline figures the page shows.

Two jobs, both read-only:

1. Consistency of every layer file in exposure-atlas/data/layers/: country codes known to the index,
   years inside the layer's list of years and in rising order, values inside the range the unit allows,
   lower and upper bounds on the right side of the value, and the count of countries in the index.

2. For every measure of every exposure profile, the figures of the tiles above the map (world, median
   country, highest, lowest), worked out here with the same rules as the page: opening year, how far a
   country's latest figure may be carried forward, ties, rounding. The result is written as JSON so that a
   browser test can compare it with what the page prints.

Usage: python3 scripts/atlas/check_layers.py [--out tiles_expected.json]
Exit code 1 if a consistency check fails.
"""
import argparse, json, re, sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'exposure-atlas' / 'data'


def fmt(v, d):
    """The page's number format: en-GB grouping, fixed decimals, millions in words."""
    if v is None:
        return '–'
    if abs(v) >= 1e6:
        q = (Decimal(repr(v)) / Decimal(1000000)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)
        s = f'{q:,}'
        if s.endswith('.0'):
            s = s[:-2]
        return s + ' million'
    q = Decimal(repr(v)).quantize(Decimal(1).scaleb(-(d or 0)), rounding=ROUND_HALF_UP)
    if q == 0:
        q = abs(q)
    return f'{q:,}'


def var_unit(L, x):
    return 'kg per person' if (L['id'] == 'asbestos_use' and x == 'kg_per_person') else L['unit']


def dec(L, x):
    return 3 if (L['id'] == 'asbestos_use' and x == 'kg_per_person') else L['decimals']


def unit_txt(L, v, x):
    n, u = fmt(v, dec(L, x)), var_unit(L, x)
    return n + '%' if u == '%' else n + (' ' + u if u else '')


def years_of(L):
    pf = L.get('projected_from')
    return [y for y in L.get('years', []) if not (pf and y >= pf)]


def def_year(L):
    ys = years_of(L)
    if not ys:
        return None
    dy = L.get('default_year')
    return dy if (dy and dy in ys) else ys[-1]


def max_age(L):
    if L['id'] == 'pill':
        return 10
    if L['id'] in ('hbv', 'hcv'):
        return 9
    if L['id'] in ('hepb_vaccine', 'hpv_vaccine'):
        return 3
    if L.get('nature') == 'survey':
        return 3
    if L.get('nature') == 'policy':
        return 2
    return 1


def value_at(L, iso, variant, year):
    rows = (L.get('data', {}).get(iso) or {}).get(variant)
    if not rows:
        return None
    if L.get('single_year'):
        return rows[-1]
    best = None
    pf = L.get('projected_from')
    for r in rows:
        if r[0] <= year and r[1] is not None and (not pf or r[0] < pf):
            # A year of net export (asbestos use below zero) is a blank that no older figure is carried over.
            best = None if (L['kind'] == 'consumption' and r[1] < 0) else r
    if best and year - best[0] > max_age(L):
        return None
    return best


def world_row(L, variant, year):
    gv = L.get('global_values')
    if gv:
        g = [r for r in gv.get(variant, []) if r[0] <= year]
        if g:
            return g[-1]
    sr = L.get('source_regions')
    if sr:
        gk = next((k for k in sr if re.search('global|world', k, re.I)), None)
        if gk:
            g = [r for r in sr[gk].get(variant, []) if r[0] <= year]
            if g:
                return g[-1]
    return None


def median(vals):
    v = sorted(vals)
    n = len(v)
    if not n:
        return None
    return v[(n - 1) // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


def tiles(L, variant, year, countries):
    lst = []
    for iso in countries:
        r = value_at(L, iso, variant, year)
        if r and r[1] is not None:
            lst.append((iso, r[1], r[0]))
    if not lst:
        return None
    vals = [r[1] for r in lst]
    mx, mn = max(vals), min(vals)

    def who(v):
        same = sorted((r for r in lst if r[1] == v), key=lambda r: countries[r[0]]['name'])
        return {'names': [countries[r[0]]['name'] for r in same], 'year': same[0][2]}
    w = world_row(L, variant, year)
    out = {'year': year, 'variant': variant, 'n': len(lst),
           'median': unit_txt(L, median(vals), variant),
           'highest': unit_txt(L, mx, variant), 'highest_who': who(mx),
           'lowest': unit_txt(L, mn, variant), 'lowest_who': who(mn)}
    if w:
        out['world'] = unit_txt(L, w[1], variant)
        out['world_year'] = w[0]
        if w[2] is not None and w[3] is not None:
            out['world_range'] = fmt(w[2], dec(L, variant)) + ' to ' + fmt(w[3], dec(L, variant))
    return out


def check_layer(meta, L, countries, problems, notes):
    lid = meta['id']
    below_zero = 0
    P = lambda msg: problems.append(f'{lid}: {msg}')
    for k in ('unit', 'decimals', 'variants', 'kind'):
        if L.get(k) != meta.get(k):
            P(f'{k} differs between index.json and the layer file')
    if L.get('years') != meta.get('years'):
        P('years differ between index.json and the layer file')
    years = set(L.get('years', []))
    data = L.get('data', {})
    with_fig = 0
    unit = L['unit']
    for iso, byvar in data.items():
        if iso not in countries:
            P(f'country code {iso} is not in index.countries')
        if any(rows for rows in byvar.values()):
            with_fig += 1
        for var, rows in byvar.items():
            if var not in L['variants']:
                P(f'{iso}: variant {var} is not in the list of variants')
            prev = None
            for r in rows:
                if len(r) < 2:
                    P(f'{iso}/{var}: short row {r}')
                    continue
                y, v = r[0], r[1]
                lo = r[2] if len(r) > 2 else None
                hi = r[3] if len(r) > 3 else None
                if not L.get('single_year') and y not in years:
                    P(f'{iso}/{var}: year {y} is not in the layer years')
                if prev is not None and y <= prev:
                    P(f'{iso}/{var}: years not in rising order at {y}')
                prev = y
                if v is None:
                    continue
                if not isinstance(v, (int, float)) or v != v:
                    P(f'{iso}/{var}/{y}: value {v!r} is not a number')
                    continue
                if v < 0:
                    if L['kind'] == 'consumption':
                        below_zero += 1      # production plus imports minus exports can be below zero
                    else:
                        P(f'{iso}/{var}/{y}: negative value {v}')
                if (unit == '%' or L['kind'] == 'index') and v > 100:
                    P(f'{iso}/{var}/{y}: value {v} above 100')
                if lo is not None and lo > v + 1e-9:
                    P(f'{iso}/{var}/{y}: lower bound {lo} above value {v}')
                if hi is not None and hi < v - 1e-9:
                    P(f'{iso}/{var}/{y}: upper bound {hi} below value {v}')
    if below_zero:
        notes.append(f'{lid}: {below_zero} figures below zero (net export); the page leaves these years blank')
    if meta.get('n_countries') != with_fig:
        P(f"n_countries says {meta.get('n_countries')}, the file has figures for {with_fig}")
    for key in ('global_values',):
        for var, rows in (L.get(key) or {}).items():
            for r in rows:
                if r[1] is not None and r[1] < 0:
                    P(f'{key}/{var}: negative value')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out')
    a = ap.parse_args()
    idx = json.loads((DATA / 'index.json').read_text())
    xp = json.loads((DATA / 'exposures.json').read_text())
    countries = idx['countries']
    metas = {m['id']: m for m in idx['layers']}
    problems, notes, layers = [], [], {}
    files = sorted(p.stem for p in (DATA / 'layers').glob('*.json'))
    for lid in files:
        if lid not in metas:
            problems.append(f'{lid}: layer file without an entry in index.json')
    for lid, meta in metas.items():
        f = DATA / 'layers' / f'{lid}.json'
        if not f.exists():
            problems.append(f'{lid}: no layer file')
            continue
        layers[lid] = json.loads(f.read_text())
        check_layer(meta, layers[lid], countries, problems, notes)
    expected, used = {}, set()
    for p in xp['profiles']:
        for i, m in enumerate(p.get('measures') or []):
            lid = m['layer']
            L = layers.get(lid)
            if not L:
                if lid not in ('asbestos_ban', 'hepb_intro', 'hpv_intro'):
                    problems.append(f"{p['id']}: measure {i} names the unknown layer {lid}")
                continue
            used.add(lid)
            if L['kind'] == 'status':
                continue
            variant = m.get('variant') or L['variants'][0]
            if variant not in L['variants']:
                problems.append(f"{p['id']}: measure {i} names variant {variant}, not in layer {lid}")
                continue
            t = tiles(L, variant, def_year(L), countries)
            if t is None:
                problems.append(f"{p['id']}: measure {i} ({lid}/{variant}) has no figure at its opening year")
                continue
            t['layer'] = lid
            expected.setdefault(p['id'], {})[str(i)] = t
    unused = sorted(set(layers) - used)
    n = sum(len(v) for v in expected.values())
    print(f'{len(layers)} layers checked, {n} measures with tiles in {len(expected)} profiles')
    if unused:
        print('layers no profile uses:', ', '.join(unused))
    for q in notes:
        print('NOTE', q)
    for q in problems[:60]:
        print('PROBLEM', q)
    if len(problems) > 60:
        print(f'... and {len(problems) - 60} more')
    if a.out:
        Path(a.out).write_text(json.dumps(expected, indent=1, ensure_ascii=False))
    sys.exit(1 if problems else 0)


if __name__ == '__main__':
    main()
