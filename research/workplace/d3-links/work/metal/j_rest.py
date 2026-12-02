from common import *
NQ="not_quantified"
# ---------- electroplater
JOB="electroplater"
T={"chrome-plating":("chrome plating baths","镀铬槽作业"),"nickel-plating":("nickel plating","镀镍"),
"pickling-acid":("pickling in acids","酸洗"),"anodising":("anodising aluminium","铝阳极氧化"),
"blasting-polishing":("sandblasting and polishing before plating","镀前喷砂、抛光"),
"other-plating":("cadmium and other metal plating","镀镉及其他电镀"),"degreasing":("degreasing parts before plating","镀前除油脱脂")}
items=[]
items.append(link(JOB,T,"Chromium(VI) compounds","task_specific","T2",NQ,"No share given.",
 S("c9","Section 1.4 occupational exposure","chromium trioxide during chrome plating"),
 "past_and_current",["chrome-plating"],[("chromic acid (chromium trioxide) plating solutions","铬酸（三氧化铬）镀液")],
 "Gas bubbling off chrome baths carries a mist of chromic acid that is breathed in and settles on skin.",
 "镀铬槽冒泡时带出铬酸雾，被吸入，也沾在皮肤上。","high",
 [S("c9","Section 1.4","Industries and processes in which exposure to chromium (VI) occurs include: production, use and welding of chromium-containing metals and alloys (e.g. stainless steels, high-chromium steels); electroplating"),
  S("x_cr","Description","leather tanning and metal finishing (chrome plating)"),
  S("p26656300","Abstract (chrome plating workers; blood chromium higher than controls)","The blood Cr ion concentration and micronucleus frequency of the Cr-exposed group were higher than those of the control group")],
 "T3 study: country not confirmed from abstract."))
items.append(link(JOB,T,"Nickel compounds","task_specific","T2",NQ,"No share given.",
 S("x_ni","Occupational Exposures Overview","Occupations that involve producing nickel alloy and stainless steel, welding, electroplating, grinding, and cutting operations may be exposed as well"),
 "past_and_current",["nickel-plating"],[("nickel salt plating solutions","镍盐镀液")],
 "Nickel plating baths and the neutralising of nickel solutions give nickel mist and splashes.","镀镍槽和镍液处理会产生镍雾和溅液。","medium",
 [S("c10","Section 1.3.4 Nickel salts","Nickel acetate is used in electroplating")],""))
items.append(link(JOB,T,"Acid mists, strong inorganic","task_specific","T2",NQ,"No share given. CAREX (EU 1990-93) estimates 67,800 workers exposed in fabricated metal products manufacture.",
 S("f33","Section 1.2.1","pickling and other acid treatment of metals"),
 "past_and_current",["pickling-acid"],[("sulfuric acid pickling baths","硫酸酸洗槽")],
 "Mist rises from pickling tanks when hydrogen and steam leave the acid surface.","酸洗槽里氢气和蒸汽冒出，带出酸雾。","high",
 [S("f33","Section 1.2.1 and Table 1.1 (CAREX EU)","mist may escape from tanks filled with acid")],
 "Cancer: larynx (established), lung (suspected). Sector figure in basis is not a share of workers."))
items.append(link(JOB,T,"Cadmium & cadmium compounds","task_specific","T2",NQ,"No share given.",
 S("c8","Section 1.4","mechanical plating"),
 "past_and_current",["other-plating"],[("cadmium plating","镀镉")],
 "Cadmium plating handles cadmium salts and parts coated with cadmium.","镀镉时接触镉盐和镀了镉的零件。","medium",
 [S("c8","Section 1.4","coatings and plating, 7%"),S("x_cd","Description","coatings and plating")],"Cadmium use in plating has fallen in the EU."))
items.append(link(JOB,T,"Trichloroethylene","task_specific","T2",NQ,"No share given.",
 S("v106tce","Section 1.2.2","before final surface treatments, such as galvanizing, electroplating"),
 "past_and_current",["degreasing"],[("degreasing solvents","除油脱脂溶剂")],
 "Parts are degreased in solvent before plating.","镀前用溶剂给零件除油。","medium",
 [S("v106tce","Section 1.2.2","before final surface treatments")],""))
items.append(link(JOB,T,"Silica dust, crystalline (quartz/cristobalite)","task_specific","T2",NQ,"No share given.",
 S("c14","Section 1.4","sandblasting of metal surfaces"),
 "past_and_current",["blasting-polishing"],[("silica sand blasting abrasive","石英砂喷砂磨料")],
 "Blasting parts before plating can create silica dust when the abrasive contains sand.","镀前喷砂时若磨料含石英砂，会产生硅尘。","low",
 [S("wes","Section 3.3.2","sandblasting of metal surfaces")],"Depends on abrasive used."))
cons=[{"agent":"Arsenic & inorganic arsenic compounds","reason":"Preliminary lead (some baths) had no source in IARC Vol. 100C."},
 {"agent":"Cobalt (not in explorer)","reason":"Electroplating use (Vol. 131) but cobalt without tungsten carbide is not an explorer agent."},
 {"agent":"Nitrate/Lead","reason":"No plating-specific source read for lead anodes."}]
write_job(JOB,ABOUT%JOB,{"en":"Electroplater and metal finisher","zh":"电镀工、表面处理工"},T,items,cons)

# ---------- aluminium
JOB="aluminium-smelter"
T={"pot-tending":("tending electrolytic pots","电解槽作业"),"anode-making-baking":("anode making and baking","阳极制造焙烧"),
"tapping-casting":("tapping and casting metal","出铝铸造"),"pitch-handling":("carbon (pitch) handling","沥青炭素料处理"),
"pot-relining":("pot relining","电解槽大修")}
items=[]
items.append(link(JOB,T,"Aluminium production","iarc_occupation","T1",NQ,"No share given; IARC evaluated the industry itself.",
 S("f22","Section 5 Evaluation","Occupational exposures during aluminium production are carcinogenic to humans (Group 1)"),
 "past_and_current",list(T),[("coal-tar pitch and petroleum coke anode paste","煤沥青、石油焦阳极糊")],
 "Pot-room and anode-plant air carries tar fumes and dust (PAHs), with fluorides and sulfur dioxide.","电解车间和阳极车间的空气里有焦油烟和粉尘（多环芳烃），还有氟化物、二氧化硫。","high",
 [S("f22","Section 5 Evaluation","Occupational exposures during aluminium production cause cancer of bladder, and of the lung"),
  S("f22","Section 1.3 Human exposure","Workers in aluminium production are primarily exposed to polycyclic aromatic hydro")],
 "Cancers: lung, bladder. Exposures fell over time but not equally in all plants."))
items.append(link(JOB,T,"Carbon electrode manufacture","iarc_occupation","T1",NQ,"No share given; IARC evaluated the industry itself.",
 S("v92","Section 5 summary, carbon electrode manufacture","A study of carbon electrode workers in China showed an excess risk for lung cancer"),
 "past_and_current",["anode-making-baking","pitch-handling"],[("coal-tar pitch binder","煤沥青黏结剂")],
 "Anode making mixes and bakes coke with coal-tar pitch, releasing tar vapour.","制造阳极时把焦炭与煤沥青混合、焙烧，放出焦油蒸气。","high",
 [S("f22","Section 1.3 (anode manufacturing)","in anode-manufacturing for the aluminium industry")],"Group 2A; lung cancer limited. Includes Chinese study."))
items.append(link(JOB,T,"Coal-tar pitch","task_specific","T2",NQ,"No share given.",
 S("f22","Section 1.2 Manufacturing processes","Pre-baked anodes are produced by moulding petroleum coke and coal-tar pitch binder"),
 "past_and_current",["anode-making-baking","pitch-handling"],[("coal-tar pitch binder and Soderberg paste","煤沥青、自焙阳极糊")],
 "Pitch binder is handled hot in anode making and given off as fume when anodes bake or the paste is added to pots.","阳极制造中热沥青黏结剂挥发出烟，自焙阳极糊加入电解槽时也冒烟。","high",
 [S("f17","Section 1.2.1","Coal-tar pitch is used in electrode manufacture, roofing and paving")],"Cancer: lung, bladder (limited)."))
items.append(link(JOB,T,"Asbestos (all forms)","task_specific","T2",NQ,"No share given.",
 S("f22","Section 1.3","asbestos; extreme heat"),
 "mainly_past",["pot-relining"],[("asbestos insulation and refractory materials","石棉保温、耐火材料")],
 "Old pot linings and insulation could contain asbestos.","旧的电解槽内衬和保温材料可能含石棉。","low",
 [S("f22","Section 1.3","Other potential exposures in these occupational settings include")],"Only a list entry; low confidence."))
cons=[{"agent":"Nickel compounds / Chromium(VI)","reason":"Vol. 100F says only 'various trace metals such as vanadium, chromium and nickel'; no valence or data."},
 {"agent":"Benzo[a]pyrene (not in explorer)","reason":"Main PAH marker; not an explorer agent. Batch summary."}]
write_job(JOB,ABOUT%JOB,{"en":"Aluminium smelter worker","zh":"电解铝工"},T,items,cons)

# ---------- coke steel
JOB="coke-steel-worker"
T={"coke-oven-charging-pushing":("charging and pushing coke ovens","装煤推焦"),"quenching-coke":("quenching coke","熄焦"),
"tar-byproduct-plant":("tar and by-product plant work","化产回收（焦油）"),"blast-furnace-steelmaking-tapping":("blast furnace and steelmaking tapping","高炉出铁炼钢出钢"),
"rolling-finishing":("rolling, pickling and finishing steel","轧钢、酸洗、精整")}
items=[]
items.append(link(JOB,T,"Coke production","iarc_occupation","T1",NQ,"No share given; IARC evaluated the industry itself.",
 S("f18","Section 5 Evaluation","Coke production is carcinogenic to humans (Group 1)"),
 "past_and_current",["coke-oven-charging-pushing","quenching-coke","tar-byproduct-plant"],[("coke-oven gas, coal tar","焦炉煤气、煤焦油")],
 "Emissions from oven doors, charging and pushing carry PAHs; topside workers are most exposed.","装煤、推焦、炉门冒出的烟气含多环芳烃，炉顶工人接触最多。","high",
 [S("f18","Section 1.2 Human exposure","Coke-oven workers are primarily exposed to polycyclic aromatic hydrocarbons"),
  S("f18","Table 1.1 (includes Chinese coke-oven studies, Liu 2006, Yang 2007)",None),
  S("p16675419","Abstract (47 coke oven workers, northern China)","exposure to COEs had the highest odds ratio among variables analyzed")],
 "Cancer: lung. Steelmaking itself is not covered by this evaluation."))
items.append(link(JOB,T,"Coal-tar distillation","task_specific","T2",NQ,"No share given.",
 S("f16","Section 1.1","The part of coke-oven tar that is normally distillable at atmospheric pressure boils at up to"),
 "past_and_current",["tar-byproduct-plant"],[("coal tar and pitch","煤焦油、沥青")],
 "Tar from the ovens is processed in the by-product plant, where tar vapours and pitch are handled.","焦炉焦油在化产车间处理，会接触焦油蒸气和沥青。","low",
 [S("f16","Section 5 Evaluation","cause cancer of the skin")],"IARC evaluated tar distillers as an industry; whether coke-plant by-product work equals that is not established, so T2 low."))
items.append(link(JOB,T,"Chromium(VI) compounds","task_specific","T2",NQ,"No share given.",
 S("c9","Section 1.4","alkaline chromates during steel smelting and welding"),
 "past_and_current",["blast-furnace-steelmaking-tapping"],[("stainless and alloy steel melts","不锈钢、合金钢钢水")],
 "Melting and tapping alloy steel gives chromium VI in fume.","炼钢、出钢（特别是合金钢）时烟尘中含六价铬。","medium",
 [S("c9","Section 1.4","production, use and welding of chromium-containing metals and alloys")],""))
items.append(link(JOB,T,"Silica dust, crystalline (quartz/cristobalite)","task_specific","T2",NQ,"No share given. CAREX (EU) lists 68,000 workers potentially exposed in iron and steel basic industries.",
 S("c14","Section 1.4","‘iron and steel basic industries’ (n = 68000)"),
 "past_and_current",["blast-furnace-steelmaking-tapping","coke-oven-charging-pushing"],[("refractory bricks and linings","耐火砖、炉衬")],
 "Refractory linings are broken out and repaired around furnaces and ovens, giving silica dust.","拆修炉衬、耐火砖时产生硅尘。","medium",
 [S("f18","Section 1.2","may be exposed to a large number of compounds, including asbestos, silica, amines, arsenic, cadmium, lead, nickel")],""))
items.append(link(JOB,T,"Acid mists, strong inorganic","task_specific","T2",NQ,"No share given. CAREX (EU) lists 37,100 workers exposed in iron and steel basic industries.",
 S("f33","Section 1.2.1","pickling and other acid treatment of metals"),
 "past_and_current",["rolling-finishing"],[("sulfuric acid pickling baths","硫酸酸洗槽")],
 "Mist rises from acid pickling tanks in steel finishing lines.","钢材酸洗槽冒出酸雾。","medium",
 [S("f33","Section 1.2.1","a trend in the steel industry to use hydrochloric acid instead of sulfuric acid")],"Trend to hydrochloric acid reduces sulfuric mist."))
items.append(link(JOB,T,"Asbestos (all forms)","task_specific","T2",NQ,"No share given.",
 S("f18","Section 1.2","including asbestos, silica, amines"),
 "mainly_past",["coke-oven-charging-pushing"],[],
 "Old oven insulation could contain asbestos.","旧炉体保温材料可能含石棉。","low",
 [S("f18","Section 1.2","including asbestos, silica, amines")],"List entry only."))
cons=[{"agent":"Iron and steel founding","reason":"Applies to foundries; steelmaking and rolling not evaluated as such (see foundry job)."},
 {"agent":"Benzene","reason":"Benzene is recovered as a by-product (Vol. 100F-18 1.1) but no exposure data read."},
 {"agent":"Arsenic, Cadmium, Lead, Nickel","reason":"Only a generic list in Vol. 100F-18 1.2."},
 {"agent":"Coal gasification","reason":"Different industry."}]
write_job(JOB,ABOUT%JOB,{"en":"Coke-oven and steel-plant worker","zh":"焦化工、炼铁炼钢工"},T,items,cons)

# ---------- battery
JOB="battery-worker"
T={"paste-form-plates":("pasting and forming lead plates","涂板化成"),"cast-grids":("casting lead grids","铅栅铸造"),
"break-smelt-scrap":("breaking and smelting scrap batteries","破碎熔炼废电池"),"dismantle-electronics":("manual dismantling of electronics","手工拆解电子产品"),
"sort-scrap":("sorting scrap","分拣废料"),"nicd-cells":("making nickel-cadmium or nickel-metal-hydride cells","镍镉、镍氢电池制造")}
WESQ=lambda n: S("wes","Section 4.1.1 Economic activity, waste collection, treatment and disposal and material recovery",n)
wsrc=S("wes","Section 4.1.1",
 "cobalt (13.7% vs 1.0%), cadmium (13.6% vs 1.6%) and nickel (14.0% vs 2.3%)")
items=[]
items.append(link(JOB,T,"Lead compounds, inorganic","exposure_sources","T2",NQ,"No share given.",
 S("v87","Section 1.4.3 Occupational exposure","battery manufacturing plants"),
 "past_and_current",["paste-form-plates","cast-grids","break-smelt-scrap"],[("lead-acid battery paste, grids and scrap batteries","铅酸电池铅膏、铅栅、废电池")],
 "Lead dust and fume come from paste mixing, grid casting and smelting scrap.","混铅膏、铸铅栅、熔炼废电池时产生铅尘、铅烟。","high",
 [S("v87","Section 1.2.5 Secondary lead production","Much of the secondary lead comes from lead batteries"),
  S("x_pb","Occupational Exposures Overview","battery production or recycling"),
  S("p22539657","Abstract (Chinese battery plant, 144 workers)","144 battery plant workers"),
  S("p9580401","Abstract (LMIC battery factories, 18 studies)","the mean pooled blood lead level of workers was 37.996")],
 "Stomach cancer evidence limited (2A)."))
items.append(link(JOB,T,"Cadmium & cadmium compounds","task_specific","T2","some",
 "EU-OSHA WES 2022-23, sector waste collection, treatment and disposal and material recovery: 13.6% of workers probably exposed to cadmium (1.6% of all workers). Sector figure, not battery-specific; Ni-Cd manufacture is not covered.",
 wsrc,"past_and_current",["nicd-cells","dismantle-electronics","sort-scrap"],[("nickel-cadmium batteries","镍镉电池"),("circuit boards","电路板")],
 "Cadmium oxide dust arises in making Ni-Cd cells, and cadmium in scrap electronics is released when it is dismantled.","制造镍镉电池有氧化镉粉尘；拆解电子废料时，里面的镉也会释放出来。","high",
 [S("c8","Section 1.4 (a) Battery manufacture","Zhang et al. (2002) investigated the renal damage of cadmium-exposed workers in an Ni–Cd battery factory in the People’s Republic of China"),
  S("c8","Section 1.4","Ni–Cd battery manufacture"),
  S("wes","Section 3.8.2 and Table 40","The recycling of e-waste can also result in exposure (9%)")],"",level="sector"))
items.append(link(JOB,T,"Nickel compounds","task_specific","T2","some",
 "EU-OSHA WES 2022-23, sector waste collection, treatment and disposal and material recovery: 14.0% probably exposed to nickel (2.3% of all workers). Sector figure.",
 wsrc,"past_and_current",["nicd-cells","dismantle-electronics","sort-scrap"],[("nickel-cadmium and nickel-metal-hydride batteries","镍镉、镍氢电池")],
 "Nickel oxides are handled when cells are made, and nickel from scrap batteries and electronics is released in dismantling and sorting.","制造镍镉、镍氢电池要接触镍的氧化物；拆解、分拣废电池和电子废料时也会释放镍。","medium",
 [S("c10","Section 1.3 Production and use","manufacture of nickel–cadmium (Ni–Cd) batteries, and nickel–metal-hydride batteries"),
  S("x_ni","Description","rechargeable batteries")],"",level="sector"))
items.append(link(JOB,T,"Trivalent antimony","task_specific","T2",NQ,"No share given.",
 S("v131","Section 1.4.2 Occupational exposure","Workers in battery-formation areas in lead storage battery plants may also be exposed to high levels of antimony dust and stibine"),
 "past_and_current",["paste-form-plates","cast-grids"],[("lead-antimony alloys (grids)","铅锑合金（铅栅）")],
 "Antimony from lead alloys and oxide paste is breathed in around grid casting and battery formation.","铅锑合金铅栅铸造和电池化成时，会吸入锑粉尘。","medium",
 [S("v131","Table 1.7 (battery industry, e-waste recycling)",None)],"Lung cancer evidence limited (2A)."))
items.append(link(JOB,T,"Polychlorinated biphenyls","task_specific","T2",NQ,"No share given.",
 S("v107","Section 5 exposure summary","recycling of electronic equipment"),
 "past_and_current",["dismantle-electronics","sort-scrap"],[("old capacitors, transformers and electronic scrap","旧电容器、变压器、电子废料")],
 "Workers dismantling old electronics, capacitors and cables handle PCB-containing parts and dust.","拆解旧电子产品、电容、电缆时会接触含多氯联苯的部件和粉尘。","high",
 [S("p26757157","Abstract (e-waste recycling workers, Southern China)","The median concentrations were 894 ng/g and 2868 ng/g lipid in hair and serum"),
  S("p34365263","Abstract (Chinese e-waste dismantling workers)","dermal absorption of some low-chlorinated congeners was a non-negligible route")],
 "Chinese worker studies support the IARC statement. Melanoma established; breast, NHL suspected."))
items.append(link(JOB,T,"2,3,7,8-TCDD (dioxin)","task_specific","T3",NQ,"No share given.",
 S("p25797584","Abstract (Agbogbloshie, Ghana)","exposure to EWRS activities was the most important determinant for PCDD/F exposure"),
 "current",["dismantle-electronics"],[("cables and circuit boards burned in informal recycling","露天烧线缆、电路板")],
 "Burning cables and boards to get metal makes dioxins that workers breathe.","露天焚烧电线、电路板取金属会产生二噁英，工人会吸入。","medium",
 [S("p25797584","Abstract","indicating a combustion pattern")],"Ghana study (no Chinese worker dioxin study found). Informal recycling only."))
items.append(link(JOB,T,"Acid mists, strong inorganic","task_specific","T2",NQ,"No share given.",
 S("f33","Section 1.2.1","lead batteries"),
 "past_and_current",["paste-form-plates"],[("sulfuric acid battery electrolyte","硫酸电解液")],
 "Forming plates in sulfuric acid baths gives off acid mist.","化成时硫酸槽冒出酸雾。","medium",
 [S("f33","Section 1.2.1","Major industries with exposure to strong inorganic acid mists include")],""))
items.append(link(JOB,T,"Arsenic & inorganic arsenic compounds","task_specific","T2",NQ,"No share given.",
 S("c6","Section 1.3","Elemental arsenic is used in the manufacture of alloys, particularly with lead (e.g. in lead acid batteries)"),
 "past_and_current",["cast-grids","break-smelt-scrap"],[("lead-arsenic alloys","铅砷合金")],
 "Arsenic in lead alloys can come off as fume when grids are cast or scrap is smelted.","铸铅栅、熔炼废电池时，铅合金中的砷可能随烟冒出。","low",
 [S("c6","Section 1.3",None)],"Use only; no measurements."))
cons=[{"agent":"Asbestos (all forms)","reason":"WES waste-sector 10.2% not battery or e-waste specific."},
 {"agent":"Beryllium & beryllium compounds","reason":"Scrap recovery listed in Vol. 100C-7 generally."},
 {"agent":"Cobalt (not in explorer)","reason":"WES waste sector 13.7%; lithium-ion cathodes; not an explorer agent."},
 {"agent":"Tetrabromobisphenol A (not in explorer)","reason":"E-waste flame retardant, Group 2A; not an explorer agent."}]
write_job(JOB,ABOUT%JOB,{"en":"Battery maker and battery or e-waste recycler","zh":"电池制造、废旧电池和电子垃圾回收工"},T,items,cons)
