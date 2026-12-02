exec(open('gen1.py').read().split('# ---------------- RUBBER')[0])
M=lambda l,q=None:S('IARC Monographs Vol. 100C (2012), '+l[0],D+l[1],l[2],q)
def tidf(tk):return lambda *ids:[t for t in tk if t['id'] in ids]
# ---------- PLASTICS ----------
J='plastics-composites-worker'
tk=[T('moulding','injection and blow moulding','注塑吹塑'),T('hand-layup','hand lay-up with resin','手糊树脂'),T('gelcoat-spray','spraying gel coat','喷胶衣'),T('sand-trim','sanding and trimming composites','打磨修边'),T('pvc-polymerisation','polymerisation plant work (PVC)','聚合生产')]
tid=tidf(tk);it=[]
it.append(L(J,'Styrene','task_specific','T2','past_and_current',
 'Styrene in polyester resin evaporates into the air when you lay up, brush, roll or spray fibreglass parts.','玻璃钢手糊、刷涂、滚压和喷胶衣时，树脂中的苯乙烯挥发到空气中被吸入。','high',
 [S('IARC Monographs Vol. 121 (2019), Styrene',D+'121-007-Mono01.pdf','Section 1.4.2(a)',"occupational exposure to styrene is greatest in the fabrication of objects from fibreglass-reinforced polyester composite plastics"),
  S('IARC Monographs Vol. 121 (2019), Styrene',D+'121-007-Mono01.pdf','Section 1.4.2(a), Pfäffli et al. 1979 (Finland)',"hand lay-up and 130.2 ± 68.8 ppm [554 ± 293 mg/m3] for spray application")],
 tasks=tid('hand-layup','gelcoat-spray'),products=[{"en":"unsaturated polyester resin (about 40% styrene) and gel coat","zh":"不饱和聚酯树脂（约含40%苯乙烯）、胶衣"}],
 notes="Finnish levels are from the 1970s; modern levels are lower but not quantified here. Limited evidence (leukaemia, lymphoma, myeloma). Check the safety data sheet (SDS / 安全技术说明书)."))
it.append(L(J,'Vinyl chloride','task_specific','T2','past_and_current',
 'In PVC polymerisation you can breathe vinyl chloride; PVC processing exposes you to much less.','PVC聚合装置可吸入氯乙烯；PVC加工中接触少得多。','high',
 [S(F('31','F')+' (Vinyl chloride)',D+'mono100F-31_new.pdf','Section 1.3.1(a)-(b); Table 1.1',"Measured concentrations of VCM in PVC-processing plants were considerably lower than those in plants where vinyl chloride and PVC were produced")],
 tasks=tid('pvc-polymerisation','moulding'),notes="CAREX: 9,100 EU workers in plastic products n.e.c. Closed-loop polymerisation since late 1970s cut exposure; Chinese plant measured 0.3-17.8 ppm (2005)."))
it.append(L(J,'Formaldehyde','exposure_sources','T2','past_and_current',
 'Resins and some plastics release formaldehyde during production and processing.','树脂和部分塑料生产、加工中会释放甲醛。','medium',
 [S(F('29','F')+' (Formaldehyde)',D+'mono100F-29_new.pdf','Section 1.3.2; Table 1.1',"A very wide range of exposure levels has been observed in the production of resins and plastic products")],
 notes="CAREX table (read from extracted text): about 16,000 EU workers in plastic products n.e.c.; row alignment inferred."))
it.append(L(J,'Dichloromethane','exposure_sources','T2','mainly_past',
 'Dichloromethane was measured at very high levels in plastics and synthetic-fibre manufacture in the 1980s-90s.','20世纪八九十年代塑料、合成纤维生产中曾测到很高浓度的二氯甲烷。','low',
 [S('IARC Monographs Vol. 110 (2017), Dichloromethane',D+'mono110-C04-Dichloromethane.pdf','Section 1.4',"exceeding 1000 mg/m3 were recorded in paint stripping, in the printing industry, and in the manufacture of plastics and synthetic fibres")],
 notes="Manufacture of plastics, not necessarily moulding or composites; present-day use not documented."))
it.append(L(J,'Acrylonitrile','task_specific','T2','past_and_current',
 'Acrylonitrile is present where acrylic and ABS-type plastics are polymerised.','丙烯腈聚合（如ABS类塑料）装置有接触。','low',
 [S('IARC Monographs Vol. 136 (2024), Q&A','https://www.iarc.who.int/wp-content/uploads/2024/07/QA-Mono-Vol136.pdf','Q&A 2',"Occupational exposure may occur in the production of acrylonitrile and its use in polymer production.")],
 tasks=tid('pvc-polymerisation'),notes="Polymer production; moulding of finished plastic not documented."))
it.append(L(J,'Cadmium & cadmium compounds','task_specific','T2','past_and_current',
 'Cadmium compounds can be present in PVC compounding.','PVC配料混炼中可能接触镉化合物。','low',
 [S('IARC Monographs Vol. 100C (2012), Cadmium',D+'mono100C-8-new.pdf','Section 1.5.2',"cadmium alloy production, mechanical plating, zinc smelting, brazing with a silver–cadmium–silver alloy solder, and polyvinylchloride compounding")],
 notes="Source does not say which period or compounds."))
cni=[C('1,3-Butadiene','IARC: not usually detectable when finished plastic products are made; CAREX lists ~7,000 EU plastics workers; conflicting, left out (see chemical-plant-operator).'),
 C('Ethylene oxide','CAREX 1,100 EU workers only; no task evidence.'),
 C('Dust from sanding composites (glass fibre, epoxy, isocyanates)','No matching explorer agent.'),
 C('Trivalent antimony','Plastics/PET catalyst plausible; Vol 131 exposure data not checked.'),
 C('Benzene','No plastics-specific source.')]
save(J,'Plastics and composites worker',tk,it,cni,{"iarc_notes":[]})

# ---------- DYE ----------
J='dye-pigment-worker'
tk=[T('weigh-mix-dyes','weighing and mixing dyes and pigments','称量调配染料颜料'),T('vat-jet-dyeing','vat and jet dyeing','染缸染色'),T('dye-synthesis','dye synthesis from aromatic amines','染料中间体合成'),T('handle-powders','handling powders','粉料投放'),T('clean-vessels','cleaning vessels','清洗设备')]
tid=tidf(tk);it=[]
it.append(L(J,'Textile manufacturing industry','iarc_occupation','T1','past_and_current',
 'Dyers handle dye powders and dye baths; IARC found excess bladder cancer among dyers.','染色工接触染料粉末和染液；IARC发现染色工膀胱癌增多。','medium',
 [S('IARC Monographs Vol. 48 (1990), Some Flame Retardants and Textile Chemicals, and Exposures in the Textile Manufacturing Industry',D+'mono48-18.pdf','Section 4.5 Evaluation',"This evaluation is based mainly on findings of bladder cancer among dyers (possibly due to exposure to dyes)"),
  S('IARC Monographs Vol. 48 (1990)',D+'mono48-18.pdf','Section 2.3(a)',"Five of 20 workers involved in weighing benzidine-derived dyes in three UK textile mills had benzidine in their urine")],
 tasks=tid('weigh-mix-dyes','vat-jet-dyeing','handle-powders'),notes="Group 2B, limited evidence (bladder, nasal cavity). Evaluation excludes asbestos textiles and mule spinning. Dyes responsible not identified."))
it.append(L(J,'Auramine production','iarc_occupation','T1','mainly_past',
 'Making auramine involved dye intermediates; UK workers had 13 times the expected bladder cancer.','生产金胺涉及染料中间体；英国工人膀胱癌约为预期的13倍。','medium',
 [S(F('12','F')+' (Auramine)',D+'mono100F-12_new.pdf','Sections 1.3.1 and 2',"A 13-fold excess of bladder tumours was observed among men engaged in the manufacture of auramine")],
 tasks=tid('dye-synthesis'),notes="No exposure measurements; co-exposure to benzidine, naphthylamines could not be excluded."))
it.append(L(J,'Magenta production','iarc_occupation','T1','mainly_past',
 'Making magenta involved aniline, toluidines and, historically, arsenic acid; bladder cancer was greatly raised.','生产品红涉及苯胺、甲苯胺，过去还用砷酸；膀胱癌明显增多。','medium',
 [S(F('13','F')+' (Magenta)',D+'mono100F-13_new.pdf','Sections 1.3.1 and 2',"A 23-fold excess of bladder tumours was found in men engaged in the manufacture of magenta")],
 tasks=tid('dye-synthesis'),notes="Co-exposures preclude a conclusion for magenta itself."))
it.append(L(J,'Benzidine','task_specific','T2','past_and_current',
 'Benzidine-based dyes released benzidine into workers\' urine when weighed and used.','称量、使用联苯胺系染料时，工人尿中可检出联苯胺。','medium',
 [S('IARC Monographs Vol. 48 (1990)',D+'mono48-18.pdf','Section 2.3(a)',"four of ten dyers potentially exposed to benzidine-derived dyes had benzidine"),
  S(F('6','F')+' (4-Aminobiphenyl)',D+'mono100F-6_new.pdf','Section 1.3.1 (India, Beyerbach 2006)',"4-Aminobiphenyl was found in 30 of 33 urine samples from exposed workers")],
 tasks=tid('weigh-mix-dyes','vat-jet-dyeing','dye-synthesis'),notes="Removed from EU/US markets since the late 1970s; biomonitoring in India (2006) shows exposure continued elsewhere."))
it.append(L(J,'2-Naphthylamine','exposure_sources','T2','mainly_past',
 'It was made and used for azo dyes in the past.','过去用于生产偶氮染料。','medium',
 [S(F('10','F')+' (2-Naphthylamine)',D+'mono100F-10_new.pdf','Section 1.3.1',"In the past, occupational exposure to 2-naphthylamine mainly occurred during its production and when it was used in the manufacture of azo dyes")],tasks=tid('dye-synthesis')))
it.append(L(J,'4-Aminobiphenyl','exposure_sources','T2','past_and_current',
 'It was a dye intermediate and is released from benzidine dyes in the body.','曾作染料中间体，联苯胺类染料在体内也可释放。','low',
 [S(F('6','F')+' (4-Aminobiphenyl)',D+'mono100F-6_new.pdf','Section 1.3.1',"mainly occurred during its production and its use as a rubber antioxidant and dye intermediate")],tasks=tid('dye-synthesis')))
it.append(L(J,'ortho-Toluidine','exposure_sources','T2','past_and_current',
 'o-Toluidine is an intermediate for over 90 dyes and pigments; breathed or absorbed through skin.','邻甲苯胺是90多种染料颜料的中间体，经呼吸和皮肤接触。','medium',
 [S(F('11','F')+' (o-Toluidine)',D+'mono100F-11_new.pdf','Sections 1.2 and 1.3.1',"during the production of dyes, pigments and rubber chemicals manufactured from this chemical")],tasks=tid('dye-synthesis')))
it.append(L(J,'4-Chloro-ortho-toluidine','exposure_sources','T2','mainly_past',
 'It was made and used as an intermediate for dyes and pigments.','曾作染料、颜料中间体生产和使用。','medium',
 [S('IARC Monographs Vol. 99 (2010), 4-Chloro-ortho-toluidine',D+'mono99-16.pdf','Section 1.3.2',"production and use of this chemical as an intermediate for the manufacture of dyestuffs, pigments")],tasks=tid('dye-synthesis'),notes="Reported German exposures 1929-1982; no measurements."))
it.append(L(J,'Chromium(VI) compounds','exposure_sources','T2','past_and_current',
 'Zinc and lead chromate pigments expose workers during production.','锌铬黄、铅铬黄等颜料生产中接触六价铬。','medium',
 [S('IARC Monographs Vol. 100C (2012), Chromium (VI)',D+'mono100C-9-new.pdf','Section 1.5',"insoluble chromates of zinc and lead during pigment production and spray painting")],tasks=tid('weigh-mix-dyes','handle-powders')))
it.append(L(J,'Cadmium & cadmium compounds','exposure_sources','T2','past_and_current',
 'Cadmium pigment production and formulation gives some of the highest exposures.','镉系颜料生产、配制接触较高。','medium',
 [S('IARC Monographs Vol. 100C (2012), Cadmium',D+'mono100C-8-new.pdf','Section 1.5.2',"cadmium pigment manufacture and formulation")],tasks=tid('weigh-mix-dyes','handle-powders')))
cni=[C('Lead compounds, inorganic','Lead pigments plausible; Vol 87 exposure data not read.'),
 C('Benzene','No dye-specific exposure data read.'),
 C('Solvent thinners (稀料)','Mixtures; no explorer agent can be tied without a source.'),
 C('Formaldehyde / Arsenic','Process chemicals in auramine and historic magenta production; covered by those T1 links.')]
save(J,'Dye and pigment worker',tk,it,cni,{"iarc_notes":[]})

# ---------- LAB ----------
J='lab-technician'
tk=[T('prepare-solvents','preparing and handling solvents','配制使用有机溶剂'),T('fixation-staining','tissue fixation and staining','甲醛固定、染色'),T('cytostatics','handling cytostatics and mutagens','处理细胞毒药物、致突变物'),T('radiochemistry','radiochemistry work','放射化学操作'),T('fume-cupboard-waste','fume-cupboard work and waste','通风橱操作、废液处理')]
tid=tidf(tk);it=[]
it.append(L(J,'Formaldehyde','task_specific','T2','past_and_current',
 'Fixing and grossing tissue in formalin in pathology and anatomy labs releases formaldehyde vapour.','病理、解剖实验室用福尔马林固定、取材时会释放甲醛蒸气。','high',
 [S(F('29','F')+' (Formaldehyde)',D+'mono100F-29_new.pdf','Section 1.3.2',"Short-term exposures to high levels (3 ppm and higher; ≥ 3.7 mg/m3) have been reported for embalmers, pathologists, and paper workers"),
  WES('Section 3.7.6, Table 34','Handling formaldehyde ... when working in a pathology lab 5%; grossing 4%; gross anatomy lab 6% (of exposed workers)')],
 tasks=tid('fixation-staining'),products=[{"en":"formalin (formaldehyde solution) for tissue specimens","zh":"福尔马林（甲醛溶液）固定标本"}],
 notes="Applies to pathology/anatomy settings, not every lab. WES shares are of exposed workers."))
it.append(L(J,'ortho-Toluidine','task_specific','T2','past_and_current',
 'o-Toluidine is used in tissue stains and a glucose reagent; air levels are reported low.','邻甲苯胺用于组织染色和血糖试剂，空气浓度报告较低。','medium',
 [S(F('11','F')+' (o-Toluidine)',D+'mono100F-11_new.pdf','Section 1.3.1',"Laboratory and medical personnel may be exposed when using ortho-toluidine for staining tissues"),
  WES('Section 3.7.7, Table 36','Handling o-toluidine during lab work tasks 64% of those exposed')],tasks=tid('fixation-staining')))
it.append(L(J,'4-Chloro-ortho-toluidine','task_specific','T2','past_and_current',
 'It is used as a biological stain or in colorimetry in research labs.','在研究实验室中用作生物染色剂或比色。','low',
 [S('IARC Monographs Vol. 99 (2010), 4-Chloro-ortho-toluidine',D+'mono99-16.pdf','Section 1 summary',"workers in research laboratories who use this amine as a biological stain or in colorimetry")],tasks=tid('fixation-staining')))
it.append(L(J,'Benzene','task_specific','T2','past_and_current',
 'Laboratory technicians in refineries appear among benzene-exposed groups.','炼油厂化验员列入苯接触人群。','low',
 [S(F('24','F')+' (Benzene)',D+'mono100F-24_new.pdf','Table 1.3 (Capleton & Levy 2005)',"Laboratory technicians")],tasks=tid('prepare-solvents'),notes="Table values not readable from text extraction; listing only."))
it.append(L(J,'Trichloroethylene','task_specific','T2','past_and_current',
 'Lab work is the most common circumstance of trichloroethylene exposure in the EU survey.','欧盟调查中实验室操作是接触三氯乙烯最常见情形。','low',
 [WES('Section 3.6.2, Table 22','Using trichloroethylene during lab work tasks 27% of exposed workers')],tasks=tid('prepare-solvents'),notes="Share of exposed workers, not prevalence among technicians."))
cni=[C('Ethylene oxide; 1,3-Butadiene; Arsenic; Cadmium; Chromium(VI); Nickel; Cobalt','WES lists lab work as one circumstance (3-18% of exposed) but not the leading one; strict rule: lab work must be the leading WES circumstance or be corroborated by IARC.'),
 C('Dichloromethane','IARC table lists laboratory workers (Japan) with no details.'),
 C('X- and gamma-radiation','WES: 5% of exposed in lab radiation machines; radiochemistry unsourced.'),
 C('Cyclophosphamide and other cytostatics','No laboratory exposure documentation found.'),
 C('Bis(chloromethyl)ether','Only 14 laboratory staff in US 1981-83 survey.')]
save(J,'Laboratory technician',tk,it,cni,{"iarc_notes":[]})

# ---------- MINING ----------
SECT='mining of metal ores or other mining and quarrying'
def wesp(band,v,agent):
    return P(band,f"EU-OSHA WES 2022-23: {v}% of surveyed workers in {SECT} (n=158) probably exposed to {agent} in the last working week, any level.",
      WES('Section 4.1 (sector text) and sectors.json sector_agent','RCS (97.1% vs 8.4%), arsenic (13.1%), asbestos (8.6%) and DEE (97.5% vs 19.9%)'),level="sector",setting=SECT)
silica=lambda:S('IARC Monographs Vol. 100C (2012), Silica dust',D+'mono100C-14-new.pdf','Table 1.2',"Most occupations (underground, surface, mill) and mines (metal and non-metal, coal)")
J='underground-miner'
tk=[T('rock-drilling','rock drilling (jackleg, jumbo)','风钻凿岩'),T('blasting-charging','blasting and charging','装药爆破'),T('mucking-loading','mucking and loading','装岩运输'),T('roof-bolting','roof bolting and support','锚杆支护'),T('shotcrete','tunnel lining with shotcrete','隧道喷射混凝土')]
tid=tidf(tk);it=[]
it.append(L(J,'Haematite mining (underground)','iarc_occupation','T1','mainly_past',
 'Underground iron-ore miners breathed radon and dust; lung cancer was raised.','井下赤铁矿矿工吸入氡和粉尘，肺癌增多。','high',
 [S('IARC Monographs Vol. 100D (2012), Radiation',D+'mono100D-9_new.pdf','Section 5 Evaluation',"Underground haematite mining with exposure to radon is carcinogenic to humans (Group 1).")],
 tasks=tk,notes="Chinese haematite miners (5,406): lung cancer SMR 3.7; radon and dust effects could not be separated."))
it.append(L(J,'Radon-222 & decay products','exposure_sources','T2','past_and_current',
 'Radon gas from rock and water in the mine builds up underground and you breathe its decay products.','矿井岩石和水中的氡积聚在井下，吸入其子体。','high',
 [S('IARC Monographs Vol. 100D (2012), Radon',D+'mono100D-9_new.pdf','Section 2.1',"cancer risks in 19 cohorts of underground miners exposed to radon have been investigated"),
  S('CAREX Canada, Radon profile','https://www.carexcanada.ca/profile/radon/','Occupational exposures overview',"The highest exposed workers are those involved in underground mining, especially for uranium.")],
 notes="Levels vary greatly by mine; today's exposure not quantified here."))
it.append(L(J,'Silica dust, crystalline (quartz/cristobalite)','exposure_sources','T2','past_and_current',
 'Drilling, blasting and loading rock make fine quartz dust you breathe.','凿岩、爆破、装岩产生含石英的细粉尘。','high',
 [silica(),S('IARC Monographs Vol. 100C (2012), Silica dust',D+'mono100C-14-new.pdf','Section 1.4(b) Mines',"estimated mean concentration of respirable silica dust were reported as 89.5 mg/m3")],
 prev=wesp('most',97.1,'respirable crystalline silica'),notes="Chinese gold mine, Jiangxi (Tse 2007), estimated; tin mine silica collinear with arsenic."))
it.append(L(J,'Engine exhaust, diesel','exposure_sources','T2','past_and_current',
 'Diesel loaders and trucks underground fill the air with exhaust.','井下柴油装载、运输设备排放尾气。','high',
 [S('IARC Monographs Vol. 105 (2014), Diesel exhaust',D+'mono105-005-Diesel-S5-S6.pdf','Section 5.1',"Miners (in settings where diesel engines are used) and tunnel construction workers are the most highly exposed occupational groups")],
 prev=wesp('most',97.5,'diesel engine exhaust'),notes="Only mines using diesel equipment."))
it.append(L(J,'Arsenic & inorganic arsenic compounds','exposure_sources','T2','past_and_current',
 'Some ores (e.g. copper, gold) contain arsenic.','部分矿石（如铜、金）含砷。','medium',
 [WES('Section 3.8.1, Table 38','Copper or gold mined or quarried at the workplace 6% of exposed')],prev=wesp('some',13.1,'arsenic')))
it.append(L(J,'Asbestos (all forms)','exposure_sources','T2','past_and_current',
 'A minority of mining workers are probably exposed to asbestos, source not specified.','少数矿工可能接触石棉，来源未明。','low',
 [WES('Section 4.1','asbestos (8.6% vs 1.7%)')],prev=wesp('few',8.6,'asbestos'),notes="Circumstance not documented for mining."))
cni=[C('Nickel; Chromium(VI)','Unsourced leads.'),C('Uranium; Erionite','Not checked.'),C('Industrial chemicals','WES: mining workers not exposed to industrial chemicals.')]
save(J,'Underground miner',tk,it,cni,{"iarc_notes":[]})

J='quarry-worker'
tk=[T('drill-blast','drilling and blasting','钻孔爆破'),T('crush-screen','crushing and screening','破碎筛分'),T('load-haul','loading and hauling','装载运输'),T('stone-cutting','cutting dimension stone','荒料开采切割'),T('bagging-cleaning','bagging and dust cleaning','装袋清灰')]
tid=tidf(tk);it=[]
it.append(L(J,'Silica dust, crystalline (quartz/cristobalite)','task_specific','T2','past_and_current',
 'Drilling, crushing and cutting stone makes fine quartz dust.','钻孔、破碎、切割石料产生含石英的细粉尘。','high',
 [S('CAREX Canada, Crystalline silica profile','https://www.carexcanada.ca/profile/silica_crystalline/','Health effects',"with the strongest link in quarry and granite workers"),silica()],
 tasks=tid('drill-blast','crush-screen','stone-cutting','bagging-cleaning'),prev=wesp('most',97.1,'respirable crystalline silica')))
it.append(L(J,'Engine exhaust, diesel','exposure_sources','T2','past_and_current',
 'Diesel loaders and trucks in the pit.','采场柴油装载、运输车辆尾气。','medium',
 [S('IARC Monographs Vol. 105 (2014), Diesel exhaust',D+'mono105-005-Diesel-S5-S6.pdf','Section 5.1',"Exposure to diesel engine exhaust occurs in many different occupational settings, including the mining, railroad")],
 tasks=tid('load-haul'),prev=wesp('most',97.5,'diesel engine exhaust'),notes="Surface miners were the low-exposure group in US studies."))
it.append(L(J,'Asbestos (all forms)','exposure_sources','T2','past_and_current',
 'Some rock contains asbestos.','部分岩石含石棉。','low',[WES('Section 4.1','asbestos (8.6% vs 1.7%)')],prev=wesp('few',8.6,'asbestos')))
cni=[C('Arsenic','WES figure driven by copper/gold mining.'),C('Solar radiation','No job-specific source.'),C('Radon','Granite quarry radon unsourced.')]
save(J,'Quarry worker',tk,it,cni,{"iarc_notes":[]})

J='coal-miner'
tk=[T('face-cutting','cutting coal at the face','采煤机割煤'),T('heading-driving','heading and roadway driving','掘进巷道'),T('drill-bolt','drilling and roof bolting','打眼锚杆支护'),T('transport','transport by belt and rail','皮带运输'),T('prep-plant','coal preparation','选煤')]
tid=tidf(tk);it=[]
it.append(L(J,'Silica dust, crystalline (quartz/cristobalite)','task_specific','T2','past_and_current',
 'Cutting and drilling rock around the coal seam makes quartz dust.','岩巷掘进和打眼产生含石英粉尘。','high',
 [silica(),S('Focusing on Coal Workers\' Lung Diseases: China, Australia, United States. Int J Environ Res Public Health 2018','https://pmc.ncbi.nlm.nih.gov/articles/PMC6266950/','Introduction; Table 1',"more quartz dust is being generated through activities such as cutting or drilling rock")],
 tasks=tid('heading-driving','drill-bolt'),notes="China: 10,072 new silicosis cases among coal workers in 2016. WES had too few coal miners."))
it.append(L(J,'Engine exhaust, diesel','exposure_sources','T3','current',
 'Diesel machines in some underground coal mines.','部分井下煤矿使用柴油设备。','low',
 [S('Elemental carbon vs DPM in US metal/nonmetal and Australian coal mines. J Occup Environ Hyg 2015','https://pmc.ncbi.nlm.nih.gov/articles/PMC4487601/','Abstract',"A strong correlation between TC and EC was also found in nine underground coal mines in Australia.")],
 notes="No Chinese coal mine data found."))
it.append(L(J,'Radon-222 & decay products','exposure_sources','T3','past_and_current',
 'Some coal mines have high radon.','个别煤矿氡浓度高。','low',
 [S('Radon in a Brazilian underground coal mine. Radiat Environ Biophys 2006','https://doi.org/10.1007/s00411-006-0046-3','Abstract',"A high statistically significant SMR for lung cancer mortality was observed only in the underground miners")],notes="Single mine."))
cni=[C('Coal dust','Not in explorer; see iarc_notes.'),C('Arsenic','Domestic coal burning, not mining.')]
save(J,'Coal miner',tk,it,cni,{"iarc_notes":[{"evaluation":"Coal dust","group":"3","volume":"Vol. 68 (1997)","note":{"en":"IARC could not classify coal dust as to carcinogenicity (Group 3). Silica in the dust is a carcinogen.","zh":"IARC对煤尘无法分类（3类）。粉尘中的结晶型二氧化硅致癌。"},"sources":[S("IARC List of Classifications","https://monographs.iarc.who.int/wp-content/uploads/2019/02/List_of_Classifications.pdf","row Coal dust, Group 3, Vol 68, 1997","Coal dust 3 68 1997")]}]})
