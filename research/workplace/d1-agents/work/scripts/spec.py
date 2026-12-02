# Specification of D1 entries. Each entry:
# id, in_explorer, group (None -> take from explorer), vol_year (None -> explorer), rel, loomis, file(s), phrases, notes
# phrases: (text, [regex keywords that must all appear in the file], optional file override)
# file paths are relative to work/ (mono/, mono2/, qa/)
OC, MO, OG = "occupational_circumstance", "mainly_occupational", "occupational_and_general"
T1, T2, NL, AF = "Table 1", "Table 2", "not listed", "after 2017"

E = []
def add(**k): E.append(k)

# ---------------- occupational circumstances (explorer) ----------------
add(id="Acheson process (occupational)", rel=OC, loomis=T1, f="mono/mono111-03.txt",
    p=[("silicon carbide production by the Acheson process (furnace and mixing workers)", ["acheson"]),
       ("manufacture of abrasives and refractory materials from silicon carbide", ["abrasive|refractor"])])
add(id="Aluminium production", rel=OC, loomis=T1, f="mono/mono100F-22_new.txt",
    p=[("primary aluminium smelting: potroom workers (Soderberg and prebake cells)", ["soderberg","potroom"]),
       ("carbon anode and paste production for aluminium electrolysis", ["anode","pitch"])])
add(id="Art glass / glass containers / pressed ware manufacture", rel=OC, loomis=NL, f="mono/mono58-9.txt",
    p=[("manufacture of art glass, glass containers and pressed ware: furnace, batch-mixing and finishing work", ["glass"]),
       ("arsenic, lead and silica exposure in glassworks", ["arsenic|lead|silica"])])
add(id="Auramine production", rel=OC, loomis=T1, f="mono/mono100F-12_new.txt",
    p=[("manufacture of the dye auramine", ["auramine"]),
       ("chemical and dye manufacture", ["manufactur"])])
add(id="Carbon electrode manufacture", rel=OC, loomis=NL, f="mono/mono92-10.txt",
    p=[("production of carbon electrodes and anodes (coal-tar pitch binders; baking and handling)", ["electrode|anode","pitch"]),
       ("aluminium and steel industry electrode supply", ["aluminium|aluminum"])])
add(id="Carpentry and joinery", rel=OC, loomis=NL, f="mono/Suppl7-163.txt",
    p=[("carpenters and joiners: sawing, sanding and shaping wood", ["carpent|joiner"]),
       ("wood dust and solvent, paint and glue exposure on building sites", ["wood"])])
add(id="Coal gasification", rel=OC, loomis=T1, f="mono/mono100F-15_new.txt",
    p=[("coal gasification plants: gas producers, stokers and by-product workers", ["gasification","tar"]),
       ("exposure to coal-tar, PAHs and coal dust", ["polycyclic|pah|benzo"])])
add(id="Coal-tar distillation", rel=OC, loomis=T1, f="mono/mono100F-16_new.txt",
    p=[("coal-tar distillation plants: still and pitch workers", ["distill","pitch"]),
       ("handling of coal-tar products", ["tar"])])
add(id="Coke production", rel=OC, loomis=T1, f="mono/mono100F-18_new.txt",
    p=[("coke ovens: topside, battery and by-product workers", ["coke oven","battery|topside|oven"]),
       ("steel and iron industry coke plants", ["steel"])])
add(id="Dry cleaning", rel=OC, loomis=NL, f="mono/mono63-5.txt",
    p=[("dry-cleaning shops and laundries: machine operators, pressers, counter staff", ["dry.clean"]),
       ("exposure to perchloroethylene and other solvents", ["perchloroethylene|tetrachloroethylene"])])
add(id="Firefighter (occupational)", rel=OC, loomis=AF, f="mono/C06-Section_6-132.txt",
    p=[("firefighting: municipal, industrial and wildland fires, and fire investigation", ["firefight"]),
       ("exposure to combustion products at fires and in fire stations", ["exposure"])])
add(id="Haematite mining (underground)", rel=OC, loomis=T1, f="mono/mono100D-9_new.txt",
    p=[("underground haematite (iron ore) mining with radon exposure", ["haematite|hematite"]),
       ("underground mining and milling", ["underground","radon"])])
add(id="Hairdresser or barber (occupational)", rel=OC, loomis=NL, f="mono/mono99-17.txt",
    p=[("hairdressing and barbering salons: hair dyes, bleaches, perm solutions, sprays", ["hairdresser|barber","dye"]),
       ("mostly self-employed or small salons; high share of women", ["hairdresser"])])
add(id="Iron and steel founding", rel=OC, loomis=T1, f="mono/mono100F-34_new.txt",
    p=[("iron and steel foundries: furnace, moulding, core-making, fettling and cleaning rooms", ["foundr","fettl|mould|mold|core"]),
       ("silica sand, PAHs, metal fumes and formaldehyde from binders", ["silica","polycyclic|pah"])])
add(id="Isopropyl alcohol manufacture (strong acids)", rel=OC, loomis=T1, f="mono/mono100F-32_new.txt",
    p=[("isopropyl alcohol production by the strong-acid process (sulfuric acid hydration of propylene)", ["isopropyl","strong.acid|sulfuric"]),
       ("exposure to acid mists and isopropyl oils in the process", ["acid"])])
add(id="Magenta production", rel=OC, loomis=T1, f="mono/mono100F-13_new.txt",
    p=[("manufacture of the dye magenta (fuchsine)", ["magenta"]),
       ("aromatic-amine dye chemical manufacture", ["amine|aniline|toluidine"])])
add(id="Night shift work", rel=OC, loomis=AF, f="mono/124-12-Section6.txt",
    p=[("shift work with night work in health care, emergency services, transport, manufacturing and hospitality", ["night"])],
    notes="IARC Vol. 124 (2019) evaluated night shift work (including transmeridian air travel) as Group 2A; it replaces the earlier 'Shiftwork that involves circadian disruption', 2A (Vol. 98, 2010).")
add(id="Non-arsenical insecticides (application)", rel=OC, loomis=NL, f="mono/mono53-6.txt",
    p=[("spraying and application of non-arsenical insecticides (agriculture, vector control, pest control)", ["insecticide","spray|appl"]),
       ("occupational exposure of applicators and mixers", ["occupational"])])
add(id="Painter (occupational)", rel=OC, loomis=T1, f="mono/mono100F-35_new.txt",
    p=[("construction, industrial and maintenance painters; car and boat spray painting", ["painter","spray"]),
       ("exposure to solvents, pigments, fillers and paint strippers", ["solvent","pigment"]),
       ("paint manufacture", ["manufactur"])])
add(id="Painter (maternal occupational)", rel=OC, loomis=T1, f="mono/mono100F-35_new.txt",
    p=[("women painters exposed during pregnancy (childhood leukaemia in offspring)", ["matern|pregnan"])],
    notes="Explorer lists this separately. IARC list entry is Painter (occupational exposure as a), Group 1; maternal exposure is an exposure window, not a separate IARC agent.")
add(id="Petroleum refining (occupational)", rel=OC, loomis=NL, f="mono/mono45-6.txt",
    p=[("oil refineries: process operators, maintenance, laboratory and tank-farm workers", ["refiner"]),
       ("exposure to benzene, PAHs, hydrogen sulfide and asbestos insulation", ["benzene","polycyclic|pah"])])
add(id="Printing processes", rel=OC, loomis=NL, f="mono/mono65-5.txt",
    p=[("printing works: press operators, typesetters, bookbinders, ink handlers", ["printing"]),
       ("ink solvents, mineral oils and cleaning solvents", ["solvent","ink"])])
add(id="Rubber manufacturing industry", rel=OC, loomis=T1, f="mono/mono100F-36_new.txt",
    p=[("rubber tyre and rubber goods manufacture: compounding, curing, extrusion and moulding", ["rubber","curing|vulcani"]),
       ("exposure to fumes, solvents and aromatic amines", ["amine","solvent"])])
add(id="Soot (chimney sweeps)", rel=OC, loomis=T2, f="mono/mono100F-21_new.txt",
    p=[("chimney sweeping and cleaning of boilers and flues", ["chimney"]),
       ("soot exposure in combustion and heating industries", ["soot"])])
add(id="Textile manufacturing industry", rel=OC, loomis=NL, f="mono/mono48-18.txt",
    p=[("textile mills: spinning, weaving, dyeing, finishing", ["textile","dye|dyeing"]),
       ("cotton dust, solvents and dyes", ["dust"])])

# ---------------- mainly occupational agents (explorer category Occupational) ----------------
add(id="1,1,1-Trichloroethane", rel=MO, loomis=AF, f="qa/130.txt",
    p=[("metal degreasing and cleaning, aircraft and car maintenance", ["degreas"]),
       ("adhesives, coatings, inks and electronics", ["adhesive|coating|ink"])])
add(id="1,2-Dichloropropane", rel=MO, loomis=T2, f="mono/mono110-C03-1,2-Dichloropropane.txt",
    p=[("industrial solvent and degreaser, including in printing and paint-stripping", ["printing|paint"]),
       ("chemical intermediate (propylene oxide, chlorinated solvents)", ["intermediate"])],
    notes="Bile-duct cancer cluster in offset-printing workers cleaning presses in Japan.")
add(id="1,3-Butadiene", rel=MO, loomis=T2, f="mono/mono100F-26_new.txt",
    p=[("styrene-butadiene rubber and polybutadiene production", ["styrene.butadiene|rubber"]),
       ("petrochemical plants and butadiene monomer production", ["monomer|petrochemical"])])
add(id="2-Mercaptobenzothiazole", rel=MO, loomis=NL, f="mono/115-008-2MBT.txt",
    p=[("rubber vulcanisation accelerator: tyre and rubber goods manufacture", ["rubber"]),
       ("corrosion inhibitor and fungicide production", ["corrosion|inhibitor"])])
add(id="2-Naphthylamine", rel=MO, loomis=T2, f="mono/mono100F-10_new.txt",
    p=[("former production and use as a dye intermediate and rubber antioxidant", ["rubber|dye"]),
       ("chemical and dye manufacture (largely discontinued)", ["manufactur"])])
add(id="4-Aminobiphenyl", rel=MO, loomis=T2, f="mono/mono100F-6_new.txt",
    p=[("former use as a rubber antioxidant and dye intermediate", ["rubber|dye"]),
       ("laboratory and chemical manufacture workers", ["manufactur|laborator"])])
add(id="4-Chloro-ortho-toluidine", rel=MO, loomis=NL, f="mono/mono99-16.txt",
    p=[("manufacture of azo dyes and pigments (chlordimeform insecticide intermediate)", ["dye|pigment"]),
       ("chemical manufacturing workers", ["manufactur"])])
add(id="Acid mists, strong inorganic", rel=MO, loomis=T2, f="mono/mono100F-33_new.txt",
    p=[("sulfuric acid mist in pickling, electroplating and battery manufacture", ["pickling|electroplat|battery"]),
       ("manufacture of soaps, detergents, phosphate fertiliser and chemicals", ["soap|detergent|fertili"])])
add(id="Acrylonitrile", rel=MO, loomis=AF, f="mono/C02-Mono02-Acrylonitrile-136.txt",
    p=[("acrylonitrile production and its use in acrylic fibres, ABS/SAN plastics and nitrile rubber", ["acrylic|rubber|plastic"]),
       ("textile fibre spinning and plastics compounding", ["fibre|fiber"])],
    notes="Reclassified from 2B (Vol. 71, 1999) to Group 1 in Vol. 136, 2024.")
add(id="Asbestos (all forms)", rel=MO, loomis=T2, f="mono/013-asbestos-100C.txt",
    p=[("construction, demolition and renovation, insulation and roofing work", ["construction","insulation"]),
       ("shipbuilding and ship repair; brake and friction product manufacture", ["shipyard|shipbuild","brake|friction"]),
       ("asbestos mining, milling and asbestos-cement manufacture", ["mining","cement"])])
add(id="Benzidine", rel=MO, loomis=T2, f="mono/mono100F-7_new.txt",
    p=[("manufacture of benzidine-based dyes", ["dye"]),
       ("leather, paper and textile dyeing", ["leather|paper|textile"])])
add(id="Beryllium & beryllium compounds", rel=MO, loomis=T2, f="mono/mono100C-7-new.txt",
    p=[("beryllium ore extraction, alloy production and machining", ["alloy","machin"]),
       ("aerospace, nuclear, electronics and dental-laboratory work", ["aerospace|electronic","dental"])])
add(id="Bis(chloromethyl)ether; chloromethyl methyl ether", rel=MO, loomis=T2, f="mono/mono100F-25_new.txt",
    p=[("chemical manufacture: ion-exchange resin production and chloromethylation", ["ion.exchange|resin|chloromethylat"]),
       ("laboratory use as an alkylating agent", ["laborator"])])
add(id="Bitumens (hard, mastic asphalt work)", rel=MO, loomis=NL, f="mono/mono103-006-Bitumens.txt",
    p=[("mastic-asphalt work: roof and floor laying, waterproofing", ["mastic"]),
       ("road paving and asphalt mixing", ["paving|road"])])
add(id="Bitumens (oxidized, roofing)", rel=MO, loomis=NL, f="mono/mono103-006-Bitumens.txt",
    p=[("roofing: hot-applied oxidised bitumen on flat roofs", ["roofing"]),
       ("manufacture of roofing felts and shingles", ["felt|shingle"])])
add(id="Cadmium & cadmium compounds", rel=MO, loomis=T2, f="mono/mono100C-8-new.txt",
    p=[("cadmium smelting and refining; zinc and lead smelting by-product", ["smelt|refin"]),
       ("nickel-cadmium battery, pigment, plating and plastic-stabiliser manufacture", ["batter","pigment"]),
       ("soldering and brazing with cadmium alloys", ["solder|braz"])])
add(id="Chromium(VI) compounds", rel=MO, loomis=T2, f="mono/mono100C-9-new.txt",
    p=[("chromate and dichromate production; chrome plating", ["chromate","plating"]),
       ("stainless-steel welding and chromate-pigment paints and primers", ["weld","pigment"]),
       ("leather tanning and wood preservation", ["tann|leather","wood"])])
add(id="Cobalt metal with tungsten carbide", rel=MO, loomis=NL, f="mono/mono86-6E.txt",
    p=[("hard-metal (cemented carbide) tool production: powder handling, pressing and grinding", ["hard.metal|tungsten carbide"]),
       ("diamond-tool polishing", ["diamond"])],
    notes="Classified 2A in Vol. 86 (2006). Vol. 131 (2022) also put cobalt metal without tungsten carbide and soluble cobalt(II) salts in Group 2A; see separate entry.")
add(id="Coal-tar pitch", rel=MO, loomis=T2, f="mono/mono100F-17_new.txt",
    p=[("roofing and paving with coal-tar pitch; pitch-coated products", ["roofing","paving|road"]),
       ("electrode and refractory binder, aluminium and coke industries", ["electrode|aluminium|aluminum"])])
add(id="Creosotes", rel=MO, loomis=NL, f="mono/mono92-10.txt",
    p=[("wood preservation: pressure-impregnation plants and treated timber handling (railway sleepers, poles, fence posts)", ["wood","impregnat|preserv"]),
       ("creosote production in coal-tar distillation", ["creosote"])])
add(id="Dichloromethane", rel=MO, loomis=NL, f="mono/mono110-C04-Dichloromethane.txt",
    p=[("paint stripping and degreasing", ["strip","degreas"]),
       ("foam blowing, adhesive and pharmaceutical manufacture", ["adhesive|foam|pharmaceutical"])])
add(id="N,N-Dimethylformamide", rel=MO, loomis=NL, f="mono/115-010-DMF.txt",
    p=[("synthetic leather, polyurethane and acrylic fibre production (solvent)", ["leather|fibre|fiber","polyurethane|acrylic"]),
       ("pharmaceutical, pesticide and electronics manufacture", ["pharmaceutical|electronic"])])
add(id="Ethylene oxide", rel=MO, loomis=T1, f="mono/mono100F-28_new.txt",
    p=[("hospital and medical-device sterilisation", ["steriliz|sterilis"]),
       ("ethylene oxide and ethylene glycol production; spice fumigation", ["glycol","fumigat"])])
add(id="Formaldehyde", rel=OG, loomis=T2, f="mono/mono100F-29_new.txt",
    p=[("furniture, wood-panel, resin and plastics manufacture", ["furniture|wood","resin"]),
       ("pathology and anatomy laboratories, hospitals, embalming and funeral services", ["pathology|anatomy|embalm"])],
    notes="Explorer category is Occupational; kept as occupational_and_general because indoor air and consumer products also contribute (IARC Vol. 100F).")
add(id="Hydrazine", rel=MO, loomis=NL, f="mono/115-012-HDZ.txt",
    p=[("production of blowing agents, pesticides and pharmaceuticals", ["blowing|pesticid"]),
       ("rocket and aerospace propellant handling; boiler-water treatment", ["propellant|rocket","boiler"])])
add(id="Leather dust", rel=MO, loomis=T2, f="mono/mono100C-13-new.txt",
    p=[("leather and shoe manufacture and repair: cutting, buffing and sanding", ["shoe|boot|footwear","buff|sand|grind"]),
       ("tanneries", ["tann"])])
add(id="Mineral oils, untreated/mildly treated", rel=MO, loomis=T2, f="mono/mono100F-19_new.txt",
    p=[("metalworking with cutting oils (machining, tool setting)", ["metalwork|machin"]),
       ("cotton and jute spinning; printing; lubricant use", ["spinning|printing|lubricant"])])
add(id="Nickel compounds", rel=MO, loomis=T2, f="mono/mono100C-10-new.txt",
    p=[("nickel mining, smelting and refining", ["smelt","refin"]),
       ("electroplating, stainless-steel and alloy production, welding", ["plating","weld"]),
       ("nickel-cadmium and nickel-metal-hydride battery manufacture", ["batter"])])
add(id="Pentachlorophenol", rel=MO, loomis=T2, f="mono/117-008-Pentachlorophenol.txt",
    p=[("wood preservation and treated-timber handling; sawmills", ["wood"]),
       ("manufacture of PCP; agricultural use as pesticide", ["manufactur","pesticid|agricultur"])])
add(id="Polychlorophenols & sodium salts (mixed)", rel=MO, loomis=NL, f="mono/mono71-34.txt",
    p=[("wood preservation (antisapstain) and timber treatment", ["wood"]),
       ("production of chlorophenol-based pesticides", ["pesticid|fungicid|herbicid"])])
add(id="Shale oils", rel=MO, loomis=T2, f="mono/mono100F-20_new.txt",
    p=[("shale oil extraction and refining (oil shale industry)", ["shale"]),
       ("exposure to oil mist and fumes in retorting and refining", ["refin|retort"])])
add(id="Silica dust, crystalline (quartz/cristobalite)", rel=OG, loomis=T2, f="mono/mono100C-14-new.txt",
    p=[("mining, quarrying and tunnelling", ["quarr","mining"]),
       ("foundries, ceramics, glass and cement; stone and concrete cutting; sandblasting", ["foundr","ceramic","sandblast|blasting"]),
       ("construction: demolition, drilling, grinding concrete and masonry", ["construction"])],
    notes="Explorer category is Occupational; occupational_and_general because natural and consumer sources exist, but nearly all substantial exposure is at work.")
add(id="Silicon carbide, fibrous", rel=MO, loomis=NL, f="mono/mono111-03.txt",
    p=[("silicon carbide whisker and fibre production; composite and ceramic-reinforcement manufacture", ["whisker|fibre|fiber"]),
       ("silicon carbide production by the Acheson process", ["acheson"])],
    notes="Explorer and the IARC 2019 list give fibrous silicon carbide 2B (Vol. 111, 2017); silicon carbide whiskers are a separate row (see that entry).")
add(id="Styrene", rel=MO, loomis=AF, f="mono/121-007-Mono01.txt",
    p=[("reinforced-plastics and fibreglass boat building (hand lay-up)", ["boat|reinforced|fibreglass|fiberglass|glass.reinforced"]),
       ("polystyrene, resin and rubber production", ["polystyrene","rubber|resin"])])
add(id="Sulfur mustard", rel=MO, loomis=T2, f="mono/mono100F-30_new.txt",
    p=[("manufacture and military handling of mustard gas; destruction of chemical weapons stockpiles", ["war|military|weapon","manufactur"])])
add(id="Tetrachloroethylene", rel=MO, loomis=NL, f="mono/mono106-002_new.txt",
    p=[("dry cleaning", ["dry.clean"]),
       ("metal degreasing and textile finishing", ["degreas","textile"])])
add(id="Trichloroethylene", rel=MO, loomis=T2, f="mono/mono106-001_new.txt",
    p=[("vapour degreasing of metal parts", ["degreas"]),
       ("manufacture of refrigerants and other chemicals; printing, textiles and dry cleaning", ["refrigerant|intermediate","printing|dry.clean"])])
add(id="Trivalent antimony", rel=MO, loomis=AF, f="mono/C02-Mono02-131.txt",
    p=[("antimony trioxide as flame-retardant synergist in plastics, textiles and rubber", ["flame"]),
       ("glass, ceramics and pigment production; smelting", ["glass|ceramic","smelt"])],
    notes="Vol. 131 (2022) classified trivalent antimony compounds as 2A (antimony trioxide had been 2B in Vol. 47, 1989).")
add(id="Vinyl chloride", rel=MO, loomis=T2, f="mono/mono100F-31_new.txt",
    p=[("vinyl chloride monomer and PVC polymerisation plants (autoclave cleaning)", ["polymeri","poly\\(vinyl chloride\\)|pvc"]),
       ("PVC processing and compounding", ["process"])])
add(id="Welding fumes", rel=MO, loomis=T2, f="mono/mono118-C06.txt",
    p=[("welding in shipbuilding, construction, metal fabrication, car repair", ["weld"])],
    notes="Settings come only from Loomis Table 2 ('various work environments where welding is performed'); the Vol. 118 monograph exposure chapter was not read. Add job tasks (shipbuilding, construction, metal fabrication) from Vol. 118 Section 1 in V1.")
add(id="Wood dust", rel=MO, loomis=T2, f="mono/mono100C-15-new.txt",
    p=[("sawmills, furniture and joinery shops, and construction carpentry", ["sawmill","furniture"]),
       ("forestry and logging; wood-panel and pulp manufacture", ["forestry|logging","panel|particle|pulp"])])
add(id="alpha-Chlorinated toluenes & benzoyl chloride", rel=MO, loomis=NL, f="mono/mono71-19.txt",
    p=[("production of benzoyl chloride, benzotrichloride and benzyl chloride (dyes, pesticides, plastics intermediates)", ["benzotrichloride|benzyl chloride|benzal"]),
       ("chemical manufacture workers", ["manufactur"])])
add(id="ortho-Toluidine", rel=MO, loomis=T2, f="mono/mono100F-11_new.txt",
    p=[("manufacture of dyes, pigments and rubber chemicals", ["dye","rubber"]),
       ("clinical and pathology laboratories", ["laborator"])])

# ---------------- other explorer agents with substantial work exposure ----------------
add(id="Arsenic & inorganic arsenic compounds", rel=OG, loomis=T2, f="mono/mono100C-6_new.txt",
    p=[("copper, lead and gold smelting and refining; mining", ["smelt"]),
       ("wood preservation, glass and pesticide manufacture; semiconductor production", ["wood","glass|semiconductor"])])
add(id="Benzene", rel=OG, loomis=T2, f="mono/120-12-Section6.txt",
    p=[("petroleum refining and fuel distribution", ["petroleum|refin|gasoline"])],
    notes="Vol. 120 (2017/2018) reconfirmed Group 1 with additional cancers; exposure settings from Loomis Table 2: manufacture and use of paints, rubber products, glues; petrol distribution; shoe manufacturing and repair.")
add(id="Automotive gasoline", rel=OG, loomis=AF, f="qa/138.txt",
    p=[("gasoline production, transport and vehicle refuelling", ["refuel"]),
       ("service-station attendants, tanker workers, pump repairers and car mechanics", ["service station","mechanic"])],
    notes="Group 1 in Vol. 138 (2025; volume published July 2026); previously 2B (Vol. 45, 1988). MTBE and ETBE 2B in the same volume (not in the explorer).")
add(id="Engine exhaust, diesel", rel=OG, loomis=T2, f="mono/mono105-005-Diesel-S5-S6.txt",
    p=[("professional drivers, bus and truck depot workers, mechanics", ["driver|mechanic"]),
       ("underground mining and tunnelling; railway, port and airport work", ["mining|miner","railway|railroad"])])
add(id="Solar radiation", rel=OG, loomis=T2, f="mono/mono100D-6_new.txt",
    p=[("outdoor work: farming, fishing, construction, roofing, road work, lifeguards, mountain guides", ["outdoor"]),
       ("outdoor workers receive a larger share of lifetime UV dose", ["occupational"])])
add(id="X- and gamma-radiation", rel=OG, loomis=T2, f="mono/mono100D-7_new.txt",
    p=[("medical and dental radiography, radiotherapy, interventional cardiology", ["radiograph|radiolog"]),
       ("nuclear industry, industrial radiography, aircrew", ["nuclear","aircrew|flight|aircraft"])])
add(id="Radon-222 & decay products", rel=OG, loomis=T2, f="mono/mono100D-9_new.txt",
    p=[("underground mining (uranium and other ores); tunnelling", ["underground","uranium"]),
       ("caves, spas, basements and ground-floor workplaces", ["indoor|dwelling"])])
add(id="Plutonium", rel=MO, loomis=T2, f="mono/mono100D-9_new.txt",
    p=[("nuclear weapons and fuel production workers (Mayak, Rocky Flats, Sellafield)", ["plutonium"])])
add(id="Uranium, mixture of isotopes", rel=OG, loomis=NL, f="mono/mono100D-9_new.txt",
    p=[("uranium mining, milling and enrichment", ["uranium"])],
    notes="Group 1 listing created July 2023 by splitting uranium out of 'Radionuclides, alpha-particle-emitting' (IARC list note 2).")
add(id="Thorium-232 & decay products", rel=OG, loomis=NL, f="mono/mono100D-9_new.txt",
    p=[("thorium refining, gas-mantle and optical-glass production; monazite sand processing", ["thorium"])])
add(id="Radium-224 & decay products", rel=OG, loomis=T2, f="mono/mono100D-9_new.txt",
    p=[("radium dial painting (luminising) and radium handling", ["radium","dial|luminous|luminis"])])
add(id="Radium-226 & decay products", rel=OG, loomis=T2, f="mono/mono100D-9_new.txt",
    p=[("radium dial painting (luminising) and radium handling", ["radium","dial|luminous|luminis"])])
add(id="Radium-228 & decay products", rel=OG, loomis=T2, f="mono/mono100D-9_new.txt",
    p=[("radium handling and radium-contaminated materials", ["radium"])])
add(id="Radioiodines, incl. iodine-131", rel=OG, loomis=T2, f="mono/mono100D-10_new.txt",
    p=[("nuclear medicine and nuclear power staff; accident clean-up workers", ["nuclear","accident|clean"])])
add(id="UV emissions from welding", rel=MO, loomis=T2, f="mono/mono118-C06.txt",
    p=[("arc welding and welders' helpers/bystanders", ["weld"])],
    notes="Group 1 listing created September 2022 by splitting welding UV out of 'Ultraviolet radiation'; Vol. 118 (2017).")
add(id="Outdoor air pollution", rel=OG, loomis=T2, f="mono/mono109-C07-Section_6.txt",
    p=[("traffic police, taxi/bus/truck drivers, street vendors and other outdoor workers in polluted cities", ["outdoor|exposure"])],
    notes="Where-at-work phrases come from Loomis Table 2 (workers spending most time in polluted outdoor environments). The Vol. 109 section-6 file does not discuss workers.")
add(id="Tobacco smoke, secondhand", rel=OG, loomis=T2, f="mono2/mono100E-7_new.txt",
    p=[("hospitality, casinos, bars and other indoor workplaces where smoking is allowed", ["occupational"])],
    notes="Settings (restaurants, bars, casinos, planes) from Loomis Table 2.")
add(id="Lead compounds, inorganic", rel=OG, loomis=NL, f="mono/mono87-14.txt",
    p=[("lead smelting, battery manufacture and recycling", ["batter","smelt"]),
       ("soldering, ceramics glazing, painting and bridge/steel demolition", ["solder|glaz|paint"])])
add(id="Polychlorinated biphenyls", rel=OG, loomis=T2, f="mono/mono107-006-PCBs-S5-S6.txt",
    p=[("manufacture and repair of transformers and capacitors", ["capacitor|transformer"]),
       ("waste incineration, recycling and building demolition", ["demolition|incinerat|recycl"])])
add(id="2,3,7,8-TCDD (dioxin)", rel=OG, loomis=T2, f="mono/mono100F-27_new.txt",
    p=[("chlorophenol and herbicide (2,4,5-T) production and spraying", ["herbicide|chlorophenol"]),
       ("waste incineration, pulp bleaching and metal recycling", ["incinerat"])])
add(id="Lindane", rel=OG, loomis=T2, f="mono/Vol113-008-LIN-01032019.txt",
    p=[("lindane production, seed and wood treatment, and veterinary/agricultural application", ["manufactur|production","wood|seed|livestock"])])
add(id="DDT", rel=OG, loomis=NL, f="mono/Vol113-007-DDT-01032019.txt",
    p=[("vector-control spraying (malaria) and DDT production", ["spray","malaria|vector"])])
add(id="Glyphosate", rel=OG, loomis=NL, f="mono/mono112-C04-Glyphosate.txt",
    p=[("agriculture, forestry, landscaping and weed control: mixers, loaders and sprayers", ["forest|agricultur","spray|applicat"])])
add(id="Malathion", rel=OG, loomis=NL, f="mono/mono112-C01-Malathion.txt",
    p=[("pesticide manufacture, agricultural application, mosquito and medfly control, and use in public health programmes", ["applicat","mosquito|medfly|public health"])])
add(id="Diazinon", rel=OG, loomis=NL, f="mono/mono112-C03-Diazinon.txt",
    p=[("agricultural and veterinary use; sheep dip, orchard and greenhouse application", ["applicat|spray","sheep|livestock|greenhouse|orchard"])])
add(id="Dieldrin / aldrin", rel=OG, loomis=NL, f="mono/117-011-Aldrin-Dieldrin.txt",
    p=[("termite control and agricultural pest control (historical); pesticide manufacture", ["termite","manufactur"])],
    notes="Use now banned in most countries; occupational exposure is mainly historical or from legacy contamination.")
add(id="Perfluorooctanoic acid (PFOA)", rel=OG, loomis=AF, f="mono/C06-Section_6-135.txt",
    p=[("fluoropolymer and PFAS manufacture; firefighting foam use; textile, paper and carpet treatment", ["firefight|fluoropolymer|manufactur"])],
    notes="Group 1 in Vol. 135 (2023). PFOS is 2B in the same volume (not in the explorer). Section-6 file is a short evaluation; exposure details need V1 against the Q&A.")
add(id="Chlorophenoxy herbicides", rel=OG, loomis=NL, f=None,
    p=[("herbicide manufacture and spraying in agriculture and forestry", [])],
    notes="Explorer lists group 2B (Vol. 41, Sup 7, 71). Phrase unverified (2,4-D evaluation text not read).")
add(id="Talc (perineal use)", rel=OG, loomis=AF, f="mono/C01-Mono01-Talc-136.txt",
    p=[("talc mining and milling; paper, rubber, ceramics, paint and cosmetics manufacture", ["mining","paper|rubber|ceram"])],
    notes="AMBIGUOUS: the explorer entry is perineal use (ovarian cancer); IARC Vol. 136 (2024) evaluated talc itself as Group 2A (limited evidence in humans for ovarian cancer, strong mechanistic evidence); talc containing asbestiform fibres is Group 1 (Vol. 14/42, Sup 7). The occupational phrases come from the exposure chapter of Vol. 136.")
add(id="Magnetic fields, extremely low-frequency", rel=OG, loomis=NL, f="mono/mono80-6E.txt",
    p=[("electric utility workers, welders, railway and electrical-equipment workers", ["occupation"])],
    notes="Group 2B (Vol. 80, 2002; childhood leukaemia). Occupational exposure phrases: unverified beyond keyword 'occupation'; V1 should check Vol. 80 Section 1.")
add(id="Radiofrequency electromagnetic fields (glioma, acoustic neuroma)", rel=OG, loomis=NL, f="mono/mono102-010-Summary-Evaluation.txt",
    p=[("radar, broadcasting, telecommunications and industrial heating/sealing work; occupational exposure", ["occupation"])],
    notes="Group 2B (Vol. 102, 2011). Unverified beyond keyword; V1 should check Vol. 102 Section 1.")
add(id="Frying, high-temperature emissions", rel=OG, loomis=NL, f="mono/mono95-6.txt",
    p=[("professional cooking: restaurant, canteen and commercial kitchen staff", ["cook|frying"])],
    notes="Group 2A (Vol. 95, 2010). Explorer category Environmental. Phrase unverified beyond keyword.")
add(id="Aflatoxins", rel=OG, loomis=T1, f="mono2/mono100F-23_new.txt",
    p=[("handling and processing of contaminated grain, peanuts and animal feed", ["grain","feed"]),
       ("food manufacture, laboratories and health services (CAREX estimate)", ["food manufactur","laborator|health"])])
add(id="Hepatitis B virus (chronic)", rel=OG, loomis=NL, f="mono2/mono100B-7_new.txt",
    p=[("health-care workers exposed to blood (needlestick injury)", ["health.care|needle|occupational"])],
    notes="Biological agent; relevance at work is occupational infection of health-care and laboratory workers, not the cancer agent as such. Unverified phrase.")
add(id="Hepatitis C virus (chronic)", rel=OG, loomis=NL, f="mono2/mono100B-8_new.txt",
    p=[("occupational exposure to blood (primarily contaminated needles) in health care", ["occupational exposure to blood"])])
add(id="Human immunodeficiency virus type 1", rel=OG, loomis=NL, f="mono2/mono100B-10_new.txt",
    p=[("occupational transmission in the health-care setting by needlestick or skin injury", ["health care setting|health-care setting","needle"])])

# ---------------- agents NOT in the explorer ----------------
def new(name, grp, vol, rel, loomis, p, notes="", f=None):
    add(id=name, nx=True, group=grp, vol=vol, rel=rel, loomis=loomis, f=f, p=p, notes=notes)

new("Benzo[a]pyrene", "1", "Vol. 92, 2010 (Sup 7, 92, 100F)", OG, T1,
    [("coal-tar, coke, aluminium smelting, asphalt, roofing and foundry work (PAH mixtures)", [])],
    "Upgraded to Group 1 on mechanistic evidence (Vol. 100F). Occupational exposure is always to PAH mixtures. Phrase unverified.")
new("4,4'-Methylenebis(2-chloroaniline) (MOCA)", "1", "Vol. 99, 2010 (Sup 7, 99, 100F)", MO, T1,
    [("curing agent for polyurethane elastomers: casting, moulding and manufacture of polyurethane parts", [])],
    "Group 1 on mechanistic evidence (bladder cancer evidence in humans limited). Phrase unverified.")
new("Benzidine, dyes metabolized to", "1", "Vol. 99, 2010 (100F)", MO, T1,
    [("production and use of benzidine-based azo dyes in textile, leather and paper dyeing", [])],
    "Phrase unverified.")
new("Neutron radiation", "1", "Vol. 75, 2000 (100D)", MO, T1,
    [("nuclear power, accelerator and research-reactor workers; aircrew", [])],
    "Group 1 with supporting mechanistic evidence. Phrase unverified.")
new("Ionizing radiation (all types)", "1", "Vol. 100D, 2012", OG, T2,
    [("nuclear industry, medicine, industrial radiography, mining, aircrew", [])],
    "Umbrella entry; see also X- and gamma-radiation and individual radionuclides. Phrase from Loomis Table 2 'Occupational exposure settings'.")
new("Radionuclides, alpha-particle-emitting, internally deposited", "1", "Vol. 78, 2001 (100D)", OG, T2,
    [("mining and processing of uranium and other minerals; nuclear industry workers; human and veterinary medicine", [])],
    "Phrase from Loomis Table 2 'Occupational exposure settings'.")
new("Radionuclides, beta-particle-emitting, internally deposited", "1", "Vol. 78, 2001 (100D)", OG, T2,
    [("nuclear industry and laboratory work with beta-emitters", [])],
    "Loomis Table 2 gives no setting for this entry. Phrase unverified.")
new("Ultraviolet radiation (wavelengths 100-400 nm, encompassing UVA, UVB, and UVC)", "1", "Vol. 55, 1992; Vol. 100D, 2012; Vol. 118, 2017", OG, T2,
    [("outdoor work; arc welding; some germicidal-lamp and industrial curing work", [])],
    "Umbrella entry; welding UV also listed separately. Phrase unverified beyond Loomis Table 2 (welding).")
new("Acrylamide", "2A", "Vol. 60, 1994 (Sup 7, 60)", MO, NL,
    [("polyacrylamide production; grouting and tunnelling; laboratory gel work; water-treatment polymers", [])],
    "Phrase unverified; the main population exposure is dietary.")
new("Epichlorohydrin", "2A", "Vol. 71, 1999 (11, Sup 7, 71)", MO, NL,
    [("epoxy resin and glycerol production; use as solvent for resins and in paper-wet-strength resins", [])], "Phrase unverified.")
new("Ethylene dibromide (1,2-dibromoethane)", "2A", "Vol. 71, 1999 (15, Sup 7, 71)", MO, NL,
    [("former fuel additive and soil/grain fumigant; chemical manufacture", [])], "Phrase unverified.")
new("Dimethyl sulfate", "2A", "Vol. 71, 1999 (4, Sup 7, 71)", MO, NL,
    [("chemical industry methylating agent: dye, pharmaceutical and pesticide manufacture", [])], "Phrase unverified.")
new("Diethyl sulfate", "2A", "Vol. 71, 1999 (54, 71)", MO, NL,
    [("chemical industry ethylating agent (ethanol production by strong-acid process; dye manufacture)", [])], "Phrase unverified.")
new("Dimethylcarbamoyl chloride", "2A", "Vol. 71, 1999 (12, Sup 7, 71)", MO, NL,
    [("chemical, pharmaceutical and pesticide synthesis", [])], "Phrase unverified; limited number of exposed workers.")
new("1,2,3-Trichloropropane", "2A", "Vol. 63, 1995", MO, NL,
    [("solvent, degreaser and paint remover; intermediate in epoxy resin and polysulfone production", [])], "Phrase unverified.")
new("Glycidol", "2A", "Vol. 77, 2000", MO, NL,
    [("chemical intermediate; stabiliser for natural oils and vinyl polymers; surfactant and epoxy production", [])], "Phrase unverified.")
new("Glycidyl methacrylate", "2A", "Vol. 125, 2020", MO, AF,
    [("production of epoxy polymers, vinyl and acrylic resins, powder coatings; dental-composite preparation", ["dental","powder coating|resin"])],
    "", f="qa/125.txt")
new("Styrene-7,8-oxide", "2A", "Vol. 121, 2018 (Sup 7, 60, 121)", MO, AF,
    [("reinforced-plastics industry (styrene oxidation product); chemical intermediate", [])],
    "Vol. 121 Q&A/monograph exposure text not read. Phrase unverified.")
new("Vinyl fluoride", "2A", "Vol. 97, 2008 (Sup 7, 63, 97)", MO, NL,
    [("manufacture of polyvinyl fluoride film and coatings", [])], "Phrase unverified.")
new("Vinyl bromide", "2A", "Vol. 97, 2008", MO, NL,
    [("flame-retardant acrylic and modacrylic fibre production", [])], "Phrase unverified.")
new("Tetrafluoroethylene", "2A", "Vol. 110, 2017", MO, NL,
    [("PTFE and fluoropolymer manufacture", [])], "Phrase unverified.")
new("2-Nitrotoluene", "2A", "Vol. 101, 2013", MO, NL,
    [("dye, rubber chemical and agrochemical intermediate production", [])], "Phrase unverified.")
new("Tetrabromobisphenol A", "2A", "Vol. 115, 2018", OG, NL,
    [("flame-retardant manufacture; electronics and circuit-board production; e-waste recycling", [])], "Phrase unverified.")
new("Tris(2,3-dibromopropyl) phosphate", "2A", "Vol. 71, 1999 (20, Sup 7, 71)", MO, NL,
    [("former flame-retardant treatment of textiles (finishing workers)", [])], "Mostly historical. Phrase unverified.")
new("Tris(chloropropyl) phosphate (TCPP)", "2A", "Vol. 141, 2026", MO, AF,
    [("workers producing or handling TCPP-containing foam; offices with treated furnishings", ["foam"])],
    "", f="qa/141.txt")
new("1,3-Propane sultone", "2A", "Vol. 110, 2017", MO, NL,
    [("chemical intermediate (dyes, lithium-battery electrolyte additive)", [])], "Phrase unverified; limited workforce. The list text gives year 2017 but the volume cell is blank; Vol. 110 is inferred."),
new("Captafol", "2A", "Vol. 53, 1991", MO, NL,
    [("fungicide production and agricultural application (use now largely banned)", [])], "Phrase unverified.")
new("Indium phosphide", "2A", "Vol. 86, 2006", MO, NL,
    [("semiconductor and optoelectronic device manufacture (crystal growing, wafer cutting and polishing)", [])], "Phrase unverified.")
new("Cobalt metal (without tungsten carbide) and soluble cobalt(II) salts", "2A", "Vol. 131, 2022", MO, AF,
    [("cobalt refining, alloy and battery production; pigment and catalyst manufacture; hard-metal and diamond tool work", [])],
    "Vol. 131: cobalt metal and soluble cobalt(II) salts 2A (previously 2B, Vol. 52 and 86); cobalt(II) oxide 2B; weapons-grade tungsten alloy 2B (per search-result summary; verify).", f="qa/131.txt")
new("2-Bromopropane", "2A", "Vol. 133, 2023", MO, AF,
    [("solvent in dry cleaning and in adhesive production and application; impurity of 1-bromopropane", ["dry cleaning","adhesive"])],
    "Group 2A per IARC Q&A for Vol. 133.", f="qa/133.txt")
new("Acrolein", "2A", "Vol. 128, 2021", OG, AF,
    [("firefighters; high-temperature cooking in kitchens; chemical manufacture", ["firefight","kitchen"])],
    "Group 2A per Vol. 128 Q&A.", f="qa/128.txt")
new("Aniline", "2A", "Vol. 127, 2021", MO, AF,
    [("production of dyes, rubber chemicals, polyurethane (MDI) and pharmaceuticals", [])],
    "Group 2A on mechanistic grounds; Vol. 127 Q&A says worker exposures are higher than general population. Specific industries not read; phrase unverified.", f="qa/127.txt")
new("ortho-Anisidine", "2A", "Vol. 127, 2021 (previously 2B, Vol. 73)", MO, AF,
    [("dye and pigment manufacture; intermediate for pharmaceuticals", [])],
    "Group 2A (Vol. 127). Phrase unverified.", f="qa/127.txt")
new("ortho-Nitroanisole", "2A", "Vol. 127, 2021 (previously 2B, Vol. 65)", MO, AF,
    [("dye and pigment intermediate production", [])], "Group 2A (Vol. 127). Phrase unverified.", f="qa/127.txt")
new("Polybrominated biphenyls", "2A", "Vol. 107, 2016 (41, Sup 7, 107)", MO, NL,
    [("former flame-retardant manufacture and plastics compounding", [])], "Phrase unverified; mostly historical (Michigan 1973 incident).")
new("Dibenz[a,h]anthracene and other PAH 2A (dibenzo[a,l]pyrene, cyclopenta[cd]pyrene)", "2A", "Vol. 92, 2010 (Sup 7, 92)", MO, NL,
    [("coal-tar, creosote, coke, aluminium and roofing PAH mixtures", [])],
    "Grouped entry for PAHs not in the explorer; individual PAHs always met as mixtures. Phrase unverified.")
new("N-Nitrosodimethylamine and N-nitrosodiethylamine", "2A", "Vol. 17, 1978 (Sup 7)", MO, NL,
    [("rubber, tyre and leather tanning; fish and meat processing; pesticide and amine manufacture", [])],
    "Grouped entry. Phrase unverified (Vol. 17 and later reviews).")

# ----- 2B with clear occupational relevance -----
new("Engine exhaust, gasoline", "2B", "Vol. 46, 1989 (Sup 7, 46)", OG, NL,
    [("mechanics, garage and service-station workers, drivers", [])], "Phrase unverified.")
new("Fuel oils, residual (heavy)", "2B", "Vol. 45, 1989 (Sup 7, 45)", MO, NL,
    [("marine and power-plant fuel handling; boiler and ship engine-room work", [])], "Phrase unverified.")
new("Diesel fuel, marine", "2B", "Vol. 45, 1989 (Sup 7, 45)", MO, NL,
    [("shipping and port workers", [])], "Phrase unverified.")
new("Carbon black", "2B", "Vol. 93, 2010 (Sup 7, 65, 93)", MO, NL,
    [("carbon black production; rubber/tyre, ink, paint and plastics compounding", [])], "Phrase unverified.")
new("Titanium dioxide", "2B", "Vol. 93, 2010", MO, NL,
    [("pigment production; paint, plastics, paper and cosmetics manufacture; sanding and spraying", [])], "Phrase unverified.")
new("Nickel, metallic and alloys", "2B", "Vol. 49, 1990 (Sup 7)", MO, NL,
    [("stainless-steel and alloy work; welding; plating; machining", [])], "Phrase unverified (nickel compounds are Group 1).")
new("Lead (metallic)", "2B", "Vol. 87, 2006 (Sup 7, 23, 87)", OG, NL,
    [("smelting, batteries, soldering, ammunition, plumbing and demolition", [])], "Phrase unverified; inorganic lead compounds are 2A.")
new("Cobalt(II) oxide", "2B", "Vol. 131, 2022", MO, AF,
    [("cobalt processing, battery cathode and ceramic/pigment production", [])], "Phrase unverified.", f="qa/131.txt")
new("Weapons-grade tungsten (with nickel and cobalt) alloy", "2B", "Vol. 131, 2022", MO, AF,
    [("armour-penetrating munition manufacture and military handling", ["munition|armour|armor"])],
    "Group 2B per Vol. 131 evaluation (see Q&A).", f="qa/131.txt")
new("Vanadium pentoxide", "2B", "Vol. 86, 2006", MO, NL,
    [("vanadium alloy and steel production; oil-fired boiler cleaning; catalyst manufacture", [])], "Phrase unverified.")
new("Molybdenum trioxide", "2B", "Vol. 118, 2017", MO, NL,
    [("molybdenum and steel alloy production, catalyst manufacture, welding", [])], "Phrase unverified.")
new("Indium tin oxide", "2B", "Vol. 118, 2017", MO, NL,
    [("flat-panel display and touch-screen manufacture; target production and recycling", [])], "Phrase unverified.")
new("Carbon nanotubes, multiwalled, MWCNT-7", "2B", "Vol. 111, 2017", MO, NL,
    [("nanomaterial production and composite manufacture", [])], "Phrase unverified.")
new("Refractory ceramic fibres", "2B", "Vol. 81, 2002", MO, NL,
    [("furnace and kiln insulation: production, installation and removal", [])], "Phrase unverified.")
new("Special-purpose glass fibres (E-glass, '475' glass)", "2B", "Vol. 81, 2002", MO, NL,
    [("manufacture and use of special-purpose glass fibre products", [])], "Phrase unverified.")
new("Naphthalene", "2B", "Vol. 82, 2002", MO, NL,
    [("coal-tar and petroleum processing; moth-repellent and dye manufacture", [])], "Phrase unverified.")
new("Ethylbenzene", "2B", "Vol. 77, 2000", MO, NL,
    [("styrene production; solvent in paints and varnishes; fuel handling", [])], "Phrase unverified.")
new("Chloroform", "2B", "Vol. 73, 1999", MO, NL,
    [("refrigerant (HCFC-22) and fluoropolymer production; laboratories", [])], "Phrase unverified.")
new("Carbon tetrachloride", "2B", "Vol. 71, 1999", MO, NL,
    [("chemical manufacture (formerly degreasing, fumigation, dry cleaning)", [])], "Phrase unverified.")
new("1,2-Dichloroethane", "2B", "Vol. 71, 1999", MO, NL,
    [("vinyl chloride monomer production; solvent and degreaser", [])], "Phrase unverified.")
new("1,4-Dioxane", "2B", "Vol. 71, 1999", MO, NL,
    [("solvent in coatings, adhesives and laboratory use; stabiliser for chlorinated solvents", [])], "Phrase unverified.")
new("Tetrahydrofuran", "2B", "Vol. 119, 2017", MO, NL,
    [("solvent in PVC cement, adhesives, coatings and pharmaceutical manufacture; polymer production", [])], "Phrase unverified.")
new("Pyridine", "2B", "Vol. 119, 2017", MO, NL,
    [("chemical, agrochemical and pharmaceutical manufacture; solvent use", [])], "Phrase unverified.")
new("Furfuryl alcohol", "2B", "Vol. 119, 2017", MO, NL,
    [("foundry core and mould binders (furan resins); resin manufacture", [])], "Phrase unverified.")
new("Vinylidene chloride", "2B", "Vol. 119, 2017", MO, NL,
    [("production of PVDC polymers and films", [])], "Phrase unverified.")
new("1-Bromopropane", "2B", "Vol. 115, 2018", MO, NL,
    [("degreasing and cleaning (electronics, aircraft), adhesive spraying (foam furniture)", [])], "Phrase unverified.")
new("Methyl isobutyl ketone", "2B", "Vol. 101, 2013", MO, NL,
    [("solvent in paints, coatings, adhesives and extraction", [])], "Phrase unverified.")
new("1,3-Dichloropropene (technical grade)", "2B", "Vol. 71, 1999", MO, NL,
    [("soil fumigation application", [])], "Phrase unverified.")
new("Chloroprene", "2B", "Vol. 71, 1999", MO, NL,
    [("neoprene (polychloroprene) rubber production", [])], "Phrase unverified.")
new("Isoprene", "2B", "Vol. 71, 1999", MO, NL,
    [("synthetic rubber and polyisoprene manufacture", [])], "Phrase unverified.")
new("Propylene oxide", "2B", "Vol. 60, 1994", MO, NL,
    [("polyurethane polyol production; chemical manufacture; fumigation", [])], "Phrase unverified.")
new("Toluene diisocyanates", "2B", "Vol. 71, 1999", MO, NL,
    [("polyurethane foam, coatings and adhesive production; spray painting with isocyanate paints", [])], "Phrase unverified.")
new("4,4'-Methylenedianiline", "2B", "Vol. 71, 1999", MO, NL,
    [("MDI/polyurethane and epoxy resin production; curing agent", [])], "Phrase unverified.")
new("Diethanolamine", "2B", "Vol. 101, 2013", MO, NL,
    [("metalworking fluid use; surfactant and cosmetic manufacture", [])], "Phrase unverified.")
new("Di(2-ethylhexyl) phthalate (DEHP)", "2B", "Vol. 77, 2000 (Sup 7, 77)", MO, NL,
    [("PVC plasticiser: flooring, cable and film production and processing", [])], "Phrase unverified.")
new("Butyl benzyl phthalate, dibutyl phthalate, diisononyl phthalate", "2B", "Vol. 142, 2026", OG, AF,
    [("automobile, PVC film and plastic manufacture and processing, recycling, nail salons and health-care workers", ["automobile","nail salon"])],
    "Group 2B per Lancet Oncology summary (3 July 2026); full volume in press. Three separate agents reported as one entry.", f="qa/142.txt")
new("Butyraldehyde", "2B", "Vol. 141, 2026", MO, AF,
    [("chemical manufacture, food service, health care, firefighting and charcoal production", ["food service","charcoal"])], "", f="qa/141.txt")
new("Cumyl hydroperoxide", "2B", "Vol. 141, 2026", MO, AF,
    [("inhalation/dermal exposure in manufacturing and handling (catalyst, curing agent, phenol/acetone production)", ["manufactur"])], "", f="qa/141.txt")
new("Methyl tert-butyl ether (MTBE) and ethyl tert-butyl ether (ETBE)", "2B", "Vol. 138, 2025", MO, AF,
    [("production of the additives; ship and railroad tanker workers, pump repairers, service-station attendants, mechanics", ["tanker","service station"])],
    "Two separate agents, both 2B, reported as one entry.", f="qa/138.txt")
new("Crotonaldehyde", "2B", "Vol. 128, 2021", OG, AF,
    [("firefighters; coke ovens, aldehyde manufacture, garages and toll booths", ["firefight"])], "", f="qa/128.txt")
new("Vinclozolin", "2B", "Vol. 140, 2025", OG, AF,
    [("production and agricultural use on fruit and vegetables", ["agricultural"])], "", f="qa/140.txt")

add(id="Atrazine", rel=OG, loomis=AF, f="qa/140.txt",
    p=[("pesticide production and agricultural/horticultural application (corn, turf, lawns)", ["pesticide production","agricultural"])],
    notes="Group 2A in Vol. 140 (2025), previously 3 (Vol. 73). Vinclozolin 2B in the same volume (not in the explorer).")
add(id="Alachlor", rel=OG, loomis=AF, f="qa/140.txt",
    p=[("pesticide production and agricultural/horticultural application", ["agricultural"])])
add(id="Fission products, incl. strontium-90", rel=OG, loomis=T1, f="mono/mono100D-10.txt",
    p=[("nuclear accident clean-up and nuclear-site workers", ["fission"])])

new("Silicon carbide whiskers", "2A", "Vol. 111, 2017", MO, NL,
    [("production and handling of silicon carbide whiskers (ceramic and metal-matrix composite reinforcement)", ["whisker"])],
    "Row 'Silicon carbide whiskers' reads Group 2A in the IARC 2019 list (Vol. 111); not in the explorer. Exposure keyword matched in the Vol. 111 file used for the Acheson/silicon carbide entries; confirm in V1.",
    f="mono/mono111-03.txt")

new("Anthracene", "2B", "Vol. 133, 2023", MO, AF,
    [("carbon black, creosote and carbon-anode manufacture; coking; roof tear-off of old coal-tar roofs; asphalt paving; firefighting", ["carbon black","creosote","asphalt paving"])],
    "Group 2B per Vol. 133 Q&A (previously Group 3, Vol. 92, 2010). Sufficient evidence in animals only.", f="qa/133.txt")
new("Butyl methacrylate", "2B", "Vol. 133, 2023", MO, AF,
    [("production; manufacture of paints, coatings, adhesives and plastics; construction; furniture, textile and printing; ship repair; health and dental care; personal care services (highest in paint and adhesive manufacture)", ["paints, coatings","adhesive"])],
    "Group 2B per Vol. 133 Q&A.", f="qa/133.txt")
new("Perfluorooctanesulfonic acid (PFOS)", "2B", "Vol. 135, 2023", OG, AF,
    [("PFOS production and use in manufacture of other products; waste management; firefighting foams", ["producing pfoa or pfos","firefighting foams"])],
    "Group 2B per Vol. 135 Q&A (first evaluation). Exposure statement in the Q&A covers PFOA and PFOS together.", f="qa/135.txt")
