import json,re,sys
sys.path.insert(0,'.')
from jobs_src import J
picked=json.load(open('esco_picked.json'))
# map label->entry across all
bylabel={}
for k,l in picked.items():
    for e in l: bylabel[e['label']]=e
ISCO={}
for l in picked.values():
    for e in l:
        for g in (e.get('isco') or []): ISCO[g['code']]=g['title']
ISCO.update({
"7111":"House builders","7119":"Building frame and related trades workers not elsewhere classified","7132":"Spray painters and varnishers",
"7133":"Building structure cleaners","7411":"Building and related electricians","7412":"Electrical mechanics and fitters","7233":"Agricultural and industrial machinery mechanics and repairers",
"8121":"Metal processing plant operators","3135":"Metal production process controllers","8131":"Chemical products plant and machine operators","7231":"Motor vehicle mechanics and repairers",
"8143":"Paper products machine operators","8155":"Fur and leather preparing machine operators","8156":"Shoemaking and related machine operators","3111":"Chemical and physical science technicians",
"3141":"Life science technicians (excluding medical)","2113":"Chemists","7542":"Shotfirers and blasters","3134":"Petroleum and natural gas refining plant operators","5245":"Service station attendants",
"8332":"Heavy truck and lorry drivers","3131":"Power production plant operators","7543":"Product graders and testers (excluding foods and beverages)","8331":"Bus and tram drivers","8322":"Car, taxi and van drivers",
"5141":"Hairdressers","5142":"Beauticians and related workers","8157":"Laundry machine operators","9121":"Hand launderers and pressers","5120":"Cooks","3434":"Chefs","5411":"Firefighters",
"2221":"Nursing professionals","3221":"Nursing associate professionals","5321":"Health care assistants","2269":"Health professionals not elsewhere classified","3211":"Medical imaging and therapeutic equipment technicians",
"2212":"Specialist medical practitioners","2262":"Pharmacists","3213":"Pharmaceutical technicians and assistants","5329":"Health care assistants not elsewhere classified","3251":"Dental assistants and therapists","3212":"Medical and pathology laboratory technicians",
"6130":"Mixed crop and animal producers","6111":"Field crop and vegetable growers","6112":"Tree and shrub crop growers","7544":"Pest and weed controllers","6113":"Gardeners; horticultural and nursery growers","9214":"Garden and horticultural labourers","9611":"Garbage and recycling collectors","4412":"Mail carriers and sorting clerks","5419":"Protective services workers not elsewhere classified",
"6210":"Forestry and related workers","9215":"Forestry labourers","8172":"Wood processing plant operators","7522":"Cabinet-makers and related workers","7523":"Woodworking-machine tool setters and operators","7536":"Shoemakers and related workers","7535":"Tanners, fellmongers and pelt dressers",
"8153":"Sewing machine operators","8151":"Fibre preparing, spinning and winding machine operators","8152":"Weaving and knitting machine operators","7421":"Electronics mechanics and servicers","8219":"Assemblers not elsewhere classified","7321":"Pre-press technicians","7323":"Print finishing and binding workers","9111":"Domestic cleaners and helpers","9112":"Cleaners and helpers in offices, hotels and other establishments","9122":"Vehicle cleaners","7315":"Glass makers, cutters, grinders and finishers","8181":"Glass and ceramics plant operators","7314":"Potters and related workers","9312":"Civil engineering labourers","9612":"Refuse sorters","7126":"Plumbers and pipe fitters","7212":"Welders and flamecutters","7223":"Metal working machine tool setters and operators","7222":"Toolmakers and related workers","8142":"Plastic products machine operators","8141":"Rubber products machine operators","8154":"Bleaching, dyeing and fabric cleaning machine operators","8122":"Metal finishing, plating and coating machine operators","8212":"Electrical and electronic equipment assemblers","7214":"Structural-metal preparers and erectors","3133":"Chemical processing plant controllers","8111":"Miners and quarriers","8112":"Mineral and stone processing plant operators","8114":"Cement, stone and other mineral products machine operators","7113":"Stonemasons, stone cutters, splitters and carvers","9313":"Building construction labourers","7121":"Roofers","7124":"Insulation workers","7131":"Painters and related workers","7211":"Metal moulders and coremakers","7115":"Carpenters and joiners","8342":"Earthmoving and related plant operators","7322":"Printers"})
explorer={a['id']:a for a in json.load(open('/home/user/epidetective/data/workplace/explorer_agents.json'))['agents']}
sect=json.load(open('/home/user/epidetective/exposure-atlas/data/sectors.json'))
def sector_hint(isic):
    if not isic: return None
    out={"isic":isic,"isic_title":sect['isic'].get(isic),"source_file":"exposure-atlas/data/sectors.json","survey_values_are_sector_level_not_job_level":True}
    for s in sect['surveys']:
        rows=[(r['factor'] if 'factor' in r else r['agent'],r['value']) for r in s['sector_agent'] if r['isic']==isic and r['agent'] and r['value']>=10]
        rows.sort(key=lambda x:-x[1])
        if rows: out[s['id']]=[{"agent":a,"value":v} for a,v in rows[:6]]
    return out
bad=re.compile(r'manager|supervisor|assessor|plant manager|topman|topwoman|mattock|repair and maintenance|operations manager|rad |rod |costruction|rebar|practitioner',re.I)
CNO={
"hairdresser":[{"code":"4-10-03-02","title":"美发师","source":"中国就业网 职业画像 (official), page dated 2022-04-15; code read on the page","url":"https://chinajob.mohrss.gov.cn/c/2022-04-15/347806.shtml","edition_note":"Page predates publication of the 2022 edition; code is the same in the 2022 edition per the national occupational standard (not read).","verified":True}],
"cook-chef":[{"code":"4-03-02-01","title":"中式烹调师","source":"中国就业网 职业画像 (official), page dated 2022-06-08; code read on the page","url":"https://chinajob.mohrss.gov.cn/c/2022-06-08/352032.shtml","edition_note":"Official profile page; edition not stated on page; check against 2022 edition full text.","verified":True}],
"textile-worker":[{"code":"6-05-01-03","title":"缝纫工","source":"中国就业网 职业画像 (official), page dated 2022-06-08; code read on the page","url":"https://chinajob.mohrss.gov.cn/c/2022-06-08/352031.shtml","edition_note":"Official profile page; edition not stated on page; check against 2022 edition full text.","verified":True}],
"welder":[{"code":"6-18-02-04","title":"焊工","source":"national occupational standard 焊工 (2018 edition) as quoted by secondary websites; official page not read","url":None,"edition_note":"Code reported as the same in the 2022 edition by a secondary listing; unconfirmed.","verified":False}],
"painter":[{"code":"6-18-03-03","title":"涂装工","source":"secondary web summary of the 2022 edition; official page not read","url":None,"edition_note":"unconfirmed","verified":False}],
"beautician":[{"code":"4-10-03-01","title":"美容师","source":"national occupational standard 美容师 (报批稿) found by web search; not read","url":None,"edition_note":"unconfirmed","verified":False}],
}
items=[];problems=[]
ESCO_SRC=lambda: {"citation":"ESCO v1 classification, European Commission (occupation pillar), REST API","url":"https://ec.europa.eu/esco/api/resource/occupation","locator":"preferredLabel, alternativeLabel, broaderIscoGroup of each listed uri","quote":None,"verified":True}
for d in J:
    esco=[];alts=[]
    for lab in d['esco']:
        e=bylabel.get(lab)
        if not e: problems.append((d['id'],'esco missing',lab));continue
        esco.append({"uri":e['uri'],"code":e['code'],"label":e['label']})
        alts+= [a for a in e['alts'] if not bad.search(a)]
    en=[]
    for s in d['syn_en']+alts:
        if s.lower() not in [x.lower() for x in en] and s.lower()!=d['en'].lower(): en.append(s)
    en=d['syn_en']+[a for a in alts if a.lower() not in [x.lower() for x in d['syn_en']]][:6]
    isco=[]
    for c in d['isco']:
        if c not in ISCO: problems.append((d['id'],'isco title missing',c))
        isco.append({"code":c,"title":ISCO.get(c,"")})
    cn=[]
    for code,title in ([] if d['id'] in CNO else d['cn']):
        cn.append({"code":code or None,"title":title.split(' (')[0],"source":"职业分类大典 2022 (code from secondary web sources, not read)" if code else "title only; code not found","verified":False})
    cn=CNO.get(d['id'],cn)
    ia=d['iarc']
    if ia:
        if ia[0] not in explorer: problems.append((d['id'],'explorer id',ia[0]))
        a=explorer.get(ia[0],{})
        iarc={"evaluated":True,"agent":ia[0],"group":ia[1],"iarc_vol":a.get('iarc_vol'),"iarc_year":a.get('iarc_year'),"checked_group_in_explorer":a.get('group')==ia[1],"kind":("agent_proxy: explorer entry is the agent; the job itself was named as an occupation only in older IARC volumes or as the exposure setting" if ia[0] in ("Wood dust","Leather dust","Night shift work","Non-arsenical insecticides (application)","Bitumens (oxidized, roofing)","Bitumens (hard, mastic asphalt work)","Soot (chimney sweeps)","Auramine production") else "occupation_or_industry")}
        if a.get('group')!=ia[1]: problems.append((d['id'],'group mismatch',ia,a.get('group')))
    else: iarc={"evaluated":False,"agent":None,"group":None}
    srcs=[ESCO_SRC()]
    if ia and ia[0] in explorer: srcs.append({"citation":"IARC evaluation as recorded in the Cancer Evidence Explorer snapshot: "+ia[0]+", Vol. "+str(explorer[ia[0]].get('iarc_vol'))+" ("+str(explorer[ia[0]].get('iarc_year'))+")","url":explorer[ia[0]].get('evaluation_url'),"locator":"data/workplace/explorer_agents.json, agents[id]","quote":None,"verified":False})
    srcs.append({"citation":"O*NET-SOC 2019 taxonomy structure (lists SOC 2018 codes and titles), O*NET Resource Center","url":"https://www.onetcenter.org/taxonomy/2019/structure.html","locator":"all SOC codes and titles checked against the O*NET-SOC taxonomy structure page (SOC 2018 codes)","quote":None,"verified":True})
    tasks=[{"en":t.split(' / ')[0],"zh":t.split(' / ')[1]} for t in d['tasks']]
    notes={"main_tasks":tasks,"likely_agents_preliminary":d['agents'],
      "status":"Preliminary list for D3; agent and recognition statements come from background knowledge of IARC evaluations and are not yet source-checked."}
    if d['prod']: notes["product_terms_zh"]=d['prod']; notes["product_terms_note"]="Product terms, not job titles: workers search for them to describe solvent or material exposure; contents vary by product and batch."
    items.append({"id":d['id'],"name":{"en":d['en'],"zh":d['zh']},
      "synonyms":{"en":en,"zh":d['syn_zh']},"sector":d['sector'],
      "isco08":isco,"esco":esco,"soc2018":[{"code":c,"title":t,"verified":True} for c,t in d['soc']],
      "cn_occ":cn,"selection_reasons":sorted(set(r for r in d['reasons'] if r!='agency_or_subcontract')) + (["agency_or_subcontract"] if 'agency_or_subcontract' in d['reasons'] else []),
      "iarc_occupation":iarc,"agency_temp_relevant":bool(d['agency']),
      "sector_exposure":sector_hint(d['isic']),
      "sources":srcs,"notes":notes})
out={"_about":"D2 job profiles for 'Work and cancer'. Made 2026-12-02 by research agent D2. ESCO ids, labels and ISCO groups read from the ESCO REST API; IARC groups checked against data/workplace/explorer_agents.json; SOC 2018 codes and titles checked against the O*NET-SOC structure page; Chinese codes only verified where read on chinajob.mohrss.gov.cn (see verified flags). Sector shares copied from exposure-atlas/data/sectors.json (sector-level, not job-level).","items":items}
json.dump(out,open('../jobs.json','w'),indent=1,ensure_ascii=False)
print(len(items),"jobs");[print(p) for p in problems]
