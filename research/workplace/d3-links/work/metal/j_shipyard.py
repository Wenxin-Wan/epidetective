from common import *
JOB = "shipyard-worker"
T = {
 "welding-cutting-hull": ("welding and cutting hull sections", "船体焊接切割"),
 "blasting-painting": ("blasting and painting hulls and tanks", "船体喷砂涂装"),
 "removing-lagging": ("removing lagging and old insulation", "拆除旧保温"),
 "confined-space-work": ("work in confined spaces (tanks, holds, engine rooms)", "舱室、油舱等密闭空间作业"),
 "outfitting-pipework": ("outfitting and pipework", "舾装、管系安装"),
}
NQ = "not_quantified"
items = []

items.append(link(JOB, T, "Welding fumes", "task_specific", "T2", NQ,
 "No share of shipyard workers given. Vol. 118 reports shipyard fume measurements (Table 1.8) and lists shipbuilding among the industries where welding and flame cutting are done.",
 S("v118", "Table 1.8 (shipyard measurements) and Table 1.2", None),
 "past_and_current", ["welding-cutting-hull", "confined-space-work"],
 [("welding rods and wire", "焊条、焊丝")],
 "Hull sections are welded and flame-cut, often inside tanks and double bottoms where the fume stays in the air.",
 "船体分段焊接、气割，常在舱室、双层底里干，烟尘排不出去，吸入更多。",
 "high",
 [S("v118", "Section 1.3.1 and Table 1.8 (shipyard welders, personal and area samples)", "Welding in confined spaces, air displacement form shielding gas") if False else S("v118", "Section 1.3.1 and Table 1.8 (shipyard welders, personal and area samples)", None),
  S("v118eval", "Section 6.1 Cancer in humans", "Welding fumes cause cancer of the lung"),
  S("x_weld", "General information", "Welding is performed in many industry sectors, including repair, construction, mining and manufacturing.")],
 "Outcome evidence for welding fumes is in welders generally. Work in confined spaces raised urinary chromium and nickel in welders (Vol. 118 1.3.2)."))

items.append(link(JOB, T, "UV emissions from welding", "task_specific", "T2", NQ,
 "No share of shipyard workers given.",
 S("v118", "Section 1.3.5(a) UV", "Unprotected bystanders can also be exposed to UV radiation"),
 "current", ["welding-cutting-hull", "outfitting-pipework"], [],
 "The welding arc gives off ultraviolet light that reaches the eyes and skin of welders and of fitters or helpers working next to them.",
 "电弧发出紫外线，焊工和在旁边干活的装配、辅助工的眼睛和皮肤都会受到照射。",
 "high",
 [S("v118", "Section 1.3.5(a) UV", "welders of all types in all industries are exposed to UV radiation from the welding arc"),
  S("v118eval", "Section 6.1 Cancer in humans", "Ultraviolet radiation from welding causes ocular melanoma")],
 "Cancer: ocular melanoma."))

items.append(link(JOB, T, "Asbestos (all forms)", "task_specific", "T2", NQ,
 "No share of shipyard workers given. Vol. 118: in a NIOSH shipyard cohort, 6% of welders were considered to have had high asbestos exposure.",
 S("v118", "Section 1.3.6 Coexposures (asbestos, solvents)", "6% of welders were considered to have experienced high exposures to asbestos"),
 "mainly_past", ["removing-lagging", "welding-cutting-hull", "outfitting-pipework"],
 [("asbestos insulation and lagging on pipes, boilers and bulkheads", "管道、锅炉、舱壁的石棉保温层"), ("asbestos-containing paints and coatings", "含石棉的油漆涂料")],
 "Ships were insulated with asbestos; tearing out old insulation, or welding and fitting next to it, put the fibres in the air.",
 "船上的保温层用过石棉，拆旧保温层，或在旁边焊接、装配，纤维就会飘到空气中。",
 "high",
 [S("asb", "Section 1.2 Human exposure (Williams et al. 2007b, shipyard and non-shipyard settings)", "Average fibre concentrations in US shipyards were about 2-fold greater"),
  S("asb", "Section 1.2 Human exposure (Germany 1950s-1990)", "removal of asbestos insulations in the ship repair industry (320 [f/ mL])") if False else S("asb", "Section 1.2 Human exposure (Germany 1950s-1990)", None),
  S("v118", "Section 1.3.6 Coexposures (asbestos, solvents)", "it was commonly used as an insulating material in ships"),
  S("f35", "Section 1.1.1(h) Asbestos in paints", "particularly those used in shipyards and on bridges")],
 "Mainly past in new-build yards after bans; no current-exposure source was read for ship repair or ship breaking, where old asbestos may remain aboard (not verified)."))

items.append(link(JOB, T, "Chromium(VI) compounds", "task_specific", "T2", NQ,
 "No share of shipyard workers given. Vol. 118 Table 1.9: shipyard manual metal arc welding of stainless steel, mean chromium VI 140 ug/m3 (range 3.6 to 640).",
 S("v118", "Table 1.9 (Karlsen et al. 1994, shipyard MMA stainless steel)", None),
 "past_and_current", ["welding-cutting-hull", "blasting-painting"],
 [("stainless-steel welding rods", "不锈钢焊条"), ("chromate primers and anti-corrosion paints", "铬酸盐底漆、防锈漆")],
 "Welding stainless steel gives chromium VI in the fume, and chromate paints give it off when old coatings are blasted, ground or burned off.",
 "焊接不锈钢会产生六价铬烟尘；旧的铬酸盐防锈漆在喷砂、打磨、烧割时也会产生含铬粉尘。",
 "high",
 [S("c9", "Section 1.4 Human exposure, occupational exposure", "removal in construction and maritime industries"),
  S("v118", "Section 1.3.2 and Table 1.9", "Chromium VI exposures tended to be highest for MMA-SS welders (range of means, 50"),
  S("x_cr", "Occupational Exposures Overview", "However, many workers are exposed to moderate or high levels of chromium (VI) in fabricated metal products, transportation equipment manufacturing")],
 ""))

items.append(link(JOB, T, "Nickel compounds", "task_specific", "T2", NQ,
 "No share of shipyard workers given. Vol. 118 Table 1.9: shipbuilding, stainless-steel MMA and GMA welding, nickel 72 and 100 ug/m3 (medians).",
 S("v118", "Table 1.9 (Angerer and Lehnert 1990, shipbuilding)", None),
 "past_and_current", ["welding-cutting-hull"],
 [("stainless-steel and nickel-alloy welding rods", "不锈钢、镍合金焊条")],
 "Welding stainless steel or nickel alloys on hull and pipe work releases nickel in the fume.",
 "焊接船体、管系的不锈钢或镍合金时，烟尘里含镍。",
 "medium",
 [S("v118", "Section 1.3.2 and Table 1.9", "nickel exposures were lowest in two studies of GTA welding"),
  S("x_ni", "Occupational Exposures Overview", "The largest occupational groups exposed to nickel are welders (working with stainless steel)")],
 ""))

items.append(link(JOB, T, "Painter (occupational)", "task_specific", "T1", NQ,
 "No share given.",
 S("f35", "Section 5 Evaluation", None),
 "past_and_current", ["blasting-painting"],
 [("special waterproof coatings for ships, tanks and pipes", "船舶、油罐、管道用的特种防水涂料"), ("anti-corrosion and antifouling paints", "防锈漆、防污漆")],
 "Hull and tank painting means breathing paint solvents and the fine dust of old paint, with pigments and fillers in the coating.",
 "给船体、油舱喷涂时会吸入油漆溶剂，以及打磨旧漆产生的粉尘，涂料里还有颜料、填料。",
 "medium",
 [S("f35", "Section 5 Evaluation", "There is sufficient evidence in humans for the carcinogenicity of occupational exposure as a painter"),
  S("f35", "Section 1 Exposure data, table of paint ingredients: 'Special waterproof coatings (ships, tanks, pipes)'", "Special waterproof coatings (ships, tanks, pipes)")],
 "IARC evaluated painters as an occupation; shipyard painters are not separately evaluated, so the link applies to the painting task and confidence is medium. Cancers: lung, mesothelioma, bladder."))

items.append(link(JOB, T, "Lead compounds, inorganic", "task_specific", "T2", NQ,
 "No share of shipyard workers given.",
 S("v87", "Section 1.4.3 Occupational exposure", "steel welding or cutting operations, construction, painting and printing industries"),
 "past_and_current", ["blasting-painting", "welding-cutting-hull"],
 [("lead-based primers and paints", "含铅底漆、油漆")],
 "Lead paint on old steel is released when it is blasted, ground or burned off, and lead fume comes from cutting or welding coated steel.",
 "旧钢板上的铅漆在喷砂、打磨、烧割时会释放出铅；切割、焊接涂了铅漆的钢板也会冒铅烟。",
 "low",
 [S("v87", "Section 1.4.3 Occupational exposure", "Potentially high levels of lead may occur in the following industries or workplaces"),
  S("f35", "Section 1.1.1 Pigments and fillers", "Hazardous pigments and fillers")],
 "General sources only (no shipyard measurements read). Group 2A; stomach cancer limited."))

items.append(link(JOB, T, "Silica dust, crystalline (quartz/cristobalite)", "task_specific", "T2", NQ,
 "No share given. Vol. 100C: 'sandblasting of metal surfaces' is among the main industries with exposure.",
 S("c14", "Section 1.4 Human exposure, occupational exposure", "sandblasting of metal surfaces"),
 "past_and_current", ["blasting-painting"],
 [("silica sand for abrasive blasting (older practice)", "喷砂用石英砂")],
 "Blasting steel hulls and tanks to remove rust and paint can create fine silica dust when the abrasive contains silica, and dust from old coatings.",
 "给船体、油舱喷砂除锈除漆时，如果磨料含石英砂，会产生细小的硅尘。",
 "medium",
 [S("c14", "Section 1.4 Human exposure, occupational exposure", "handling or use of sand- and other silica-containing products (e.g. foundry processes, such as casting, furnace installation and repair; abrasive blasting"),
  S("wes", "Section 3.3.2 Respirable crystalline silica", "sandblasting of metal surfaces")],
 "Whether the abrasive contains silica depends on the yard and period; no shipyard measurements were read."))

items.append(link(JOB, T, "Arsenic & inorganic arsenic compounds", "task_specific", "T2", NQ,
 "No share given.",
 S("c6", "Section 1.3 Production and use", "antifouling agents in paints"),
 "mainly_past", ["blasting-painting"],
 [("antifouling paints containing arsenic compounds (historic)", "含砷防污漆（旧时）")],
 "In the past, antifouling hull paints could contain arsenic compounds, released when old coats were scraped or blasted off.",
 "过去船底防污漆可能含砷化合物，刮除、喷砂清除旧漆时会释放出来。",
 "low",
 [S("c6", "Section 1.3 Production and use", "antifouling agents in paints"),
  S("f35", "Section 1 Exposure data, table of paint ingredients", "Arsenic compounds (e.g. copper aceto-arsenate) Asbestos Antifouling agents")],
 "Historic use of arsenical antifouling agents; current use not established here."))

considered = [
 {"agent": "Engine exhaust, diesel", "reason": "No shipyard-specific figure read; AWES manufacturing sector 20% and WES all workers 19.9% are not specific."},
 {"agent": "Polychlorinated biphenyls", "reason": "The Vol. 100F painter table lists PCBs near 'special waterproof coatings (ships, tanks, pipes)' but the column alignment in the PDF text could not be confirmed, so no link."},
 {"agent": "Coal-tar pitch", "reason": "Paint table lists coal-tar and asphalt as fillers in waterproof coatings for ships, but the evaluated agent behind that row (coal tar, pitch or bitumens) could not be confirmed."},
 {"agent": "Dichloromethane", "reason": "Paint-stripper use documented in general (Vol. 110) but no shipyard data."},
 {"agent": "Trichloroethylene", "reason": "Degreasing before painting is documented generally (Vol. 106) but no shipyard data."},
 {"agent": "Solar radiation", "reason": "Outdoor yard work, but no shipyard-specific figure."},
 {"agent": "Formaldehyde, Benzene (paint solvents)", "reason": "Covered by the IARC painter evaluation (T1 link); no separate shipyard exposure data."},
]
write_job(JOB, ABOUT % JOB, {"en": "Shipyard worker", "zh": "造船厂工人"}, T, items, considered)
