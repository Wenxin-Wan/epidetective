"""China's exposure limits as read from GBZ 2.1-2019 (Tables 1 and 2), written into
research/workplace/d5-limits/limits_cn.json.

    python3 scripts/workplace/cn_limits.py [text dump of the standard]

The rows below were read twice: once from the text layer of the standard and once, independently, from the
rendered pages. The two readings agreed on every value kept here. With the text dump (`pdftotext -layout`)
the script checks every row again: the row number, the CAS number and each value must stand together on the
page named. Two copies were checked this way, the one supplied by the site owner and the one on the China CDC
site (URL below); they differ in one value used here, the unit of the asbestos fibre limit (see that row).
The standard itself is not in the repository; summary_cn.md describes the two copies.

Benzene is not touched: its values come from Amendment 1 (2022). The radiation agents are not touched
either: their limits are in GB 18871-2002, which was not read.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "..", "..", "research", "workplace", "d5-limits", "limits_cn.json")
CHECKED = "2026-12-03"
TITLE = "GBZ 2.1-2019, Table %d (consolidated with Amendments 1 and 2 in force)"
URL = "https://www.chinacdc.cn/jkyj/hjwsyzdkz/bzxg/202109/W020220826468162167916.pdf"     # the 2019 text on the China CDC site
SKIN, SENS = "skin (皮)", "sensitiser (敏)"
MG = "mg/m3"
BSM = {"en": "as benzene-soluble matter", "zh": "按苯溶物计"}


def fr(en, zh):
    return {"en": en, "zh": zh}


# agent: (table, row no., page of the copy, name in the standard, English name in the standard, CAS,
#         [(kind, value, unit, fraction)], notations, note)
ROWS = {
    "1,1,1-Trichloroethane": (1, 250, 23, "1,1,1-三氯乙烷", "1,1,1-Trichloroethane", "71-55-6", [("PC-TWA", 900, MG, None)], [], ""),
    "1,2-Dichloropropane": (1, 82, 12, "1,2-二氯丙烷", "1,2-Dichloropropane", "78-87-5",
                            [("PC-TWA", 350, MG, None), ("PC-STEL", 500, MG, None)], ["carcinogen G1"], ""),
    "1,3-Butadiene": (1, 48, 10, "1,3-丁二烯", "1,3-Butadiene", "106-99-0", [("PC-TWA", 5, MG, None)], ["carcinogen G1"], ""),
    "Acid mists, strong inorganic": (1, 178, 18, "硫酸及三氧化硫", "Sulfuric acid and sulfur trioxide", "7664-93-9; 7446-11-9",
                                     [("PC-TWA", 1, MG, None), ("PC-STEL", 2, MG, None)], ["carcinogen G1"],
                                     "The row is for sulfuric acid and sulfur trioxide; other strong acids have their own rows."),
    "Acrylonitrile": (1, 24, 8, "丙烯腈", "Acrylonitrile", "107-13-1",
                      [("PC-TWA", 1, MG, None), ("PC-STEL", 2, MG, None)], [SKIN, "carcinogen G2B"], ""),
    "Beryllium & beryllium compounds": (1, 222, 21, "铍及其化合物（按Be计）", "Beryllium and compounds, as Be", "7440-41-7",
                                        [("PC-TWA", 0.0005, MG, None), ("PC-STEL", 0.001, MG, None)], [SKIN, "carcinogen G1"], ""),
    "Bis(chloromethyl)ether; chloromethyl methyl ether": (
        1, (200, 266), (19, 25), "氯甲醚；双氯甲醚", "Chloromethyl methyl ether; bis(chloromethyl) ether", "107-30-2; 542-88-1",
        [("MAC", 0.005, MG, None)], ["carcinogen G1"], "Two rows, no. 200 and no. 266, each with a MAC of 0.005."),
    "Bitumens (hard, mastic asphalt work)": (1, 262, 25, "石油沥青烟（按苯溶物计）", "Asphalt (petroleum) fume, as benzene-soluble matter",
                                             "8052-42-4", [("PC-TWA", 5, MG, BSM)], ["carcinogen G2B"], ""),
    "Bitumens (oxidized, roofing)": (1, 262, 25, "石油沥青烟（按苯溶物计）", "Asphalt (petroleum) fume, as benzene-soluble matter",
                                     "8052-42-4", [("PC-TWA", 5, MG, BSM)], ["carcinogen G2B"], ""),
    "Cadmium & cadmium compounds": (1, 113, 14, "镉及其化合物（按Cd计）", "Cadmium and compounds, as Cd", "7440-43-9",
                                    [("PC-TWA", 0.01, MG, None), ("PC-STEL", 0.02, MG, None)], ["carcinogen G1"], ""),
    "Chromium(VI) compounds": (1, 254, 24, "三氧化铬、铬酸盐、重铬酸盐（按Cr计）", "Chromium trioxide, chromate, dichromate, as Cr",
                               "1333-82-0; 18540-29-9", [("PC-TWA", 0.05, MG, None)], ["carcinogen G1", SENS], ""),
    "Coal-tar pitch": (1, 213, 20, "煤焦油沥青挥发物（按苯溶物计）", "Coal tar pitch volatiles, as benzene-soluble matter", "65996-93-2",
                       [("PC-TWA", 0.2, MG, BSM)], ["carcinogen G1"], ""),
    "Cobalt metal with tungsten carbide": (1, 116, 14, "钴及其化合物（按Co计）", "Cobalt and compounds, as Co", "7440-48-4",
                                           [("PC-TWA", 0.05, MG, None), ("PC-STEL", 0.1, MG, None)], ["carcinogen G2B", SENS],
                                           "The general row for cobalt and its compounds; the standard has no row for hard metal."),
    "Coke production": (1, 156, 17, "焦炉逸散物（按苯溶物计）", "Coke oven emissions, as benzene-soluble matter", None,
                        [("PC-TWA", 0.1, MG, BSM)], ["carcinogen G1"], ""),
    "Dichloromethane": (1, 85, 12, "二氯甲烷", "Dichloromethane", "75-09-2", [("PC-TWA", 200, MG, None)], ["carcinogen G2A"], ""),
    "Ethylene oxide": (1, 127, 15, "环氧乙烷", "Ethylene oxide", "75-21-8", [("PC-TWA", 2, MG, None)], ["carcinogen G1", SKIN], ""),
    "Formaldehyde": (1, 149, 16, "甲醛", "Formaldehyde", "50-00-0", [("MAC", 0.5, MG, None)], [SENS, "carcinogen G1"], ""),
    "Hydrazine": (1, 157, 17, "肼", "Hydrazine", "302-01-2",
                  [("PC-TWA", 0.06, MG, None), ("PC-STEL", 0.13, MG, None)], [SKIN, "carcinogen G2A"], ""),
    "N,N-Dimethylformamide": (1, 73, 11, "二甲基甲酰胺", "Dimethylformamide (DMF)", "68-12-2", [("PC-TWA", 20, MG, None)],
                              [SKIN, "carcinogen G2A"], ""),
    "Nickel compounds": (1, 221, 21, "镍及其无机化合物（按Ni计）", "Nickel and inorganic compounds, as Ni", "7440-02-0",
                         [("PC-TWA", 1, MG, fr("nickel metal and insoluble compounds", "金属镍与难溶性镍化合物")),
                          ("PC-TWA", 0.5, MG, fr("soluble nickel compounds", "可溶性镍化合物"))],
                         ["carcinogen G1 (nickel compounds)", "carcinogen G2B (metal and alloys)", SENS], ""),
    "Pentachlorophenol": (1, 286, 26, "五氯酚及其钠盐", "Pentachlorophenol and sodium salts", "87-86-5", [("PC-TWA", 0.3, MG, None)],
                          [SKIN, "carcinogen G2B"], ""),
    "Styrene": (1, 17, 7, "苯乙烯", "Styrene", "100-42-5", [("PC-TWA", 50, MG, None), ("PC-STEL", 100, MG, None)],
                [SKIN, "carcinogen G2B"], ""),
    "Tetrachloroethylene": (1, 268, 25, "四氯乙烯", "Tetrachloroethylene", "127-18-4", [("PC-TWA", 200, MG, None)], ["carcinogen G2A"], ""),
    "Trichloroethylene": (1, 251, 24, "三氯乙烯", "Trichloroethylene", "79-01-6", [("PC-TWA", 30, MG, None)], ["carcinogen G1", SENS], ""),
    "Trivalent antimony": (1, 281, 26, "锑及其化合物（按Sb计）", "Antimony and compounds, as Sb", "7440-36-0", [("PC-TWA", 0.5, MG, None)],
                           [], "The row covers antimony and all its compounds."),
    "Vinyl chloride": (1, 207, 20, "氯乙烯", "Vinyl chloride", "75-01-4", [("PC-TWA", 10, MG, None)], ["carcinogen G1"], ""),
    "alpha-Chlorinated toluenes & benzoyl chloride": (
        1, 19, 8, "苄基氯", "Benzyl chloride", "100-44-7", [("MAC", 5, MG, fr("benzyl chloride only", "仅苄基氯"))], ["carcinogen G2A"],
        "Only benzyl chloride has a row; benzal chloride, benzotrichloride and benzoyl chloride have none."),
    "ortho-Toluidine": (1, 137, 15, "N-甲苯胺；O-甲苯胺", "N-Methyl aniline; o-Toluidine", "95-53-4", [("PC-TWA", 2, MG, None)],
                        [SKIN, "carcinogen G1 (o-toluidine)"], ""),
    "Arsenic & inorganic arsenic compounds": (1, 259, 24, "砷及其无机化合物（按As计）", "Arsenic and inorganic compounds, as As", "7440-38-2",
                                              [("PC-TWA", 0.01, MG, None), ("PC-STEL", 0.02, MG, None)], ["carcinogen G1"], ""),
    "Lead compounds, inorganic": (1, 224, 22, "铅及其无机化合物（按Pb计）", "Lead and inorganic compounds, as Pb", "7439-92-1",
                                  [("PC-TWA", 0.05, MG, fr("lead dust", "铅尘")), ("PC-TWA", 0.03, MG, fr("lead fume", "铅烟"))],
                                  ["carcinogen G2B (lead)", "carcinogen G2A (inorganic lead compounds)"], ""),
    "2,3,7,8-TCDD (dioxin)": (1, 66, 11, "二噁英类化合物", "Polychlorinated dibenzo-p-dioxins and polychlorinated dibenzofurans", "1746-01-6",
                              [("PC-TWA", 30, "pg TEQ/m3", None)], ["carcinogen G1"],
                              "The unit is picograms of toxic equivalents (TEQ) per cubic metre, for the whole dioxin group."),
    "Polychlorinated biphenyls": (1, 202, 19, "氯联苯（54%氯）", "Chlorodiphenyl (54% Cl)", "11097-69-1",
                                  [("PC-TWA", 0.5, MG, fr("PCB with 54% chlorine", "含氯 54% 的氯联苯"))], [SKIN, "carcinogen G2A"], ""),
    "Welding fumes": (2, 6, 32, "电焊烟尘", "Welding fume", None, [("PC-TWA", 4, MG, "total")], ["carcinogen G2B"], ""),
    "Wood dust": (2, 25, 33, "木粉尘（硬）", "Wood dust (hard)", None, [("PC-TWA", 3, MG, fr("total dust, hardwood", "总尘，硬木"))],
                  ["carcinogen G1", SENS], ""),
    "Asbestos (all forms)": (2, 34, 34, "石棉（石棉含量>10%）", "Asbestos (asbestos > 10%)", "1332-21-4",
                             [("PC-TWA", 0.8, "fibres/cm3", None),
                              ("PC-TWA", 0.8, MG, fr("total dust with more than 10% asbestos", "总尘，石棉含量超过 10%"))], ["carcinogen G1"],
                             "The fibre limit is printed as 0.8 f/mL, which is 0.8 fibres per cm3; the standard lists the dust limit "
                             "first. The copy supplied by the site owner (file of 29 Aug 2019) misprints the unit as f/m3; the copy "
                             "on the China CDC site (file of 6 Sep 2019) has f/mL."),
    "Silica dust, crystalline (quartz/cristobalite)": (
        2, 40, 34, "矽尘", "Silica dust", "14808-60-7",
        [("PC-TWA", 1, MG, fr("total dust, 10% to 50% free silica", "总尘，游离 SiO2 含量 10%～50%")),
         ("PC-TWA", 0.7, MG, fr("respirable dust, 10% to 50% free silica", "呼尘，游离 SiO2 含量 10%～50%")),
         ("PC-TWA", 0.7, MG, fr("total dust, over 50% and up to 80% free silica", "总尘，游离 SiO2 含量 50%～80%")),
         ("PC-TWA", 0.3, MG, fr("respirable dust, over 50% and up to 80% free silica", "呼尘，游离 SiO2 含量 50%～80%")),
         ("PC-TWA", 0.5, MG, fr("total dust, over 80% free silica", "总尘，游离 SiO2 含量超过 80%")),
         ("PC-TWA", 0.2, MG, fr("respirable dust, over 80% free silica", "呼尘，游离 SiO2 含量超过 80%"))],
        ["carcinogen G1 (crystalline)"], ""),
}

# Substances searched for in Tables 1 and 2 by CAS number and by both names: no row.
NO_ROW = {
    "2-Mercaptobenzothiazole": "", "2-Naphthylamine": "", "4-Aminobiphenyl": "", "4-Chloro-ortho-toluidine": "", "Benzidine": "",
    "Sulfur mustard": "", "Mineral oils, untreated/mildly treated": "", "Shale oils": "", "Creosotes": "", "Soot (chimney sweeps)": "",
    "Leather dust": "", "Engine exhaust, diesel": "",
    "Erionite": "Only a general row for zeolite dust exists (Table 2, no. 8).",
    "Silicon carbide, fibrous": "Only a row for silicon carbide dust exists (Table 2, no. 38), not for the fibres.",
    "Automotive gasoline": "Row no. 236 (solvent gasolines, PC-TWA 300 mg/m3) is for solvent grades, not motor fuel.",
    "Polychlorophenols & sodium salts (mixed)": "Only pentachlorophenol and its sodium salts have a row (Table 1, no. 286).",
}
# Jobs, industries and processes: the standard sets limits for substances, not for kinds of work.
WORK = ["Acheson process (occupational)", "Aluminium production", "Art glass / glass containers / pressed ware manufacture",
        "Auramine production", "Carbon electrode manufacture", "Carpentry and joinery", "Coal gasification", "Coal-tar distillation",
        "Dry cleaning", "Firefighter (occupational)", "Haematite mining (underground)", "Hairdresser or barber (occupational)",
        "Iron and steel founding", "Isopropyl alcohol manufacture (strong acids)", "Magenta production", "Night shift work",
        "Non-arsenical insecticides (application)", "Painter (maternal occupational)", "Painter (occupational)",
        "Petroleum refining (occupational)", "Printing processes", "Rubber manufacturing industry", "Textile manufacturing industry"]
UNTOUCHED = ["Benzene", "X- and gamma-radiation", "Radon-222 & decay products", "Solar radiation", "UV emissions from welding",
             "Uranium, mixture of isotopes", "Plutonium"]


def number(x):
    return ("%.10f" % x).rstrip("0").rstrip(".") if isinstance(x, float) else str(x)


def check(dump):
    """Each row against the text layer: number, CAS and values together on the page named."""
    pages = open(dump, encoding="utf-8").read().split("\f")
    bad = 0
    for agent, (table, nos, pgs, zh, en, cas, values, _n, _note) in ROWS.items():
        nos, pgs = (nos if isinstance(nos, tuple) else (nos,)), (pgs if isinstance(pgs, tuple) else (pgs,))
        for no, pg in zip(nos, pgs):
            lines = pages[pg - 1].split("\n")
            hits = [i for i, l in enumerate(lines) if re.match(r"\s*%d(\s+\S|\s*$)" % no, l)]     # a tall row has its number on a line of its own
            ok = False
            for i in hits:
                win = " ".join(lines[max(0, i - 6):i + 8])
                want = [number(v[1]) for v in values] + [c for c in (cas or "").split("; ") if c and len(nos) == 1]
                if len(nos) > 1:
                    want.append((cas or "").split("; ")[nos.index(no)])
                if all(re.search(r"(?<![\d.])%s(?![\d.])" % re.escape(w), win) for w in want):
                    ok = True
            if not ok:
                bad += 1
                print("NOT FOUND in the text: %s, Table %d no. %d, page %d" % (agent, table, no, pg))
    print("%d rows checked against the text, %d not found" % (sum(len(r[1]) if isinstance(r[1], tuple) else 1 for r in ROWS.values()), bad))
    return bad


def main():
    if len(sys.argv) > 1 and check(sys.argv[1]):
        sys.exit(1)
    d = json.load(open(PATH, encoding="utf-8"))
    seen = set()
    for it in d["items"]:
        a = it["agent"]
        seen.add(a)
        if a in UNTOUCHED:
            continue
        it["last_checked"] = CHECKED
        it["applies_from"] = "2020-04-01"
        it["transitional"] = None
        if a in ROWS:
            table, nos, _pg, zh, en, cas, values, notations, note = ROWS[a]
            row = " and ".join("no. %d" % n for n in (nos if isinstance(nos, tuple) else (nos,)))
            it.update({"substance_in_source": zh, "substance_en_source": en, "cas": cas, "verified": True, "notations": notations,
                       "values": [{"kind": k, "value": v, "unit": u, "fraction": f, "note": ""} for k, v, u, f in values],
                       "legal_source": {"title": TITLE % table, "row": "Table %d, %s" % (table, row), "url": URL},
                       "notes": ("Read from the text layer and, independently, from the rendered page; both readings agree. " + note).strip()})
        elif a in NO_ROW or a in WORK:
            why = ("Tables 1 and 2 searched by CAS number and by the Chinese and English names: no row. " + NO_ROW[a]).strip() if a in NO_ROW \
                else "A kind of work, not a substance: the standard sets no limit for it. The agents met in this work have their own rows."
            it.update({"values": [], "notations": [], "verified": True, "notes": why,
                       "legal_source": {"title": "GBZ 2.1-2019, Tables 1 and 2 (consolidated with Amendments 1 and 2 in force)",
                                        "row": None, "url": URL}})
        else:
            sys.exit("no decision for " + a)
    missing = (set(ROWS) | set(NO_ROW) | set(WORK) | set(UNTOUCHED)) - seen
    if missing:
        sys.exit("not in limits_cn.json: %s" % sorted(missing))
    d["_about"] = ("China: exposure limits from GBZ 2.1-2019 (chemical hazardous agents) with Amendments 1 (2022) and 2 (2024, in force "
                   "2025-05-01). Benzene was read from the official copy of Amendment 1. All other rows were read on %s from the 2019 "
                   "text, twice and independently, in two copies (one supplied by the site owner, one on the China CDC site; see "
                   "summary_cn.md), and are written by scripts/workplace/cn_limits.py. A verified row with no values means the standard has no row for the agent. The "
                   "radiation agents are not verified: their limits are in GB 18871-2002, which was not read." % CHECKED)
    json.dump(d, open(PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    n = sum(1 for it in d["items"] if it["verified"])
    print("limits_cn.json: %d of %d rows verified, %d with values" % (n, len(d["items"]), sum(1 for it in d["items"] if it["verified"] and it["values"])))


if __name__ == "__main__":
    main()
