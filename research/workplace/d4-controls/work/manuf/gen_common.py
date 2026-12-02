import json
OUT='/home/user/epidetive'
OUT='/home/user/epidetective/research/workplace/d4-controls/'
def S(cit,url,loc,verified,quote=None):
    return {"citation":cit,"url":url,"locator":loc,"quote":quote,"verified":verified}
HOC=S("NIOSH, Hierarchy of Controls (page updated 28 Oct 2026)","https://www.cdc.gov/niosh/hierarchy-of-controls/about/","Overview: five levels, elimination to PPE; PPE not to be relied on alone",True)
EUDIR=S("EU-OSHA, Directive 2004/37/EC - carcinogens, mutagens or reprotoxic substances at work (summary page, latest update 27/05/2025)","https://osha.europa.eu/en/legislation/directive/directive-200437ec-carcinogens-or-mutagens-work","Contents: Prevention measures; Training and information; Health surveillance.",True,"If replacement is not possible, the employer shall use a closed technological system.")
CNLAW=S("中华人民共和国职业病防治法 (2018年12月29日第四次修正), text copy hosted by 中国疾控中心 nirp.chinacdc.cn","https://nirp.chinacdc.cn/fgbz/fl/202403/P020240306623674844122.pdf","第二十条、第二十二条、第二十三条、第二十六条、第三十三至三十六条、第三十九条",True,"用人单位必须采用有效的职业病防护设施，并为劳动者提供个人使用的职业病防护用品。")
CNRULE=S("工作场所职业卫生管理规定 (国家卫生健康委员会令第5号, 2020-12-31公布, 2021-02-01施行), 中国政府网","https://www.gov.cn/gongbao/content/2021/content_5595925.htm","第二十条 (检测频次)、第二十七条 (优先采用新技术、新材料，逐步替代)、第二十八条 (知悉危害并采取防护)",True,"用人单位应当优先采用有利于防治职业病危害和保护劳动者健康的新技术、新工艺、新材料、新设备")
EULAW=S("Directive 2004/37/EC (original 2004 text via EU Publications Office, Cellar); later amendments (2017-2024) not re-read","https://publications.europa.eu/resource/celex/32004L0037","Art. 4 (reduction and replacement), Art. 5(1)-(5) (prevention; closed system; exposure as low as technically possible; evacuation at source), Art. 11 (information and training), Art. 14 (health surveillance), Annex I (hardwood dusts; PAH in coal soot, tar, pitch)",True,"workers' exposure must be prevented")
def CFR(sec,title,loc,quote=None):
    return S(f"US eCFR, 29 CFR {sec} {title}",f"https://www.ecfr.gov/current/title-29/section-{sec}",loc,True,quote)
C1048=CFR("1910.1048","Formaldehyde","(f)(1) engineering controls; (d) exposure monitoring; (l) medical surveillance; (n) training")
C1028=CFR("1910.1028","Benzene","(f)(1) engineering controls and work practices; (g) respiratory protection; (i) medical surveillance")
C1052=CFR("1910.1052","Methylene chloride","(f)(1) engineering and work-practice controls; (j) medical surveillance; (l) information and training")
C1018=CFR("1910.1018","Inorganic arsenic","(g)(1) controls; (k) housekeeping; (m) hygiene; (n) medical surveillance")
C1025=CFR("1910.1025","Lead","(e)(1) controls; (h) housekeeping; (i) hygiene facilities; (j) medical surveillance")
C1027=CFR("1910.1027","Cadmium","(f)(1) compliance hierarchy; (f)(1)(v) no rotation as a method of compliance; (j) hygiene; (l) medical surveillance")
C1001=CFR("1910.1001","Asbestos","(f)(1) engineering controls; (k) housekeeping; (l) medical surveillance")
C1053=CFR("1910.1053","Respirable crystalline silica","(f)(1) engineering and work-practice controls; (h) housekeeping; (i) medical surveillance")
C1003=CFR("1910.1003","13 carcinogens (4-nitrobiphenyl etc., including benzidine)","(c)(3) open-vessel operations prohibited; hygiene and housekeeping provisions")
C134=CFR("1910.134","Respiratory protection","(b) definition of fit test; program requirements")
C1200=CFR("1910.1200","Hazard communication","(b)(1) labels, safety data sheets, training")
C1000=CFR("1910.1000","Air contaminants (Tables Z-1 to Z-3)","searched full text: no entry for wood dust; entries for oil mist (mineral), propylene dichloride, antimony, trichloroethylene")
MASK_EN="An ordinary dust mask does not stop vapours or fine dust. A respirator must be the right type for the hazard, fitted to your face and used with training. It comes last, after the measures above."
MASK_ZH="普通口罩挡不住有机蒸气和细微粉尘。呼吸防护器要选对类型、做适合性检验（密合测试）并经过培训，而且排在前面各项措施之后，不能代替它们。"
def LO(org,title,url,lang,j,chk): return {"org":org,"title":title,"url":url,"lang":lang,"jurisdiction":j,"url_checked":chk}
LINKS_COMMON=[
 LO("EU-OSHA","Stop carcinogens at work (Roadmap on Carcinogens)","https://osha.europa.eu/en/themes/cancer-and-work/stop-carcinogens-work","en","eu",True),
 LO("EU-OSHA","Directive 2004/37/EC - carcinogens, mutagens or reprotoxic substances at work","https://osha.europa.eu/en/legislation/directive/directive-200437ec-carcinogens-or-mutagens-work","en","eu",True),
 LO("NIOSH","Hierarchy of Controls","https://www.cdc.gov/niosh/hierarchy-of-controls/about/","en","us",True),
 LO("国家卫生健康委员会 (via 中国政府网)","工作场所职业卫生管理规定 (令第5号)","https://www.gov.cn/gongbao/content/2021/content_5595925.htm","zh","cn",True),
 LO("INRS","Institut national de recherche et de sécurité (link only; French)","https://www.inrs.fr/","fr","eu",False),
 LO("HSE (UK, as good practice)","COSHH essentials","https://www.hse.gov.uk/coshh/essentials/","en","intl",False),
]
RIGHTS_EU={"en":"For the carcinogens and processes the Directive covers (Annex I, e.g. hardwood dust and work with coal soot, and substances classified as carcinogens), the employer must prevent exposure, replace them with a less dangerous option where technically possible, use a closed system where possible, otherwise keep exposure as low as technically possible, and give information, training and health surveillance (Directive 2004/37/EC, Arts 4, 5, 11, 14).",
 "zh":"对指令所涵盖的致癌物和工艺（附件I，如硬木粉尘、煤烟灰作业，以及被归类为致癌物的物质），用人单位须防止劳动者接触：技术上可行时用危害较小的物质替代，尽可能采用密闭系统，否则把接触降到技术上可达到的最低水平，并提供信息、培训和健康监护（指令 2004/37/EC 第4、5、11、14条）。"}
RIGHTS_CN={"en":"The employer must use effective protective facilities and supply suitable personal protective equipment (Occupational Diseases Law, Art. 22), prefer and gradually switch to less harmful technology and materials (Art. 23), monitor workplace hazards (Art. 26), tell workers the hazards and protections in the labour contract (Art. 33), train workers (Art. 34) and pay for health examinations before, during and on leaving the job (Art. 35); workers may demand protective facilities and refuse work without protection (Art. 39).",
 "zh":"用人单位必须采用有效的职业病防护设施并提供合格的个人防护用品（《职业病防治法》第二十二条）；优先采用有利于保护健康的新技术、新材料并逐步替代危害严重的（第二十三条）；监测工作场所职业病危害因素（第二十六条）；在劳动合同中如实告知危害和防护措施（第三十三条）；上岗前和在岗期间培训（第三十四条）；组织上岗前、在岗期间和离岗时的职业健康检查，费用由用人单位承担（第三十五条）。劳动者有权要求提供防护设施和用品，并拒绝没有职业病防护措施的作业（第三十九条）。"}
def H(el=(),en=(),ad=(),pp=()):
    f=lambda L:[{"en":a,"zh":b} for a,b in L]
    return {"eliminate_substitute":f(el),"engineering":f(en),"administrative":f(ad),"ppe":f(pp)}
GEN={HOC["url"],EUDIR["url"],CNLAW["url"],CNRULE["url"],EULAW["url"]}
def item(task,agents,hier,sources,note=None):
    sp=any(s["url"] not in GEN and s["verified"] for s in sources)
    d={"for":{"agent":None,"agents":agents,"task":task},"hierarchy":hier,"sources":sources,"verified":sp}
    if not sp: note=(note+" " if note else "")+"Task-level wording is a plain-language application of general hierarchy-of-controls and legal duties; no task-specific source was read (verified false)."
    if note: d["notes"]=note
    return d
def T3(L): return [{"en":a,"zh":b,"level":lv,"source":s} for a,b,lv,s in L]
def write(job,name_en,name_zh,about,top3,items,subs,links,us_rights,notes,sources,extra=None):
    d={"_about":about,"job":job,"job_name":{"en":name_en,"zh":name_zh},"top3":T3(top3),"masks_note":{"en":MASK_EN,"zh":MASK_ZH},
       "items":items,"substitution_examples":subs,"link_outs":links,
       "rights":{"eu":RIGHTS_EU,"us":us_rights,"cn":RIGHTS_CN},"sources":sources,"notes":notes}
    if extra: d.update(extra)
    json.dump(d,open(OUT+job+'.json','w'),ensure_ascii=False,indent=1)
    print(job,len(items),'items')
ABOUT_PRE="D4 controls for this job. Research agent D4-manufacturing, 2 December 2026. Tasks and agents follow research/workplace/d3-links/%s.json. Built from sources read in this session: NIOSH Hierarchy of Controls and engineering-control pages, EU-OSHA Directive 2004/37/EC summary, US eCFR 29 CFR 1910 standards, the PRC Occupational Diseases Law (2018 text) and the NHC Workplace Occupational Health Management Provisions. HSE (UK), stopcarcinogensatwork.eu, NEPSI, EUR-Lex, osha.gov and cecc.gov were not reachable from this session, so anything resting only on them is marked verified false. Task-level measures are the writer's plain-language synthesis of the cited general guidance, not copied text."
