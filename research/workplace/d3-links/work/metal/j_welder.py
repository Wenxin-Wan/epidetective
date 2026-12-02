from common import *
JOB = "welder"
T = {
 "arc-welding-mild-steel": ("arc welding of mild steel", "碳钢电弧焊"),
 "stainless-nickel-alloy-welding": ("stainless steel and nickel alloy welding", "不锈钢、镍合金焊接"),
 "gas-cutting-gouging": ("gas cutting and gouging", "气割、碳弧气刨"),
 "confined-space-welding": ("welding in confined spaces", "密闭空间焊接"),
 "grinding-welds": ("grinding welds", "打磨焊缝"),
}
NQ = "not_quantified"
items = []

# 1 Welding fumes
items.append(link(JOB, T, "Welding fumes", "exposure_sources", "T2", "most",
 "IARC Vol. 118 Table 1.5: 64% (ECRHS II, self-reported) and 98% (CANJEM, expert assessment) of job periods of welders and flame cutters involved welding fumes.",
 S("v118", "Section 1.1.5, Table 1.5 (welders and flame cutters: 64% ECRHS II, 98% CANJEM)"),
 "past_and_current",
 ["arc-welding-mild-steel", "stainless-nickel-alloy-welding", "gas-cutting-gouging", "confined-space-welding"],
 [("welding rods and flux-cored wire (electrodes)", "焊条、药芯焊丝"), ("welding wire for gas-shielded welding", "气体保护焊丝")],
 "Arc welding and flame cutting heat the metal, the rod and its coating into a fume that welders breathe in, most of all in confined spaces or without fume extraction.",
 "电弧焊和气割时，金属、焊条和药皮受热冒出烟尘，焊工直接吸入；在密闭空间里或没有排烟时吸入更多。",
 "high",
 [S("v118eval", "Section 6.1 Cancer in humans", "Welding fumes cause cancer of the lung"),
  S("v118", "Section 1.1.5, Table 1.5", None),
  S("x_weld", "Occupational Exposures Overview", "The largest occupational groups exposed to welding fumes are welders and related machine operators")],
 "IARC evaluated welding (the process) rather than the welder occupation as such, so this is rated T2 (IARC exposure data) rather than T1; coordinator may want to treat 'welding fumes' as T1 for welders. Welding done by other trades is common: Vol. 118 estimates only about one in ten exposed workers has the job title welder."))

# 2 UV
items.append(link(JOB, T, "UV emissions from welding", "exposure_sources", "T2", NQ,
 "No share of welders is given. EU-OSHA WES 2022-23: 2.9% of all workers probably exposed to artificial UV; two thirds of those exposed work in welding, torching, brazing, cutting or lasering of metals.",
 S("wes", "Section 3.1.2 and Table 3 (66% of workers exposed to artificial UV: welding, torching, brazing, cutting or lasering metals)", "is welding, torching, brazing, cutting or lasering metals"),
 "current",
 ["arc-welding-mild-steel", "stainless-nickel-alloy-welding", "gas-cutting-gouging", "confined-space-welding"],
 [],
 "The welding arc gives off ultraviolet light that reaches the eyes and skin of the welder, and of other people working close by if they are not shielded.",
 "电弧会发出紫外线，照到焊工的眼睛和皮肤，在旁边干活又没挡好的人也会受到照射。",
 "high",
 [S("v118", "Section 1.3.5(a) UV", "welders of all types in all industries are exposed to UV radiation from the welding arc"),
  S("v118eval", "Section 6.1 Cancer in humans", "Ultraviolet radiation from welding causes ocular melanoma"),
  S("x_uv", "Occupational Exposures Overview", "The largest occupational group exposed is welders and related machine operators")],
 "Cancer: ocular (eye) melanoma. Oxyfuel welding emits much less UV than arc welding (Vol. 118 1.3.5)."))

# 3 Chromium VI
items.append(link(JOB, T, "Chromium(VI) compounds", "task_specific", "T2", NQ,
 "No share of welders given. CAREX Canada: welders are the largest occupational group exposed to chromium (VI) (about 85,000 Canadians exposed in all jobs). EU-OSHA WES: welding, cutting or brazing is the circumstance of 27% of all workers exposed to chromium VI.",
 S("x_cr", "Occupational Exposures Overview", "the groups with the largest number of exposures to chromium (VI) are welders (who are exposed when welding stainless steel)"),
 "past_and_current",
 ["stainless-nickel-alloy-welding", "grinding-welds"],
 [("stainless-steel and chromium-alloy welding rods and wire", "不锈钢、铬合金焊条和焊丝"), ("chromium-plated steel", "镀铬钢件")],
 "Welding or cutting stainless steel, or steel with a chromium coating, turns the chromium in the metal and the rod into hexavalent chromium in the fume.",
 "焊接或切割不锈钢、镀铬件时，金属和焊条里的铬会变成六价铬进入烟尘。",
 "high",
 [S("v118", "Section 1.3.2 and Table 1.9", "Chromium VI exposures tended to be highest for MMA-SS welders (range of means, 50"),
  S("c9", "Section 1.4 Human exposure, occupational exposure", "Industries and processes in which exposure to chromium (VI) occurs include: production, use and welding of chromium-containing metals and alloys"),
  S("wes", "Section 3.8.4 and Table 44", "The main circumstances of exposure to hexavalent chromium are welding, cutting or brazing tasks (27%")],
 "Mild-steel welding gives airborne chromium and nickel up to 10 times lower than stainless steel (Vol. 118 1.3.2). Vol. 118 Table 1.1 lists chromium VI under 'all stainless-steel welding'."))

# 4 Nickel
items.append(link(JOB, T, "Nickel compounds", "task_specific", "T2", NQ,
 "No share of welders given. CAREX Canada: welders working with stainless steel are the largest occupational group exposed to nickel (about 100,000 Canadians in all jobs). EU-OSHA WES: 33% of workers exposed to nickel are exposed through welding, cutting or brazing nickel, nickel alloys or stainless steel.",
 S("x_ni", "Occupational Exposures Overview", "The largest occupational groups exposed to nickel are welders (working with stainless steel)"),
 "past_and_current",
 ["stainless-nickel-alloy-welding", "grinding-welds"],
 [("stainless-steel and nickel-alloy welding rods and wire", "不锈钢、镍基合金焊条和焊丝")],
 "Welding or grinding stainless steel and nickel alloys releases nickel into the fume and the grinding dust.",
 "焊接、打磨不锈钢和镍合金时，镍会进入烟尘和打磨粉尘。",
 "high",
 [S("v118", "Section 1.3.2 and Table 1.9 (stainless-steel welding, nickel 1.6 to 440 ug/m3 depending on process)", "nickel exposures were lowest in two studies of GTA welding"),
  S("wes", "Section 3.8.6 and Table 48", "A third of the workers are exposed to nickel fumes during welding operations (33%)"),
  S("x_ni", "Occupational Exposures Overview", None)],
 "Explorer agent covers nickel compounds (Group 1); metallic nickel and alloys are Group 2B and not in the explorer."))

# 5 Cadmium
items.append(link(JOB, T, "Cadmium & cadmium compounds", "task_specific", "T2", NQ,
 "No share of welders given. CAREX Canada: welders are the largest occupational group exposed to cadmium (about 25,000 Canadians in all jobs). EU-OSHA WES: welding, cutting or brazing cadmium-plated steel or hard-metal alloys is the circumstance of 24% of workers exposed to cadmium.",
 S("x_cd", "Occupational Exposures Overview", "the largest occupational group exposed is welders"),
 "past_and_current",
 ["gas-cutting-gouging", "arc-welding-mild-steel"],
 [("cadmium-plated steel", "镀镉钢件"), ("silver-cadmium brazing alloys", "含镉银钎料")],
 "Welding, cutting or brazing parts that are plated with cadmium, or using cadmium-containing solder, gives off cadmium fume.",
 "焊接、切割镀镉的零件，或用含镉钎料钎焊时，会冒出含镉烟尘。",
 "medium",
 [S("x_cd", "Occupational Exposures Overview", "this exposure can occur when welding cadmium-coated surfaces or stainless steel that contains cadmium"),
  S("wes", "Section 3.8.2 and Table 40", "Exposure to cadmium is frequent during welding, cutting or brazing of cadmium-plated steel or hard metal"),
  S("c8", "Section 1.4 occupational exposure, Wang et al. (2006), two vehicle-manufacturing plants in China", "The geometric mean concentration of cadmium in the blood of welders was 3.54")],
 "Only parts that are cadmium plated or alloys that contain cadmium; plating is not always known to the welder (check the safety data sheet)."))

# 6 Lead compounds
items.append(link(JOB, T, "Lead compounds, inorganic", "task_specific", "T2", NQ,
 "No share of welders given. CAREX Canada: welders are the largest occupational group exposed to lead (about 273,000 Canadians in all jobs). EU-OSHA WES: welding, cutting or brazing brass, bronze, lead alloys or lead-plated steel is the circumstance of 10% of workers exposed to lead.",
 S("x_pb", "Occupational Exposures Overview", "the two largest exposed groups are welders, followed by police officers"),
 "past_and_current",
 ["gas-cutting-gouging", "arc-welding-mild-steel"],
 [("lead-containing solder, brass and bronze", "含铅焊料、黄铜、青铜"), ("steel coated with lead paint or primer", "涂铅漆或铅底漆的钢件")],
 "Cutting or welding steel coated with lead paint or plating, or brass, bronze and lead solder, gives off lead fume.",
 "切割、焊接涂了铅漆或镀铅的钢件，或焊接黄铜、青铜、含铅焊料时，会冒出铅烟。",
 "medium",
 [S("v87", "Section 1.4.3 Occupational exposure", "Potentially high levels of lead may occur in the following industries or workplaces: lead smelting and refining industries, battery manufacturing plants, steel welding or cutting operations"),
  S("wes", "Section 3.8.5 and Table 46", None),
  S("v118", "Table 1.1 (inorganic lead: in solder, brass and bronze alloys; welding on lead-containing or lead-coated materials)", None)],
 "IARC evidence for inorganic lead is limited (stomach cancer); Group 2A."))

# 7 Asbestos
items.append(link(JOB, T, "Asbestos (all forms)", "task_specific", "T2", NQ,
 "No share of welders given. Vol. 118: in a US shipyard cohort, 6% of welders were considered to have had high asbestos exposure (historic job-exposure matrix).",
 S("v118", "Section 1.3.6 Coexposures (asbestos, solvents)", "6% of welders were considered to have experienced high exposures to asbestos"),
 "mainly_past",
 ["confined-space-welding", "arc-welding-mild-steel"],
 [("asbestos insulation on ships and pipes", "船舶、管道的石棉保温层"), ("asbestos heat-protective blankets and gloves used by welders", "石棉防火毯、焊工防护用品")],
 "In the past, welders cut or welded next to asbestos insulation, wore asbestos protective gear or used asbestos blankets, and the heat released the fibres.",
 "过去焊工在石棉保温层旁边切割、焊接，或使用石棉防护用品、石棉毯，高温会把石棉纤维弄到空气中。",
 "medium",
 [S("v118", "Section 1.3.6 Coexposures (asbestos, solvents)", "A historical exposure related to welding is asbestos"),
  S("v118", "Table 1.1 (asbestos: insulation material and heat-protective equipment of welders; shipyard welding)", None)],
 "Mainly shipyard and repair welding before bans. Welders on repair and demolition jobs can still meet old asbestos materials (not sourced here)."))

# 8 TCE
items.append(link(JOB, T, "Trichloroethylene", "task_specific", "T2", NQ,
 "No figure for TCE alone. Vol. 118 (CANJEM): among welder occupations (sheet metal workers, mechanics, welders) 10-20% of job periods were exposed to both chlorinated solvents and welding fumes.",
 S("v118", "Section 1.3.6 Coexposures (asbestos, solvents)", "10–20% of the job periods were deemed exposed to both chlorinated solvents and welding fumes"),
 "past_and_current",
 ["arc-welding-mild-steel", "gas-cutting-gouging"],
 [("degreasing solvents for metal parts", "金属零件除油脱脂溶剂")],
 "Parts are cleaned with chlorinated solvents before welding, and welders breathe the solvent vapour and its breakdown products near the arc.",
 "焊前常用氯化溶剂清洗零件，焊工会吸入溶剂蒸气，以及电弧附近产生的分解产物。",
 "low",
 [S("v118", "Section 1.3.6 Coexposures (asbestos, solvents)", "The use of chlorinated solvents, such as trichloroethylene (TCE) or tetrachloroethylene, for cleaning coated metal in tandem with welding"),
  S("v106tce", "Section 1.2.2 Use", "Degreasing is important in all metalworking and maintenance operations")],
 "Vol. 118: the Working Group could not find reported TCE exposure levels for welders. Tetrachloroethylene (2A) is named with TCE but not linked separately."))

# 9 Benzene
items.append(link(JOB, T, "Benzene", "task_specific", "T2", NQ,
 "No figure for welders alone. Vol. 118 (CANJEM): 11% of job periods exposed to any welding fumes were also exposed to benzene (4% after 1980).",
 S("v118", "Section 1.3.6 Coexposures (asbestos, solvents)", "Benzene has historically been used in solvents for metal cleaning"),
 "mainly_past",
 ["arc-welding-mild-steel", "gas-cutting-gouging"],
 [("metal-cleaning solvents containing benzene (historic)", "含苯的金属清洗溶剂（旧时）")],
 "In the past, benzene was in solvents used to clean metal before welding.",
 "过去清洗金属零件用的溶剂里含有苯，焊接前清洗时会接触到。",
 "low",
 [S("v118", "Section 1.3.6 Coexposures (asbestos, solvents)", "Among CANJEM job periods exposed to any welding fumes, 11% were also deemed exposed to benzene (4% after 1980)")],
 "Mainly past: 4% of welding-exposed job periods after 1980 (Vol. 118)."))

considered = [
 {"agent": "Beryllium & beryllium compounds", "reason": "Vol. 118 Table 1.1 lists it as a hardening agent in some copper, magnesium and aluminium alloys welded by GMA/GTA, but no exposure data for welders and the alloys are not among the job's main tasks."},
 {"agent": "Silica dust, crystalline (quartz/cristobalite)", "reason": "Vol. 118 Table 1.1: some welding fluxes contain silica; no exposure data for welders found."},
 {"agent": "Arsenic & inorganic arsenic compounds", "reason": "Vol. 118 Table 1.1: impurity in some mild-steel welding fumes only; no exposure data."},
 {"agent": "Formaldehyde", "reason": "Vol. 118 Table 1.1 lists metal coatings and degreasing solvents as sources; no exposure data for welders."},
 {"agent": "Magnetic fields, extremely low-frequency", "reason": "Exposure documented (Vol. 118 1.3.5; NIOSH: welders have the highest average daily median ELF magnetic field of the workers listed) but the only IARC cancer link is childhood leukaemia (limited), not a cancer of the exposed worker."},
 {"agent": "Tetrachloroethylene", "reason": "Named with TCE in Vol. 118 1.3.6 as a cleaning solvent, no separate exposure data; covered by the TCE link."},
 {"agent": "Engine exhaust, diesel", "reason": "Sector-level survey figures only (AWES manufacturing 20%, WES all workers 19.9%); no welder-specific source."},
 {"agent": "Solar radiation", "reason": "Outdoor construction and shipyard welding likely, but no welder-specific figure; sector surveys only."},
 {"agent": "Cobalt (not in explorer)", "reason": "Cobalt metal without tungsten carbide and soluble cobalt(II) salts (Group 2A, Vol. 131) are not explorer agents; WES: 36% of workers exposed to cobalt are exposed during welding, cutting or brazing; CAREX Canada lists welders among the largest exposed groups. Listed in the batch summary."},
]
write_job(JOB, ABOUT % JOB, {"en": "Welder and flame-cutter", "zh": "焊工、电焊工"}, T, items, considered)
