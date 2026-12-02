from lib import *
SIL57=lambda: P("most","EU WES 2022-23: 57.5% of construction workers probably exposed to RCS (any level), against 8.4% of all workers. Sector figure.",S('WES',WESLOC_SECT,"exposure to RCS (57.5% vs 8.4%)"))
# ------------- ASBESTOS REMOVAL / DEMOLITION -------------
J='asbestos-demolition'
tasks=T(("strip-acm","stripping asbestos-containing materials","清除含石棉材料"),
("demolition","demolition and breaking of walls and floors","拆墙破地"),
("lagging","lagging and insulating pipes and boilers (and removing old lagging)","管道锅炉保温(及拆除旧保温层)"),
("cutting-boards","cutting insulation boards and sheets","切割保温板、板材"),
("waste","bagging and disposing of waste","废料装袋清运"))
items=[]
items.append(item(J,"Asbestos (all forms)","exposure_sources","T2",NQ,"past_and_current",tasks,
 PR(("asbestos insulation, lagging and sprayed coatings","石棉保温层、喷涂石棉"),("asbestos-cement sheets and pipes","石棉水泥板、管")),
 "Breaking out, stripping or cutting old asbestos-containing materials releases fibres that workers breathe; today this mostly happens in maintenance, refurbishment and removal of old buildings.",
 "拆除、清理或切割含石棉的旧材料会释放石棉纤维;现在的接触主要发生在旧建筑的维修、翻新和清除中。",
 "high",
 [S('100CASB',"Section 1.5 (occupational exposure)","current occupational exposures to asbestos primarily occur during maintenance activities or remediation of buildings that contain asbestos"),
  S('100CASB',"Section 1.5, Hagemeyer et al. 2006 (West Germany, historical)","removal of asbestos insulations in the ship repair industry (320 [f/mL])"),
  S('WES',"Table 9 and Table 11","Removal of asbestos-containing materials: 7% of asbestos-exposed workers; control-measure use tabulated in Table 11"),
  X('asb',"Occupational exposures overview","Many of the workers currently expected to be exposed work in the construction sector")],
 "Period: insulation and removal exposures were much higher in 1940-1970 (insulators ~8-9 f/mL median 1940-65, Williams 2007a in IARC 100C), far lower under modern controls. EU asbestos ban 2005 (WES); China not checked here. No prevalence share because the job is defined by the exposure."))
items.append(item(J,"Silica dust, crystalline (quartz/cristobalite)","task_specific","T2",SIL57(),"current",[tasks[1],tasks[3]],
 PR(("concrete, brick, mortar and plaster","混凝土、砖、砂浆、抹灰层")),
 "Breaking concrete, masonry and plaster with hand tools or machines makes respirable silica dust.",
 "破拆混凝土、砖墙、抹灰层会产生可吸入的含二氧化硅粉尘。",
 "high",
 [S('100CSIL',"Table 1.2 (Construction)","Masonry, concrete work, demolition"),
  S('100CSIL',"Table 1.3, Tjoe-Nij et al. 2003 (Netherlands) and Woskie et al. 2002 (USA)","Demolition worker 1.1 (4.0) mg/m3 in one study; 0.14 mg/m3 in another (geometric means, respirable crystalline silica)"),
  S('WES',"Table 12","Demolitions or teardowns (in construction trades): 4% of RCS-exposed workers")],
 "Quote in the second source is a summary of table values, not verbatim."))
items.append(item(J,"Lead compounds, inorganic","task_specific","T2",
 P("some","EU WES 2022-23: 19.1% of workers in specialised construction probably exposed to lead. Sector figure.",S('WES',WESLOC_SECT,"lead and inorganic compounds in specialised construction activities (19.1% vs 3.8%)")),
 "past_and_current",[tasks[1],tasks[3]],PR(("old lead-based paint","旧的含铅漆")),
 "Breaking out or burning off old lead paint, and cutting old lead pipework, put lead dust or fume in the air.",
 "拆除、切割涂有旧含铅漆的构件和旧铅管,会产生含铅粉尘或烟。",
 "medium",
 [S('WES',"Table 46","Stripping old paint that was likely to have been applied before 2001: 5% of lead-exposed workers (sanding, blasting or grinding: 5%)")],
 "Group 2A (stomach cancer, limited)."))
items.append(item(J,"Polychlorinated biphenyls","task_specific","T2",NQ,"mainly_past",[tasks[1]],
 PR(("old sealants and caulks in buildings of the 1960s-70s","60-70年代建筑的旧密封胶、嵌缝胶")),
 "Removing old PCB-containing sealants and materials (abatement) can expose workers to PCBs.",
 "清除含多氯联苯的旧密封胶等材料时,工人会接触多氯联苯。",
 "low",
 [S('107',"Section 5.1","More recent exposures may occur during abatement in construction (up to 120 µg/m3)")],
 "IARC states abatement in construction only; no worker count."))
items.append(item(J,"Engine exhaust, diesel","exposure_sources","T2",
 P("some","AWES 2011-12 (Australia), construction industry: 37% of respondents probably exposed. Sector figure.",AW("Industry table, construction industry: Diesel engine exhaust 37%")),
 "current",[tasks[1],tasks[4]],PR(),
 "Demolition machinery, compressors and lorries run on diesel on site.",
 "拆除机械、空压机、运渣车多用柴油,现场会吸入尾气。",
 "low",
 [S('105',"Section 5.1","construction workers are exposed to levels of elemental carbon of around 10 µg/m3")],
 ""))
items.append(item(J,"Chromium(VI) compounds","task_specific","T2",NQ,"mainly_past",[tasks[1]],
 PR(("chromate paint on old structures","旧构件上的铬酸盐漆")),
 "Removing old chromate paint with abrasive blasting or burning releases chromium(VI).",
 "喷砂或烧除旧的铬酸盐漆层会释放六价铬。",
 "low",
 [S('100CCR',"Section 1.5.2","chromate-paint removal with abrasive blasting")],
 ""))
cni=[("Man-made vitreous fibres (mineral wool, glass wool)","Not in the explorer; IARC Group 3 (not classifiable) per D2 note, not verified here."),
("Welding fumes","Torch cutting of steel structures during demolition: no source."),
("Solar radiation","Much of this work is enclosed or screened; no job-level source."),
("Benzo[a]pyrene / coal tar","Removal of tar-containing roofing is covered under the roofer job.")]
write(J,ABOUT,{"id":"asbestos-demolition","name":{"en":"Asbestos removal, demolition and insulation worker","zh":"石棉拆除、拆房、保温绝热工"}},tasks,items,cni)

# ------------- STONE WORKER -------------
J='stone-worker'
tasks=T(("cut-slabs","dry or wet cutting slabs with saw or angle grinder","干切、湿切石板(切割机、角磨机)"),
("polish-edge","polishing and edging","抛光磨边"),
("drill-chisel","drilling and chiselling","钻孔、凿石"),
("install","installing countertops on site","现场安装台面"),
("clean-up","cleaning the workshop by sweeping or compressed air","扫地、吹灰"))
items=[item(J,"Silica dust, crystalline (quartz/cristobalite)","exposure_sources","T2",
 P("not_quantified","EU WES 2022-23 gives 97.1% probable RCS exposure for the sector 'mining of metal ores or other mining and quarrying' but no figure for stone cutting and finishing; engineered-stone fabrication has no sector figure.",None),
 "past_and_current",tasks,
 PR(("engineered stone (quartz agglomerate) worktops, more than 90% crystalline silica","人造石英石台面(结晶二氧化硅含量90%以上)"),("granite (about 40-50% silica) and other natural stone","花岗岩(二氧化硅约40%-50%)等天然石材"),("marble (under 10% silica)","大理石(二氧化硅低于10%)")),
 "Cutting, grinding, polishing and drilling stone makes fine respirable silica dust, far more with engineered stone, and dry cutting or sweeping and compressed-air cleaning raise it further.",
 "切割、打磨、抛光、钻凿石材会产生很细的可吸入二氧化硅粉尘,人造石英石的粉尘最多;干切、扫地、用压缩空气吹灰会让粉尘更多。",
 "high",
 [S('100CSIL',"Table 1.2 (Quarrying and related milling operations)","monumental stone cutting and abrasive blasting"),
  S('100CSIL',"Section 1.5.2 (CAREX Europe estimate)","Nearly 87% of these workers were employed in ‘construction’ (n = 2080000)"),
  S('FAZIO',"Abstract","composed of over 90% crystalline silica by weight"),
  S('FAZIO',"Section on exposure and controls","exposure to respirable crystalline silica when cutting ES frequently exceeds safe exposure levels"),
  S('WES',"Section 3.3.2, main circumstances paragraph","working with artificial stone (cutting, grinding, etc.)"),
  X('sil',"Overview","Engineered stone contains much higher levels of silica (approximately 90%) compared to other countertop materials like granite (40%) and marble (5%)")],
 "IARC 100C (2012) predates the engineered-stone outbreaks; engineered-stone evidence comes from peer-reviewed reviews (T3). Same agent causes silicosis, not only lung cancer; silicosis outbreaks are reported in Spain, Australia, USA, China (Fazio 2025). Chinese-language reports of rapid silicosis in 人造石英石 workers were found in search results (chinanews, 2026) but could not be opened, so no Chinese source is cited as verified. Band left not_quantified on purpose."),
]
cni=[("Styrene","A review says resin VOCs such as styrene may be produced when engineered-stone slabs are made; no measurements read, so not linked."),
("Formaldehyde","D2 lead 'resin vapours'; no source read."),
("Asbestos (all forms)","No stone-fabrication source; mixed stone cutting mentions asbestos only for contaminated rock."),
("Radon-222 & decay products","Granite workshops: no source read."),
("Engine exhaust, diesel","Quarry sector 97.5% (WES) but that is quarrying, not stone fabrication."),
("Solar radiation","On-site installers work indoors mostly; no job-level source.")]
write(J,ABOUT,{"id":"stone-worker","name":{"en":"Stonemason and stone or engineered-stone cutter","zh":"石材加工工、石匠"}},tasks,items,cni)

# ------------- CONSTRUCTION LABOURER -------------
J='construction-labourer'
tasks=T(("mix-concrete","mixing and pouring concrete and mortar","搅拌、浇筑混凝土砂浆"),
("cut-drill","cutting and drilling concrete and bricks","切割、钻凿混凝土砖墙"),
("carry","loading and carrying materials","搬运材料"),
("clean-site","site clean-up and sweeping dust","清扫工地"),
("outdoors","working outdoors in sun and traffic","户外日晒、车辆尾气"))
items=[]
items.append(item(J,"Silica dust, crystalline (quartz/cristobalite)","exposure_sources","T2",SIL57(),"current",[tasks[0],tasks[1],tasks[3]],
 PR(("concrete, mortar, brick and stone","混凝土、砂浆、砖、石")),
 "Cutting, drilling, mixing and sweeping dusty material on site puts respirable silica in the air labourers breathe.",
 "切割、钻凿、搅拌、清扫工地上的粉尘,工人会吸入含二氧化硅的粉尘。",
 "high",
 [X('sil',"Prevalence estimate","the largest exposed groups are construction trades labourers (133,000 workers exposed)"),
  S('100CSIL',"Table 1.3, Woskie et al. 2002 (USA)","Labourers 0.026 (5.9) mg/m3 geometric mean respirable crystalline silica"),
  S('WES',"Table 12","Drilling or making holes in walls (in construction trades): 16%; Mixing concrete or cement: 13%; sand dust on site: 20% of RCS-exposed workers")],
 "Highest-ranked occupational group in CAREX Canada. Task-level exposures vary widely (dry cutting and grinding highest)."))
items.append(item(J,"Solar radiation","exposure_sources","T2",
 P("most","AWES 2011-12 (Australia), construction industry: 86% of respondents probably exposed to solar UV. Sector figure.",AW("Industry table, construction industry: Solar UV 86%")),
 "current",[tasks[4]],PR(),
 "Labourers work outdoors for most of the day, often next to reflective concrete.",
 "普工大部分时间在户外干活,旁边的混凝土还会反光,日晒时间长。",
 "high",
 [X('sol',"Quick summary / occupational exposures","The largest occupational groups exposed are construction trades helpers and labourers"),
  S('100D',"Section 1 (exposure)","the annual solar exposure dose for outdoor workers is typically around 250 times the MED"),
  S('WES',"Table 1","Working outside during the day in the open: 63% of solar-UV-exposed workers")],
 "WES fieldwork ran September to February, so its solar figures are understated; the sector share used is AWES."))
items.append(item(J,"Engine exhaust, diesel","exposure_sources","T2",
 P("some","AWES 2011-12 (Australia), construction industry: 37% of respondents probably exposed to diesel exhaust. Sector figure.",AW("Industry table, construction industry: Diesel engine exhaust 37%")),
 "current",[tasks[4]],PR(),
 "Excavators, lorries, generators and compressors on site run on diesel, and labourers work beside them.",
 "挖掘机、货车、发电机、空压机多用柴油,普工在旁边干活会吸入尾气。",
 "medium",
 [S('105',"Section 5.1","train crews, construction workers and workers involved in loading and unloading ships are exposed to levels of elemental carbon of around 10 µg/m3"),
  S('105',"Section 5.1","Exposure to diesel engine exhaust occurs in many different occupational settings, including the mining, railroad, construction and transport industries.")],
 "Tunnel construction workers are higher (over 100 µg/m3 elemental carbon)."))
items.append(item(J,"Asbestos (all forms)","exposure_sources","T2",
 P("few","EU WES 2022-23: 6.7% of civil-engineering workers probably exposed (any level). AWES: 4% for construction. Sector figures.",S('WES',WESLOC_SECT,"exposure to asbestos in civil engineering (6.7% vs 1.7%)")),
 "past_and_current",[tasks[1],tasks[3]],PR(("asbestos-containing building materials in older buildings","旧建筑中的含石棉建材")),
 "Labourers disturb old asbestos-containing materials when they break out, clear or sweep up on renovation and demolition sites.",
 "在旧建筑翻新、拆除现场破拆、清理、清扫时,会接触旧的含石棉材料。",
 "high",
 [X('asb',"Occupational exposures overview","the largest exposed groups are carpenters (36,000 workers exposed), construction trades helpers and labourers (36,000 workers exposed), electricians (21,000 workers exposed)"),
  S('100CASB',"Section 1.5, Williams et al. 2007a","estimated 8h-TWA exposure estimates for labourers were approximately one-fifth to one-tenth of those of insulators")],
 "Legacy exposure; Canadian ban 2018 per CAREX page."))
items.append(item(J,"Chromium(VI) compounds","exposure_sources","T2",
 P("some","EU WES 2022-23: 21.4% of workers in construction of buildings and specialised construction probably exposed. AWES: 18%. Sector figures.",S('WES',WESLOC_SECT,"hexavalent chromium (21.4% vs 4.7%)")),
 "current",[tasks[0],tasks[1]],PR(("Portland cement and wet concrete","波特兰水泥、湿混凝土")),
 "Cement can contain chromium(VI), so mixing and handling it exposes labourers.",
 "水泥里可能含六价铬,搅拌、搬运水泥会接触。",
 "medium",
 [S('100CCR',"Section 1.4","an impurity in Portland cement"),
  S('WES',"Section on sector differences","hexavalent chromium (21.4% vs 4.7%)")],
 "WES attributes the chromium(VI) excess to building and specialised construction; the cement route is IARC's, the survey does not say which task."))
items.append(item(J,"Wood dust","exposure_sources","T2",
 P("some","EU WES 2022-23: 11.5% of workers in construction of buildings and specialised construction probably exposed to wood dust; AWES 36%. Sector figures.",S('WES',WESLOC_SECT,"wood dust (11.5% vs 3.2%)")),
 "current",[tasks[2],tasks[3]],PR(),
 "Labourers sweep up, carry and cut formwork and timber on site.",
 "普工在工地清扫、搬运、锯切模板和木料时会吸入木粉尘。",
 "low",
 [S('100CWOOD',"Table 1.2 (WOODEX, EU 2000-03)","The highest exposure levels were estimated to occur in the construction sector and furniture industry."),
  AW("Industry table, construction industry: Wood dust 36%")],
 "No job-level data for labourers; carpenters dominate."))
items.append(item(J,"Lead compounds, inorganic","exposure_sources","T2",
 P("some","EU WES 2022-23: 19.1% of workers in specialised construction probably exposed to lead. Sector figure.",S('WES',WESLOC_SECT,"lead and inorganic compounds in specialised construction activities (19.1% vs 3.8%)")),
 "past_and_current",[tasks[1],tasks[3]],PR(("old lead-based paint","旧的含铅漆")),
 "Breaking out or sweeping old painted surfaces can raise lead dust.",
 "破拆、清扫涂有旧含铅漆的墙面构件会扬起含铅粉尘。",
 "low",
 [S('WES',"Table 46","Stripping old paint that was likely to have been applied before 2001: 5% of lead-exposed workers")],
 "Group 2A (stomach cancer, limited)."))
items.append(item(J,"Welding fumes","task_specific","T2",NQ,"current",[tasks[2],tasks[3]],PR(),
 "Labourers who work beside welders, or help with cutting and welding, breathe the fume.",
 "在电焊工旁边干活,或帮着切割、焊接的普工,会吸入焊接烟尘。",
 "low",
 [X('weld',"Occupational exposures","The largest occupational groups exposed to welding fumes are welders and related machine operators, construction trades helpers and labourers")],
 "Not evaluated as an occupation; share not reported."))
cni=[("Bitumens (hard, mastic asphalt work) / (oxidized, roofing)","CAREX Canada ranks labourers first for bitumen exposure (22,000 workers), but only in asphalt and roofing crews; covered under roofer and road-paver."),
("Coal-tar pitch","As above, helpers on roofing or paving crews."),
("Benzene","AWES 14% for the sector; no job-level source."),
("Formaldehyde","AWES 15% for the sector; no job-level source."),
("Trichloroethylene, Arsenic, Nickel","AWES shows 4-6% in construction, no job-level source."),
("Tobacco, secondhand","AWES lists 59% for construction; this is workplace smoke, not a work-specific agent, and explorer category is lifestyle."),
("Creosotes","CAREX Canada lists construction trades helpers among the largest exposed groups for creosote (treated timber); not read in enough detail to quote counts, candidate for review.")]
write(J,ABOUT,{"id":"construction-labourer","name":{"en":"Construction labourer","zh":"建筑普工、小工"}},tasks,items,cni)
