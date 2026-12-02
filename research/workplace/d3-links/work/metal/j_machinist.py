from common import *
JOB="machinist"
T={"cutting-fluid-machining":("turning, milling and grinding with cutting fluid","车铣磨削（切削液）"),
"solvent-cleaning":("cleaning parts with solvent","溶剂清洗零件"),
"polishing-buffing":("polishing and buffing","抛光打磨"),
"hardmetal-grinding":("hard-metal tool grinding","硬质合金刀具磨削"),
"machine-maintenance":("machine maintenance, oil changes and repair welding","设备保养、换油、维修焊接")}
NQ="not_quantified"; items=[]
items.append(link(JOB,T,"Mineral oils, untreated/mildly treated","task_specific","T2",NQ,
 "No share of machinists given. EU-OSHA WES: 2.0% of all workers exposed to mineral oil mists; using straight cutting oils is the circumstance of 33% of those exposed.",
 S("wes","Section 3.5 and Table 18","The main circumstances of exposure were using straight cutting oils (33% of those exposed)"),
 "past_and_current",["cutting-fluid-machining","machine-maintenance"],
 [("straight (neat) cutting oils and metalworking fluids","纯油型切削油、金属加工液"),("lubricating and hydraulic oils","润滑油、液压油")],
 "Machining sprays oil mist into the air and soaks skin and clothes, especially with straight (non-water) cutting oils.",
 "车铣磨削时油雾飘在空气里，皮肤和衣服被油浸湿，纯油型切削油尤其如此。",
 "high",
 [S("f19","Section 1.3.1 and Section 2","mule-spinning, metal machining and jute-processing"),
  S("f19","Section 1.3.1 Occupational exposure","Such occupations include metalworking, printing-press operating, and cotton- and jute-spinning"),
  S("f19","Section 5 Evaluation","Untreated or mildly treated mineral oils cause cancer of the skin")],
 "Hazard depends on how far the oil was refined and on year; older straight oils carried the evidence. Cancer: skin (scrotum observed). IARC states metal machining as an occupation with sufficient evidence for the oils."))
items.append(link(JOB,T,"Cobalt metal with tungsten carbide","task_specific","T2",NQ,"No share given.",
 S("v86","Section 5.1 Exposure data","workers may be exposed during the manufacture and maintenance of hardmetal tools"),
 "past_and_current",["hardmetal-grinding"],
 [("hard-metal (tungsten carbide with cobalt) tools and inserts","硬质合金（碳化钨钴）刀具、刀片")],
 "Grinding and sharpening tungsten-carbide tools makes dust containing cobalt and tungsten carbide.",
 "磨削、刃磨硬质合金刀具时产生含钴和碳化钨的粉尘。","medium",
 [S("x_co","Occupational Exposures Overview","machinists and machining and tooling inspectors")],"Lung cancer evidence is limited (Group 2A). Lung cancer evidence from hard-metal production workers; CAREX figure is for cobalt in general."))
items.append(link(JOB,T,"Trichloroethylene","task_specific","T2",NQ,"No share given.",
 S("v106tce","Section 1.2.2 Use","Degreasing is important in all metalworking and maintenance operations"),
 "past_and_current",["solvent-cleaning"],
 [("degreasing and cleaning solvents","除油清洗溶剂")],
 "Parts are washed in solvent baths or with rags, and the vapour is breathed and soaks into the skin.",
 "用溶剂槽或抹布清洗零件，会吸入蒸气，皮肤也会吸收。","medium",
 [S("wes","Section 3.6.2","Workers using trichloroethylene to degrease manually were exposed at a high level as well")],
 "Use declining in some regions; Vol. 106 reports higher recent concentrations in Asia than in Europe/North America."))
items.append(link(JOB,T,"1,1,1-Trichloroethane","task_specific","T2",NQ,"No share given.",
 S("v130","Section 1.2.3 Uses","used for cold cleaning, vapour degreasing, and ultrasonic cleaning of metal parts"),
 "mainly_past",["solvent-cleaning"],
 [("degreasing solvents (1970s-1990s)","除油清洗溶剂（上世纪70-90年代）")],
 "Until the 1990s this solvent was widely used to degrease metal parts.","上世纪90年代以前，这种溶剂常用来清洗金属零件上的油污。","medium",
 [S("v130","Section 1.2.3 Uses",None)],"Cancer: multiple myeloma (limited)."))
items.append(link(JOB,T,"Benzene","task_specific","T2",NQ,"No share given.",
 S("v118","Section 1.3.6","Benzene has historically been used in solvents for metal cleaning"),
 "mainly_past",["solvent-cleaning"],[("metal-cleaning solvents containing benzene (historic)","含苯的金属清洗溶剂（旧时）")],
 "In the past benzene was in solvents used to clean metal parts.","过去清洗金属零件的溶剂里含苯。","low",
 [S("v118","Section 1.3.6",None)],"Source is the welding monograph; no machinist-specific data."))
items.append(link(JOB,T,"Chromium(VI) compounds","task_specific","T2",NQ,"No share given.",
 S("x_cr","Occupational Exposures Overview","construction millwrights and industrial mechanics"),
 "past_and_current",["polishing-buffing","machine-maintenance"],
 [("stainless and chromium steels","不锈钢、铬钢")],
 "Grinding, polishing and repair-welding stainless or chromium steel makes chromium VI dust and fume.",
 "打磨、抛光和补焊不锈钢、铬钢时产生六价铬粉尘、烟尘。","medium",
 [S("wes","Section 3.8.4 Table 44","Grinding welds"),
  S("x_cr","Occupational Exposures Overview","many workers are exposed to moderate or high levels of chromium (VI) in fabricated metal products, transportation equipment manufacturing, and machinery manufacturing")],""))
items.append(link(JOB,T,"Nickel compounds","task_specific","T2",NQ,"No share given.",
 S("x_ni","Occupational Exposures Overview","machining tool operators"),
 "past_and_current",["cutting-fluid-machining","polishing-buffing"],[("nickel alloys and stainless steel","镍合金、不锈钢")],
 "Machining and sanding nickel alloys and stainless steel releases nickel dust.","加工、打磨镍合金和不锈钢时产生含镍粉尘。","medium",
 [S("wes","Section 3.8.6","during machining or sanding metal")],""))
items.append(link(JOB,T,"Cadmium & cadmium compounds","task_specific","T2",NQ,"No share given.",
 S("x_cd","Occupational Exposures Overview","machinists and machining and tooling inspectors"),
 "past_and_current",["cutting-fluid-machining"],[("cadmium-containing alloys and plated parts","含镉合金、镀镉件")],
 "Machining cadmium-containing alloys and plated parts gives cadmium dust.","加工含镉合金、镀镉零件时产生含镉粉尘。","low",
 [S("wes","Section 3.8.2","machining of metal alloys (11%)")],"WES: 11% of workers exposed to cadmium are exposed while machining metal alloys."))
items.append(link(JOB,T,"Welding fumes","task_specific","T2","some",
 "Vol. 118 Table 1.5, motor vehicle, agricultural and industrial mechanics and fitters: 50% (ECRHS II) and 44% (CANJEM) of job periods involved welding fumes. Figure is for the maintenance and fitter part of this job, not machinists at the machine.",
 S("v118","Section 1.1.5, Table 1.5",None),
 "past_and_current",["machine-maintenance"],[("welding rods and wire","焊条、焊丝")],
 "Maintenance staff weld repairs on machines, and breathe the fume.","维修工给设备补焊，会吸入焊接烟尘。","medium",
 [S("v118eval","Section 6.1","Welding fumes cause cancer of the lung")],"Weak match: the figure is for mechanics and fitters.",level="job"))
cons=[
 {"agent":"Beryllium & beryllium compounds","reason":"Machining of beryllium alloys is plausible but no machinist source read."},
 {"agent":"Asbestos (all forms)","reason":"Brake and gasket work is documented for vehicle mechanics (WES), not machinists."},
 {"agent":"Tetrachloroethylene","reason":"Degreasing use documented (Vol. 106) but no machinist exposure data."},
 {"agent":"Dichloromethane","reason":"Metal degreasing 8-13% of use (Vol. 110) but no machinist data."},
 {"agent":"Nitrosamines and diethanolamine (not in explorer)","reason":"Metalworking fluid additives; not explorer agents. Listed in batch summary."},
 {"agent":"UV emissions from welding","reason":"Only if repair welding; covered by welder job."}]
write_job(JOB,ABOUT%JOB,{"en":"Machinist, grinder and metal-maintenance worker","zh":"机加工、磨工、设备维修工"},T,items,cons)
