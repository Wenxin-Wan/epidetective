import json
OUT='/home/user/epidetective/research/workplace/d3-links/'
D='https://publications.iarc.who.int/download/'
def S(c,u,l,q=None,v=True): return {"citation":c,"url":u,"locator":l,"quote":q,"verified":v}
def F(n,t): return f"IARC Monographs Vol. 100{t} (2012), chapter {n}"
WES=lambda l,q=None: S("Cavet M et al. Occupational cancer risk factors in Europe - Overview of the findings of the Workers' Exposure Survey. EU-OSHA, 2025","https://osha.europa.eu/sites/default/files/documents/occupational-cancer-risk-factors-europe-overview-findings-WES_771_EN.pdf",l,q)
RUB=S("IARC Monographs Vol. 100F (2012), Rubber-manufacturing industry",D+"mono100F-36_new.pdf","Section 1.3 Human exposure; Section 5 Evaluation","Occupational exposures in the rubber-manufacturing industry are carcinogenic to humans (Group 1).")
def P(band="not_quantified",basis="No figure for this job in the sources read.",src=None,level="job",setting=None):
    d={"band":band,"level":level,"basis":basis,"source":src}
    if setting: d["setting"]=setting
    return d
def L(job,agent,type,tier,period,how_en,how_zh,conf,sources,prev=None,tasks=None,products=None,notes=""):
    return {"job":job,"agent":agent,"type":type,"tier":tier,"prevalence":prev or P(),"period":period,
     "tasks":tasks or [],"products":products or [],"how":{"en":how_en,"zh":how_zh},"confidence":conf,"sources":sources,"notes":notes}
def T(i,en,zh): return {"id":i,"en":en,"zh":zh}
def save(job,name,tasks,items,cni,extra=None):
    d={"_about":f"D3 job x agent links for '{job}'. Research agent D3-chemicals-mining, 2 December 2026. Sources: IARC Monographs (Vols 48, 100C, 100D, 100F, 105, 110, 115, 121, 136 Q&A), EU-OSHA WES 2022-23 (PDF and exposure-atlas/data/sectors.json), CAREX Canada profiles, Europe PMC papers. verified:true = source text read. Sector-level survey figures are not job-level.",
       "job":job,"job_name":name,"tasks":tasks,"items":items,"considered_not_included":cni}
    if extra: d.update(extra)
    json.dump(d,open(OUT+job+'.json','w'),ensure_ascii=False,indent=1)
    from collections import Counter
    print(job,len(items),Counter((i['type'],i['tier']) for i in items))
def C(agent,reason): return {"agent":agent,"reason":reason}

# ---------------- RUBBER ----------------
J='rubber-worker'
tk=[T('mixing-milling','mixing and milling rubber and chemicals','炼胶配料'),T('calendering-extruding','calendering and extruding','压延压出'),
    T('building-curing','tyre building and curing (vulcanising)','轮胎成型硫化'),T('solvent-gluing','solvent gluing and component assembly','涂胶'),T('repair-retreading','tyre repair and retreading','补胎翻新')]
tid=lambda *ids:[t for t in tk if t['id'] in ids]
it=[]
it.append(L(J,'Rubber manufacturing industry','iarc_occupation','T1','past_and_current',
 'You breathe dust from rubber chemicals when mixing, fumes from hot rubber at milling, extruding and curing, and solvent vapour when parts are glued.',
 '炼胶配料时会吸入橡胶助剂粉尘，压延、压出、硫化时接触受热橡胶的烟气，涂胶成型时吸入溶剂蒸气。','high',[RUB,
 S(F('36','F')+' (rubber)',D+'mono100F-36_new.pdf','Sections 1.1.1-1.1.6',"At this stage, solvents are frequently used, with the possibility of inhalation of solvent vapours")],
 tasks=tk,products=[{"en":"rubber compounding chemicals (accelerators, antioxidants, fillers)","zh":"橡胶配合剂（促进剂、防老剂、填料）"},{"en":"solvent-based cements and bonding agents","zh":"溶剂型胶水、粘合剂"}],
 notes="IARC evaluated the whole industry; exposures have fallen over time but IARC says recent cytogenetic studies 'continue to raise concerns'. Hardly any current exposure data from Asia were available to the Working Group (Section 1.3.1). EU-OSHA WES: 78.5% of workers in manufacture of rubber and plastic products probably exposed to at least one of 24 cancer risk factors (sector, any factor, not agent-specific)."))
it.append(L(J,'Benzene','task_specific','T2','past_and_current',
 'Solvents used for gluing and assembly can contain benzene, which you breathe or absorb through the skin.',
 '涂胶、粘合用的溶剂里可能含苯，通过呼吸或皮肤进入身体。','medium',
 [S(F('24','F')+' (Benzene)',D+'mono100F-24_new.pdf','Section 1.3.1',"solvents in the rubber, paint (including paint applications) and parts-manufacturing industries"),
  S(F('36','F')+' (rubber)',D+'mono100F-36_new.pdf','Section 1.4/2.2 (historically well known associations)',"benzene and leukaemia")],
 tasks=tid('solvent-gluing','repair-retreading'),products=[{"en":"solvent-based cements and cleaners","zh":"溶剂型胶水、清洗剂"}],
 notes="Current benzene content of rubber solvents is not documented in the sources read; leukaemia excess in rubber workers was attributed to solvents, particularly benzene, in older studies."))
it.append(L(J,'2-Naphthylamine','exposure_sources','T2','mainly_past',
 'Some older rubber chemicals contained 2-naphthylamine as an impurity.','过去有些橡胶助剂含有2-萘胺杂质。','medium',
 [S(F('10','F')+' (2-Naphthylamine)',D+'mono100F-10_new.pdf','Section 1.3.1',"products containing 2-naphthylamine as a contaminant, such as certain rubber chemicals"),
  S(F('36','F')+' (rubber)',D+'mono100F-36_new.pdf','Section 1.4',"2-naphthylamine and bladder cancer")],
 tasks=tid('mixing-milling'),products=[{"en":"certain rubber chemicals (antioxidants) contaminated with 2-naphthylamine","zh":"含2-萘胺杂质的某些橡胶助剂"}]))
it.append(L(J,'4-Aminobiphenyl','exposure_sources','T2','mainly_past',
 'It was used in the past as a rubber antioxidant.','过去曾用作橡胶防老剂。','low',
 [S(F('6','F')+' (4-Aminobiphenyl)',D+'mono100F-6_new.pdf','Sections 1.2 and 1.3.1',"4-Aminobiphenyl has been used in the past as a rubber antioxidant")],
 tasks=tid('mixing-milling'),notes="IARC: no exposure measurements available for these situations."))
it.append(L(J,'ortho-Toluidine','task_specific','T2','past_and_current',
 'Rubber antioxidants and vulcanising can release o-toluidine; workers near curing breathe it or absorb it through skin.',
 '生产橡胶防老剂和硫化橡胶制品时会释放邻甲苯胺，硫化工段的工人可通过呼吸和皮肤接触。','medium',
 [S(F('11','F')+' (o-Toluidine)',D+'mono100F-11_new.pdf','Section 1.3.1',"plants producing rubber antioxidants or vulcanising rubber articles ranged up to several hundred µg/m3"),
  WES('Section 3.7.7, Table 36','Working in the vulcanisation or curing area (in rubber, rubber goods, plastic or resin manufacture) 17% of those exposed')],
 tasks=tid('building-curing','mixing-milling'),notes="WES figure is a share of exposed workers, not of rubber workers."))
it.append(L(J,'2-Mercaptobenzothiazole','task_specific','T2','past_and_current',
 'This vulcanisation accelerator is handled as dust in compounding and can be absorbed through the skin before curing.',
 '这种硫化促进剂在配料时有粉尘，硫化前接触生胶时可经皮肤吸收。','low',
 [S('IARC Monographs Vol. 115 (2018), 2-Mercaptobenzothiazole',D+'115-008-2MBT.pdf','Section 1.4.3 (Working Group note)',"skin contact with expressed 2-mercaptobenzothiazole and absorption would be higher in jobs before curing (green rubber), such as milling, calendaring, and tyre building")],
 tasks=tid('mixing-milling','calendering-extruding','building-curing'),notes="Measured exposures are from 2-MBT production plants; for rubber users the link rests on the Working Group's reasoning. Limited evidence (bladder)."))
it.append(L(J,'Trichloroethylene','task_specific','T2','mainly_past',
 'Chlorinated solvents were measured in rubber plants where parts were glued or cleaned.','橡胶厂胶粘、清洗工序曾测到含氯溶剂。','low',
 [S(F('36','F')+' (rubber)',D+'mono100F-36_new.pdf','Section 1.3.5',"chlorinated hydrocarbons (trichloroethylene and 1,1,1-trichloroethane)")],
 tasks=tid('solvent-gluing'),notes="Dutch plants, late 1980s; current use not documented."))
it.append(L(J,'1,1,1-Trichloroethane','task_specific','T2','mainly_past',
 'Chlorinated solvents were measured in rubber plants where parts were glued or cleaned.','橡胶厂胶粘、清洗工序曾测到含氯溶剂。','low',
 [S(F('36','F')+' (rubber)',D+'mono100F-36_new.pdf','Section 1.3.5',"chlorinated hydrocarbons (trichloroethylene and 1,1,1-trichloroethane)")],
 tasks=tid('solvent-gluing'),notes="Dutch plants, late 1980s; a solvent largely phased out afterwards (not sourced here)."))
it.append(L(J,'Formaldehyde','exposure_sources','T2','past_and_current',
 'Formaldehyde is released at lower levels during rubber manufacture.','橡胶生产中会有较低浓度的甲醛释放。','low',
 [S(F('29','F')+' (Formaldehyde)',D+'mono100F-29_new.pdf','Section 1.3.2',"Lower concentrations have usually been encountered during the manufacture of man-made vitreous fibres, abrasives and rubber")]))
it.append(L(J,'Asbestos (all forms)','exposure_sources','T3','mainly_past',
 'In a German rubber cohort, high asbestos exposure (and talc dust) was linked to lung cancer.','德国橡胶业队列研究发现高石棉接触（及滑石粉）与肺癌有关。','low',
 [S(F('36','F')+' (rubber)',D+'mono100F-36_new.pdf','Section 2.4',"an increased risk for lung cancer in association with high exposure levels for asbestos was observed")],
 notes="Semiquantitative exposure estimates (Straif et al. 2000); source of asbestos in plants not described."))
cni=[C('1,3-Butadiene','IARC Vol 100F: butadiene is not usually detectable in workplace air when finished rubber and plastic products are made (it matters in monomer/SBR production, see chemical-plant-operator); CAREX nevertheless lists about 7,100 EU rubber-product workers, so the point is conflicting.'),
 C('Styrene','Documented for styrene-butadiene polymer production, not for tyre or goods manufacturing.'),
 C('Mineral oils, untreated/mildly treated','Mineral oils are named as softeners but the degree of refining is not stated.'),
 C('Lead compounds, inorganic','Lead oxide is a vulcanisation activator, but no exposure data found for rubber workers.'),
 C('Carbon black, N-nitrosamines, PAHs, talc','Not in the explorer (see summary).')]
save(J,'Rubber worker',tk,it,cni)

# ---------------- CHEMICAL PLANT ----------------
J='chemical-plant-operator'
tk=[T('charge-weigh','charging reactors and weighing raw materials','投料称量'),T('sampling-checks','sampling and process checks','取样巡检'),T('tank-loading','tank and tanker loading','储罐槽车装卸'),T('cleaning-reactors','cleaning reactors and filters','清釜清滤'),T('maintenance-shutdown','maintenance shutdowns','检修停车')]
tid=lambda *ids:[t for t in tk if t['id'] in ids]
gen="Exposure depends on the product made in your plant."
it=[]
it.append(L(J,'Vinyl chloride','exposure_sources','T2','past_and_current',
 'You breathe vinyl chloride gas in plants making the monomer or PVC.','在生产氯乙烯单体或聚氯乙烯的工厂里会吸入氯乙烯气体。','high',
 [S(F('31','F')+' (Vinyl chloride)',D+'mono100F-31_new.pdf','Section 1.3.1; Table 1.1 (CAREX)',"occurs primarily in vinyl chloride/PVC plants and in PVC-processing plants"),
  S(F('31','F')+' (Vinyl chloride)',D+'mono100F-31_new.pdf','Section 1.3.1(a), Zhu et al. 2005 (China plant)',"Concentrations in air of VCM at different worksites in the plant ranged from 0.3 to 17.8 ppm")],
 products=[{"en":"vinyl chloride monomer, PVC resin","zh":"氯乙烯单体、聚氯乙烯树脂"}],
 notes="CAREX (1990-93): 10,400 EU workers exposed in manufacture of industrial chemicals (top industry). Closed-loop polymerisation from late 1970s greatly cut exposure, but high levels still reported in some countries. "+gen))
it.append(L(J,'Benzene','exposure_sources','T2','past_and_current',
 'Benzene is a raw material and solvent in chemical manufacturing; you breathe it or absorb it through skin.','苯是化工原料和溶剂，通过呼吸和皮肤接触。','medium',
 [S(F('24','F')+' (Benzene)',D+'mono100F-24_new.pdf','Section 1.3.1',"It also occurs during crude-oil refining and chemical manufacturing"),
  WES('Section 3.6.1',"commonly used as a solvent in chemical and pharmaceutical industries")],
 notes="IARC cites Chinese data (Liang 2005): highest benzene in leather, electronics, machinery and shoe industries; chemical plants not separately reported. "+gen))
it.append(L(J,'1,3-Butadiene','task_specific','T2','past_and_current',
 'In butadiene and synthetic-rubber plants you breathe it at tank farms, when sampling and when cleaning reactors.','在丁二烯和合成橡胶装置，储罐区、取样和清釜时会吸入。','high',
 [S(F('26','F')+' (1,3-Butadiene)',D+'mono100F-26_new.pdf','Section 1.3.1',"production of purified butadiene monomer, production of various butadiene-based rubber and plastic polymers"),
  WES('Section 3.7.1, Tables 24-25','Working in a tank farm in a rubber, plastics or resins industry 5%; cleaning out reactors 4%; working on samples in the laboratory 6% (of exposed workers)')],
 tasks=tid('tank-loading','sampling-checks','cleaning-reactors'),notes="IARC: median levels 8-20 mg/m3 in earlier decades of SBR production, below 2 mg/m3 in modern western plants, ~4 mg/m3 reported from China; some tasks still ~200 mg/m3 briefly."))
it.append(L(J,'Ethylene oxide','task_specific','T2','past_and_current',
 'Loading and distributing ethylene oxide gives the highest exposures in production plants.','环氧乙烷装卸、分装环节接触最高。','high',
 [S(F('28','F')+' (Ethylene oxide)',D+'mono100F-28_new.pdf','Section 1.3.1(a)',"workers involved in loading and distribution of ethylene oxide have the highest exposure"),
  WES('Section 3.7.5, Table 32','Working with ethylene oxide in chemical or pharmaceutical products manufacturing 8% of exposed')],tasks=tid('tank-loading')))
it.append(L(J,'Acrylonitrile','exposure_sources','T2','past_and_current',
 'You can be exposed where acrylonitrile is made or turned into plastics, fibres and rubber.','在生产丙烯腈或用其聚合生产塑料、纤维、合成橡胶的装置可能接触。','medium',
 [S('IARC Monographs Vol. 136 (2024), Q&A, Talc and acrylonitrile','https://www.iarc.who.int/wp-content/uploads/2024/07/QA-Mono-Vol136.pdf','Q&A 2 "Who is exposed to acrylonitrile?"',"Occupational exposure may occur in the production of acrylonitrile and its use in polymer production.")],
 notes="Only the Q&A summary was read; the full Vol 136 monograph exposure section is not yet checked."))
it.append(L(J,'Formaldehyde','exposure_sources','T2','past_and_current',
 'Formaldehyde is made and used in resin production.','甲醛生产和树脂生产中会接触。','medium',
 [S(F('29','F')+' (Formaldehyde)',D+'mono100F-29_new.pdf','Section 1.3.2; Table 1.1',"A very wide range of exposure levels has been observed in the production of resins and plastic products")]))
it.append(L(J,'Styrene','exposure_sources','T2','past_and_current',
 'Styrene is breathed where styrene, polystyrene and styrene plastics or rubbers are made, at lower levels than in fibreglass work.','在苯乙烯、聚苯乙烯等装置接触，浓度通常低于玻璃钢作业。','medium',
 [S('IARC Monographs Vol. 121 (2019), Styrene',D+'121-007-Mono01.pdf','Section 1.4.2',"exposures are generally lower in the production of styrene, polystyrene, and styrene-based plastics and rubbers")]))
it.append(L(J,'Dichloromethane','exposure_sources','T2','past_and_current',
 'Dichloromethane is a process solvent in plastics and pharmaceutical manufacture.','二氯甲烷是塑料、制药生产中的工艺溶剂。','medium',
 [S('IARC Monographs Vol. 110 (2017), Dichloromethane',D+'mono110-C04-Dichloromethane.pdf','Section 1.2 and 1.4',"Full-shift exposures to dichloromethane at concentrations exceeding 100 mg/m3 were thought to have occurred")],
 notes="Quantitative data are from the 1980s-90s; IARC names certain jobs in pharmaceutical and plastic industries."))
it.append(L(J,'Trichloroethylene','exposure_sources','T2','past_and_current',
 'Trichloroethylene is handled in chemical and pharmaceutical manufacturing.','化工、制药生产中会接触三氯乙烯。','medium',
 [WES('Section 3.6.2, Table 22','Working with trichloroethylene in chemical or pharmaceutical products manufacturing 22% of exposed workers')]))
it.append(L(J,'Bis(chloromethyl)ether; chloromethyl methyl ether','exposure_sources','T2','mainly_past',
 'It can still form as a contaminant when certain chemicals are made, mostly in closed systems.','在个别化学品生产中可能作为杂质产生，多为密闭操作。','low',
 [S(F('25','F')+' (BCME/CMME)',D+'mono100F-25_new.pdf','Section 1.3.1',"The most likely source of exposure to BCME is during the production or use of chemicals in which it may be present as a contaminant")]))
it.append(L(J,'ortho-Toluidine','exposure_sources','T2','past_and_current',
 'You can be exposed where o-toluidine is made and where dyes, pigments and rubber chemicals are made from it.','在邻甲苯胺及其染料、颜料、橡胶助剂的生产中可接触。','medium',
 [S(F('11','F')+' (o-Toluidine)',D+'mono100F-11_new.pdf','Section 1.3.1',"Occupational exposure to ortho-toluidine can occur by inhalation or skin contact during its production"),
  WES('Section 3.7.7, Table 36','Working with ortho-toluidine in chemical or pharmaceutical products manufacturing 13% of exposed')],notes="Historic plant: 25-28.6 mg/m3 during distillation and extraction."))
for ag,nm,zh in [('Benzidine','Section 1.3.1; Table 1.1','联苯胺'),('2-Naphthylamine','Section 1.3.1','2-萘胺'),('4-Aminobiphenyl','Section 1.3.1','4-氨基联苯')]:
    f={'Benzidine':'7','2-Naphthylamine':'10','4-Aminobiphenyl':'6'}[ag]
    q={'Benzidine':None,'2-Naphthylamine':"In the past, occupational exposure to 2-naphthylamine mainly occurred during its production",'4-Aminobiphenyl':"Historically, occupational exposure to 4-aminobiphenyl mainly occurred during its production"}[ag]
    it.append(L(J,ag,'exposure_sources','T2','mainly_past',
     'Exposure occurred mainly where this aromatic amine was produced and made into dyes; production is now mostly stopped or closed.','主要发生在该芳香胺及染料的生产中；现多已停产或在密闭系统内生产。','low',
     [S(F(f,'F')+f' ({ag})',D+f'mono100F-{f}_new.pdf',nm,q)],
     notes="Dye-intermediate production. Benzidine may be made only for captive use in closed systems (IARC)."))
it.append(L(J,'Acid mists, strong inorganic','exposure_sources','T2','past_and_current',
 'Mists of sulfuric and other strong acids form in acid and chemical plants.','硫酸等强酸生产和使用中会产生酸雾。','medium',
 [S(F('33','F')+' (Strong inorganic acid mists)',D+'mono100F-33_new.pdf','Section 1.2.1; Table 1.1 (CAREX)',"Major industries with exposure to strong inorganic acid mists include those that manufacture phosphate fertilizer, isopropanol")],
 notes="CAREX: 78,400 EU workers in manufacture of industrial chemicals (largest group). Exposure declined from the early 1970s."))
it.append(L(J,'Isopropyl alcohol manufacture (strong acids)','iarc_occupation','T1','past_and_current',
 'In the strong-acid process for isopropanol, workers are exposed to sulfuric acid mists and process chemicals.','强酸法生产异丙醇时，工人接触硫酸雾和工艺化学品。','medium',
 [S(F('32','F')+' (Isopropyl alcohol manufacture)',D+'mono100F-32_new.pdf','Section 1.1-1.2',"potential exposures from the indirect-hydration process include propylene, sulfuric acid, isopropanol")],
 tasks=tid('charge-weigh','cleaning-reactors'),notes="No exposure measurements in IARC; how widely the strong-acid process is still used is not documented in the source."))
cni=[C('Asbestos (all forms)','Lagging in older plants is plausible but no exposure data for plant operators found.'),
 C('Chromium(VI) compounds / Nickel compounds','AWES manufacturing shows 19% / 16% but this is the whole manufacturing sector, too broad.'),
 C('Night shift work','Process operators work rotating shifts, but no job-level source reached; suggest EWCS.'),
 C('Hydrazine; N,N-Dimethylformamide; 1,2-Dichloropropane; Pentachlorophenol; Polychlorinated biphenyls; Tetrachloroethylene','Process-specific chemicals; exposure sections not read in this pass.'),
 C('Petroleum refining; Coal gasification; Coke production; Aluminium production','Different plant types, covered by other jobs.'),
 C('Diesel exhaust','No source for tank farm or loading work.')]
save(J,'Chemical plant operator',tk,it,cni,{"iarc_notes":[]})
