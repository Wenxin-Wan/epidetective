import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_sources import src, SRC

D3 = "/home/user/epidetective/research/workplace/d3-links"
OUT = "/home/user/epidetective/research/workplace/d4-controls"
LEVELS = ["eliminate_substitute", "engineering", "administrative", "ppe"]
ES, EN_, AD, PP = LEVELS

def M(level, en, zh, srcs):
    return {"level": level, "en": en, "zh": zh, "src": srcs if isinstance(srcs, list) else [srcs]}

# ---------------------------------------------------------------- generic respirator note
PPE_RESP = M(PP,
 "A respirator is the last layer, after the steps above. It must be the right type for the hazard, fitted to your face (fit test) and you need training. An ordinary dust mask does not stop vapours.",
 "呼吸防护用品是最后一道防线，要在上面各项措施之后才用。必须选对类型、做适合性检验(戴得严)并经过培训。普通防尘口罩挡不住有机蒸气。",
 ["RCS_WIKI", "CN_GBZ340_PPE"])

# ---------------------------------------------------------------- blocks by agent code
B = {}
B["silica"] = [
 M(ES, "Where there is a choice, use materials with little or no crystalline silica.",
       "有选择时，用二氧化硅含量很低或不含的材料。", "NIOSH_SIL"),
 M(EN_, "Cut, grind, drill and chip with water fed to the tool, or with a dust extractor fitted to the tool. Keep the tool in good order.",
        "切割、打磨、钻孔、凿击时，用带供水的工具，或装有吸尘罩的工具，并保持工具完好。", ["SIL_CFR", "CN_GBZ340"]),
 M(AD, "Clean up with an industrial vacuum with a fine-dust filter, or wet cleaning. Do not dry-sweep and do not blow dust off with compressed air.",
       "用带细尘过滤器的工业吸尘器或湿法清扫；不要干扫，也不要用压缩空气吹灰。", ["SIL_CFR_F", "RCS_WIKI_CLEAN", "CN_GBZ340_CLEAN"]),
 M(AD, "Your employer should assess the dust, have a written plan for each dusty task, train you and offer health checks.",
       "用人单位应当评估粉尘情况、为每项产尘作业制定书面方案、培训劳动者并组织职业健康检查。", ["SIL_CFR_G", "CN_RULE_HEALTH"]),
]
B["asbestos"] = [
 M(ES, "Leave asbestos materials undisturbed unless the job needs them removed. If they must be removed, only trained teams (with a permit where the law requires one) do it.",
       "含石棉材料能不动就不动；必须拆除时，只能由受过培训的队伍(法律要求许可的须持许可)去做。", "EU_ASB"),
 M(AD, "Before demolition or maintenance, the employer must find out whether asbestos is there (building records, survey). If nobody knows, treat the material as asbestos.",
       "拆除或维修前，用人单位应先查明有没有石棉(查建筑资料、做检测)；没人能确定时，按含石棉处理。", "EU_ASB"),
 M(EN_, "Wet the material, use a vacuum with a HEPA filter, enclose or isolate the work area, and put waste in leak-tight bags.",
        "把材料打湿，用带高效(HEPA)过滤器的吸尘器，把作业区封闭隔离，废料装入不漏的袋子。", ["ASB_CFR", "ASB_CFR_H"]),
 M(AD, "Your employer should have a written work plan, train you, keep work clothes apart from street clothes, give you a clean place to eat, offer health checks before and during exposure, and keep exposure records.",
       "用人单位应当有书面作业方案、培训劳动者、工作服与便服分开、提供不受污染的吃饭地方、在接触前和接触期间组织健康检查并保存接触记录。", "EU_ASB"),
 M(PP, "Many asbestos tasks require a respirator chosen and provided by the employer, fitted to you, with training. Never use an ordinary dust mask for asbestos.",
       "许多石棉作业要求戴呼吸防护用品，由用人单位选配、提供，要做适合性检验并经过培训。石棉作业不能用普通防尘口罩。", ["ASB_CFR_H", "RCS_WIKI"]),
]
B["lead"] = [
 M(AD, "The employer should find out before the job whether lead is in old paint, solder or flashing, and assess the exposure.",
       "开工前，用人单位应先弄清旧漆、焊锡、铅皮等是否含铅，并评估接触情况。", "LEAD_CFR_D"),
 M(EN_, "Use dust and fume controls at the source first (for example extraction or wet methods). A respirator only adds to these controls.",
        "先在源头控制粉尘和烟(例如抽风、湿法作业)；呼吸防护用品只是补充。", "LEAD_CFR_E"),
 M(AD, "No eating, drinking or smoking where lead dust is. Wash before breaks. Blood lead tests should be offered.",
       "有铅尘的地方不吃东西、不喝水、不吸烟；休息前先洗手洗脸；用人单位应安排血铅检测。", "LEAD_CFR_I"),
]
B["cr6"] = [
 M(ES, "Use cement with low soluble chromium (VI). In the EU, cement used by hand must stay under 2 mg/kg soluble chromium (VI) once hydrated.",
       "用可溶性六价铬含量低的水泥。在欧盟，手工使用的水泥遇水后可溶性六价铬须低于2毫克/千克。", "REACH47"),
 M(AD, "Wash off wet cement or mortar from skin. Where skin contact happens, the employer should provide washing facilities and clean change rooms.",
       "皮肤沾上湿水泥、砂浆要及时洗掉；有皮肤接触的，用人单位应提供洗手洗澡设施和干净的更衣室。", "CR6_CFR"),
]
B["solar"] = [
 M(EN_, "Provide shade (tent, shelter) for breaks and for work that can be done in it.",
        "为休息和能在阴凉处做的活提供遮阳(帐篷、棚子)。", "SUN"),
 M(AD, "Where possible, plan the hardest outdoor tasks outside the midday hours, when UV is strongest.",
       "能安排的话，把最重的户外活放在中午以外的时间，中午紫外线最强。", "SUN"),
 M(PP, "Long sleeves and trousers of tightly woven cloth, a hat with a brim all round, UV-blocking sunglasses. Sunscreen is an extra, not a replacement.",
       "穿织得紧密的长袖长裤，戴四周有帽檐的帽子和防紫外线的墨镜；防晒霜只是补充，不能代替。", "SUN"),
]
B["diesel"] = [
 M(ES, "Where possible use electric or lower-emission engines instead of older diesel engines.",
       "能换的话，用电动或排放更低的发动机代替老旧柴油发动机。", "DIESEL"),
 M(EN_, "Keep engines well maintained. In enclosed or semi-enclosed places, ventilate, or connect a hose to the exhaust pipe and vent it outside.",
        "发动机要保养好；在封闭、半封闭的地方要通风，或用软管接到排气管排到室外。", "DIESEL"),
 M(AD, "The employer should assess exhaust exposure, including in enclosed places where it builds up.",
       "用人单位应评估尾气接触情况，特别是尾气容易积聚的封闭场所。", "DIESEL"),
]
B["welding"] = [
 M(EN_, "Put a portable fume extractor close to the weld or solder joint and vent it away from other people. In a NIOSH test it cut fume from 2 to 60 mg/m3 down to 3 to 13 mg/m3.",
        "把移动式抽烟装置放在焊点或焊锡点附近，并把烟排到别人不在的地方。NIOSH的一项测试中，焊烟从2至60毫克/立方米降到3至13毫克/立方米。", "WELD44"),
]
B["wood"] = [
 M(EN_, "Use tools with dust extraction connected to a vacuum or collector; in a workshop, extraction at each machine.",
        "用带吸尘接口的工具，接上吸尘器或集尘器；在车间里，每台机器都装抽尘。", ["WOOD49", "OSHA_WOOD"]),
 M(AD, "Clean with a vacuum or wet methods. Do not blow dust off with compressed air.",
       "用吸尘器或湿法清洁，不要用压缩空气吹灰。", "CN_GBZ340_CLEAN"),
]
B["formaldehyde"] = [
 M(ES, "Choose boards, glues and varnishes with low formaldehyde emission. In the EU, furniture and wood-based articles have an emission limit of 0.062 mg/m3 from 6 August 2026.",
       "选甲醛释放量低的板材、胶和清漆。欧盟自2026年8月6日起，对家具和木质品的甲醛释放设了0.062毫克/立方米的上限。", "REACH_FORM"),
 M(EN_, "Bring in fresh air and take vapour away from where you breathe; work with windows open or extraction on.",
        "引入新鲜空气，把蒸气从呼吸的位置带走；开窗或开抽风。", "EU_CMR"),
]
B["solvent"] = [
 M(ES, "Use water-based paints, cleaners and strippers where the job allows. In the EU, paint strippers with 0.1% or more dichloromethane are restricted.",
       "条件允许时，用水性漆、水性清洗剂和水性脱漆剂。在欧盟，含0.1%及以上二氯甲烷的脱漆剂受限制。", ["REACH59", "VOC2004", "EU_CMR"]),
 M(EN_, "Take vapour away at the source: extraction or a booth for spraying, a low-pressure (HVLP) spray gun, fresh air indoors.",
        "在源头把蒸气抽走：喷漆用抽风或喷房、低压(HVLP)喷枪，室内要有新鲜空气。", ["PAINT5", "EU_CMR"]),
 M(AD, "Read the safety data sheet (SDS) of every paint, thinner and cleaner. The employer should check that products have one in Chinese or your language and not use products that lack it.",
       "每种漆、稀料、清洗剂都要看安全技术说明书(SDS)。用人单位应检查产品有没有中文说明书，没有的不应使用。", ["CN_RULE_24", "EU_CMR"]),
 M(AD, "Keep solvents in sealed, clearly labelled containers; limit the amount at the work place.",
       "溶剂装在密封、标签清楚的容器里；工作场所只放用得着的量。", "EU_CMR"),
 M(PP, "For solvent vapour you need a respirator with a vapour (gas) filter, and for spray mist a particle filter as well. A paper dust mask does not stop vapours. Fit test and training are needed.",
       "挡溶剂蒸气要用带气体(蒸气)滤盒的呼吸器，喷漆雾还要加颗粒物滤棉；纸质防尘口罩挡不住蒸气。要做适合性检验并经过培训。", ["CN_GBZ340_PPE", "PAINT5"]),
]
B["bitumen"] = [
 M(ES, "Ask the employer to use fume-suppressing asphalt.", "请用人单位使用低烟沥青(抑烟沥青)。", "KETTLE"),
 M(EN_, "Put the kettle downwind in the open, with the lid closed as much as possible, on firm level ground, never in a confined space. Use a kettle in good condition with working temperature controls. Chop the asphalt first and fill through the loading door, not the lid.",
        "沥青锅放在开阔通风的下风处，尽量盖紧锅盖，放在平稳的地面，不要放在密闭空间。锅要完好、温控有效。先把沥青切小，从加料门加料，不要开盖加。", "KETTLE"),
 M(AD, "Keep the temperature as low as the job allows (at least 25 degrees below the flash point, for fire safety). The supervisor marks off the area round the kettle.",
       "温度够用就好，不要为了熔得快而调高(至少比闪点低25度，防火)。班组长应把锅周围围起来，不让其他人靠近。", "KETTLE"),
 M(PP, "Hard hat, face shield, long sleeves, gloves, goggles and boots protect against splashes and skin contact. They do not remove the fume.",
       "安全帽、面罩、长袖、手套、护目镜和靴子能防溅和皮肤接触，但挡不住烟。", "KETTLE"),
]
B["coaltar"] = [
 M(AD, "Treat old roofs and old road surfaces as possibly containing coal tar. The employer should check before heating, milling or tearing them off, and plan the work from the result.",
       "旧屋面、旧路面可能含煤焦油沥青。用人单位应在加热、铣刨或拆除前先查明，并据此安排作业。", "EU_CMR"),
]
B["pcb"] = [
 M(AD, "Do not cut, open or burn old transformers, capacitors or sealants until the employer has identified what they contain. Specialists should handle them.",
       "没弄清含什么以前，不要切割、拆开或焚烧旧变压器、电容器、密封胶。应由专业人员处理。", "EU_CMR"),
]
B["creosote"] = [
 M(AD, "Handle treated timber as hazardous: wear gloves and long sleeves, do not eat or drink while handling it, wash afterwards, and keep work clothes apart from street clothes.",
       "防腐木、枕木按有害材料对待：戴手套、穿长袖，处理时不吃不喝，处理后洗手洗澡，工作服与便服分开。", "EU_CMR"),
 M(EN_, "Do not cut or sand treated timber without dust extraction; do not burn it.",
        "没有吸尘装置不要切割、打磨防腐木，也不要烧。", "CN_GBZ340"),
]

AGENT_CODE = {
 "Silica dust, crystalline (quartz/cristobalite)": ["silica"],
 "Asbestos (all forms)": ["asbestos"],
 "Lead compounds, inorganic": ["lead"],
 "Chromium(VI) compounds": ["cr6"],
 "Solar radiation": ["solar"],
 "Engine exhaust, diesel": ["diesel"],
 "Welding fumes": ["welding"],
 "Wood dust": ["wood"],
 "Formaldehyde": ["formaldehyde"],
 "Dichloromethane": ["solvent"],
 "Benzene": ["solvent"],
 "Trichloroethylene": ["solvent"],
 "Painter (occupational)": [],
 "Painter (maternal occupational)": ["solvent"],
 "Bitumens (oxidized, roofing)": ["bitumen"],
 "Coal-tar pitch": ["coaltar"],
 "Polychlorinated biphenyls": ["pcb"],
 "Creosotes": ["creosote"],
 "Pentachlorophenol": ["creosote"],
 "Carpentry and joinery": [],
}

# ---------------------------------------------------------------- task-specific extras
X = {}
X["painter"] = {
 "sanding-stripping": [
   M(EN_, "Sand with a sander connected to a vacuum (dust extraction), or use wet methods. Do not dry-sand old paint.",
          "打磨用接了吸尘器的打磨机，或用湿法；旧漆不要干磨。", ["SIL_CFR", "LEAD_CFR_E"]),
   M(AD, "Check old paint for lead and old fillers or textured coatings for asbestos before you sand, scrape or strip. If either is found, stop and tell the employer.",
         "打磨、刮、铲前先查旧漆含不含铅、旧腻子和拉毛涂层含不含石棉；查出来就停工，告诉用人单位。", ["LEAD_CFR_D", "EU_ASB"])],
 "mixing-thinning": [
   M(AD, "Do not use thinner or solvent to clean your skin. Keep lids on and use as little thinner as the job needs.",
         "不要用稀料、溶剂洗手洗皮肤；用完盖好盖子，稀料够用就好。", "EU_CMR")],
 "brush-roller": [
   M(AD, "Indoors, ventilate the room while painting and until the smell is gone. Others in the building should keep out of the room.",
         "室内刷漆时要通风，直到气味散去；无关的人不要进房间。", "EU_CMR")],
 "spray": [
   M(EN_, "Spray in a booth with air moving away from you, or with local extraction, using a low-pressure (HVLP) gun. These cut overspray a lot but do not remove it, so a respirator is still needed.",
          "在气流把雾吹离你的喷房里喷，或用局部抽风，并用低压(HVLP)喷枪。这样能大幅减少漆雾但不能全部消除，所以仍要戴呼吸器。", "PAINT5")],
 "exterior-old-buildings": [
   M(AD, "In old buildings or on demolition sites, ask whether an asbestos survey exists before you work on walls, ceilings and coatings.",
         "在旧建筑、拆除现场干活前，先问有没有石棉检测报告，再动墙面、顶面和涂层。", "EU_ASB")],
}
X["roofer"] = {
 "hot-bitumen": [],
 "torch-on": [
   M(EN_, "Keep the fume away from your face: work in open air with the air moving past you, and do not torch in closed roof spaces.",
          "让烟远离脸：在开阔处作业、让风从身边吹过，不要在封闭的屋顶空间里热熔。", "KETTLE")],
 "tear-off": [
   M(AD, "Before tearing off old roofing, the employer should check for asbestos (cement sheets, old felt), coal tar and lead flashing, and plan the work from the result. Roofers' asbestos work can need special rules, so do not start if nobody has checked.",
         "拆旧屋面前，用人单位应先查有没有石棉(水泥瓦、旧油毡)、煤焦油沥青和铅皮，并据此安排作业；没人查过就不要动手。", ["EU_ASB", "LEAD_CFR_D"])],
 "cutting": [
   M(EN_, "Cut tiles and sheets with a saw that feeds water to the blade, or with dust extraction. Do not use a dry angle grinder.",
          "切瓦片、板材用带供水的锯，或带吸尘的工具；不要用干切的角磨机。", "SIL_CFR")],
 "outdoors": [],
}
X["asbestos-demolition"] = {
 "strip-acm": [], "waste": [
   M(AD, "Wet waste before bagging, seal it in leak-tight labelled bags, and keep it out of the open until it is taken away.",
         "废料先打湿再装袋，用不漏的、有标签的袋子封好，运走前不要敞开放。", ["ASB_CFR", "EU_CMR"])],
 "demolition": [
   M(EN_, "Break walls and floors with water on the tool or with dust extraction. Mark and limit the area to the people who need to be there.",
          "拆墙破地时，用带水的工具或带吸尘的工具；划定作业区，只让必须在场的人进入。", ["SIL_CFR", "EU_ASB"])],
 "lagging": [
   M(ES, "New insulation must not contain asbestos: in the EU, making and processing asbestos products is prohibited.",
         "新的保温材料不能含石棉：欧盟禁止生产、加工石棉制品。", "EU_ASB_RED")],
 "cutting-boards": [
   M(AD, "Do not cut boards or sheets that may contain asbestos until the employer has identified them. Dust-free work comes first.",
         "没有查明前，不要切割可能含石棉的板材；优先用不产尘的做法。", "EU_ASB_RED")],
}
X["stone-worker"] = {
 "cut-slabs": [
   M(EN_, "Wet cutting with plenty of water at the blade or an extraction hood on the tool. Wet methods alone may not be enough with engineered stone, so also use extraction and check the dust levels.",
          "切割时刀口大量供水，或工具上装吸尘罩。加工人造石时，只用湿法可能不够，还要有抽风并检测粉尘。", ["SIL_CFR", "RCS_WIKI"])],
 "polish-edge": [
   M(EN_, "Polish and edge with water fed to the tool or with extraction on the tool, in a bay with ventilation. In NIOSH tests, extraction on grinders cut exposure more than water alone.",
          "抛光磨边用带供水或带吸尘的工具，在有通风的工位上做。NIOSH的研究显示，磨具上装抽风比单靠水降尘更多。", ["RCS_WIKI", "SIL_CFR"])],
 "drill-chisel": [
   M(EN_, "Drill with a shroud and dust collector, or with water at the bit. Use a HEPA vacuum to clean holes.",
          "钻孔用带罩的集尘装置或在钻头处供水；清孔用高效(HEPA)吸尘器。", "SIL_CFR")],
 "install": [
   M(AD, "Do as much cutting and shaping as possible in the workshop where controls exist, not on the customer's site. On site, cut with water or extraction and clean with a vacuum.",
         "尽量在有防护设施的车间里切割成形，少在客户现场做；现场切割要用水或抽尘，用吸尘器清扫。", ["NIOSH_SIL", "SIL_CFR"])],
 "clean-up": [
   M(AD, "Clean the workshop with a vacuum or wet methods only. Sweeping and compressed air put settled dust back into the air.",
         "车间只用吸尘器或湿法清扫；扫地、吹气会让落下的粉尘重新飞起来。", ["SIL_CFR_F", "RCS_WIKI_CLEAN"])],
}
X["construction-labourer"] = {
 "mix-concrete": [
   M(AD, "Handle wet cement, concrete and mortar so that skin stays clear of it, and wash it off at once.",
         "湿水泥、混凝土、砂浆尽量不沾皮肤，沾上马上洗掉。", "CR6_CFR")],
 "cut-drill": [
   M(AD, "In older buildings, ask whether an asbestos survey and a lead paint check exist before cutting or drilling.",
         "在老建筑里切割、钻凿前，先问有没有石棉检测、含铅涂料检查。", ["EU_ASB", "LEAD_CFR_D"])],
 "carry": [],
 "clean-site": [],
 "outdoors": [],
}
X["electrician"] = {
 "drill-chase": [
   M(EN_, "Drill and chase with a dust shroud and extractor on the tool, and use a HEPA vacuum to clean the hole or channel.",
          "钻孔、开槽用带罩子的吸尘设备，孔和槽用高效(HEPA)吸尘器清理。", "SIL_CFR"),
   M(AD, "Before drilling into old walls, boards or ceilings, ask for the asbestos survey or register.",
         "在旧墙、旧板、旧顶棚上钻孔前，先要石棉检测报告或台账。", "EU_ASB")],
 "solder-cable": [
   M(EN_, "Solder with an extractor close to the joint so fume does not reach your face.",
          "焊锡时在接点附近装抽烟装置，让烟不往脸上飘。", "WELD44")],
 "old-buildings": [
   M(ES, "If asbestos boards are in the way, ask the employer to have trained, permitted staff deal with them. Do not cut, break or drill them yourself.",
         "石棉板碍事时，请用人单位安排受过培训、有许可的人员处理；自己不要切、敲、钻。", "EU_ASB")],
 "plant-maint": [],
}
X["plumber-pipefitter"] = {
 "cut-thread": [],
 "solder-weld": [],
 "remove-lagging": [
   M(ES, "Do not strip old lagging yourself if it may contain asbestos. In the EU, removal firms need a permit, and workers need approved training first.",
         "旧保温层可能含石棉时，不要自己拆。在欧盟，拆除单位要有许可，工人要先接受规定的培训。", "EU_ASB")],
 "drilling": [
   M(EN_, "Drill through walls with a dust shroud and extractor on the tool, and clean with a HEPA vacuum. Ask for the asbestos survey first in older buildings.",
          "墙体钻孔用带罩子的吸尘设备，用高效(HEPA)吸尘器清理；老建筑先要石棉检测报告。", ["SIL_CFR", "EU_ASB"])],
}
X["carpenter-joiner"] = {
 "saw-plane-sand": [],
 "cut-boards": [
   M(EN_, "Cut boards with a saw connected to extraction, ideally outdoors or in a space with air extraction, and sweep nothing dry.",
          "切板材用接了抽尘的锯，最好在室外或有抽风的地方，不要干扫。", ["WOOD49", "CN_GBZ340_CLEAN"])],
 "glue-fix": [],
 "install": [
   M(AD, "In older buildings, check for asbestos boards and concrete dust sources before drilling or cutting. On site use tools with vacuum extraction.",
         "在老建筑里钻、切之前，先查有没有石棉板；现场用带吸尘的工具。", ["EU_ASB", "SIL_CFR"])],
 "treated-wood": [],
}
X["road-paver"] = {
 "hot-asphalt": [
   M(EN_, "The paver itself should have a working exhaust ventilation system. NIOSH guidance asks for at least 80% capture of the fume. Keep it maintained and ask that it is switched on.",
          "摊铺机本身应装有可用的排风系统。NIOSH指南要求烟气捕集率至少80%。要保养好并保持开启。", "PAVER")],
 "raking": [],
 "rolling": [],
 "milling": [
   M(EN_, "Use milling machines with an enclosed drum housing and conveyors and ventilation. If there is no ventilation, use a good water-spray system to stop dust being made and to knock it down.",
          "用滚筒和输送带封闭好、带通风的铣刨机；没有通风的，用好的喷水系统，既防止起尘，也把空中的粉尘压下去。", "MILL")],
 "plant": [],
}

# ---------------------------------------------------------------- substitution examples (job level)
SUBST = {
 "painter": [
   ("Water-based paints and cleaners in place of solvent-based ones; paint strippers without dichloromethane (restricted in the EU at 0.1% or more).",
    "用水性漆和水性清洗剂代替溶剂型；用不含二氯甲烷的脱漆剂(欧盟对含0.1%及以上的限制)。", "REACH59"),
   ("The EU limits the solvent (VOC) content of decorative paints, with lower limits for water-based products.",
    "欧盟限制装饰涂料的溶剂(VOC)含量，水性产品的限值更低。", "VOC2004")],
 "roofer": [
   ("Fume-suppressing asphalt instead of ordinary hot asphalt. The NIOSH 2022 toolbox talk tells workers to ask for it.",
    "用低烟(抑烟)沥青代替普通热沥青。NIOSH 2022年的班前会材料告诉工人要提出这一要求。", "KETTLE")],
 "asbestos-demolition": [
   ("Asbestos-free insulation for new work: in the EU the manufacture and processing of asbestos products is prohibited.",
    "新建工程用不含石棉的保温材料：欧盟禁止生产、加工石棉制品。", "EU_ASB_RED")],
 "stone-worker": [
   ("Stone with little or no crystalline silica instead of high-silica stone. NIOSH notes that some engineered stone products contain up to 95% crystalline silica.",
    "用二氧化硅含量很低或不含的石材代替高硅石材。NIOSH指出，有些人造石的结晶二氧化硅含量高达95%。", "NIOSH_SIL")],
 "construction-labourer": [
   ("Cement with low soluble chromium (VI): in the EU, 2 mg/kg or less once hydrated for cement used by hand.",
    "用可溶性六价铬低的水泥：欧盟规定手工使用的水泥遇水后不超过2毫克/千克。", "REACH47")],
 "electrician": [],
 "plumber-pipefitter": [],
 "carpenter-joiner": [
   ("Low-emission boards: the EU sets a formaldehyde emission limit of 0.062 mg/m3 for furniture and wood-based articles from 6 August 2026.",
    "用低释放量板材：欧盟自2026年8月6日起，对家具和木质品设了0.062毫克/立方米的甲醛释放上限。", "REACH_FORM")],
 "road-paver": [
   ("Electric or lower-emission engines instead of older diesel engines (EU-OSHA OSHwiki).",
    "用电动或排放更低的发动机代替老旧柴油发动机(EU-OSHA OSHwiki)。", "DIESEL")],
}

# ---------------------------------------------------------------- top3 per job
def T(level, en, zh, key, loc=None):
    return {"en": en, "zh": zh, "level": level, "source": src(key, loc)}

TOP3 = {
 "painter": [
   T(ES, "Use water-based paints, cleaners and strippers where the job allows. Your employer should replace the most harmful products first.",
         "条件允许时用水性漆、水性清洗剂和水性脱漆剂。用人单位应当先替换危害最大的产品。", "EU_CMR"),
   T(EN_, "Take dust and vapour away at the source: sander with vacuum extraction, spray in a booth or with extraction, fresh air indoors.",
          "在源头把粉尘和蒸气抽走：打磨机接吸尘器，喷漆用喷房或抽风，室内保证新鲜空气。", "PAINT5"),
   T(AD, "Before sanding or stripping old paint, find out whether it holds lead or asbestos. Your employer should assess this before the job.",
         "打磨、脱旧漆前，先查明含不含铅或石棉。用人单位应在开工前评估。", "LEAD_CFR_D")],
 "roofer": [
   T(ES, "Ask your employer to use fume-suppressing asphalt.", "请用人单位使用低烟(抑烟)沥青。", "KETTLE"),
   T(EN_, "Kettle downwind in the open, lid closed, working temperature controls, filled through the loading door.",
          "沥青锅放在开阔的下风处，盖紧锅盖，温控有效，从加料门加料。", "KETTLE"),
   T(AD, "Before tearing off old roofing, check for asbestos, coal tar and lead, and plan the work from the result.",
         "拆旧屋面前，先查有没有石棉、煤焦油沥青和铅，并据此安排作业。", "EU_ASB")],
 "asbestos-demolition": [
   T(AD, "Before demolition or maintenance, the employer must identify asbestos, draw up a plan of work and use trained staff (with a permit where required).",
         "拆除或维修前，用人单位应先查明石棉、制定作业方案、使用受过培训的人员(要求许可的须持许可)。", "EU_ASB"),
   T(EN_, "Wet the material, use HEPA vacuums, isolate the area and seal waste in leak-tight bags.",
          "把材料打湿，用高效(HEPA)吸尘器，隔离作业区，废料装入不漏的袋子。", "ASB_CFR"),
   T(AD, "Health checks before and during exposure, exposure records kept (in the EU for 40 years), clean eating area and separate clothes.",
         "接触前和接触期间做健康检查，接触记录保存(欧盟规定40年)，有干净的吃饭区，工作服与便服分开。", "EU_ASB")],
 "stone-worker": [
   T(ES, "Use stone with little or no crystalline silica where the customer and the job allow.",
         "客户和工程允许时，选二氧化硅含量很低或不含的石材。", "NIOSH_SIL"),
   T(EN_, "Water at the blade or extraction on the tool for every cut, grind, polish and drill, and good workshop ventilation.",
          "每次切割、打磨、抛光、钻孔都要刀口供水或工具带吸尘，车间要通风好。", "SIL_CFR"),
   T(AD, "Clean with a vacuum or wet methods, never by dry sweeping or compressed air.",
         "用吸尘器或湿法清扫，不要干扫，也不要用压缩空气吹。", "SIL_CFR_F")],
 "construction-labourer": [
   T(EN_, "Water or dust extraction on every tool that cuts, drills or breaks concrete and brick.",
          "切割、钻凿、破碎混凝土和砖的每一件工具都要带水或带吸尘。", "SIL_CFR"),
   T(AD, "Clean the site with a vacuum or wet methods, not by dry sweeping or blowing.",
         "用吸尘器或湿法清理工地，不要干扫或吹灰。", "SIL_CFR_F"),
   T(AD, "In older buildings, ask for the asbestos survey and a lead paint check before cutting or drilling.",
         "在老建筑里切割、钻凿前，先要石棉检测报告和含铅涂料检查。", "EU_ASB")],
 "electrician": [
   T(AD, "Before drilling into old walls, boards or ceilings, ask for the asbestos survey or register.",
         "在旧墙、旧板、旧顶棚钻孔前，先要石棉检测报告或台账。", "EU_ASB"),
   T(EN_, "Drill and chase with a dust shroud and extractor on the tool, and clean with a HEPA vacuum.",
          "钻孔、开槽用带罩子的吸尘设备，用高效(HEPA)吸尘器清理。", "SIL_CFR"),
   T(AD, "Where there is lead (solder, old paint): no eating or drinking at the work spot, wash before breaks, and ask about blood lead tests.",
         "有铅的地方(焊锡、旧漆)：工作位置不吃不喝，休息前洗手洗脸，可以问问血铅检测。", "LEAD_CFR_I")],
 "plumber-pipefitter": [
   T(AD, "Do not remove old lagging or boilers yourself if they may contain asbestos. The employer should identify the material and use trained, permitted staff.",
         "旧保温层、锅炉可能含石棉时不要自己拆。用人单位应先查明，并安排受过培训、有许可的人员。", "EU_ASB"),
   T(EN_, "Fume extractor close to the joint when soldering, brazing or welding, vented away from others.",
          "钎焊、焊接时，在接头附近装抽烟装置，排到别人不在的地方。", "WELD44"),
   T(EN_, "Drill through walls with a dust shroud and extractor on the tool.",
          "墙体钻孔用带罩子的吸尘设备。", "SIL_CFR")],
 "carpenter-joiner": [
   T(EN_, "Extraction at the tool or machine, connected to a vacuum or collector, for sawing, planing and sanding.",
          "锯、刨、打磨时，工具或机器上要有抽尘，接到吸尘器或集尘器。", "WOOD49"),
   T(ES, "Choose low-formaldehyde boards, glues and varnishes where the job allows.",
         "条件允许时选低甲醛释放的板材、胶和清漆。", "EU_CMR"),
   T(AD, "Clean with a vacuum or wet methods, not by blowing dust off with compressed air.",
         "用吸尘器或湿法清洁，不要用压缩空气吹灰。", "CN_GBZ340_CLEAN")],
 "road-paver": [
   T(EN_, "The paver should have a working fume exhaust system, kept maintained and switched on.",
          "摊铺机应有可用的排烟系统，保养好并保持开启。", "PAVER"),
   T(EN_, "Milling machines with enclosed drum housing and ventilation, or good water sprays, to control dust.",
          "铣刨机要有封闭的滚筒罩和通风，或有效的喷水系统来控制粉尘。", "MILL"),
   T(ES, "Electric or lower-emission engines, well maintained, in place of older diesel engines.",
         "用电动或排放更低的发动机代替老旧柴油发动机，并保养好。", "DIESEL")],
}

# ---------------------------------------------------------------- link-outs
def L(org, title, url, lang, jur): return {"org": org, "title": title, "url": url, "lang": lang, "jurisdiction": jur}
LINK_EU = [
 L("EU-OSHA", "Directive 2004/37/EC: carcinogens, mutagens or reprotoxic substances at work (summary)", SRC["EU_CMR"][1], "en", "eu"),
 L("EU-OSHA", "Directive 2009/148/EC: exposure to asbestos at work (summary)", SRC["EU_ASB"][1], "en", "eu"),
 L("EU-OSHA", "Roadmap on Carcinogens (home; not reachable in this session, not verified)", "https://roadmaponcarcinogens.eu/", "en", "eu"),
 L("INRS", "Silice cristalline: ce qu'il faut retenir (link only)", "https://www.inrs.fr/risques/silice-cristalline/ce-qu-il-faut-retenir.html", "fr", "eu"),
 L("INRS", "Amiante: ce qu'il faut retenir (link only)", "https://www.inrs.fr/risques/amiante/ce-qu-il-faut-retenir.html", "fr", "eu"),
 L("INRS", "Bâtiment et travaux publics (link only)", "https://www.inrs.fr/metiers/btp.html", "fr", "eu"),
 L("HSE (UK)", "COSHH essentials, good practice only (site not reachable in this session, not verified)", "https://www.hse.gov.uk/coshh/essentials/", "en", "intl"),
]
LINK_US = [
 L("NIOSH", "Hierarchy of Controls", SRC["HOC"][1], "en", "us"),
 L("NIOSH", "Silica and Worker Health", SRC["NIOSH_SIL"][1], "en", "us"),
 L("OSHA (eCFR)", "29 CFR 1926.1153 Respirable crystalline silica", SRC["SIL_CFR"][1], "en", "us"),
 L("OSHA (eCFR)", "29 CFR 1926.1101 Asbestos", SRC["ASB_CFR"][1], "en", "us"),
 L("OSHA (eCFR)", "29 CFR 1926.62 Lead", SRC["LEAD_CFR_D"][1], "en", "us"),
 L("OSHA (eCFR)", "29 CFR 1926.1126 Chromium (VI)", SRC["CR6_CFR"][1], "en", "us"),
]
LINK_CN = [
 L("国家卫生健康委员会", "工作场所职业卫生管理规定(第5号令)", SRC["CN_RULE"][1], "zh", "cn"),
 L("国家卫生健康委员会", "GBZ/T 340-2025 工作场所粉尘危害预防控制指南(推荐性标准)", SRC["CN_GBZ340"][1], "zh", "cn"),
]
EXTRA_LINKS = {
 "roofer": [L("NIOSH", "Construction toolbox talk: asphalt fumes, roofing operations", SRC["KETTLE"][1], "en", "us")],
 "road-paver": [L("NIOSH", "Engineering controls for hot mix asphalt pavers", SRC["PAVER"][1], "en", "us"),
                L("NIOSH", "Best practice controls for silica during asphalt pavement milling (2015-105)", SRC["MILL"][1], "en", "us")],
 "painter": [L("NIOSH", "Engineering controls database: spray painting (autobody analogue)", SRC["PAINT5"][1], "en", "us")],
 "carpenter-joiner": [L("NIOSH", "Engineering controls database: wood dust", SRC["WOOD49"][1], "en", "us")],
 "plumber-pipefitter": [L("NIOSH", "Engineering controls database: welding, portable local exhaust ventilation", SRC["WELD44"][1], "en", "us")],
 "electrician": [L("NIOSH", "Engineering controls database: welding, portable local exhaust ventilation", SRC["WELD44"][1], "en", "us")],
 "construction-labourer": [L("CDC", "Sun safety", SRC["SUN"][1], "en", "us"),
                           L("EU-OSHA", "OSHwiki: diesel exhaust", SRC["DIESEL"][1], "en", "eu")],
}

# ---------------------------------------------------------------- rights
US_SCOPE = {
 "painter": "29 CFR 1926.62 (lead) and 1926.1126 (chromium VI) apply to construction work; shop or factory painting falls under general-industry standards, not read here.",
 "roofer": "29 CFR 1926.1101 (asbestos) has its own provisions for roofing; there is no specific OSHA standard for asphalt fume in roofing, so the general duty clause applies (the NIOSH toolbox talk cites 1926.59 and Section 5(a)(1)).",
 "asbestos-demolition": "29 CFR 1926.1101 covers construction, demolition and removal; asbestos in general-industry or shipyard work has separate standards, not read here.",
 "stone-worker": "29 CFR 1926.1153 covers construction work such as on-site countertop installation; countertop fabrication shops are likely under the general-industry silica standard (29 CFR 1910.1053), which was not read here.",
 "construction-labourer": "Construction standards 29 CFR 1926.1153, 1926.1101, 1926.62 and 1926.1126 apply to this job; there is no OSHA standard for solar radiation or diesel exhaust, so only the general duty clause applies.",
 "electrician": "Construction standards apply on building sites; maintenance in plants falls under general-industry standards, not read here.",
 "plumber-pipefitter": "Construction standards apply on building sites; service work in occupied buildings may fall under other standards, not read here.",
 "carpenter-joiner": "No OSHA standard sets a wood dust or formaldehyde duty for construction carpentry in this research; the silica and asbestos construction standards apply where those dusts arise. Formaldehyde has a construction standard (29 CFR 1926.1148), not read here.",
 "road-paver": "No OSHA standard covers asphalt fume, solar radiation or diesel exhaust in paving, so the general duty clause applies; 29 CFR 1926.1153 covers silica from milling.",
}
def rights(job, agents):
    a = set(agents)
    eu_en = ("Directive 2004/37/EC covers carcinogens classified 1A or 1B and the processes in its Annex I (including hardwood dust, respirable crystalline silica from work processes, diesel exhaust, and coal tar or pitch PAHs), not every IARC agent; "
             "for those, Art. 4 requires replacement where technically possible, Art. 5 a closed system where possible, otherwise exposure as low as technically possible, and Art. 14 health surveillance.")
    eu_zh = "欧盟指令2004/37/EC适用于分类为1A、1B类的致癌物和附件一所列的工艺(含硬木粉尘、作业过程产生的可吸入结晶二氧化硅粉尘、柴油机尾气、煤烟煤焦油沥青中的多环芳烃)，并非所有IARC致癌物；对这些，第4条要求技术可行时替代，第5条要求尽可能封闭使用，否则把接触降到技术上可行的最低水平，第14条要求健康监护。"
    if "Asbestos (all forms)" in a:
        eu_en += " For asbestos, Directive 2009/148/EC also requires identifying asbestos before work, a plan of work, training, health assessment and exposure records."
        eu_zh += " 对石棉，指令2009/148/EC还要求作业前查明石棉、制定作业方案、培训、健康评估和保存接触记录。"
    us_std = []
    if "Silica dust, crystalline (quartz/cristobalite)" in a: us_std.append("29 CFR 1926.1153 (silica)")
    if "Asbestos (all forms)" in a: us_std.append("29 CFR 1926.1101 (asbestos)")
    if "Lead compounds, inorganic" in a: us_std.append("29 CFR 1926.62 (lead)")
    if "Chromium(VI) compounds" in a: us_std.append("29 CFR 1926.1126 (chromium VI)")
    us_en = "Under the OSH Act the employer must keep the workplace free of recognised hazards likely to cause death or serious harm (Section 5(a)(1), general duty clause)"
    if us_std: us_en += "; for this job the construction standards " + ", ".join(us_std) + " set specific duties"
    us_en += "."
    us_zh = "依据美国《职业安全与健康法》，雇主须使工作场所没有可能造成死亡或严重伤害的已知危害(第5条(a)(1)，一般责任条款)"
    if us_std: us_zh += "；本工种适用的建筑业标准有：" + "、".join(us_std)
    us_zh += "。"
    cn_en = ("Under the Law on Prevention and Control of Occupational Diseases and the NHC Provisions on Occupational Health Management at Workplaces (Order No. 5, Art. 4 and Art. 27), "
             "the employer is the responsible party for preventing occupational disease and should prefer new technology and materials that replace hazardous ones.")
    cn_zh = ("依据《中华人民共和国职业病防治法》和《工作场所职业卫生管理规定》(国家卫生健康委员会令第5号)第四条、第二十七条，"
             "用人单位是职业病防治的责任主体，应当优先采用有利于防治职业病危害的新技术、新材料，逐步替代有危害的技术和材料。")
    srcs = [src("DIR37"), src("EU_CMR"), src("GDC"), src("CN_RULE"), src("CN_RULE_27"), src("CN_LAW")]
    if "Asbestos (all forms)" in a: srcs.insert(1, src("EU_ASB"))
    for k in ("SIL_CFR", ) if "Silica dust, crystalline (quartz/cristobalite)" in a else (): srcs.append(src(k))
    if "Asbestos (all forms)" in a: srcs.append(src("ASB_CFR"))
    if "Lead compounds, inorganic" in a: srcs.append(src("LEAD_CFR_D"))
    if "Chromium(VI) compounds" in a: srcs.append(src("CR6_CFR"))
    return {"eu": {"en": eu_en, "zh": eu_zh}, "us": {"en": us_en, "zh": us_zh}, "cn": {"en": cn_en, "zh": cn_zh},
            "sources": srcs,
            "us_scope_note": US_SCOPE.get(job, ""), "notes": "EU articles 2, 4, 5, 14 and Annex I were read in the consolidated text (Publications Office). The US general duty clause and the Chinese Law on Prevention and Control of Occupational Diseases were not read in the original text (OSHA site and law hosts not reachable); no article numbers are cited for the Chinese law. The NHC Provisions articles (4, 27) were read on gov.cn."}

JOBNAME = {}

def build(job):
    d3 = json.load(open(f"{D3}/{job}.json"))
    tasks = d3["tasks"]
    agents_by_task = {}
    for it in d3["items"]:
        for t in it["tasks"]:
            agents_by_task.setdefault(t["id"], []).append(it["agent"])
    all_agents = [it["agent"] for it in d3["items"]]
    items = []
    skipped = []
    for t in tasks:
        ags = agents_by_task.get(t["id"], [])
        if not ags:
            skipped.append(t["id"]); continue
        measures = []
        seen = set()
        def add(m):
            k = (m["level"], m["en"])
            if k not in seen:
                seen.add(k); measures.append(m)
        for ag in ags:
            for code in AGENT_CODE[ag]:
                for m in B[code]:
                    if job == 'asbestos-demolition' and 'REACH47' in m['src']: continue
                    add(m)
        for m in X[job].get(t["id"], []): add(m)
        # respirator note when any dust/vapour/fume agent present
        if any(AGENT_CODE[a] and AGENT_CODE[a][0] not in ("solar",) for a in ags) and not any(m["level"] == PP and "respirator" in m["en"].lower() for m in measures):
            add(PPE_RESP)
        hier = {l: [] for l in LEVELS}
        srcs = {}
        for m in measures:
            hier[m["level"]].append({"en": m["en"], "zh": m["zh"]})
            for k in m["src"]:
                if k not in srcs: srcs[k] = src(k)
        if not hier[ES]:
            pass
        items.append({
          "for": {"agent": None, "agents": ags, "task": t["id"], "task_en": t["en"], "task_zh": t["zh"]},
          "hierarchy": hier,
          "sources": list(srcs.values()),
        })
    subs = [{"en": e, "zh": z, "source": src(k)} for e, z, k in SUBST[job]]
    links = LINK_EU + LINK_US + LINK_CN + EXTRA_LINKS.get(job, [])
    notes = []
    if skipped:
        notes.append("No item written for tasks without any D3 link (no agent to control): " + ", ".join(skipped) + ".")
    if not subs:
        notes.append("No sourced substitution example found for this job; none invented.")
    out = {
      "_about": "D4 controls for job '%s', written 2 Dec 2026 by research agent D4-construction from the D3 file of the same job. Summaries are in the agent's own words. Hierarchy of controls per NIOSH; employer duties first. Each measure carries sources in `sources` of its item; `verified` is true only where the source page or legal text was read in this session." % job,
      "job": job,
      "top3": TOP3[job],
      "items": items,
      "substitution_examples": subs,
      "link_outs": links,
      "rights": rights(job, all_agents),
      "sources": [src("HOC"), src("EU_CMR"), src("CN_RULE")],
      "notes": " ".join(notes) + " Item sources apply to the measures in the item, not necessarily to each sentence; sentences whose source is verified:false were reached only through search summaries.",
    }
    json.dump(out, open(f"{OUT}/{job}.json", "w"), ensure_ascii=False, indent=1)
    return out, skipped

if __name__ == "__main__":
    stats = []
    for job in TOP3:
        o, sk = build(job)
        nm = sum(len(h) for it in o["items"] for h in it["hierarchy"].values())
        unver = sorted({s["citation"][:60] for it in o["items"] for s in it["sources"] if not s["verified"]})
        stats.append((job, len(o["items"]), nm, len(o["substitution_examples"]), sk, unver))
    for s in stats: print(s)
