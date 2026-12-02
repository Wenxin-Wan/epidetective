import json, os
OUT = '/home/user/epidetective/research/workplace/d4-controls/'
D3 = '/home/user/epidetective/research/workplace/d3-links/'
TODAY = '2026-12-02'

def S(c, u, loc, q=None, v=True):
    return {"citation": c, "url": u, "locator": loc, "quote": q, "verified": v}

def ecfr(sec, title, loc, q=None, v=True, part=None):
    return S(f"29 CFR {sec} {title} (eCFR, text as of December 2025, read 2 Dec 2026)",
             f"https://www.ecfr.gov/current/title-29/section-{sec}", loc, q, v)

CR = ecfr("1910.1026", "Chromium (VI), general industry", "(c) PEL 5 ug/m3; (d) exposure determination; (f) methods of compliance; (g)-(i)")
CR_SY = ecfr("1915.1026", "Chromium (VI), shipyards", "(a) Scope; same structure as 1910.1026")
PB = ecfr("1910.1025", "Lead, general industry", "(c) PEL 50 ug/m3; (e)(1); (j)(2) blood lead every 6 months")
CD = ecfr("1910.1027", "Cadmium", "(f)(1) compliance hierarchy, Table I SECALs; (l) medical surveillance")
COKE = ecfr("1910.1029", "Coke oven emissions", "(c) PEL 150 ug/m3; (e) monitoring; (f)(2)-(3) engineering and work-practice controls; (g)-(j)")
SIL = ecfr("1910.1053", "Respirable crystalline silica, general industry", "(c) PEL 50 ug/m3; (f)(1)-(3) methods of compliance; (h) housekeeping; (i) medical surveillance")
ASB_SY = ecfr("1915.1001", "Asbestos, shipyard employment", "(g)(1)-(2) control methods: wet methods, HEPA local exhaust, enclosure")
SY_VENT = ecfr("1915.51", "Ventilation and protection in welding, cutting and heating (shipyards)", "(b) mechanical ventilation; (c) confined spaces")
RESP = ecfr("1910.134", "Respiratory protection", "(a)(1) primary objective is to prevent contamination by engineering control; (f) fit testing")
HAZ = ecfr("1910.1200", "Hazard communication", "(g) safety data sheets; (h) information and training")
NIOSH_HOC = S("NIOSH, Hierarchy of Controls (CDC web page, read 2 Dec 2026)", "https://www.cdc.gov/niosh/hierarchy-of-controls/about/index.html", "Overview: five levels, elimination to PPE")
NIOSH_ECD = S("NIOSH Engineering Controls Database, Welding Operations: Local Exhaust Ventilation Systems (page last reviewed 16 Nov 2018)", "https://www.cdc.gov/niosh/engcontrols/ecd/detail44.html", "'How well does this control work?'", "Without LEV, total welding fume concentrations ranged from 2 to 60 mg/m3 of air. Ventilation cut the fumes to 3 to 13 mg/m3.")
NIOSH_WELD = S("NIOSH, Welding Fumes and Manganese (CDC web page, read 2 Dec 2026)", "https://www.cdc.gov/niosh/welding/about/index.html", "Risk of exposure: confined space welding can significantly increase exposure to manganese fumes")
NIOSH_LEAD = S("NIOSH, Preventing Work-related Lead Exposure (CDC web page, read 2 Dec 2026)", "https://www.cdc.gov/niosh/lead/prevention/index.html", "Workers and Employers boxes; take-home lead")
NIOSH_SIL = S("NIOSH, Silica and Worker Health (CDC web page, read 2 Dec 2026)", "https://www.cdc.gov/niosh/silica/about/index.html", "Other exposures: cristobalite occurs in foundries; Countertop work: substitution first")
NIOSH_MWF = S("NIOSH, Criteria for a Recommended Standard: Occupational Exposure to Metalworking Fluids, Publication 98-102 (publication page read; the PDF itself was not read)", "https://www.cdc.gov/niosh/publications/numbered/98-102.html", "Publication page (abstract only)", None, False)
EUDIR = S("Directive 2004/37/EC of the European Parliament and of the Council of 29 April 2004 (original OJ L 158 text, read via EU Publications Office; later amendments to limit values and Annex I not read)", "https://publications.europa.eu/resource/celex/32004L0037", "Art. 2 (definitions), Art. 4, Art. 5(1)-(5), Art. 11, Art. 14, Annex I", "reduce the use of a carcinogen or mutagen at the place of work, in particular by replacing it, in so far as is technically possible", True)
EUROC = S("EU-OSHA, Roadmap on Carcinogens (web page read 2 Dec 2026)", "https://osha.europa.eu/en/themes/dangerous-substances/roadmap-to-carcinogens", "Overview of the initiative", None, True)
CNREG = S("国家卫生健康委员会令第5号《工作场所职业卫生管理规定》(2020年12月31日公布，2021年2月1日施行；中国政府网公报页，已读)", "https://www.gov.cn/gongbao/content/2021/content_5595925.htm", "第十条、第十二条、第十六条、第十八条、第二十条、第二十二条、第二十七条、第三十条、第三十一条", None, True)
CNLAW = S("《中华人民共和国职业病防治法》(2018年修正)，本次未读到全文；仅作为上位法引用，不引用条号", "https://nirp.chinacdc.cn/fgbz/fl/202403/P020240306623674844122.pdf", "全文（未读）", None, False)
OSHACT = S("US Occupational Safety and Health Act of 1970, Section 5(a)(1) general duty clause (not read in this session)", "https://www.osha.gov/laws-regs/oshact/section5-duties", "Section 5(a)(1)", None, False)
OSHA_FS = S("OSHA fact sheet FS-3648, Controlling Hexavalent Chromium Exposures during Electroplating (found by search; host not reachable from this session, content not read)", "https://osha.gov/Publications/OSHA_FS-3648_Electroplating.pdf", "Control measures list: product substitution", None, False)
ECHA_CR = S("ECHA, workshop on implications of use of trivalent chromium in functional plating with decorative character (search result only, not read)", "https://echa.europa.eu/de/-/workshop-on-implications-of-use-of-trivalent-chromium-in-functional-plating-with-decorative-character", "Workshop page", None, False)
HSE_WL3 = S("HSE, WL3 guidance on welding fume extraction (search result only, host not reachable, not read)", "https://www.hse.gov.uk/PUBNS/guidance/wl3.pdf", "On-torch extraction", None, False)
D3SRC_DIOXIN = S("Levels of PCDD/Fs and PCBs in blood of informal e-waste recycling workers from Agbogbloshie, Ghana, and controls. Environ Int 2015 (abstract; from D3 file)", "https://pubmed.ncbi.nlm.nih.gov/25797584/", "Abstract", "indicating a combustion pattern", True)
D3SRC_PCB = S("Measurement of polychlorinated biphenyls with hand wipes and matched serum collected from Chinese E-waste dismantling workers. Sci Total Environ 2021 (abstract; from D3 file)", "https://pubmed.ncbi.nlm.nih.gov/34365263/", "Abstract", "dermal absorption of some low-chlorinated congeners was a non-negligible route", True)

RESP_NOTE = ("PPE is the last line, not the first. A respirator must be the right type for the hazard, fitted to your face and you must be trained in it; an ordinary dust mask does not stop vapours or fine fume.",
             "个人防护是最后一道防线，不能代替前面的措施。呼吸器必须选对类型、做过密合测试并经培训；普通防尘口罩挡不住蒸气和很细的烟尘。")
SDS = ("Ask for the safety data sheet (SDS, 安全技术说明书) of every product and of the metal or coating you work on. Your employer must have it at the workplace and train you on it.",
       "要求看到每种材料以及所加工金属、涂层的安全技术说明书（SDS）。用人单位应当把它放在工作场所，并对你进行培训。")
MON = ("Ask whether your exposure has been measured for your task and where the results are. Under Chinese rules the employer must test regularly and tell workers the results.",
       "问一问：你这个岗位的接触浓度测过没有，结果在哪里。按国内规定，用人单位须定期检测并向劳动者公布结果。")
HYG = ("Wash hands and face before eating, drinking or smoking; do not eat in work areas; change out of dirty work clothes before going home; do not blow dust off clothes with compressed air.",
       "吃饭、喝水、吸烟前先洗手洗脸；不在作业区吃东西；下班前换下脏工作服再回家；不要用压缩空气吹衣服上的粉尘。")

def pair(t): return {"en": t[0], "zh": t[1]}
def H(el=(), en=(), ad=(), pp=()):
    return {"eliminate_substitute": [pair(x) for x in el], "engineering": [pair(x) for x in en],
            "administrative": [pair(x) for x in ad], "ppe": [pair(x) for x in pp]}
def top(en, zh, level, src): return {"en": en, "zh": zh, "level": level, "source": src}

TASKS = {}
def item(agents, task, hier, srcs, basis=None, sub=None):
    names = TASKS.get(task, {})
    d = {"for": {"agent": None, "agents": agents, "task": task, "task_en": names.get("en"), "task_zh": names.get("zh")},
         "hierarchy": hier, "sources": srcs}
    weak = basis and any(k in basis for k in ["not read", "No ", "no source", "not documented", "not opened", "by analogy", "inference", "not checked"])
    d["verified"] = not weak
    if basis: d["basis"] = basis
    return d

def link(org, title, url, lang, jur, checked):
    return {"org": org, "title": title, "url": url, "lang": lang, "jurisdiction": jur, "url_checked": checked}

COMMON_LINKS = [
    link("EU-OSHA", "Roadmap on Carcinogens: understand the risks and take action", "https://osha.europa.eu/en/themes/dangerous-substances/roadmap-to-carcinogens", "en", "eu", True),
    link("EU-OSHA", "Directive 2004/37/EC on carcinogens, mutagens and reprotoxic substances at work (summary)", "https://osha.europa.eu/en/legislation/directive/directive-200437ec-carcinogens-or-mutagens-work", "en", "eu", True),
    link("HSE (UK, good practice)", "COSHH essentials: control guidance sheets by task", "https://www.hse.gov.uk/coshh/essentials/", "en", "intl", False),
    link("NIOSH", "Hierarchy of Controls", "https://www.cdc.gov/niosh/hierarchy-of-controls/about/index.html", "en", "us", True),
    link("INRS (France, link only)", "Institut national de recherche et de sécurité", "https://www.inrs.fr/", "fr", "eu", False),
    link("国家卫生健康委员会", "《工作场所职业卫生管理规定》(国家卫生健康委令第5号)", "https://www.gov.cn/gongbao/content/2021/content_5595925.htm", "zh", "cn", True),
]

def rights(us_text, us_srcs, extra_cn=None):
    cn = ("Under China's Provisions on Occupational Health Management in Workplaces (NHC Order No. 5, in force 1 Feb 2021), the employer must give pre-job and regular occupational-health training (Art. 10), provide protective equipment that meets national standards and not pay cash instead (Art. 16), test hazard factors at set intervals and show workers the results (Art. 20), give job-start, in-service and leaving health checks at its own cost (Art. 30), and give you a copy of your health-monitoring file when you leave (Art. 31); it should also give priority to technology and materials that replace hazardous ones (Art. 27).",
          "按《工作场所职业卫生管理规定》（国家卫生健康委令第5号，2021年2月1日施行），用人单位应当组织上岗前和在岗期间的职业卫生培训（第十条）；提供符合国家标准的职业病防护用品，不得发钱代替（第十六条）；按规定周期检测职业病危害因素并向劳动者公布结果（第二十条）；组织上岗前、在岗期间、离岗时的职业健康检查，费用由用人单位承担（第三十条）；劳动者离开时可免费索取职业健康监护档案复印件（第三十一条）；并应优先采用能替代有害技术、材料的新技术、新材料（第二十七条）。上位法为《职业病防治法》（本次未读全文，不引条号）。")
    return {
        "eu": {"en": "Directive 2004/37/EC applies to the carcinogens and processes it covers (classified carcinogens and the processes in its Annex I), not to every IARC agent; for those, the employer must replace the carcinogen where technically possible (Art. 4), otherwise use a closed system where possible or reduce exposure as low as technically possible (Art. 5), train workers (Art. 11) and provide health surveillance (Art. 14).",
               "zh": "欧盟第2004/37/EC号指令适用于它所涵盖的致癌物和工艺（已分类的致癌物及附件一所列工艺），并非所有IARC致癌物；对这些物质，雇主在技术上可行时必须替代（第4条），否则尽可能封闭使用，或把接触降到技术上可行的最低水平（第5条），并培训工人（第11条）、提供健康监护（第14条）。",
               "sources": [EUDIR]},
        "us": {"en": us_text[0], "zh": us_text[1], "sources": us_srcs + [OSHACT]},
        "cn": {"en": cn[0], "zh": cn[1], "sources": [CNREG, CNLAW]},
    }

def load_tasks(job):
    d3 = json.load(open(D3 + job + '.json'))
    TASKS.clear()
    for t in d3['tasks']: TASKS[t['id']] = t

def write(job, doc):
    doc["_about"] = f"D4 controls for job '{job}', batch metal. Written by agent D4-metal on {TODAY} from the D3 file d3-links/{job}.json and the sources listed. Summaries in own words. url_checked=false link-outs were not reachable or not opened in this session. Not committed."
    doc["job"] = job
    doc["last_checked"] = TODAY
    json.dump(doc, open(OUT + job + '.json', 'w'), ensure_ascii=False, indent=1)

def check(job, doc):
    d3 = json.load(open(D3 + job + '.json'))
    ids = {t['id'] for t in d3['tasks']}
    covered = {i['for']['task'] for i in doc['items'] if i['for']['task']}
    missing = ids - covered
    extra = covered - ids
    agents = {it['agent'] for it in d3['items']}
    cov_ag = set()
    for i in doc['items']:
        cov_ag |= set(i['for']['agents'])
    print(job, 'tasks missing:', missing, 'unknown:', extra, '| agents not mentioned:', agents - cov_ag)
