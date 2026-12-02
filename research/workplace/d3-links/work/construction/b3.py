from lib import *
SIL57=lambda: P("most","EU WES 2022-23: 57.5% of construction workers probably exposed to RCS (any level), against 8.4% of all workers. Sector figure.",S('WES',WESLOC_SECT,"exposure to RCS (57.5% vs 8.4%)"))
LEAD19=lambda: P("some","EU WES 2022-23: 19.1% of workers in specialised construction probably exposed to lead (any level). Sector figure.",S('WES',WESLOC_SECT,"lead and inorganic compounds in specialised construction activities (19.1% vs 3.8%)"))
ASB=lambda: P("few","EU WES 2022-23: 6.7% of civil-engineering workers probably exposed to asbestos; AWES construction 4%. Sector figures.",S('WES',WESLOC_SECT,"exposure to asbestos in civil engineering (6.7% vs 1.7%)"))
# ---------- ELECTRICIAN ----------
J='electrician'
tasks=T(("drill-chase","drilling and chasing walls and ceilings","墙面开槽、顶面钻孔"),
("solder-cable","soldering and cable work","焊锡、电缆接头"),
("old-buildings","working in old buildings with asbestos-containing boards","旧建筑内作业(石棉板)"),
("plant-maint","maintenance in plants","工厂设备维护"),
("line-work","outdoor line work","户外线路作业"))
items=[]
items.append(item(J,"Asbestos (all forms)","exposure_sources","T2",ASB(),"past_and_current",[tasks[0],tasks[2],tasks[3]],
 PR(("asbestos insulation boards, sprayed coatings and cement sheets in older buildings and plants","旧建筑、工厂里的石棉保温板、喷涂层、石棉水泥板")),
 "Electricians drill, cut and pull cable through old asbestos-containing boards, ceilings and insulation, which releases fibres.",
 "电工在旧建筑、旧厂房里钻孔、开槽、穿线,碰到含石棉的板材、顶棚和保温层,会释放石棉纤维。",
 "high",
 [X('asb',"Occupational exposures overview","the largest exposed groups are carpenters (36,000 workers exposed), construction trades helpers and labourers (36,000 workers exposed), electricians (21,000 workers exposed)"),
  S('100CASB',"Section 1.5, Williams et al. 2007a","For all other occupations, with the exception of labourers, estimated 8h-TWA exposure estimates were at least 50- to 100-fold less than that of insulators."),
  S('100CASB',"Section 1.5","insulators, pipefitters, boilermakers, masons, welders, sheet-metal workers, millwrights, electricians, carpenters, painters, laborers, and maintenance workers")],
 "Exposure was much lower than for insulators, but electricians are in CAREX Canada's top four groups today. Mainly past in new-build work; still possible in old buildings (Chinese building stock not checked)."))
items.append(item(J,"Silica dust, crystalline (quartz/cristobalite)","task_specific","T2",SIL57(),"current",[tasks[0]],
 PR(("concrete, brick and plaster walls and ceilings","混凝土、砖墙、抹灰墙面和顶面")),
 "Chasing channels and drilling holes in concrete, brick or plaster makes respirable silica dust.",
 "给混凝土、砖墙、抹灰面开槽、打孔会产生含二氧化硅的粉尘。",
 "medium",
 [S('WES',"Table 12","Drilling or making holes in walls (in construction trades): 16% of RCS-exposed workers"),
  S('100CSIL',"Table 1.3, Tjoe-Nij et al. 2003 (Netherlands)","Concrete drillers and grinders 0.42 (5.0) mg/m3 geometric mean respirable crystalline silica")],
 "Sector figure; electricians are not named in IARC or CAREX silica rankings (CAREX names labourers, equipment operators, plasterers, plumbers). Link rests on the task."))
items.append(item(J,"Lead compounds, inorganic","task_specific","T2",LEAD19(),"past_and_current",[tasks[1]],
 PR(("lead-containing solder","含铅焊锡")),
 "Soldering cable lugs and joints with lead solder gives off lead fume and contaminates hands.",
 "用含铅焊锡焊接线头、接头会产生含铅烟,也会沾到手上。",
 "low",
 [S('WES',"Table 46","Handling or coming in contact with lead-containing solder: 10% of lead-exposed workers")],
 "Not specific to electricians; lead-free solder is common in new electronics (no source read). Group 2A (stomach cancer, limited)."))
items.append(item(J,"Polychlorinated biphenyls","task_specific","T2",NQ,"mainly_past",[tasks[3]],
 PR(("old transformers and capacitors","旧变压器、电容器")),
 "Repairing or maintaining old equipment that contains PCB oil, such as transformers and capacitors, exposes workers to PCBs.",
 "维修、保养含多氯联苯油的旧设备(变压器、电容器)会接触多氯联苯。",
 "low",
 [S('107',"Section 5.1","Workers may be exposed during manufacturing, repair, use, and disposal of products or equipment containing PCBs.")],
 "IARC names repair of transformers, not electricians as a job; link is by task."))
cni=[("Magnetic fields, extremely low-frequency","IARC 2B rests on childhood leukaemia from residential fields; IARC Vol. 80 finds adult occupational cancer evidence not consistent. Linking it to electricians could mislead; coordinator to decide."),
("Welding fumes","IARC Vol. 118 Table 1.5 shows 36-52% of job periods for 'electrical and electronic equipment mechanics and fitters' (equipment trades, not building electricians) and the category includes soldering fume, which IARC did not evaluate."),
("Creosotes / Pentachlorophenol","Treated utility poles: CAREX Canada names electrical power line and cable workers, a separate job from building electricians. Candidate for a 'line worker' job."),
("Solar radiation","No job-level source; sector-level only and much work is indoors."),
("Cadmium & cadmium compounds","D2 lead for solders; no source read."),
("Engine exhaust, diesel","No source.")]
write(J,ABOUT,{"id":"electrician","name":{"en":"Electrician","zh":"电工"}},tasks,items,cni)

# ---------- PLUMBER / PIPEFITTER ----------
J='plumber-pipefitter'
tasks=T(("cut-thread","cutting and threading pipes","切割套丝管道"),
("solder-weld","soldering, brazing and welding joints","钎焊、焊接管道"),
("remove-lagging","removing old lagging and boilers","拆除旧保温、锅炉"),
("drilling","drilling through walls","墙体钻孔"),
("solvent-cement","using solvent cements","使用PVC胶"))
items=[]
items.append(item(J,"Asbestos (all forms)","exposure_sources","T2",ASB(),"past_and_current",[tasks[2],tasks[3]],
 PR(("asbestos lagging and insulation on pipes and boilers","管道、锅炉的石棉保温层")),
 "Plumbers and pipefitters strip, cut or work around old asbestos lagging on pipes, boilers and ducts.",
 "管工、水暖工拆除、切割或在旁边作业旧的石棉保温层(管道、锅炉)时会接触石棉。",
 "high",
 [X('asb',"Occupational Exposures overview","in the same or similar occupational groups as we did in the 1970s (i.e. construction workers, plumbers and pipefitters)"),
  S('100CASB',"Section 2 (ovarian cancer, Pukkala et al. 2009)","plumbers, a group with known occupational exposure to asbestos"),
  S('100CASB',"Section 1.5, Williams et al. 2007a","insulators, pipefitters, boilermakers, masons, welders, sheet-metal workers, millwrights, electricians, carpenters, painters, laborers, and maintenance workers")],
 "Exposure was highest in the past (pipe lagging); today mostly when disturbing old installations. Plumbers are not a CAREX Canada top-four group for asbestos today but the profile names them historically."))
items.append(item(J,"Lead compounds, inorganic","exposure_sources","T2",LEAD19(),"past_and_current",[tasks[1],tasks[0]],
 PR(("lead pipes","铅管"),("lead-containing solder","含铅焊锡")),
 "Plumbing work with lead pipes and lead solder exposes workers to lead dust and fume.",
 "接旧铅管、用含铅焊锡做管道接头时会接触铅尘和铅烟。",
 "high",
 [S('WES',"Table 46","Doing plumbing work (in construction trades): 18% of lead-exposed workers"),
  X('lead',"Occupational exposures","Other large occupational groups (especially for men) are auto mechanics (31,000 workers exposed), plumbers (26,000 workers exposed)")],
 "Group 2A (stomach cancer, limited). Lead-free solder now common (not sourced here)."))
items.append(item(J,"Welding fumes","task_specific","T2",
 P("not_quantified","IARC Vol. 118 Table 1.5 reports 37% (ECRHS II) and 28% (CANJEM) of job periods of 'building workers (frame and finisher)' with welding fumes, but plumbers are not reported separately.",S('118',"Table 1.5, row 'Building workers (frame and finisher)'")),
 "current",[tasks[1]],PR(("steel, copper and brass pipe joints","钢管、铜管、黄铜管接头")),
 "Welding or brazing pipe joints puts metal fume into the air breathed.",
 "焊接、钎焊管道接头时会吸入金属烟尘。",
 "medium",
 [S('118',"Section 1.1.5","job titles judged by study authors to involve welding tasks, for example plumbers and sheet metal workers"),
  X('weld',"Occupational exposures","The largest occupational groups exposed to welding fumes are welders and related machine operators, construction trades helpers and labourers"),
  S('WES',"Table 46","Welding, cutting or brazing brass or bronze, lead or lead alloys: 10% of lead-exposed workers")],
 "Group 1 welding fumes (lung). Brazing and soldering fume were not separately evaluated; only 'welding fumes'."))
items.append(item(J,"Silica dust, crystalline (quartz/cristobalite)","task_specific","T2",SIL57(),"current",[tasks[3]],
 PR(("concrete, brick and plaster walls and floors","混凝土、砖墙、抹灰墙面和地面")),
 "Drilling and chasing through concrete and masonry for pipes makes respirable silica dust.",
 "为走管在混凝土、砖墙上钻孔、开槽会产生含二氧化硅的粉尘。",
 "high",
 [X('sil',"Prevalence estimate","plumbers (24,000 workers exposed)"),
  S('WES',"Table 12","Drilling or making holes in walls (in construction trades): 16% of RCS-exposed workers")],
 "Plumbers are the fourth-largest exposed group in CAREX Canada."))
cni=[("Cadmium & cadmium compounds","Legacy solders: no source read."),
("Chromium(VI) compounds","Stainless steel pipe welding is covered by welding fumes; no separate source."),
("UV emissions from welding","IARC Group 1 (eye melanoma) for arc welding; no data for plumbers."),
("Solvent cements (PVC glue)","Constituents such as tetrahydrofuran and cyclohexanone are not in the explorer (cyclohexanone IARC 3); the D2 'solvent cements' task has no explorer agent."),
("Solar radiation","No job-level source."),
("Engine exhaust, diesel","No source.")]
write(J,ABOUT,{"id":"plumber-pipefitter","name":{"en":"Plumber and pipefitter","zh":"管工、水暖工"}},tasks,items,cni)

# ---------- CARPENTER / JOINER ----------
J='carpenter-joiner'
tasks=T(("saw-plane-sand","sawing, planing and sanding wood","锯、刨、打磨木材"),
("cut-boards","cutting wood-based boards (MDF, particleboard, plywood)","切割密度板、刨花板、胶合板"),
("glue-fix","gluing, varnishing and fixing","涂胶、刷清漆、安装"),
("install","installing flooring and cabinets on site","铺地板、装柜"),
("treated-wood","working with preserved or treated wood","处理或使用防腐木"))
items=[]
items.append(item(J,"Carpentry and joinery","iarc_occupation","T1",NQ,"past_and_current",tasks,
 PR(("hardwood and softwood","硬木、软木"),("impregnated (preserved) wood","防腐处理木材")),
 "IARC found limited evidence that working as a carpenter or joiner is linked to nose and sinus cancer, and could not separate wood dust from the many other chemicals carpenters handle.",
 "国际癌症研究机构认为,木工、细木工这个工种与鼻腔、鼻窦癌有关联,证据有限,而且分不清是木粉尘还是木工接触的其他化学品造成的。",
 "high",
 [S('S7CARP',"Carpentry and joinery (Group 2B), summary","Carpenters and joiners usually work with impregnated wood, use a variety of types of wood and are exposed to many chemicals used in carpentry")],
 "1987 evaluation (Suppl. 7), Group 2B; it has not been updated. Wood dust itself is Group 1 (separate link)."))
items.append(item(J,"Wood dust","exposure_sources","T2",
 P("most","WOODEX (EU, 2000-03): 71% of workers in manufacture of joinery exposed to wood dust; 9% of all construction workers (1.2 million of 13 million). WES 2022-23: 11.5% in construction. Carpenters work in both settings, so no single share applies.",S('100CWOOD',"Table 1.2 (WOODEX)","Manufacture of joinery 472000 employed, 330000 exposed (71%); Construction 13 million, 1.2 million (9%)")),
 "current",[tasks[0],tasks[1],tasks[3]],
 PR(("particleboard, plywood and other wood boards","刨花板、胶合板等板材"),("hardwood","硬木")),
 "Sawing, planing and especially sanding wood makes inhalable dust; carpenters on building projects measured on average several mg/m3 indoors.",
 "锯、刨,尤其是打磨木材会产生木粉尘;施工现场木工在室内测到的粉尘浓度平均有几毫克每立方米。",
 "high",
 [S('100CWOOD',"Section 1.2.1","The highest exposure levels were estimated to occur in the construction sector and furniture industry."),
  S('100CWOOD',"Table 1.3 (Spee et al. 2007, Netherlands building projects)","Carpenters overall 3.3 (GSD 2.1); working indoors 5.2 mg/m3 (inhalable wood dust, geometric/arithmetic means)"),
  X('wood',"Occupational exposures overview","The largest occupational group exposed to wood dust are carpenters.")],
 "Band 'most' rests on the joinery-manufacture figure; the construction sector share (9%) includes many non-wood trades, so it understates carpenters. Reviewer to confirm which to show. Wood dust: Group 1 (nasal cavity and sinus, nasopharynx)."))
items.append(item(J,"Formaldehyde","task_specific","T2",
 P("some","AWES 2011-12 (Australia), construction industry: 15% of respondents probably exposed to formaldehyde. Sector figure.",AW("Industry table, construction industry: Formaldehyde 15%")),
 "past_and_current",[tasks[1],tasks[2],tasks[3]],
 PR(("particleboard, plywood and other resin-bonded boards","刨花板、胶合板等胶合板材"),("floor varnishes","地板清漆")),
 "Resin-bonded wood boards and some floor varnishes release formaldehyde when cut, sanded or applied.",
 "用树脂胶的板材,以及某些地板清漆,在锯切、打磨、涂刷时会释放甲醛。",
 "medium",
 [S('100CWOOD',"Section 1.2","Many of them also varnish wooden floors with solvent- or water-based varnishes, some of which may release formaldehyde."),
  S('100F29',"Section 1.2","were measured in the past during varnishing of furniture and wooden floors")],
 "The highest continuous values cited by IARC were measured in the past (2-5 ppm)."))
items.append(item(J,"Asbestos (all forms)","exposure_sources","T2",ASB(),"past_and_current",[tasks[3]],
 PR(("asbestos-containing boards, ceilings and cement sheets in older buildings","旧建筑里的石棉板、顶棚、石棉水泥板")),
 "Carpenters cut, drill and take out old asbestos-containing boards and sheets when fitting out or refurbishing old buildings.",
 "木工在旧建筑里改造、拆装时,会切割、钻孔、拆除含石棉的板材。",
 "high",
 [X('asb',"Occupational exposures overview","the largest exposed groups are carpenters (36,000 workers exposed), construction trades helpers and labourers (36,000 workers exposed)"),
  S('100CWOOD',"Section 1.2","Construction woodworkers may be exposed to asbestos and silica in their work environment.")],
 "Carpenters are the largest exposed group for asbestos in CAREX Canada."))
items.append(item(J,"Silica dust, crystalline (quartz/cristobalite)","task_specific","T2",SIL57(),"current",[tasks[3]],
 PR(("concrete, brick and plaster","混凝土、砖、抹灰层")),
 "Drilling or cutting into concrete and masonry while fixing frames and fittings makes silica dust.",
 "安装框架、配件时在混凝土、砖墙上钻孔、切割会产生含二氧化硅的粉尘。",
 "medium",
 [S('100CWOOD',"Section 1.2","Construction woodworkers may be exposed to asbestos and silica in their work environment."),
  S('WES',"Table 12","Drilling or making holes in walls (in construction trades): 16% of RCS-exposed workers")],
 "Sector figure, not carpenter-specific."))
items.append(item(J,"Pentachlorophenol","task_specific","T2",NQ,"mainly_past",[tasks[4]],
 PR(("pentachlorophenol-treated wood and wood preservatives","五氯酚处理的木材、木材防腐剂")),
 "Handling wood treated with pentachlorophenol preservatives can lead to uptake through the skin and air; IARC lists it among exposures of wood workers.",
 "接触用五氯酚处理的防腐木,可经皮肤和空气吸收。",
 "low",
 [S('117PCP',"Section 1.4, Table 1.2 (biomonitoring)","Furniture joiners 61, mean plasma 0.2 mmol/L (Jones et al. 1986)")],
 "One 1986 biomonitoring study in furniture joiners; period assumed past as PCP use has fallen (not sourced here). Group 1 (NHL, myeloma)."))
items.append(item(J,"Solar radiation","exposure_sources","T2",
 P("most","AWES 2011-12 (Australia), construction industry: 86% of respondents probably exposed to solar UV. Sector figure.",AW("Industry table, construction industry: Solar UV 86%")),
 "current",[tasks[3]],PR(),
 "Construction carpenters work outdoors on frames, roofs and decking.",
 "工地木工做框架、屋架、露台时在户外干活,会受日晒。",
 "low",
 [S('100D',"Section 1 (exposure)","the annual solar exposure dose for outdoor workers is typically around 250 times the MED"),
  S('100CWOOD',"Table 1.3 (Spee et al. 2007)","working outdoors 2.2 (mg/m3 wood dust, carpenters on building projects)")],
 "Sector-level only; joinery workshop carpenters have none."))
cni=[("Creosotes","Treated timber; no carpenter-specific exposure source read."),
("Engine exhaust, diesel","No source."),
("Chromium(VI) compounds","Copper-chromium-arsenic impregnated wood in some sawmills (IARC 100C) is a sawmill, not carpenter, exposure."),
("Arsenic & inorganic arsenic compounds","As above (CCA wood in sawmills); no carpenter exposure data."),
("Leather dust","Not relevant.")]
write(J,ABOUT,{"id":"carpenter-joiner","name":{"en":"Carpenter and joiner","zh":"木工、细木工"}},tasks,items,cni)

# ---------- ROAD PAVER ----------
J='road-paver'
tasks=T(("hot-asphalt","laying hot asphalt with paver and screed","摊铺热沥青"),
("raking","hand raking and finishing","人工耙平"),
("rolling","operating rollers","压路"),
("milling","milling and breaking old road","铣刨旧路面"),
("plant","asphalt plant work","沥青搅拌站作业"))
items=[]
items.append(item(J,"Bitumens (hard, mastic asphalt work)","iarc_occupation","T1",
 P("not_quantified","CAREX Canada counts about 22,000 construction helpers and labourers and 15,000 heavy equipment operators exposed to bitumens in Canada (2016); no shares.",X('bit',"Prevalence estimate","construction trades helpers and labourers (22,000 workers exposed), heavy equipment operators (15,000 workers exposed)")),
 "current",[tasks[0],tasks[1],tasks[2],tasks[4]],
 PR(("hot-mix asphalt","热拌沥青混合料"),("mastic asphalt","沥青玛蹄脂")),
 "Paving crews breathe bitumen fume and get hot asphalt on the skin; exposure is lower than for roofers and mastic-asphalt workers.",
 "摊铺队伍会吸入沥青烟,皮肤也会接触热沥青;接触量比屋面工和浇筑沥青玛蹄脂的工人低。",
 "medium",
 [S('103',"Section 6.4 Overall evaluation","Occupational exposures to straight-run bitumens and their emissions during road paving are possibly carcinogenic to humans (Group 2B)."),
  S('103',"Section 6.1 Cancer in humans","There is inadequate evidence in humans for the carcinogenicity of occupational exposures to bitumens and bitumen emissions during road paving."),
  S('103',"Section 1.4 (synopsis)","exposures have decreased by a factor of two to three each decade since 1970")],
 "PROXY ENTRY: the explorer has no entry for 'straight-run bitumens, road paving' (Group 2B, inadequate human evidence). The nearest explorer agent, hard bitumens in mastic-asphalt work (2B, limited evidence), is shown. The explorer's listed cancers (upper aerodigestive tract, lung, limited) belong to roofing/mastic evaluation, not to paving. Owner decision: add a road-paving agent or word this link carefully."))
items.append(item(J,"Coal-tar pitch","iarc_occupation","T1",NQ,"mainly_past",[tasks[0],tasks[3]],
 PR(("coal-tar binder in old road surfaces and recycled coal-tar asphalt","旧路面的煤焦油沥青和含煤焦油的再生沥青")),
 "Coal tar was used for paving in many countries and can still turn up in old asphalt that is milled or recycled.",
 "很多国家过去用煤焦油铺路,铣刨、回收旧沥青路面时仍可能遇到含煤焦油的沥青。",
 "high",
 [S('100F17',"Section 5 (Evaluation)","There is sufficient evidence in humans for the carcinogenicity of coal-tar pitch as encountered in paving and roofing."),
  S('100F17',"Section 1.2(b) Paving","workers in road paving have continued to be exposed to this substance due to the use of recycled coal-tar asphalt in some countries"),
  S('103',"Section 1.4(c) Coexposures","exposure to benzo[a]pyrene by inhalation among road pavers was estimated to be a factor of five higher when coal tar was present")],
 "Coal-tar paving stopped in Europe/US decades ago (e.g. Switzerland 1991); current exposure depends on recycled material. China not checked."))
items.append(item(J,"Engine exhaust, diesel","exposure_sources","T2",
 P("some","AWES 2011-12 (Australia), construction industry: 37% of respondents probably exposed to diesel exhaust. Sector figure.",AW("Industry table, construction industry: Diesel engine exhaust 37%")),
 "current",[tasks[0],tasks[2],tasks[3]],PR(),
 "Paving machines, rollers, milling machines and lorries run on diesel and paving crews work next to them.",
 "摊铺机、压路机、铣刨机、运料车多用柴油,施工人员在旁边作业会吸入尾气。",
 "high",
 [S('103',"Section 1.4(c) Coexposures","Road-paving workers are exposed to diesel exhaust because paving machines are usually powered by diesel fuel.")],
 ""))
items.append(item(J,"Silica dust, crystalline (quartz/cristobalite)","task_specific","T2",SIL57(),"current",[tasks[3],tasks[4]],
 PR(("aggregate, sand and old road surface","骨料、砂、旧路面")),
 "Milling old road, preparing the road base and mixing asphalt with sand and stone aggregate release silica dust.",
 "铣刨旧路面、整理路基、用砂石骨料拌沥青都会产生含二氧化硅的粉尘。",
 "medium",
 [S('WES',"Table 12","Ground construction, or preparing road surface for paving: 5%; Road paving and/or sealing: 4%; Mixing asphalt, tarmac or bitumen: 3% of RCS-exposed workers"),
  S('100CSIL',"Table 1.2 (Construction)","Highway and tunnel construction")],
 ""))
items.append(item(J,"Solar radiation","exposure_sources","T2",
 P("most","AWES 2011-12 (Australia), construction industry: 86% of respondents probably exposed to solar UV. Sector figure.",AW("Industry table, construction industry: Solar UV 86%")),
 "current",[tasks[0],tasks[1],tasks[2]],PR(),
 "Paving crews work in the open all day, often on a reflective road surface.",
 "道路施工人员整天在露天作业,路面还会反光。",
 "medium",
 [S('100D',"Section 1 (exposure)","the annual solar exposure dose for outdoor workers is typically around 250 times the MED"),
  X('sol',"Quick summary / occupational exposures","The largest occupational groups exposed are construction trades helpers and labourers, farmers and farm managers")],
 "No road-paver-specific figure."))
items.append(item(J,"Lead compounds, inorganic","task_specific","T2",LEAD19(),"mainly_past",[tasks[3]],
 PR(("lead-based road marking paint","含铅路面标线漆")),
 "Removing old lead-based road markings can release lead dust.",
 "清除旧的含铅路面标线会产生含铅粉尘。",
 "low",
 [S('WES',"Table 46","Removing lead-based road markings (in jobs related to road construction and maintenance): 3% of lead-exposed workers")],
 "Small share; Group 2A (stomach cancer, limited)."))
cni=[("Night shift work","Road works are often at night, but no source read on paving crews."),
("Benzo[a]pyrene / PAHs","Not an explorer agent; covered by coal-tar pitch and bitumen."),
("Asbestos (all forms)","Asbestos-cement pipes in roadworks: no source."),
("Welding fumes","No source for paving crews.")]
write(J,ABOUT,{"id":"road-paver","name":{"en":"Road paver and asphalt worker","zh":"沥青铺路工、道路施工工"}},tasks,items,cni)
