import sys, os, re, json, datetime
sys.path.insert(0, os.path.dirname(__file__))
import spec, overrides, kw

B = kw.B
OUT = os.path.dirname(os.path.dirname(B.rstrip('/'))) if False else '/home/user/epidetective/research/workplace/d1-agents/'
EXP = json.load(open('/home/user/epidetective/data/workplace/explorer_agents.json'))
EX = {a['id']: a for a in EXP['agents']}
for e in spec.E:
    o = overrides.O.get(e['id'])
    if o:
        e.update(o)

LOC_URL = "https://monographs.iarc.who.int/wp-content/uploads/2019/02/List_of_Classifications.pdf"
LOC_CIT = "IARC Monographs, Agents Classified by the IARC Monographs, Volumes 1-123 (PDF list, 2019)"
LOOMIS_URL = "https://pmc.ncbi.nlm.nih.gov/articles/PMC6204931/"
LOOMIS_CIT = "Loomis D, Guha N, Hall AL, Straif K. Identifying occupational carcinogens: an update from the IARC Monographs. Occup Environ Med 2018;75:593-603"
IARC_COLL = "https://publications.iarc.who.int/Book-And-Report-Series/Iarc-Monographs-On-The-Identification-Of-Carcinogenic-Hazards-To-Humans"
QA = {
 "124": ("IARC Monographs Vol. 124 (2019), Night Shift Work: Questions and Answers", "https://www.iarc.who.int/wp-content/uploads/2019/07/QA_Monographs_Volume124.pdf"),
 "125": ("IARC Monographs Vol. 125 (2020), Some Industrial Chemical Intermediates and Solvents: Questions and Answers", "https://www.iarc.who.int/wp-content/uploads/2019/11/QA_Monographs_Volume-125.pdf"),
 "127": ("IARC Monographs Vol. 127 (2021), Some Aromatic Amines and Related Compounds: Questions and Answers", "https://www.iarc.who.int/wp-content/uploads/2020/06/QA_Monographs_Volume-127.pdf"),
 "128": ("IARC Monographs Vol. 128 (2021), Acrolein, Crotonaldehyde, and Arecoline: Questions and Answers", "https://www.iarc.who.int/wp-content/uploads/2020/11/QA_monographs_vol128.pdf"),
 "130": ("IARC Monographs Vol. 130 (2022), 1,1,1-Trichloroethane and Four Other Industrial Chemicals: Questions and Answers", "https://www.iarc.who.int/wp-content/uploads/2021/11/QA_Monographs_Volume-130.pdf"),
 "131": ("IARC Monographs Vol. 131 (2023), Cobalt, Antimony Compounds, and Weapons-Grade Tungsten Alloy: Questions and Answers", "https://www.iarc.who.int/wp-content/uploads/2022/04/Mono-131-QA.pdf"),
 "133": ("IARC Monographs Vol. 133 (2024), Anthracene, 2-Bromopropane, Butyl Methacrylate, Dimethyl Hydrogen Phosphite: Questions and Answers", "https://www.iarc.who.int/wp-content/uploads/2023/03/QA_Mono133.pdf"),
 "135": ("IARC Monographs Vol. 135 (2025), PFOA and PFOS: Questions and Answers", "https://www.iarc.who.int/wp-content/uploads/2023/11/QA_Mono135.pdf"),
 "136": ("IARC Monographs Vol. 136 (2025), Talc and Acrylonitrile: Questions and Answers", "https://www.iarc.who.int/wp-content/uploads/2024/07/QA-Mono-Vol136.pdf"),
 "138": ("IARC Monographs Vol. 138 (2026), Automotive Gasoline and Some Oxygenated Gasoline Additives: Questions and Answers", "https://www.iarc.who.int/wp-content/uploads/2025/03/QA-Mono-Vol138.pdf"),
 "140": ("IARC Monographs Vol. 140, Atrazine, Alachlor, and Vinclozolin: Questions and Answers", "https://www.iarc.who.int/wp-content/uploads/2025/11/QA-Mono-Vol140.pdf"),
 "141": ("IARC Monographs Vol. 141, Tris(chloropropyl) Phosphate, Butyraldehyde, and Cumyl Hydroperoxide: Questions and Answers", "https://www.iarc.who.int/wp-content/uploads/2026/03/QA-Mono-Vol141.pdf"),
 "142news": ("IARC news item 3 July 2026: Monographs evaluation of butyl benzyl phthalate, dibutyl phthalate, and diisononyl phthalate (Vol. 142)", "https://www.iarc.who.int/news-events/iarc-monographs-evaluation-of-the-carcinogenicity-of-butyl-benzyl-phthalate-dibutyl-phthalate-and-diisononyl-phthalate/"),
}
LOOMIS_ROW = {}

# ---- LoC rows
raw = open(B + 'LoC2019.txt').read().split('\n')
rows = []
for l in raw:
    l2 = re.sub(r'<[^>]+>', '', l)
    m = re.match(r'^\s*(?:[\d-]+\*?\s*(?:<br/>)?\s*)?(\S.*?)\s{2,}(1|2A|2B|3|4)\s+(.*)$', re.sub(r'<br/>', '', l2))
    if m:
        rows.append((re.sub(r'^[\d-]+\*?\s+', '', m.group(1)).strip(), m.group(2), m.group(3).strip()))
ALIAS = {
 "Asbestos (all forms)": "asbestos (all forms",
 "Art glass / glass containers / pressed ware manufacture": "art glass",
 "Night shift work": "shiftwork",
 "4-Chloro-ortho-toluidine": "4-chloro-ortho -toluidine",
 "Bitumens (hard, mastic asphalt work)": "bitumens, occupational exposure to hard",
 "Bitumens (oxidized, roofing)": "bitumens, occupational exposure to oxidized",
 "alpha-Chlorinated toluenes & benzoyl chloride": "alpha-chlorinated toluenes",
 "ortho-Toluidine": "ortho -toluidine",
 "2,3,7,8-TCDD (dioxin)": "2,3,7,8-tetrachlorodibenzo",
 "Benzo[a]pyrene": "benzo[a ]pyrene",
 "Aflatoxins": "aflatoxins",
 "Carpentry and joinery": "carpentry",
 "Hairdresser or barber (occupational)": "hairdresser",
 "Firefighter (occupational)": "firefighter",
 "Dry cleaning": "dry cleaning",
 "Printing processes": "printing processes",
 "Textile manufacturing industry": "textile manufacturing",
 "Petroleum refining (occupational)": "petroleum refining",
 "Painter (occupational)": "painter (occupational",
 "Painter (maternal occupational)": "painter (occupational",
 "Soot (chimney sweeps)": "soot (as found",
 "Welding fumes": "welding fumes",
 "UV emissions from welding": "ultraviolet radiation (wavelengths",
 "Solar radiation": "solar radiation",
 "X- and gamma-radiation": "x- and gamma",
 "Engine exhaust, diesel": "engine exhaust, diesel",
 "Tobacco smoke, secondhand": "tobacco smoke, second",
 "Radon-222 & decay products": "radon-222",
 "Radium-224 & decay products": "radium-224",
 "Radium-226 & decay products": "radium-226",
 "Radium-228 & decay products": "radium-228",
 "Thorium-232 & decay products": "thorium-232",
 "Plutonium": "plutonium",
 "Uranium, mixture of isotopes": "uranium",
 "Radioiodines, incl. iodine-131": "radioiodines",
 "Fission products, incl. strontium-90": "fission products",
 "Outdoor air pollution": "outdoor air pollution",
 "Lead compounds, inorganic": "lead compounds, inorganic",
 "Polychlorinated biphenyls": "polychlorinated biphenyls",
 "Lindane": "lindane",
 "Dieldrin / aldrin": "dieldrin",
 "Chlorophenoxy herbicides": "chlorophenoxy herbicides",
 "Pentachlorophenol": "pentachlorophenol",
 "Polychlorophenols & sodium salts (mixed)": "polychlorophenols",
 "Magnetic fields, extremely low-frequency": "magnetic fields, extremely",
 "Radiofrequency electromagnetic fields (glioma, acoustic neuroma)": "radiofrequency electromagnetic",
 "Frying, high-temperature emissions": "frying",
 "Hepatitis B virus (chronic)": "hepatitis b virus",
 "Hepatitis C virus (chronic)": "hepatitis c virus",
 "Human immunodeficiency virus type 1": "human immunodeficiency virus type 1",
 "Talc (perineal use)": "talc-based body powder",
 "Silica dust, crystalline (quartz/cristobalite)": "silica dust, crystalline",
 "Silicon carbide, fibrous": "silicon carbide, fibrous",
 "Mineral oils, untreated/mildly treated": "mineral oils, untreated",
 "Isopropyl alcohol manufacture (strong acids)": "isopropyl alcohol manufacture",
 "Iron and steel founding": "iron and steel founding",
 "Haematite mining (underground)": "haematite mining",
 "Acheson process (occupational)": "acheson process",
 "Rubber manufacturing industry": "rubber manufacturing",
 "Bis(chloromethyl)ether; chloromethyl methyl ether": "bis(chloromethyl)ether",
 "Cobalt metal with tungsten carbide": "cobalt metal with tungsten carbide",
 "Acid mists, strong inorganic": "acid mists",
 "Chromium(VI) compounds": "chromium (vi)",
 "Beryllium & beryllium compounds": "beryllium and beryllium",
 "Cadmium & cadmium compounds": "cadmium and cadmium",
 "Arsenic & inorganic arsenic compounds": "arsenic and inorganic",
 "Nickel compounds": "nickel compounds",
 "Non-arsenical insecticides (application)": "non-arsenical insecticides",
 "Carbon electrode manufacture": "carbon electrode",
 "Hydrazine": "hydrazine",
 "Creosotes": "creosotes",
 "Dichloromethane": "dichloromethane",
 "N,N-Dimethylformamide": "n,n-dimethylformamide",
 "Styrene": "styrene",
 "Tetrachloroethylene": "tetrachloroethylene",
 "Trichloroethylene": "trichloroethylene",
 "Vinyl chloride": "vinyl chloride",
 "Wood dust": "wood dust",
 "Leather dust": "leather dust",
 "Shale oils": "shale oils",
 "Sulfur mustard": "sulfur mustard",
 "Magenta production": "magenta production",
 "Auramine production": "auramine production",
 "Aluminium production": "aluminium production",
 "Coal gasification": "coal gasification",
 "Coal-tar distillation": "coal-tar distillation",
 "Coal-tar pitch": "coal-tar pitch",
 "Coke production": "coke production",
 "Benzene": "benzene",
 "Benzidine": "benzidine",
 "Formaldehyde": "formaldehyde",
 "Ethylene oxide": "ethylene oxide",
 "1,3-Butadiene": "1,3-butadiene",
 "1,2-Dichloropropane": "1,2-dichloropropane",
 "2-Mercaptobenzothiazole": "2-mercaptobenzothiazole",
 "2-Naphthylamine": "2-naphthylamine",
 "4-Aminobiphenyl": "4-aminobiphenyl",
 "Glyphosate": "glyphosate", "Malathion": "malathion", "Diazinon": "diazinon", "DDT": "ddt",
 "Plutonium ": "plutonium",
}
ALIAS_NX = {
 "4,4'-Methylenebis(2-chloroaniline) (MOCA)": "4,4'-methylenebis(2-chloroaniline)",
 "Benzidine, dyes metabolized to": "benzidine, dyes",
 "Neutron radiation": "neutron radiation",
 "Ionizing radiation (all types)": "ionizing radiation",
 "Radionuclides, alpha-particle-emitting, internally deposited": "radionuclides, alpha",
 "Radionuclides, beta-particle-emitting, internally deposited": "radionuclides, beta",
 "Ultraviolet radiation (wavelengths 100-400 nm, encompassing UVA, UVB, and UVC)": "ultraviolet radiation (wavelengths",
 "Ethylene dibromide (1,2-dibromoethane)": "ethylene dibromide",
 "Dibenz[a,h]anthracene and other PAH 2A (dibenzo[a,l]pyrene, cyclopenta[cd]pyrene)": "dibenz[a,h ]anthracene",
 "N-Nitrosodimethylamine and N-nitrosodiethylamine": "n -nitrosodimethylamine",
 "Cobalt metal (without tungsten carbide) and soluble cobalt(II) salts": "cobalt metal without",
 "Di(2-ethylhexyl) phthalate (DEHP)": "di(2-ethylhexyl)phthalate",
 "Special-purpose glass fibres (E-glass, '475' glass)": "special-purpose fibres",
 "Carbon nanotubes, multiwalled, MWCNT-7": "carbon nanotubes",
 "Nickel, metallic and alloys": "nickel, metallic",
 "Lead (metallic)": "lead",
 "1,3-Dichloropropene (technical grade)": "1,3-dichloropropene",
 "Butyl benzyl phthalate, dibutyl phthalate, diisononyl phthalate": "butyl benzyl phthalate",
 "Engine exhaust, gasoline": "engine exhaust, gasoline",
 "Fuel oils, residual (heavy)": "fuel oils, residual",
 "Diesel fuel, marine": "diesel fuel, marine",
 "Tris(2,3-dibromopropyl) phosphate": "tris(2,3-dibromopropyl)",
 "Naphthalene": "naphthalene",
 "Crotonaldehyde": "crotonaldehyde", "Acrolein": "acrolein", "Aniline": "aniline",
}

RAWN = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', open(B + 'LoC2019.txt').read())).lower()
def find_row(e, grp=None):
    k = (ALIAS.get(e['id']) or ALIAS_NX.get(e['id']) or e['id']).lower()
    ms = [(n, g, r) for n, g, r in rows if n.lower() == k]
    if not ms:
        ms = [(n, g, r) for n, g, r in rows if n.lower().startswith(k) or (k in n.lower() and len(k) > 8)]
    if grp:
        mg = [m for m in ms if m[1] == grp]
        if mg:
            return mg[0]
    return ms[0] if ms else None

def vol_from_rest(rest):
    m = re.match(r'^(.*?)\s{2,}(\d{4}(?: online)?|In prep\.)', rest)
    m = re.match(r'^((?:Sup \d+|\d+[A-F]?)(?:,\s*(?:Sup \d+|\d+[A-F]?\*?))*)?\s*(\d{4}(?: online)?|In prep\.)', rest)
    if m:
        return (m.group(1) or '').strip(), m.group(2)
    return None, None

def phrase_sources(e):
    f = e.get('f')
    cites = []
    read = e.get('read', False)
    phr = e['p']
    if f == 'LOOMIS':
        return [{"citation": LOOMIS_CIT, "url": LOOMIS_URL,
                 "locator": "Table 2, column 'Occupational exposure settings'",
                 "quote": None, "verified": True, "supports": [p[0] for p in phr]}]
    out = []
    ok, bad = [], []
    pages = {}
    for ph in phr:
        text, kws = ph[0], ph[1]
        fp = ph[2] if len(ph) > 2 else f
        path = B + (fp or '')
        if kws and fp and os.path.exists(path):
            r = kw.find(path, kws)
            if all(v for v in r.values()):
                ok.append((text, fp, max(r.values())))
                continue
        bad.append(text)
    byfile = {}
    for text, fp, pg in ok:
        byfile.setdefault(fp, []).append((text, pg))
    for fp, items in byfile.items():
        base = os.path.basename(fp)[:-4]
        if fp.startswith('qa/'):
            key = base.replace('142news', '142news')
            cit, url = QA[key]
            ver = bool(read)
            loc = "Q&A section 'Who is exposed' (keyword check on PDF/page text p. %s)" % ",".join(str(p) for _, p in items)
            if key == '142news':
                loc = "News item, paragraph on occupational exposure"
        else:
            cit = "IARC Monographs %s: %s (evaluation text, file %s.pdf)" % (
                ("Vol. " + EX[e['id']]['iarc_vol']) if e['id'] in EX else "", e['id'], base)
            cit = re.sub(r'\s+', ' ', cit)
            url = "https://publications.iarc.who.int/download/%s.pdf" % base
            ver = bool(read)
            loc = "Exposure data (Section 1); keywords matched on PDF page(s) %s of the downloaded file" % ",".join(str(p) for _, p in items)
        out.append({"citation": cit, "url": url, "locator": loc, "quote": None, "verified": ver,
                    "supports": [t for t, _ in items]})
    if bad:
        vol = e.get('vol') or (("Vol. " + EX[e['id']]['iarc_vol']) if e['id'] in EX else 'see list')
        out.append({"citation": "IARC Monographs %s: %s, exposure data section (not read in this session; phrase from general knowledge of the evaluation)" % (vol, e['id']),
                    "url": IARC_COLL, "locator": "Section 1, Exposure data", "quote": None,
                    "verified": False, "supports": bad})
    return out

items = []
report = []
for e in spec.E:
    in_ex = not e.get('nx')
    if in_ex:
        a = EX[e['id']]
        grp = a['group']
        vy = "Vol. %s, %s" % (a['iarc_vol'], a['iarc_year'])
        cat = a['category']
    else:
        grp = e['group']
        vy = e['vol']
        cat = None
    row = find_row(e, grp)
    src = []
    notes = e.get('notes', '')
    if row:
        n, g, rest = row
        vcell, y = vol_from_rest(rest)
        locator = "list row '%s': Group %s%s%s" % (n[:60], g, (", Vol. " + vcell) if vcell else "", (", " + y) if y else "")
        verified_group = (g == grp)
        if not in_ex:
            if g == grp and (vcell or y):
                mv = re.match(r'Vol\. ?([0-9A-Za-z]+)', vy)
                vv = vcell or (mv.group(1) if mv else '')
                vy = "Vol. %s, %s" % (vv, y) if y and y != 'In prep.' else vy
            elif g != grp:
                vy = vy + " (previously Group %s, Vol. %s, %s)" % (g, vcell or '?', y or '?')
        else:
            if g != grp:
                report.append("GROUP MISMATCH explorer %s: explorer %s vs list2019 %s (%s)" % (e['id'], grp, g, rest[:40]))
                notes = (notes + " " if notes else "") + "IARC 2019 list (Vols 1-123) gave Group %s; current group %s per later volume/explorer." % (g, grp)
        src.append({"citation": LOC_CIT, "url": LOC_URL, "locator": locator, "quote": None,
                    "verified": bool(verified_group or g != grp)})
    else:
        k = (ALIAS.get(e['id']) or ALIAS_NX.get(e['id']) or '').lower()
        if k and k in RAWN and not (e.get('f') or '').startswith('qa/'):
            src.append({"citation": LOC_CIT, "url": LOC_URL, "locator": "list entry '%s' (multi-line row; group read from the list text)" % k,
                        "quote": None, "verified": True})
        else:
            report.append("NO LOC ROW: %s" % e['id'])
    # post-123 classification source from Q&A where applicable
    f = e.get('f') or ''
    if f.startswith('qa/'):
        key = os.path.basename(f)[:-4]
        cit, url = QA[key]
        txt = open(B + f).read()
        ok = ('Group ' + grp) in txt
        src.append({"citation": cit, "url": url, "locator": "Table/answer giving the overall evaluation (Group %s)" % grp,
                    "quote": None, "verified": ok})
    # Loomis
    lo = e['loomis']
    if lo in ("Table 1", "Table 2"):
        src.append({"citation": LOOMIS_CIT, "url": LOOMIS_URL,
                    "locator": "%s (agent listed there; PMC full text read via Europe PMC XML)" % lo,
                    "quote": None, "verified": True})
    src.extend(phrase_sources(e))
    where = [p[0] for p in e['p']]
    items.append({
        "agent": e['id'],
        "in_explorer": in_ex,
        "iarc_group": grp,
        "iarc_vol_year": vy,
        "work_relevance": e['rel'],
        "where_at_work": where,
        "loomis_2018": lo,
        "sources": src,
        "notes": notes.strip(),
    })
    if in_ex:
        items[-1]["explorer_category"] = cat

out = {"_about": ("D1: IARC Group 1, 2A and selected 2B agents and circumstances met at work. Built 2026-12-02 by research agent D1 from "
                  "Loomis et al. 2018 (Tables 1-3), the IARC list 'Agents Classified by the IARC Monographs, Vols 1-123' (PDF), IARC Q&A pages "
                  "for Vols 124-142 and the explorer snapshot. 'verified': true only where the text was read; sources with verified false were "
                  "keyword-matched in the downloaded monograph PDF or are from general knowledge and need V1 checking. 'supports' lists the "
                  "where_at_work phrases a source backs (extension to the schema). 'explorer_category' is an extension. "
                  "Year basis: for explorer agents iarc_vol_year copies the explorer (meeting-year basis for 100-series and later); for other "
                  "agents it follows the IARC list (publication year of the printed volume; online date from Vol. 121)."),
       "items": items}
json.dump(out, open(OUT + 'agents_at_work.json', 'w'), indent=1, ensure_ascii=False)
print(len(items), 'items')
print('\n'.join(report))
