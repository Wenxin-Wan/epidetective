from gen_common import *
TS=S("NIOSH Engineering Controls Database, Control of Wood Dust for Table Saws","https://www.cdc.gov/niosh/engcontrols/ecd/detail50.html","Description of control; 'How well does this control work?' (page last reviewed 16 Nov 2018)",True,"reduces wood dust emissions by greater than 90 percent")
SA=S("NIOSH Engineering Controls Database, Control of Dust Exposure for Random Orbital Hand Sanders","https://www.cdc.gov/niosh/engcontrols/ecd/detail46.html","Description of control: extra exhaust and slotted sanding pad; about 90% less dust in tests",True)
HSEW=S("HSE (UK), Wood dust: what you need to know","https://www.hse.gov.uk/woodworking/wooddust.htm","extraction (LEV) at machines; vacuum not brush; health surveillance. HSE not reachable from this session; known only from a search summary",False)
# ---------- furniture-woodworker
J="furniture-woodworker"
items=[
 item("cut-edgeband",["Wood dust","Formaldehyde"],H(
  el=[("Use machines that are already built with dust extraction and enclosed cutting zones when you buy or replace equipment.","买或换设备时，选带集尘和封闭切削区的机器。")],
  en=[("Connect every saw, router and edge-bander to dust extraction at the point where dust is made. A hood over the saw blade, as well as extraction below the table, cut dust by more than 90% in NIOSH tests.","每台锯、铣、封边机都要在出尘点接上集尘。锯片上方加罩、台面下方也抽风，美国NIOSH试验中粉尘减少90%以上。"),
      ("Keep the extraction working: check filters, ducts and fans on a schedule.","集尘系统要保持有效：按计划检查滤袋、风管和风机。")],
  ad=[("Clean with a vacuum, not a broom or compressed air, so dust is not thrown back into the air.","用吸尘器清扫，不要用扫帚或压缩空气吹，免得灰尘再扬起来。"),
      ("Ask what the dust level is: employers should measure it, and tell you the result.","问问粉尘浓度是多少：用人单位应当检测并告知结果。")],
  pp=[("Only where the measures above cannot bring dust down: a respirator that suits fine dust, fitted and trained. A paper dust mask is not enough.","只有上述措施仍压不下来时才用：适合细粉尘的呼吸防护器，经过密合测试和培训。普通纸口罩不够。")]),
  [HOC,TS,HSEW,EUDIR],"Wood dust is Group 1 (IARC). Extraction wording follows NIOSH table-saw work; the same principle (capture at source) applies to edge-banders but no source for that machine was read."),
 item("sanding",["Wood dust","Formaldehyde"],H(
  en=[("Use sanders with built-in extraction, connected to a vacuum or collector; for hand sanders an extra exhaust and a slotted sanding pad cut dust by about 90% in NIOSH tests.","用自带集尘的砂光机并接上吸尘器或集尘系统；手持砂光机加大抽风、用开槽砂纸托盘，NIOSH试验中粉尘减少约90%。"),
      ("Sand lacquered or painted surfaces in a booth or at a downdraft table, not in the open workshop.","漆面打磨放在打磨房或下吸式打磨台，不要在敞开的车间里打。")],
  ad=[("Rotate or limit time on dusty sanding where you can, but this does not replace extraction.","尽量轮换或缩短粉尘大的打磨时间，但这不能代替集尘。"),
      ("Wash hands and face before eating; do not blow dust off clothes with air.","吃东西前洗手洗脸；不要用压缩空气吹衣服上的灰。")],
  pp=[("Sanding is where a respirator is most often needed in addition to extraction: choose one rated for fine dust, fitted to you, and replace filters on time.","打磨是除了集尘之外最常需要呼吸防护器的工序：选适合细粉尘的类型，做密合测试，按时换滤芯。")]),
  [HOC,SA,HSEW],"NIOSH figure is a laboratory result."),
 item("spraying",["Formaldehyde"],H(
  el=[("Choose finishes with less hazardous ingredients where the product allows it, and ask for the safety data sheet (SDS).","在产品允许的情况下选用有害成分较少的涂料，并索取安全技术说明书。")],
  en=[("Spray only in an exhausted spray booth, with air drawn away from your face; do not spray in the open workshop.","只在有排风的喷漆房里喷，气流要从你面前往外抽；不要在敞开车间里喷。"),
      ("Keep the booth filters and fans working and checked.","喷漆房的过滤棉和风机要保持有效并定期检查。")],
  ad=[("Employers must tell you in writing which hazards the products carry, train you, and measure the air; ask to see the results.","用人单位须如实告知所用产品的危害、培训你并检测空气；可以要求查看结果。"),
      ("Keep lids on containers; label everything.","容器盖好，所有容器贴标签。")],
  pp=[("If a respirator is needed for vapours, it needs a cartridge for organic vapours, fitting and training. A dust mask does not stop vapours.","需要防蒸气时，要用带有机蒸气滤盒的呼吸防护器，并做密合测试和培训。防尘口罩挡不住蒸气。"),("Gloves and overalls suited to the product.","耐所用产品的手套和工作服。")]),
  [HOC,C1048,C1200,EUDIR,CNLAW],"Formaldehyde is released from some lacquers and resin glues; US OSHA has a formaldehyde standard (29 CFR 1910.1048) with monitoring and medical surveillance. Booth wording is general hygiene practice; no booth-specific source was read."),
 item("mixing-paint",["Formaldehyde"],H(
  el=[("Ask your employer to buy ready-to-use products so that you mix less by hand.","请用人单位尽量采购可直接使用的产品，减少手工调配。")],
  en=[("Mix at a bench with local exhaust or inside the booth, not at the open drum.","在有局部排风的台面或喷漆房内调配，不要在敞开的桶边。")],
  ad=[("Read the SDS before mixing; follow the mixing ratio; close containers; keep unused thinner away from the work area.","调配前看安全技术说明书；按比例调；容器盖好；暂不用的稀释剂放离工位远一点。"),("Wash hands before eating or smoking.","吃东西、抽烟前洗手。")],
  pp=[("Chemical-resistant gloves and eye protection; a respirator with the right cartridge only if exposure cannot otherwise be kept down.","耐化学品的手套和护目镜；只有其他办法仍压不下来时才用带合适滤盒的呼吸防护器。")]),
  [HOC,C1200,CNLAW],"Task wording is general; thinner products can contain other solvents not covered by the D3 links."),
 item("glue-assembly",["Formaldehyde","Wood dust"],H(
  el=[("Choose glues and boards with lower formaldehyde release where the job allows it, and ask for the SDS.","在工艺允许时选甲醛释放少的胶和板材，并索取安全技术说明书。")],
  en=[("Ventilate gluing and pressing areas with local exhaust; extract at hot presses.","涂胶、压贴区做局部排风；热压机处单独抽风。")],
  ad=[("Keep glue pots covered; store glue away from where you eat; employers should measure formaldehyde and offer health checks if exposure is likely.","胶桶加盖；胶放在远离吃饭的地方；可能接触甲醛时，用人单位应检测空气并提供健康检查。")],
  pp=[("Gloves suited to the glue. A respirator only if the air cannot otherwise be kept low, and it must have a formaldehyde cartridge.","适合所用胶的手套；只有空气仍压不下来时才用呼吸防护器，且须带甲醛滤盒。")]),
  [HOC,C1048,EUDIR],"No source on specific glue brands was used and none is named."),
]
top3=[
 ("Your employer should fit dust extraction to every saw, edge-bander and sander, at the point where the dust is made, and keep it working.","用人单位应在每台锯、封边机、砂光机的出尘点安装集尘，并保持有效。","engineering",TS),
 ("Your employer must replace harmful materials with less harmful ones where possible and, where not, keep exposure as low as it can be; spraying and mixing belong in an exhausted booth.","用人单位应尽可能用危害较小的材料替代，做不到的要把接触降到最低；喷漆、调漆应在有排风的房间里进行。","eliminate_substitute",EUDIR),
 ("You are entitled to training, to know the hazards of what you use, and to health checks paid by the employer.","你有权接受培训、了解所用材料的危害，并由用人单位出钱做职业健康检查。","administrative",CNLAW),
]
subs=[]
us={"en":"No limit for wood dust is listed in the 29 CFR 1910.1000 tables; formaldehyde has its own standard requiring engineering and work-practice controls, exposure monitoring and medical surveillance (29 CFR 1910.1048), and hazard communication applies to all products (29 CFR 1910.1200); the OSH Act s.5(a)(1) general duty clause covers the rest.",
    "zh":"29 CFR 1910.1000 的表中没有木粉尘限值；甲醛有专门标准，要求工程控制和工作方法控制、接触监测和医学监护（29 CFR 1910.1048）；所有产品适用危害告知标准（29 CFR 1910.1200）；其余适用《职业安全与健康法》第5(a)(1)条一般义务条款。"}
write(J,"Furniture maker, wood-machinist, furniture sprayer and sander","家具制造、木工机械、喷漆打磨工",ABOUT_PRE%J,top3,items,subs,
 LINKS_COMMON+[LO("NIOSH","Engineering Controls Database: Control of Wood Dust for Table Saws","https://www.cdc.gov/niosh/engcontrols/ecd/detail50.html","en","us",True),LO("HSE (UK, as good practice)","Wood dust: what you need to know","https://www.hse.gov.uk/woodworking/wooddust.htm","en","intl",False)],
 us,"IARC evaluated furniture and cabinet-making as Group 1 (see D3 iarc_notes); no source for substitution of wood itself exists, so substitution_examples is empty. EU: work involving hardwood dusts is listed in Annex I of Directive 2004/37/EC (read in the original text); softwood dust is not listed there. HSE and stopcarcinogensatwork.eu hardwood-dust sheets were not reachable.",
 [HOC,TS,SA,EUDIR,CNLAW,CNRULE,C1048,C1000])

# ---------- shoe-leather-worker
J="shoe-leather-worker"
items=[
 item("glue",["Benzene","Trichloroethylene"],H(
  el=[("Do not use glues, primers or cleaning solvents that contain benzene. Your employer can check the safety data sheet and change to a benzene-free product.","不要用含苯的胶、处理剂和清洗剂。用人单位可查安全技术说明书，改用不含苯的产品。"),
      ("Where the process allows, move to water-based adhesives; the employer must prefer less harmful materials.","工艺允许时改用水性胶；用人单位应优先采用危害较小的材料。")],
  en=[("Do gluing and priming at benches with local exhaust that draws vapour away from the face, not in a shared open room.","刷胶、涂处理剂在有局部排风的工位进行，让蒸气从面前被抽走，不要在大家共用的敞开房间里。"),
      ("Keep glue and solvent containers closed when not in use; use small dispensers.","不用时盖好胶桶和溶剂罐；用小容量的取胶容器。")],
  ad=[("Employers must measure benzene in the air, tell workers the result and offer health checks (blood tests) where benzene is present.","有苯时，用人单位须检测空气并告知结果，并提供健康检查（含血液检查）。"),
      ("No eating, drinking or smoking at the gluing bench; wash hands before breaks.","胶工位不吃东西、不抽烟；休息前洗手。")],
  pp=[("Chemical-resistant gloves. For benzene vapour a respirator needs an organic-vapour cartridge changed on schedule, fitting and training; a dust mask does nothing.","耐化学品手套。防苯蒸气的呼吸防护器要用有机蒸气滤盒、按期更换，并做密合测试和培训；防尘口罩没有作用。")]),
  [HOC,C1028,EUDIR,EULAW,CNLAW,CNRULE],"Benzene-free adhesives are a regulator-style control (OSHA benzene standard: engineering controls first; EU Directive: replace if possible). Chinese national standard GB 19340-2014 limits harmful substances in shoe and bag adhesives (existence from a search listing only; limit values not read)."),
 item("cut-skive",["Leather dust"],H(
  en=[("Use cutting and skiving machines with dust collection at the blade.","裁皮、片皮机在刀口处设集尘。")],
  ad=[("Clean with a vacuum, not a brush or air hose.","用吸尘器清扫，不要用扫帚或气枪吹。")],
  pp=[("If dust remains, a respirator for fine dust, fitted and trained.","仍有粉尘时，用适合细粉尘的呼吸防护器，并做密合测试和培训。")]),
  [HOC,EUDIR,CNLAW],"No leather-dust-specific control source was read; measures apply the same capture-at-source principle as for wood dust (IARC links both to nasal cancer). Mark as general."),
 item("buff-grind",["Leather dust"],H(
  en=[("Fit buffing and grinding wheels with hoods and extraction; do not buff in the open room.","磨、抛机装罩并接集尘；不要在敞开的房间里打磨。"),
      ("Keep extraction working: check filters and ducts regularly.","集尘系统保持有效，定期检查滤袋和风管。")],
  ad=[("Vacuum or wet-clean dust; ask for dust measurements and results.","用吸尘器或湿法清理灰尘；要求提供粉尘检测结果。")],
  pp=[("A fitted respirator for fine dust where dust cannot be fully captured.","粉尘抽不干净时，用做过密合测试的细粉尘呼吸防护器。")]),
  [HOC,EUDIR,CNLAW],"General principle, as above."),
 item("tan-dye",["Formaldehyde"],H(
  el=[("Choose tanning and finishing chemicals with the least hazard and ask for the SDS.","选危害最小的鞣制和涂饰化学品，并索取安全技术说明书。")],
  en=[("Closed drums and tanks, local exhaust at mixing and spraying points.","用密闭桶和罐，在调配和喷涂点设局部排风。")],
  ad=[("Training on the chemicals used; no eating in the work area; exposure checks.","对所用化学品的培训；工作区内不吃东西；接触检测。")],
  pp=[("Gloves, apron and eye protection; a respirator with the right cartridge only when other measures are not enough.","手套、围裙、护目镜；其他措施不足时才用带合适滤盒的呼吸防护器。")]),
  [HOC,C1048,C1200],"The D3 link for formaldehyde in tanning is low confidence."),
]
top3=[
 ("Your employer should not use benzene-containing glues, primers or cleaning solvents, and should switch to a safer product (water-based where possible).","用人单位不应使用含苯的胶、处理剂和清洗剂，应改用更安全的产品（能用水性的就用水性）。","eliminate_substitute",C1028),
 ("Gluing and priming should be done at benches with local exhaust that pulls vapour away from your face.","刷胶、涂处理剂应在有局部排风的工位进行，把蒸气从面前抽走。","engineering",EUDIR),
 ("Buffing, grinding and cutting leather should have dust extraction at the machine, and cleaning should be by vacuum.","磨、抛、裁皮应在机器处设集尘，清扫用吸尘器。","engineering",HOC),
]
subs=[]
us={"en":"Benzene has its own OSHA standard: engineering controls and work practices first, respirators only to supplement them, exposure monitoring and medical surveillance (29 CFR 1910.1028); formaldehyde likewise (29 CFR 1910.1048); hazard communication applies to glues and solvents (29 CFR 1910.1200); no OSHA standard is specific to leather dust.",
    "zh":"苯有专门的OSHA标准：先用工程控制和工作方法控制，呼吸防护器仅作补充，并要求接触监测和医学监护（29 CFR 1910.1028）；甲醛同样（29 CFR 1910.1048）；胶和溶剂适用危害告知标准（29 CFR 1910.1200）；皮革粉尘没有专门的OSHA标准。"}
write(J,"Shoe, bag and leather worker","制鞋、箱包、皮革工",ABOUT_PRE%J,top3,items,subs,
 LINKS_COMMON+[LO("NIOSH","Engineering Controls Database","https://www.cdc.gov/niosh/engcontrols/ecd/","en","us",False)],
 us,"substitution_examples is empty: no source was read that documents benzene-free or water-based adhesive switches in shoe-making (only a search listing for China's GB 19340-2014). Task 'stitch' has no D3 agent link. Benzene limit in China, EU and US belongs in D5.",
 [HOC,C1028,C1048,C1200,EUDIR,CNLAW,CNRULE])

# ---------- textile-worker
J="textile-worker"
items=[
 item("spin-card",["Textile manufacturing industry","Mineral oils, untreated/mildly treated"],H(
  el=[("Use clean, highly refined or synthetic lubricants in modern machines instead of untreated mineral oils; ask for the SDS.","新式机器用精制或合成润滑油，不要用未精制矿物油；索取安全技术说明书。")],
  en=[("Enclose spindles and oil mists; fit extraction where oil mist forms.","锭子等部位加罩；有油雾处设抽风。")],
  ad=[("Wash skin with soap and water after contact; do not wipe hands on cloth soaked with oil; keep oil-soaked clothes out of your pocket.","接触油后用肥皂清水洗；不要用浸油的布擦手；不要把浸油的抹布放口袋。")],
  pp=[("Gloves and aprons that suit oils; change oil-soaked clothing.","耐油手套和围裙；浸油的衣服要换。")]),
  [HOC,EUDIR,CNLAW],"D3 flags this link as mainly past (mule spinning). Measures are general oil-mist and skin hygiene; no oil-specific control source was read."),
 item("sew-finish",["Formaldehyde"],H(
  el=[("Choose easy-care finishing resins with the lowest formaldehyde release; ask for the SDS.","选甲醛释放量最低的免烫整理树脂，并索取安全技术说明书。")],
  en=[("Ventilate resin-finishing and pressing areas with local exhaust.","树脂整理和熨烫压烫区做局部排风。")],
  ad=[("Employers should measure formaldehyde where resins are used, tell you the result and offer health checks.","使用树脂处，用人单位应检测甲醛、告知结果并提供健康检查。")],
  pp=[("Gloves; a respirator with a formaldehyde cartridge only if the air cannot otherwise be kept low.","手套；只有空气仍压不下来时才用带甲醛滤盒的呼吸防护器。")]),
  [HOC,C1048,EUDIR],""),
 item("dye-print",["Textile manufacturing industry","Benzidine","Trichloroethylene"],H(
  el=[("Do not use dyes made from benzidine; they have been controlled as carcinogens for decades. Check the dye's SDS and ask the supplier.","不要使用联苯胺系染料，它作为致癌物已被管制多年。查看染料的安全技术说明书，向供应商询问。"),
      ("Replace trichloroethylene scouring and spot-cleaning solvents with less hazardous cleaners where possible.","尽可能用危害较小的清洗剂代替三氯乙烯等去渍、洗涤溶剂。")],
  en=[("Mix and weigh dyes in closed or ventilated rooms; dosing systems instead of hand scooping powder.","染料称量和调配在密闭或通风的房间里进行；用定量加料代替手舀粉末。"),
      ("Local exhaust at dye vats and solvent baths.","染缸和溶剂槽设局部排风。")],
  ad=[("Do not use compressed air or dry sweeping on dye dust; no eating at dye stations; wash after work.","染料粉尘不要用压缩空气吹或干扫；染工位不吃东西；下班洗澡。"),("Ask for health checks and exposure records.","要求做健康检查并查看接触记录。")],
  pp=[("Gloves, apron and eye protection; fitted respirators only as a last step.","手套、围裙、护目镜；呼吸防护器只作最后一步，需做密合测试。")]),
  [HOC,C1003,EUDIR,CNLAW,CNRULE],"US OSHA regulates benzidine in 29 CFR 1910.1003 (open-vessel operations prohibited, wash on exit, no dry sweeping). D3 marks benzidine as mainly past."),
]
top3=[
 ("Your employer should not use benzidine-based dyes and should replace harmful solvents and oils with less harmful ones.","用人单位不应使用联苯胺系染料，并应用危害较小的溶剂和油剂替代有害的。","eliminate_substitute",C1003),
 ("Dyeing, resin finishing and solvent baths need local exhaust and closed or ventilated mixing rooms.","印染、树脂整理和溶剂槽需要局部排风，调配应在密闭或通风的房间。","engineering",EUDIR),
 ("You are entitled to know what is in the dyes and finishes, to be trained, and to health checks at the employer's cost.","你有权知道染料和整理剂的成分，接受培训，并由用人单位出钱做健康检查。","administrative",CNLAW),
]
us={"en":"Benzidine is regulated under 29 CFR 1910.1003 (13 carcinogens: controlled areas, no open-vessel operations, hygiene rules); formaldehyde has its own standard (29 CFR 1910.1048); hazard communication applies to dyes and finishes (29 CFR 1910.1200); the OSH Act general duty clause covers the rest.",
    "zh":"联苯胺受 29 CFR 1910.1003（13种致癌物）管制：受控区域、禁止开口容器作业、卫生规定；甲醛有专门标准（29 CFR 1910.1048）；染料和整理剂适用危害告知标准（29 CFR 1910.1200）；其余适用一般义务条款。"}
write(J,"Textile and garment worker","纺织、服装工人",ABOUT_PRE%J,top3,items,[],LINKS_COMMON,us,
 "substitution_examples is empty: no source read documents a specific dye or solvent switch in textiles. Textile manufacturing is IARC-evaluated (T1) but the evaluation names no single agent, so controls are by task and agent. Tasks 'weave-knit' and 'cut' have no D3 agent link.",
 [HOC,C1003,C1048,C1200,EUDIR,CNLAW,CNRULE])

# ---------- electronics-assembly
J="electronics-assembly"
items=[
 item("solvent-clean",["Trichloroethylene","Benzene","Dichloromethane"],H(
  el=[("Do not use degreasers or board-cleaning solvents containing benzene, trichloroethylene or dichloromethane. Ask for the SDS; many board cleaners are mixtures with unclear labels.","不要使用含苯、三氯乙烯或二氯甲烷的除油剂和洗板水。要看安全技术说明书；不少洗板水是成分不明的混合物。"),
      ("Switch to aqueous or less hazardous cleaners where the process allows; check the replacement for its own hazards.","工艺允许时改用水基或危害较小的清洗剂，并核查替代品自身的危害。")],
  en=[("Clean boards in a closed machine or at a station with local exhaust; do not wipe boards with solvent-soaked cloths in open rooms.","在密闭设备或有局部排风的工位清洗电路板；不要在敞开的房间里用浸了溶剂的布擦板。")],
  ad=[("Keep solvent containers closed; use small amounts; employers should measure the air and offer health checks (blood tests when benzene is possible).","溶剂容器要盖好、少量取用；用人单位应检测空气，并在可能有苯时提供健康检查（含血液检查）。")],
  pp=[("Solvent-resistant gloves. Only when other measures are not enough: a respirator with an organic-vapour cartridge, fitted and trained. A dust mask does not stop vapours.","耐溶剂手套。其他措施不足时才用带有机蒸气滤盒的呼吸防护器，需密合测试和培训。防尘口罩挡不住蒸气。")]),
  [HOC,C1028,C1052,EUDIR,CNLAW,CNRULE],"US OSHA has standards for benzene (1910.1028) and methylene chloride (1910.1052); trichloroethylene is covered by 1910.1000 tables and hazard communication. Chinese cases of benzene poisoning in electronics are reported in the D3 file."),
 item("glue-pot",["Benzene"],H(
  el=[("Choose benzene-free, solvent-free or low-solvent adhesives and potting compounds.","选不含苯、无溶剂或低溶剂的胶粘剂和灌封胶。")],
  en=[("Dispense in a ventilated station with local exhaust.","点胶、灌封在有局部排风的工位进行。")],
  ad=[("Read the SDS; keep containers closed; wash hands before breaks.","看安全技术说明书；容器盖好；休息前洗手。")],
  pp=[("Gloves suited to the adhesive.","适合所用胶的手套。")]),
  [HOC,C1028,EUDIR],""),
 item("wafer-wet",["Arsenic & inorganic arsenic compounds"],H(
  en=[("Wet benches and process tools should be closed and exhausted; gas cabinets and monitoring for toxic gases.","湿法工艺台应密闭并设排风；气体柜及有毒气体监测。")],
  ad=[("Strict hygiene and change of clothing; medical surveillance; no compressed air for cleaning.","严格卫生和更衣；医学监护；不用压缩空气清扫。")],
  pp=[("Protective clothing and, for maintenance on contaminated equipment, suitable respirators within a respirator programme.","防护服；维修被污染设备时，在呼吸防护计划下使用合适的呼吸防护器。")]),
  [HOC,C1018,EUDIR],"D3 flags this link as low confidence (industry named only). The measures follow the OSHA inorganic arsenic standard, not a semiconductor-specific source."),
]
top3=[
 ("Your employer should not use benzene, trichloroethylene or dichloromethane for cleaning and gluing, and should check every board-cleaning product's safety data sheet.","用人单位不应用含苯、三氯乙烯或二氯甲烷的洗板水或胶，并应核查每种洗板水的安全技术说明书。","eliminate_substitute",C1028),
 ("Cleaning and gluing should be in closed machines or at stations with local exhaust.","清洗和点胶应在密闭设备或有局部排风的工位进行。","engineering",EUDIR),
 ("You are entitled to know what your cleaning solvents contain, to be trained, to see air measurements and to health checks paid by the employer.","你有权知道洗板水成分、接受培训、查看空气检测结果，并由用人单位出钱做健康检查。","administrative",CNLAW),
]
us={"en":"Benzene (29 CFR 1910.1028), methylene chloride/dichloromethane (29 CFR 1910.1052) and inorganic arsenic (29 CFR 1910.1018) each have a standard requiring engineering and work-practice controls first, exposure monitoring and medical surveillance; trichloroethylene falls under the 29 CFR 1910.1000 tables and 29 CFR 1910.1200 hazard communication.",
    "zh":"苯（29 CFR 1910.1028）、二氯甲烷（29 CFR 1910.1052）和无机砷（29 CFR 1910.1018）各有专门标准，要求先用工程控制和工作方法控制、接触监测和医学监护；三氯乙烯适用 29 CFR 1910.1000 表和 29 CFR 1910.1200 危害告知标准。"}
write(J,"Electronics assembly and semiconductor worker","电子装配、半导体工人",ABOUT_PRE%J,top3,items,[],LINKS_COMMON,us,
 "substitution_examples is empty: the only candidate (NIOSH 1993 evaluation of a citrus cleaner) concerned a metal-parts shop, not electronics, and the substitute caused skin problems, so it was not used. n-Hexane (washing solvent, not IARC-classified) is a main neurotoxic hazard in Chinese electronics; not in scope here.",
 [HOC,C1028,C1052,C1018,EUDIR,CNLAW,CNRULE])
