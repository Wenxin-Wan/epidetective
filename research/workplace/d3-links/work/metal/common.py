import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qv import check

OUT = "/home/user/epidetective/research/workplace/d3-links"
IARC = "https://publications.iarc.who.int/download/"

SRC = {
 "v118": ("IARC Monographs Vol. 118 (2017), Welding, Molybdenum Trioxide, and Indium Tin Oxide, Section 1 Exposure Data", IARC+"mono118-C01.pdf", "raw/mono118-C01.txt"),
 "v118eval": ("IARC Monographs Vol. 118 (2017), Welding, Molybdenum Trioxide, and Indium Tin Oxide, Section 6 Evaluation", IARC+"mono118-C06.pdf", "raw/mono118-C06.txt"),
 "f34": ("IARC Monographs Vol. 100F (2012), Occupational exposures during iron and steel founding", IARC+"mono100F-34_new.pdf", "raw/mono100F-34_new.txt"),
 "f22": ("IARC Monographs Vol. 100F (2012), Occupational exposures during aluminium production", IARC+"mono100F-22_new.pdf", "raw/mono100F-22_new.txt"),
 "f18": ("IARC Monographs Vol. 100F (2012), Coke production", IARC+"mono100F-18_new.pdf", "raw/mono100F-18_new.txt"),
 "f16": ("IARC Monographs Vol. 100F (2012), Occupational exposures during coal-tar distillation", IARC+"mono100F-16_new.pdf", "raw/mono100F-16_new.txt"),
 "f17": ("IARC Monographs Vol. 100F (2012), Coal-tar pitch", IARC+"mono100F-17_new.pdf", "raw/mono100F-17_new.txt"),
 "f19": ("IARC Monographs Vol. 100F (2012), Mineral oils, untreated or mildly treated", IARC+"mono100F-19_new.pdf", "raw/mono100F-19_new.txt"),
 "f33": ("IARC Monographs Vol. 100F (2012), Mists from strong inorganic acids", IARC+"mono100F-33_new.pdf", "raw/mono100F-33_new.txt"),
 "f35": ("IARC Monographs Vol. 100F (2012), Occupational exposure as a painter", IARC+"mono100F-35_new.pdf", "raw/mono100F-35_new.txt"),
 "c9": ("IARC Monographs Vol. 100C (2012), Chromium (VI) compounds", IARC+"mono100C-9-new.pdf", "raw/mono100C-9-new.txt"),
 "c10": ("IARC Monographs Vol. 100C (2012), Nickel and nickel compounds", IARC+"mono100C-10-new.pdf", "raw/mono100C-10-new.txt"),
 "c8": ("IARC Monographs Vol. 100C (2012), Cadmium and cadmium compounds", IARC+"mono100C-8-new.pdf", "raw/mono100C-8-new.txt"),
 "c14": ("IARC Monographs Vol. 100C (2012), Silica dust, crystalline, in the form of quartz or cristobalite", IARC+"mono100C-14-new.pdf", "raw/mono100C-14-new.txt"),
 "c6": ("IARC Monographs Vol. 100C (2012), Arsenic and arsenic compounds", IARC+"mono100C-6_new.pdf", "raw/mono100C-6_new.txt"),
 "asb": ("IARC Monographs Vol. 100C (2012), Asbestos", IARC+"013-asbestos-100C.pdf", "raw/013-asbestos-100C.txt"),
 "v87": ("IARC Monographs Vol. 87 (2006), Inorganic and organic lead compounds", IARC+"mono87-14.pdf", "raw/mono87-14.txt"),
 "v86": ("IARC Monographs Vol. 86 (2006), Cobalt in hard metals and cobalt sulfate, gallium arsenide, indium phosphide and vanadium pentoxide, Section 5", IARC+"mono86-6E.pdf", "raw/mono86-6E.txt"),
 "v92": ("IARC Monographs Vol. 92 (2010), Some non-heterocyclic polycyclic aromatic hydrocarbons and some related exposures, Section 5", IARC+"mono92-10.pdf", "raw/mono92-10.txt"),
 "v107": ("IARC Monographs Vol. 107 (2016), Polychlorinated biphenyls and polybrominated biphenyls, Sections 5-6", IARC+"mono107-006-PCBs-S5-S6.pdf", "raw/mono107-006-PCBs-S5-S6.txt"),
 "v106tce": ("IARC Monographs Vol. 106 (2014), Trichloroethylene", IARC+"mono106-001_new.pdf", "raw/mono106-001_new.txt"),
 "v130": ("IARC Monographs Vol. 130 (2021), 1,1,1-Trichloroethane", IARC+"C01-Mono01-130.pdf", "raw/C01-Mono01-130.txt"),
 "v131": ("IARC Monographs Vol. 131 (2022), Cobalt, antimony compounds, and weapons-grade tungsten alloy: trivalent and pentavalent antimony", IARC+"C02-Mono02-131.pdf", "raw/C02-Mono02-131.txt"),
 "wes": ("Cavet M, Matsushima A, Sanchez A. Occupational cancer risk factors in Europe: overview of the findings of the Workers' Exposure Survey. EU-OSHA, 2025", "https://osha.europa.eu/sites/default/files/documents/occupational-cancer-risk-factors-europe-overview-findings-WES_771_EN.pdf", "raw/wes.txt"),
 "x_weld": ("CAREX Canada, Welding fumes profile", "https://www.carexcanada.ca/profile/welding-fumes/", "carex/welding-fumes.txt"),
 "x_cr": ("CAREX Canada, Chromium (hexavalent) profile", "https://www.carexcanada.ca/profile/chromium_hexavalent/", "carex/chromium_hexavalent.txt"),
 "x_ni": ("CAREX Canada, Nickel profile", "https://www.carexcanada.ca/profile/nickel/", "carex/nickel.txt"),
 "x_cd": ("CAREX Canada, Cadmium profile", "https://www.carexcanada.ca/profile/cadmium/", "carex/cadmium.txt"),
 "x_pb": ("CAREX Canada, Lead profile", "https://www.carexcanada.ca/profile/lead/", "carex/lead.txt"),
 "x_co": ("CAREX Canada, Cobalt profile", "https://www.carexcanada.ca/profile/cobalt/", "carex/cobalt.txt"),
 "x_uv": ("CAREX Canada, Artificial UV radiation profile", "https://www.carexcanada.ca/profile/artificial_uv_radiation/", "carex/artificial_uv_radiation.txt"),
 "x_si": ("CAREX Canada, Silica (crystalline) profile", "https://www.carexcanada.ca/profile/silica_crystalline/", "carex/silica_crystalline.txt"),
 "x_acid": ("CAREX Canada, Mists from strong inorganic acids profile", "https://www.carexcanada.ca/profile/mists_from_strong_inorganic_acids/", "carex/mists_from_strong_inorganic_acids.txt"),
 "p26757157": ("Zheng X et al.? see title: Polychlorinated Biphenyls (PCBs) in Human Hair and Serum from E-Waste Recycling Workers in Southern China. Environ Sci Technol 2016", "https://pubmed.ncbi.nlm.nih.gov/26757157/", "epmc/abs_26757157.txt"),
 "p34365263": ("Measurement of polychlorinated biphenyls with hand wipes and matched serum collected from Chinese E-waste dismantling workers. Sci Total Environ 2021", "https://pubmed.ncbi.nlm.nih.gov/34365263/", "epmc/abs_34365263.txt"),
 "p22539657": ("High lead exposure is associated with telomere length shortening in Chinese battery manufacturing plant workers. Occup Environ Med 2012", "https://pubmed.ncbi.nlm.nih.gov/22539657/", "epmc/abs_22539657.txt"),
 "p25797584": ("Levels of PCDD/Fs and PCBs in blood of informal e-waste recycling workers from Agbogbloshie, Ghana, and controls. Environ Int 2015", "https://pubmed.ncbi.nlm.nih.gov/25797584/", "epmc/abs_25797584.txt"),
 "p16675419": ("Liu AL et al. Elevated levels of urinary 8-OHdG, lymphocytic micronuclei and serum GST in workers exposed to coke oven emissions (northern China). Environ Health Perspect 2006", "https://pmc.ncbi.nlm.nih.gov/articles/PMC1459918/", "epmc/abs_16675419.txt"),
 "p26656300": ("Mitochondrial DNA hypomethylation in chrome plating workers. Toxicol Lett 2016", "https://pubmed.ncbi.nlm.nih.gov/26656300/", "epmc/abs_26656300.txt"),
 "p9580401": ("Blood lead level among battery factory workers in low and middle-income countries: systematic review and meta-analysis. Front Public Health 2022", "https://pmc.ncbi.nlm.nih.gov/articles/PMC9580401/", "epmc/PMC9580401.txt"),
}
# fix a citation that I could not fully verify (author list)
SRC["p26757157"] = ("Polychlorinated Biphenyls (PCBs) in Human Hair and Serum from E-Waste Recycling Workers in Southern China: Concentrations, Chiral Signatures, Correlations, and Source Identification. Environ Sci Technol 2016", "https://pubmed.ncbi.nlm.nih.gov/26757157/", "epmc/abs_26757157.txt")

def S(key, locator, quote=None, verified=True):
    cit, url, path = SRC[key]
    if quote is not None and not check(path, quote):
        raise SystemExit("QUOTE NOT FOUND in %s: %s" % (key, quote))
    return {"citation": cit, "url": url, "locator": locator, "quote": quote, "verified": verified}

def WESIDX(prefix_locator):
    return None

def mk_tasks(task_defs, ids):
    out = []
    for i in ids:
        t = task_defs[i]
        out.append({"id": i, "en": t[0], "zh": t[1]})
    return out

def link(job, task_defs, agent, type_, tier, band, basis, bsrc, period, task_ids, products, how_en, how_zh, conf, sources, notes="", level="job", concerns=None):
    assert type_ in ("iarc_occupation", "exposure_sources", "task_specific")
    assert tier in ("T1", "T2", "T3")
    assert band in ("most", "some", "few", "not_quantified")
    assert period in ("current", "mainly_past", "past_and_current")
    assert conf in ("high", "medium", "low")
    if type_ == "task_specific":
        assert task_ids, agent
    return {
        "job": job, "agent": agent, "type": type_, "tier": tier,
        "prevalence": (band if isinstance(band, list) else {"band": band, "level": level, "basis": basis, "source": bsrc}),
        "period": period,
        "tasks": mk_tasks(task_defs, task_ids),
        "products": [{"en": p[0], "zh": p[1]} for p in products],
        "how": {"en": how_en, "zh": how_zh},
        "confidence": conf,
        "sources": sources, "notes": notes, **({"concerns": concerns} if concerns else {})}

def write_job(job_id, about, job_name, task_defs, items, considered, iarc_notes=None):
    agents_ok = {a["id"] for a in json.load(open("/home/user/epidetective/data/workplace/explorer_agents.json"))["agents"]}
    for it in items:
        assert it["agent"] in agents_ok, it["agent"]
    for c in considered:
        pass
    d = {"_about": about, "job": job_id, "job_name": job_name,
         "tasks": [{"id": k, "en": v[0], "zh": v[1]} for k, v in task_defs.items()],
         "iarc_notes": iarc_notes or [], "items": items, "considered_not_included": considered}
    with open(os.path.join(OUT, job_id + ".json"), "w", encoding="utf8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
    print(job_id, len(items), "links;", len(considered), "considered")

ABOUT = ("D3 job x agent links for '%s'. Made 2026-12-02 by research agent D3-metal (batch 'metal') from IARC Monograph texts "
         "(Vols 86, 87, 92, 100C, 100F, 106, 107, 118, 130, 131), CAREX Canada profiles, the EU-OSHA Workers' Exposure Survey report and "
         "peer-reviewed measurement studies read via Europe PMC. Format D3 of research/workplace/schemas.md. "
         "Prevalence bands only where a source gives a figure for the job or its sector; otherwise not_quantified. "
         "Sector-level figures come from exposure-atlas/data/sectors.json and were checked against the EU-OSHA report text.")
