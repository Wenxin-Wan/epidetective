#!/usr/bin/env python3
"""Build exposure-atlas/data/exposures.json: the plain-language profile of every exposure in the atlas.

The explanation texts (what an agent is, where people meet it, who is most exposed, whether the amount
matters, what lowers exposure), the IARC group and the cancers linked come from the Cancer Evidence
Explorer's own data, so the two tools say the same thing. The structure (which exposures have a profile,
how they are grouped, which map layers belong to each) comes from profiles.json. Corrections found when
the texts were checked against their sources are in text_overrides.json and are applied here.

Usage:
  python3 scripts/atlas/build_exposures.py --explorer <path or URL> [--date YYYY-MM-DD]

--explorer is the Cancer Evidence Explorer page (the HTML that holds `const DATA = {...}`) or a JSON file
with that object. Default: the published page, https://tools.epidetective.com/cancer/
"""
import argparse
import datetime
import json
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
ATLAS = os.path.join(ROOT, 'exposure-atlas', 'data')
EXPLORER_URL = 'https://tools.epidetective.com/cancer/'
PSEUDO_LAYERS = {'asbestos_ban': ['all'], 'hepb_intro': ['all'], 'hpv_intro': ['all']}   # drawn from regulation.json
TEXT_FIELDS = ['what', 'found_in', 'who', 'dose', 'reduce', 'when_note']
# European Code recommendations the Explorer attaches to an agent but whose text does not deal with it.
# Recommendation 12 names hepatitis B, HPV, hepatitis C, HIV and Helicobacter pylori; it has nothing on
# Epstein-Barr virus, and its short title ("Vaccinate against infections") would suggest a vaccine exists.
CODE_SKIP = {'epstein-barr-virus': {12}}
ROUTES = {
    'inhalation': 'breathed in', 'ingestion': 'eaten or drunk', 'skin': 'through the skin',
    'infection': 'by infection', 'sexual': 'through sex', 'injection': 'through blood or shared needles',
    'vertical': 'from mother to child', 'behaviour': 'through working hours', 'radiation': 'as rays on the skin and eyes',
}


def load_explorer(src):
    if re.match(r'https?://', src):
        req = urllib.request.Request(src, headers={'User-Agent': 'epidetective-build/1.0'})
        text = urllib.request.urlopen(req, timeout=90).read().decode('utf-8')
    else:
        text = open(src, encoding='utf-8').read()
    if text.lstrip().startswith('{'):
        return json.loads(text)
    m = re.search(r'const DATA\s*=\s*', text)
    if not m:
        sys.exit('No `const DATA =` found in ' + src)
    return json.JSONDecoder().raw_decode(text[m.end():])[0]


def code_recs():
    """The 14 recommendations of the European Code Against Cancer, 5th edition, as the site's own page
    gives them (code-against-cancer/index.html): number -> short title and full text, in English."""
    text = open(os.path.join(ROOT, 'code-against-cancer', 'index.html'), encoding='utf-8').read()
    m = re.search(r'var REGIONS\s*=\s*', text)
    if not m:
        sys.exit('code-against-cancer/index.html: no `var REGIONS =` found')
    regions = json.JSONDecoder().raw_decode(text[m.end():])[0]
    eu = next(r for r in regions if r['id'] == 'europe')
    return {str(i + 1): {'title': r[0]['en'], 'text': r[1]['en']} for i, r in enumerate(eu['recs'])}


def jload(*p):
    with open(os.path.join(*p), encoding='utf-8') as fh:
        return json.load(fh)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--explorer', default=EXPLORER_URL)
    ap.add_argument('--date', default=datetime.date.today().isoformat())
    a = ap.parse_args()

    D = load_explorer(a.explorer)
    P = jload(HERE, 'profiles.json')
    over = jload(HERE, 'text_overrides.json') if os.path.exists(os.path.join(HERE, 'text_overrides.json')) else {}
    # text_sources.json: per agent, the cited sources that could be opened and read when the text was checked
    # ("read": list of URLs) and sources added by that check ("add": list of {label, url}). An agent that is
    # not listed keeps the Explorer's own list.
    tsrc = jload(HERE, 'text_sources.json') if os.path.exists(os.path.join(HERE, 'text_sources.json')) else {}
    recs = code_recs()
    index = jload(ATLAS, 'index.json')
    cards = jload(ATLAS, 'cards.json')
    known = jload(ATLAS, 'agents.json')

    ex = {e['slug']: e for e in D['exposures']}
    cancer_name = {c['id']: c['name'] for c in D['cancers']}
    causes, may = {}, {}
    for l in D['links']:
        (causes if l['evidence'] == 'Sufficient' else may).setdefault(l['exposure'], []).append(cancer_name[l['cancer']])

    layers = {l['id']: l for l in index['layers']}
    card_ids = {c['id']: c for c in cards['cards']}
    story_ids = {c['id']: c for c in cards['stories']}
    errors = []
    used_layers, used_cards, used_stories, used_agents = set(), set(), set(), set()
    section_ids = {s['id'] for s in P['sections']}
    seen = set()
    for p in P['profiles']:
        if p['id'] in seen:
            errors.append('duplicate profile id ' + p['id'])
        seen.add(p['id'])
        if p['section'] not in section_ids:
            errors.append('%s: unknown section %s' % (p['id'], p['section']))
        for s in p['agents']:
            if s not in ex:
                errors.append('%s: agent %s is not in the Evidence Explorer' % (p['id'], s))
            if s not in known:
                errors.append('%s: agent %s is not in agents.json' % (p['id'], s))
            used_agents.add(s)
        for m in p.get('measures', []):
            lid, v = m['layer'], m.get('variant')
            variants = PSEUDO_LAYERS.get(lid) or (layers.get(lid) or {}).get('variants')
            if variants is None:
                errors.append('%s: unknown layer %s' % (p['id'], lid))
                continue
            if v and v not in variants:
                errors.append('%s: layer %s has no variant %s' % (p['id'], lid, v))
            used_layers.add((lid, v))
            L = layers.get(lid)
            if L:   # the agents the layer names must belong to the profile
                la = (L.get('variant_agents') or {}).get(v) if v else L['agents']
                if not set(la or []) & set(p['agents']):
                    errors.append('%s: layer %s%s names agents %s, none of them in the profile' % (p['id'], lid, ':' + v if v else '', la))
        for key, pool, used in (('card', card_ids, used_cards), ('story', story_ids, used_stories)):
            if p.get(key):
                if p[key] not in pool:
                    errors.append('%s: unknown %s %s' % (p['id'], key, p[key]))
                else:
                    used.add(p[key])
                    if not set(pool[p[key]]['agents']) & set(p['agents']):
                        errors.append('%s: %s %s names other agents' % (p['id'], key, p[key]))
        if not p.get('measures') and not p.get('card') and not p.get('story'):
            errors.append('%s: no map layer, card or story' % p['id'])
    for lid, L in layers.items():
        if L.get('variant_agents'):
            for v in L['variants']:
                if (lid, v) not in used_layers:
                    errors.append('layer %s:%s is in no profile' % (lid, v))
        elif (lid, None) not in used_layers:
            errors.append('layer %s is in no profile' % lid)
        for s in L['agents']:
            if s not in used_agents:
                errors.append('agent %s of layer %s has no profile' % (s, lid))
    for lid in PSEUDO_LAYERS:
        if (lid, None) not in used_layers:
            errors.append('layer %s is in no profile' % lid)
    for c in card_ids:
        if c not in used_cards:
            errors.append('card %s is in no profile' % c)
    for c in story_ids:
        if c not in used_stories:
            errors.append('story %s is in no profile' % c)
    for slug, fields in over.items():
        if slug.startswith('_'):
            continue
        if slug not in ex:
            errors.append('text_overrides.json: unknown agent ' + slug)
        for f in fields:
            if f not in TEXT_FIELDS + ['scenario', 'group_basis', 'why']:
                errors.append('text_overrides.json: %s has unknown field %s' % (slug, f))
    if errors:
        sys.exit('build_exposures: %d problem(s)\n  ' % len(errors) + '\n  '.join(errors))

    agents = {}
    for slug in sorted(used_agents):
        e = ex[slug]
        c = e['context']
        o = {k: v for k, v in (over.get(slug) or {}).items() if k != 'why'}

        def text(field, raw):
            v = o[field] if field in o else raw
            return re.sub(r'\s+', ' ', v).strip() if v else None
        rec = {
            'name': e['name'], 'iarc_name': e['id'], 'group': e['group'], 'category': e['category'],
            'url': known[slug]['url'],
            'summary': text('scenario', e.get('scenario')),
            'what': text('what', c.get('what')), 'found_in': text('found_in', c.get('found_in')),
            'who': text('who', c.get('who')), 'dose': text('dose', c.get('dose')),
            'reduce': text('reduce', c.get('reduce')), 'changed': text('when_note', c.get('when_note')),
            'basis': text('group_basis', e.get('group_basis')),
            'routes': [r for r in (c.get('route') or []) if r in ROUTES],
            'code': [n for n in (c.get('code') or []) if n not in CODE_SKIP.get(slug, ())],
            'causes': causes.get(e['id'], []), 'may_cause': may.get(e['id'], []),
            'eval': {k: (e.get('evaluation') or {}).get(k) for k in ('volume', 'year', 'url')},
            'sources': [{'label': s['label'], 'url': s['url']} for s in c.get('sources', [])],
        }
        if slug in tsrc:
            read = set(tsrc[slug].get('read') or [])
            rec['sources'] = [x for x in rec['sources'] if x['url'] in read] + list(tsrc[slug].get('add') or [])
            if not rec['sources']:
                sys.exit('%s: text_sources.json leaves no source' % slug)
        for n in rec['code']:
            if str(n) not in recs:
                sys.exit('%s: European Code recommendation %s does not exist' % (slug, n))
        unknown = [r for r in (c.get('route') or []) if r not in ROUTES]
        if unknown:
            sys.exit('%s: route(s) without a label: %s' % (slug, unknown))
        agents[slug] = {k: v for k, v in rec.items() if v not in (None, [], '')}
        for need in ('summary', 'what', 'found_in'):
            if need not in agents[slug]:
                sys.exit('%s: no text for %s' % (slug, need))

    others = [{'slug': e['slug'], 'name': e['name'], 'group': e['group'], 'url': known[e['slug']]['url'],
               'keys': ' '.join(e.get('aliases') or [])}
              for e in D['exposures'] if e['slug'] not in used_agents and e['slug'] in known]
    profiles = []
    for p in P['profiles']:
        keys = set((p.get('keys') or '').split())
        alias = []
        for s in p['agents']:
            for al in [ex[s]['name'], ex[s]['id']] + (ex[s].get('aliases') or []):
                al = re.sub(r'\s+', ' ', al).strip().lower()
                if al and al != p['title'].lower() and al not in alias:
                    alias.append(al)
            for al in ex[s].get('aliases') or []:
                keys.update(al.lower().split())
        q = dict(p)
        q['keys'] = ' '.join(sorted(keys))
        q['alias'] = alias
        profiles.append(q)
    out = {
        'built': a.date,
        'explorer': {'version': D['meta'].get('version'), 'built': D['meta'].get('built'), 'url': EXPLORER_URL,
                     'iarc_list': D['meta'].get('source')},
        'groups': D['meta']['group_plain'],
        'evidence': D['meta']['evidence_plain'],
        'routes': ROUTES,
        'code': recs,
        'sections': P['sections'], 'profiles': profiles, 'agents': agents, 'others': others,
    }
    dst = os.path.join(ATLAS, 'exposures.json')
    with open(dst, 'w', encoding='utf-8') as fh:
        json.dump(out, fh, ensure_ascii=False, separators=(',', ':'))
        fh.write('\n')
    print('exposures.json: %d profiles, %d agents with text, %d other agents for search, %d text corrections, %d bytes'
          % (len(profiles), len(agents), len(others), sum(len([k for k in v if k != 'why']) for s, v in over.items() if not s.startswith('_')),
             os.path.getsize(dst)))


if __name__ == '__main__':
    main()
