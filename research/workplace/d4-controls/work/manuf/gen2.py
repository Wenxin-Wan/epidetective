from gen_common import *
NPRINT=S("NIOSH Engineering Controls Database, Substitution of Cleaning Solutions in Printing Operations","https://www.cdc.gov/niosh/engcontrols/ecd/detail36.html","Description of control (page last reviewed 16 Nov 2018)",True,"Cleaning solutions should not contain potential carcinogens.")
NSWEEP=S("NIOSH, Protecting Chimney Sweeps from Respiratory Hazards: Respirator Use (Publication 2024-122, Aug 2024)","https://www.cdc.gov/niosh/docs/2024-122/pdfs/2024-122.pdf","Employer Responsibilities; Respirator Use Considerations for Sweeps",True,"Implement controls such as engineering (e.g., exhaust fans, large vacuums) or administrative")
NSIL=S("NIOSH, Silica and Worker Health","https://www.cdc.gov/niosh/silica/about/index.html","Overview: cutting, grinding, polishing make dust; kiln heating forms cristobalite; layered approach (substitution, engineering such as ventilation or wet methods, administrative, respirators)",True)
NCLEAN=S("OSHA and NIOSH, Protecting Workers Who Use Cleaning Chemicals (InfoSheet, 2012-126)","https://www.cdc.gov/niosh/docs/2012-126/pdfs/2012-126.pdf","Choosing safer cleaning chemicals; safe work practices; training",True,"Never mix different cleaning chemicals together.")
EFACT=S("EU-OSHA, E-fact 41: Cleaners and dangerous substances","https://osha.europa.eu/sites/default/files/41_cleaners_dangerous_substances.pdf","Preventing harm from dangerous substances: substitute, ventilate, PPE last",True,"Only as a last resort should personal protective equipment (PPE) such as gloves be provided")
# ---------------- printer
J="printer"
items=[
 item("press-ink",["Printing processes","Mineral oils, untreated/mildly treated"],H(
  el=[("Choose inks and press oils with the least hazard, for example plant-based inks instead of solvent-based inks, and check the safety data sheet; compare what the new product brings with it.","选危害最小的油墨和机油，例如用植物油基油墨代替溶剂型油墨，并看安全技术说明书；换产品时也要看新产品自身有什么危害。")],
  en=[("Where inks or oils form mist or vapour, use enclosure or local exhaust at the press, as the employer's duty is to keep exposure as low as technically possible.","墨或油形成雾或蒸气的地方，在印刷机处加罩或局部排风；用人单位有责任把接触降到技术上可达到的最低水平。")],
  ad=[("Wash skin with soap and water after contact with ink or oil; do not clean hands with solvent; keep soaked rags in closed containers.","接触油墨或机油后用肥皂和清水洗；不要用溶剂洗手；浸了墨或油的抹布放进有盖容器。"),("Ask to see the safety data sheets and any air measurements.","要求查看安全技术说明书和空气检测结果。")],
  pp=[("Gloves that resist the ink or oil; change soaked clothing.","耐所用油墨和机油的手套；浸湿的衣服要换。")]),
  [HOC,S("NIOSH Hierarchy of Controls: example of substituting plant-based printing inks for solvent-based inks","https://www.cdc.gov/niosh/hierarchy-of-controls/about/","Substitution section",True,"using plant-based printing inks as a substitute for solvent-based inks"),EUDIR],
  "Control wording for mineral-oil mist rests on the general duty; no printing-specific oil mist source was read."),
 item("clean-solvent",["1,2-Dichloropropane","Dichloromethane","Trichloroethylene"],H(
  el=[("Do not use press-cleaning solutions that contain carcinogens such as dichloromethane, 1,2-dichloropropane or trichloroethylene. Use water-based or oil-based cleaners instead, and read the safety data sheet; many cleaners are mixtures.","不要使用含二氯甲烷、1,2-二氯丙烷或三氯乙烯等致癌物的洗车水（清洗墨辊、橡皮布的溶剂）。改用水基或油基清洗剂，并看安全技术说明书；很多清洗剂是混合物。")],
  en=[("Where solvents are still needed, clean at stations with local exhaust and keep soaked rags in closed containers.","仍需用溶剂的地方，在有局部排风的工位清洗，浸了溶剂的抹布放进有盖容器。")],
  ad=[("Employers should measure solvent levels, tell workers the result and offer health checks; solvent vapour also goes through skin, so avoid skin contact.","用人单位应检测溶剂浓度、告知结果并提供健康检查；溶剂也可经皮肤吸收，要避免皮肤接触。")],
  pp=[("Solvent-resistant gloves. A respirator with an organic-vapour cartridge only when other measures are not enough, fitted and trained. A dust mask does not stop vapours.","耐溶剂手套。其他措施不足时才用带有机蒸气滤盒的呼吸防护器，需密合测试和培训。防尘口罩挡不住蒸气。")]),
  [HOC,NPRINT,C1052,EUDIR,CNLAW],"NIOSH names methylene chloride; trichloroethylene and 1,2-dichloropropane follow from the same rule (cleaning solutions should not contain potential carcinogens)."),
]
top3=[
 ("Your employer should not use press-cleaning solutions that contain carcinogens, and should switch to water-based or oil-based cleaners.","用人单位不应使用含致癌物的洗车水（清洗墨辊、橡皮布的溶剂），应改用水基或油基清洗剂。","eliminate_substitute",NPRINT),
 ("Where solvents are still used, cleaning should be at a station with local exhaust, with soaked rags in closed containers.","仍须用溶剂时，应在有局部排风的工位清洗，浸湿的抹布放进有盖容器。","engineering",NPRINT),
 ("You are entitled to see the safety data sheets and air measurements, to be trained, and to health checks paid by the employer.","你有权查看安全技术说明书和空气检测结果、接受培训，并由用人单位出钱做健康检查。","administrative",CNLAW),
]
subs=[
 {"en":"Water- or oil-based press-cleaning solutions in place of traditional solvent cleaners; cleaners free of methylene chloride.","zh":"用水基或油基清洗剂代替传统溶剂型清洗剂；使用不含二氯甲烷的清洗剂。","source":NPRINT},
 {"en":"Plant-based printing inks instead of solvent-based inks.","zh":"用植物油基油墨代替溶剂型油墨。","source":HOC}]
us={"en":"Methylene chloride has its own OSHA standard (29 CFR 1910.1052: engineering and work-practice controls, exposure monitoring, medical surveillance); other solvents and mineral-oil mist fall under the 29 CFR 1910.1000 tables and hazard communication (29 CFR 1910.1200); there is no OSHA standard for printing as such.",
    "zh":"二氯甲烷有专门的OSHA标准（29 CFR 1910.1052：工程控制和工作方法控制、接触监测、医学监护）；其他溶剂和矿物油雾适用 29 CFR 1910.1000 表和危害告知标准（29 CFR 1910.1200）；没有专门针对印刷行业的OSHA标准。"}
write(J,"Printer and print-shop worker","印刷工人",ABOUT_PRE%J,top3,items,subs,
 LINKS_COMMON+[LO("NIOSH","Engineering Controls Database: Substitution of Cleaning Solutions in Printing Operations","https://www.cdc.gov/niosh/engcontrols/ecd/detail36.html","en","us",True)],
 us,"Tasks plate, screen and bind have no D3 agent link and no source, so are not listed. The NIOSH substitution page is a 1990s-era database entry (reviewed 2018). n-Hexane in Chinese screen and offset printing is a major neurotoxic hazard but not IARC-classified (D3 note).",
 [HOC,NPRINT,C1052,C1200,C1000,EUDIR,CNLAW,CNRULE])

# ---------------- chimney sweep
J="chimney-sweep"
sw_sw=[NSWEEP]
items=[
 item("brush",["Soot (chimney sweeps)"],H(
  en=[("Use exhaust fans and large vacuums to take dust away while brushing, rather than letting it fall into the room or onto you.","刷烟囱时用排风扇和大功率吸尘器把灰吸走，不要让灰落进房间或落在身上。")],
  ad=[("Cut the time spent in dust; employers must train you in how to use controls and, where needed, respirators.","减少在粉尘中的时间；用人单位须培训你使用防护设施，需要时还有呼吸防护器。"),("Soot travels home on clothes, tools and vehicles: keep work clothes separate, wash hands and face before eating, and wash or change before going home.","烟灰会沾在衣服、工具和车上带回家：工作服单独放，吃饭前洗手洗脸，回家前洗澡或换衣。")],
  pp=[("Last step after the controls: a respirator selected by a hazard assessment, medically cleared, fit tested and trained. NIOSH advises at least an N95-level mask when removing dusty clothes, handling dusty tools or emptying a vacuum, and a chemical-cartridge respirator when using solvent products.","排在控制措施之后：经危害评估选定、体检合格、做过密合测试并经培训的呼吸防护器。NIOSH建议脱沾灰的衣服、搬弄沾灰工具或倒吸尘器时至少戴N95级别口罩；使用溶剂类产品时用带化学滤盒的呼吸防护器。")]),
  [HOC,NSWEEP,EULAW],"The NIOSH sheet is about respirators and controls in US practice; no source on dermal protection for sweeps was read (soot also acts through skin)."),
 item("boilers",["Soot (chimney sweeps)"],H(
  el=[("Under EU law the employer must replace the process if a less dangerous one is technically possible and otherwise keep exposure as low as technically possible.","在欧盟，如果技术上有危害更小的工艺，用人单位须替代；否则把接触降到技术上可达到的最低水平。")],
  en=[("Large vacuums and exhaust fans at the point where soot is released; clean boilers and fireplaces with the vacuum running.","在烟灰产生处用大功率吸尘器和排风扇；清理锅炉和壁炉时保持吸尘器工作。")],
  ad=[("Wet or vacuum clean-up of loose soot; do not blow or sweep it into the air.","松散烟灰用湿法或吸尘清理，不要吹或扫起扬尘。")],
  pp=[("Respirator programme as above; coveralls that are washed at work, not at home.","呼吸防护按上述方案；工作服在单位清洗，不要带回家洗。")]),
  [HOC,NSWEEP,EULAW],"Coverage of coal-soot work by EU Annex I read in the Directive text; the lines on the process come from Art. 4 and 5."),
 item("soot-waste",["Soot (chimney sweeps)"],H(
  en=[("Empty vacuums and bag soot where air is drawn away; keep soot in closed, labelled containers.","在有排风处倒吸尘器、装灰；烟灰放在有盖、有标签的容器里。")],
  ad=[("Always wear a respirator when dumping debris from a vacuum.","倒吸尘器里的灰时一定要戴呼吸防护器。")],
  pp=[("At least an N95-level filtering mask for dumping vacuum debris, within a respirator programme.","倒吸尘器的灰时至少戴N95级别口罩，并在呼吸防护方案下使用。")]),
  [HOC,NSWEEP,EUDIR],""),
]
top3=[
 ("Your employer should provide exhaust fans and large vacuums so soot and dust are taken away at the source, before relying on masks.","用人单位应提供排风扇和大功率吸尘器，在源头把烟灰粉尘抽走，不能只靠口罩。","engineering",NSWEEP),
 ("Respirators must be chosen after a hazard assessment, and you need a medical check, a fit test and training; a loose paper mask is not enough.","呼吸防护器须经危害评估后选定，并需体检、密合测试和培训；随便一个纸口罩不够。","ppe",NSWEEP),
 ("Soot goes home on clothes and tools: you are entitled to separate storage for work clothes, washing facilities and training at the employer's cost.","烟灰会通过衣服和工具带回家：你有权要求工作服单独存放、有清洗设施，并由用人单位提供培训。","administrative",EUDIR)]
us={"en":"No OSHA substance standard covers soot; the employer must provide a respiratory protection programme with medical evaluation, fit testing and training when respirators are required (29 CFR 1910.134), hazard communication (29 CFR 1910.1200) and, under the OSH Act s.5(a)(1), a workplace free of recognised serious hazards.",
    "zh":"没有专门针对烟灰的OSHA物质标准；需要用呼吸防护器时，雇主须有呼吸防护方案，包括体检评估、密合测试和培训（29 CFR 1910.134），并适用危害告知（29 CFR 1910.1200）和《职业安全与健康法》第5(a)(1)条一般义务条款。"}
write(J,"Chimney sweep","烟囱清扫工",ABOUT_PRE%J,top3,items,[],
 LINKS_COMMON+[LO("NIOSH","Protecting Chimney Sweeps from Respiratory Hazards: Respirator Use (2024-122)","https://www.cdc.gov/niosh/docs/2024-122/pdfs/2024-122.pdf","en","us",True),LO("EU-OSHA (S.T.O.P. campaign)","Chimney sweeper: the risks and solutions","https://stopcarcinogensatwork.eu/?p=15324","en","eu",False)],
 us,"Tasks inspect and roof have no D3 agent link and no source, so are not listed. substitution_examples empty: no source describing a substitution for soot work was read. The S.T.O.P. chimney sweeper page exists (seen in a search listing) but was not reachable. EU Annex I lists work with exposure to PAH in coal soot, so EU duties apply directly; other jurisdictions apply general duties.",
 [HOC,NSWEEP,C134,C1200,EULAW,EUDIR,CNLAW])

# ---------------- glass-ceramics
J="glass-ceramics-worker"
items=[
 item("batch",["Silica dust, crystalline (quartz/cristobalite)","Arsenic & inorganic arsenic compounds","Trivalent antimony"],H(
  el=[("In the EU the employer must replace a carcinogen with a less dangerous substance where technically possible (Directive Art. 4); ask whether arsenic or antimony fining agents are really needed. Check each material's safety data sheet.","在欧盟，技术上可行时用人单位须用危害较小的物质替代致癌物（指令第4条）；可以问问砷、锑类澄清剂是否真有必要。查看每种原料的安全技术说明书。")],
  en=[("Enclosed or exhausted batch handling: closed bag-emptying and conveying, extraction at mixers and hoppers.","配合料处理做到密闭或有排风：封闭式拆包、输送，混合机和料斗处抽风。")],
  ad=[("Clean with HEPA vacuums or wet methods; dry sweeping and compressed air are not acceptable where they raise silica dust (US rule 29 CFR 1910.1053(h)). Employers should measure respirable silica and offer health checks.","用带高效过滤器的吸尘器或湿法清扫；会扬起二氧化硅粉尘的地方，不接受干扫和压缩空气吹（美国 29 CFR 1910.1053(h)）。用人单位应检测呼吸性粉尘并提供健康检查。")],
  pp=[("Respirator for fine dust only after the controls, fitted and trained.","呼吸防护器只在控制措施之后使用，须做密合测试和培训。")]),
  [HOC,C1053,NSIL,C1018,EULAW],"Substitution lines rest on the generic Directive Art. 4 duty only. Antimony: no antimony-specific source read."),
 item("furnace",["Art glass / glass containers / pressed ware manufacture","Arsenic & inorganic arsenic compounds","Lead compounds, inorganic","Asbestos (all forms)"],H(
  en=[("Fume capture at melting and forming where arsenic or lead fumes come off; engineering controls first, as the OSHA arsenic and lead standards require.","熔制、成型处有砷、铅烟气时在源头抽走；先用工程控制，OSHA砷、铅标准即如此要求。")],
  ad=[("Do not cut, sand or sweep old furnace insulation or heat-protective clothing that may contain asbestos; ask whether it does. Where asbestos is present, clean up by vacuum or wet methods, never compressed air (US rule 29 CFR 1910.1001).","不要切割、打磨或干扫可能含石棉的旧炉体保温材料和防烫服；先问是否含石棉。有石棉时用吸尘或湿法清理，绝不用压缩空气（美国 29 CFR 1910.1001）。"),
      ("Change rooms and no eating at the work area where lead or arsenic is above the limit (29 CFR 1910.1025, 1910.1018); medical surveillance.","铅、砷超标的区域须有更衣室，工作区内不吃东西（29 CFR 1910.1025、1910.1018）；做医学监护。")],
  pp=[("Heat-resistant, washable protective clothing; respirators only as supplement, within a programme.","耐热、可清洗的防护服；呼吸防护器只作补充，须在管理方案下使用。")]),
  [HOC,C1025,C1018,C1001,EUDIR],"Asbestos insulation is mainly past exposure (D3). No glass-industry-specific source for fume capture was read: wording follows the OSHA standards."),
 item("grind-polish",["Lead compounds, inorganic"],H(
  en=[("Use wet grinding and polishing or machines with extraction, so lead-containing dust and slurry do not become airborne.","磨抛用湿法或带集尘的机器，防止含铅粉尘和浆料扬起。")],
  ad=[("Clean up with vacuum, not air hose or dry sweeping; wash hands and face before eating; change out of work clothes before going home; ask for blood-lead checks if lead crystal is worked (29 CFR 1910.1025).","用吸尘器清理，不用气枪或干扫；吃东西前洗手洗脸；回家前换下工作服；加工铅晶质玻璃时要求做血铅检查（29 CFR 1910.1025）。")],
  pp=[("Respirator with the right filter only as a supplement.","合适滤材的呼吸防护器只作补充。")]),
  [HOC,C1025,EUDIR],"Wet grinding is a standard dust-control approach; no glass-specific source was read."),
 item("kiln",["Silica dust, crystalline (quartz/cristobalite)"],H(
  el=[("Heating clay and silica in kilns forms cristobalite, a more harmful form of silica (NIOSH): ask for lower-silica bodies and glazes where the product allows.","窑炉加热黏土和二氧化硅会形成更有害的方石英（NIOSH）：在产品允许时，要求用低二氧化硅的坯体和釉。")],
  en=[("Extraction when loading, unloading and cleaning kilns; closed or ventilated fettling.","装窑、出窑和清窑时抽风；修坯在密闭或有排风的条件下进行。")],
  ad=[("Wet or HEPA-vacuum clean-up; no dry sweeping or air blowing; health checks for silica (chest checks).","湿法或高效过滤吸尘清理；不干扫、不用气吹；做二氧化硅相关健康检查（胸部检查）。")],
  pp=[("Respirator for fine dust after the controls; it must be fitted and used with training.","控制措施之后用防细粉尘呼吸防护器；须做密合测试并经培训。")]),
  [HOC,C1053,NSIL,EUDIR],"NIOSH names cristobalite formation in kilns; 'lower-silica bodies' is a plain application of its substitution principle, not a documented ceramic example."),
 item("glaze",["Silica dust, crystalline (quartz/cristobalite)","Cadmium & cadmium compounds"],H(
  el=[("The employer must look for a less dangerous colourant or glaze than a cadmium one where technically possible (EU Directive Art. 4; China Occupational Diseases Law Art. 23). Ask for the safety data sheet.","技术上可行时，用人单位须寻找比含镉色料、釉更安全的替代品（欧盟指令第4条；中国《职业病防治法》第二十三条）。索取安全技术说明书。")],
  en=[("Mix dry glaze powders in enclosed or exhausted booths; spray glaze in an exhausted booth; use wet methods for glaze preparation.","干釉粉在密闭或有排风的房间调配；喷釉在有排风的喷釉房进行；制釉用湿法。")],
  ad=[("Do not use rotation of workers as a way to meet the cadmium limit (US 29 CFR 1910.1027(f)(1)); wash and change clothes before eating or going home; health checks.","不能把轮岗当作达到镉限值的办法（美国 29 CFR 1910.1027(f)(1)）；吃饭和回家前洗手换衣；做健康检查。")],
  pp=[("Gloves and overalls; fitted respirator only as supplement.","手套和工作服；呼吸防护器仅作补充，须做密合测试。")]),
  [HOC,C1027,C1053,EULAW,CNLAW],"Substitution line rests on generic duty only."),
]
top3=[
 ("Your employer should control dust at the source: closed or exhausted batch handling, extraction at kilns and wet methods for grinding, glazing and cleaning.","用人单位应在源头控制粉尘：配合料处理密闭或抽风，窑炉处抽风，磨抛、上釉、清扫用湿法。","engineering",C1053),
 ("Dry sweeping and compressed air must not be used where they raise silica, lead or arsenic dust; clean by HEPA vacuum or wet methods.","会扬起二氧化硅、铅或砷粉尘的地方，不得干扫或用压缩空气吹，应用高效过滤吸尘器或湿法清理。","administrative",C1053),
 ("You are entitled to know which materials contain silica, lead, arsenic or cadmium, to training, and to health checks paid by the employer.","你有权知道哪些原料含二氧化硅、铅、砷或镉，接受培训，并由用人单位出钱做健康检查。","administrative",CNLAW)]
us={"en":"Respirable crystalline silica (29 CFR 1910.1053; general industry, construction is 29 CFR 1926.1153), lead (29 CFR 1910.1025; not construction), inorganic arsenic (29 CFR 1910.1018), cadmium (29 CFR 1910.1027; not construction) and asbestos (29 CFR 1910.1001) each have an OSHA standard requiring engineering controls first, exposure monitoring and medical surveillance; antimony falls under the 29 CFR 1910.1000 tables; hazard communication applies (29 CFR 1910.1200).",
    "zh":"呼吸性结晶二氧化硅（29 CFR 1910.1053，适用一般工业；建筑业适用29 CFR 1926.1153）、铅（29 CFR 1910.1025，不含建筑业）、无机砷（29 CFR 1910.1018）、镉（29 CFR 1910.1027，不含建筑业）和石棉（29 CFR 1910.1001）各有OSHA标准，要求先用工程控制、接触监测和医学监护；锑适用 29 CFR 1910.1000 表；并适用危害告知（29 CFR 1910.1200）。"}
write(J,"Glass and ceramics worker","玻璃、陶瓷工人",ABOUT_PRE%J,top3,items,[],
 LINKS_COMMON+[LO("NIOSH","Silica and Worker Health","https://www.cdc.gov/niosh/silica/about/index.html","en","us",True),LO("NEPSI (European silica agreement)","Good practice guide, ceramics and glass task sheets","https://guide.nepsi.eu/","en","eu",False)],
 us,"substitution_examples is empty: the NIOSH silica substitution advice read concerns stone countertops, not glass or ceramics; cadmium-free colourants and arsenic-free fining agents are plausible but no source documenting them was read. NEPSI task sheets and HSE ceramics sheets (CR series) exist but were not reachable, so silica controls here rest on OSHA and NIOSH. Silica is not in the EU Directive 2004/37/EC Annex I text read (original 2004 version); EU rules for respirable crystalline silica dust came later with the 2017 amendment (not re-read).",
 [HOC,C1053,NSIL,C1025,C1018,C1027,C1001,C1000,EUDIR,CNLAW,CNRULE])

# ---------------- cleaner
J="cleaner"
items=[
 item("disinfect",[],H(
  el=[("Ask your employer to choose the least hazardous product that does the job, and to disinfect only where it is needed: disinfectants and sanitizers are generally more hazardous than ordinary cleaners.","请用人单位选能达到目的的、危害最小的产品，只在必要时才消毒：消毒剂一般比普通清洁剂危害更大。")],
  en=[("Work in well-ventilated rooms and avoid strong chemicals in poorly ventilated spaces; use equipment that needs less chemical.","在通风良好的房间工作，避免在通风不良处使用强效化学品；用少用化学品的清洁设备。")],
  ad=[("Never mix cleaning products. Mixing bleach with ammonia can cause severe lung damage or death. Make sure products are labelled and you know the dilution.","绝不要混用清洁剂。漂白剂和氨水混用可造成严重肺损伤甚至死亡。产品要有标签，要知道怎么稀释。"),("Employers must train you on each product, including how to dilute it, first aid and spills.","用人单位须就每种产品培训你，包括稀释方法、急救和泄漏处理。")],
  pp=[("Gloves and goggles suited to the product, provided free; they come last. If you do not know which gloves are suitable, ask your safety representative.","按产品配的手套和护目镜，由用人单位免费提供；排在最后。不知道哪种手套合适就问安全代表。")]),
  [HOC,NCLEAN,EFACT],"No cancer link is documented for cleaning work in this project (D3 found no IARC-evaluated link and dropped the weak asbestos link). This is general protection guidance for cleaning chemicals, which cause skin, eye and breathing problems."),
 item("spray-degrease",[],H(
  el=[("Where a wiping method works, avoid sprays; spraying creates mists that are breathed in.","擦拭能解决的就不用喷雾；喷雾会产生可吸入的雾滴。")],
  en=[("Ventilate the area; do not spray strong products in small, closed spaces.","保持通风；不要在狭小、封闭的空间喷强效产品。")],
  ad=[("Check the safety data sheet and label; never mix products; use the correct dilution, not more.","查看安全技术说明书和标签；不混用产品；按正确浓度稀释，不要加量。")],
  pp=[("Gloves and goggles for the product; a respirator only if the product's data sheet asks for it, with fitting and training.","适合产品的手套和护目镜；只有安全技术说明书要求时才用呼吸防护器，并做密合测试和培训。")]),
  [HOC,NCLEAN,EFACT],"General guidance, not linked to a cancer agent."),
 item("toilet-acid",[],H(
  ad=[("Do not mix toilet cleaners (acid) with bleach: the gases released can cause severe health effects. Use one product at a time and rinse before the next.","不要把洁厕剂（酸性）和漂白水混用：产生的气体可严重伤害健康。一次只用一种，冲干净再用下一种。")],
  en=[("Ventilate the room while using strong cleaners.","使用强效清洁剂时让房间通风。")],
  pp=[("Eye protection and gloves suited to corrosive products.","适合腐蚀性产品的护目镜和手套。")]),
  [HOC,EFACT],"EU-OSHA e-fact names mixing bleaching and toilet cleaning products."),
]
top3=[
 ("Your employer should choose the least hazardous cleaning product that does the job and disinfect only where needed.","用人单位应选能达到目的的、危害最小的清洁产品，只在必要时才消毒。","eliminate_substitute",NCLEAN),
 ("Never mix cleaning products (for example bleach with ammonia or toilet cleaner); you are entitled to training on every product, including how to dilute it.","绝不要混用清洁剂（如漂白水与氨水或洁厕剂）；你有权接受每种产品的培训，包括稀释方法。","administrative",NCLEAN),
 ("Work in ventilated rooms; gloves and goggles are provided free and come last, not instead of the other measures.","在通风的房间工作；手套和护目镜由用人单位免费提供，但排在其他措施之后，不能代替它们。","ppe",EFACT)]
us={"en":"The employer must give labels, safety data sheets and training for hazardous chemicals (29 CFR 1910.1200) and keep the workplace free of recognised serious hazards (OSH Act s.5(a)(1)); no OSHA standard covers cleaning work as such.",
    "zh":"雇主须就危险化学品提供标签、安全数据表和培训（29 CFR 1910.1200），并使工作场所没有已知的严重危害（《职业安全与健康法》第5(a)(1)条）；没有专门针对保洁工作的OSHA标准。"}
write(J,"Cleaner and janitor","保洁员、清洁工",ABOUT_PRE%J,top3,items,[],
 [LO("EU-OSHA","E-fact 41: Cleaners and dangerous substances","https://osha.europa.eu/sites/default/files/41_cleaners_dangerous_substances.pdf","en","eu",True),
  LO("NIOSH / OSHA","Protecting Workers Who Use Cleaning Chemicals (InfoSheet)","https://www.cdc.gov/niosh/docs/2012-126/pdfs/2012-126.pdf","en","us",True)]+LINKS_COMMON,
 us,"No documented link to a cancer agent for cleaning work: this file gives general protection guidance for cleaning chemicals and says so; the page should show the 'not evaluated' state (D3 decision 9). Tasks hosp-waste and night-office have no source for control measures and are not listed. For the EU the carcinogen Directive applies only where a carcinogen is present, so the rights line is general.",
 [HOC,NCLEAN,EFACT,C1200,CNLAW,CNRULE],
 extra={"no_documented_link":True,"general_guidance_note":{"en":"No link to a cancer-causing agent is documented for cleaning work. The measures here are general protection for cleaning chemicals, which can harm skin, eyes and lungs.","zh":"保洁工作目前没有记录在案的致癌物关联。这里的措施是针对清洁化学品的一般防护，这些产品可能伤害皮肤、眼睛和肺。"}})
