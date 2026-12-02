# Overrides applied on top of spec.E by id. 'read': True means the exposure text was read by the agent.
# f="LOOMIS" means phrases come from Loomis 2018 Table 2 "Occupational exposure settings".
O = {
 "1,1,1-Trichloroethane": dict(f="qa/130.txt", read=True, p=[
   ("metal degreasing and cleaning solvent (use now mostly closed-system feedstock)", ["metal degreaser"]),
   ("chemical intermediate; medical-device and aviation-safety uses", ["chemical intermediate","aviation"])]),
 "Acrylonitrile": dict(f="qa/136.txt", read=True, p=[
   ("acrylonitrile production and polymer production", ["production of acrylonitrile","polymer production"])]),
 "Trivalent antimony": dict(f="qa/131.txt", read=True, p=[
   ("antimony mining, copper smelting and production of antimony compounds", ["copper smelting","mining"]),
   ("battery and electronic-waste manufacture and recycling; firefighters", ["recycling of batteries|manufacture and recycling of batteries","firefighters"]),
   ("flame retardants, plastics, lead-acid batteries, glass, pigments and paints", ["flame retardants"])]),
 "Weapons-grade tungsten (with nickel and cobalt) alloy": dict(f="qa/131.txt", read=True, p=[
   ("manufacture and military use of armour-penetrating munitions", ["armour-penetrating"])]),
 "Cobalt(II) oxide": dict(f="qa/131.txt", read=True, p=[
   ("cobalt industry: refining, pigments and paints, coloured glass, batteries", ["pigments","batteries"])]),
 "Glycidyl methacrylate": dict(f="qa/125.txt", read=True, p=[
   ("production of epoxy polymers, vinyl and acrylic resins and powder coatings", ["epoxy polymers","powder coatings"]),
   ("preparation of dental sealants and bone composites (no exposure data)", ["dental"])]),
 "Aniline": dict(f="qa/127.txt", read=True, p=[
   ("polyurethane (isocyanate) foam, rubber chemicals, dyes, inks and pharmaceutical production", ["polyurethane","rubber"]),
   ("brazing and soldering operations (aniline hydrochloride as flux)", ["brazing"])],
   notes="Group 2A (Vol. 127, 2020 meeting), previously 3. IARC Q&A: worker exposure higher than general population; data very sparse."),
 "ortho-Anisidine": dict(f="qa/127.txt", read=True, p=[
   ("intermediate in the manufacture of dyes, pigments and pharmaceuticals", ["intermediate","dyes and pigments"])]),
 "ortho-Nitroanisole": dict(f="qa/127.txt", read=True, p=[
   ("precursor to ortho-anisidine in dye manufacture (very little exposure information)", ["precursor"])]),
 "2-Bromopropane": dict(f="qa/133.txt", read=True, p=[
   ("production and use as cleaning agent (solvent); adhesive production and application", ["cleaning agent","adhesive"]),
   ("workplace exposure as impurity of 1-bromopropane solvent", ["impurity of 1-bromopropane"])]),
 "Acrolein": dict(f="qa/128.txt", read=True, p=[
   ("firefighters", ["firefighters are exposed"]),
   ("kitchens: high-temperature roasting and deep-fat frying", ["deep-fat frying"]),
   ("manufacture of chemicals; herbicide in recirculating water systems", ["herbicide"])]),
 "Crotonaldehyde": dict(f="qa/128.txt", read=True, p=[
   ("firefighters, coke-oven workers, aldehyde manufacture, garages and toll booths", ["firefighters"])]),
 "Automotive gasoline": dict(f="qa/138.txt", read=True, p=[
   ("gasoline production and transport; vehicle refuelling", ["production and transport","refuelling"]),
   ("service-station attendants", ["service station attendants"])]),
 "Methyl tert-butyl ether (MTBE) and ethyl tert-butyl ether (ETBE)": dict(f="qa/138.txt", read=True, p=[
   ("production of the additives; ship and railroad tanker workers; gasoline pump repairers and inspectors; service-station attendants; mechanics", ["tanker workers","pump repairers"])]),
 "Atrazine": dict(f="qa/140.txt", read=True, p=[
   ("pesticide production and agricultural or horticultural activities (inhalation and skin absorption)", ["pesticide production","agricultural or horticultural"])]),
 "Alachlor": dict(f="qa/140.txt", read=True, p=[
   ("pesticide production and agricultural or horticultural activities", ["pesticide production","agricultural or horticultural"])]),
 "Vinclozolin": dict(f="qa/140.txt", read=True, p=[
   ("pesticide production and agricultural or horticultural activities (fruit and vegetables)", ["pesticide production"])]),
 "Tris(chloropropyl) phosphate (TCPP)": dict(f="qa/141.txt", read=True, p=[
   ("workers producing or handling TCPP-containing foam; workplaces such as offices with treated furnishings and electronics", ["producing or handling foam","offices"])]),
 "Butyraldehyde": dict(f="qa/141.txt", read=True, p=[
   ("chemical manufacturing (production and use of TCPP), food service, health care, firefighting and charcoal production", ["food service","charcoal"])]),
 "Cumyl hydroperoxide": dict(f="qa/141.txt", read=True, p=[
   ("manufacturing and handling (catalyst, curing agent, intermediate in acetone and phenol production)", ["manufacturing and handling","acetone"])]),
 "Butyl benzyl phthalate, dibutyl phthalate, diisononyl phthalate": dict(f="qa/142news.txt", read=True, p=[
   ("PVC film, flooring, cable, adhesive, paint and plastics manufacture and processing; recycling", ["pvc"]),
   ("automobile industry workers; nail-salon workers; health-care workers", ["nail salon"])]),
 "Perfluorooctanoic acid (PFOA)": dict(f="qa/135.txt", read=True, p=[
   ("PFOA/PFOS production and use in manufacturing of other products (fluoropolymers)", ["producing pfoa or pfos"]),
   ("waste management; firefighting foam use", ["waste management","firefighting foams"])],
   notes="Group 1 in Vol. 135 (2023); PFOS is 2B in the same volume (not in the explorer)."),
 "Night shift work": dict(f="qa/124.txt", read=True, p=[
   ("manufacturing, medical, retail, service (including IT) and transportation sectors; air crews (transmeridian travel)", ["manufacturing, medical","transmeridian"])]),
 "Benzene": dict(f="LOOMIS", read=True, p=[
   ("manufacture and use of paints, rubber products and glues", []),
   ("distribution and handling of petrol; shoe manufacturing and repair", [])]),
 "Outdoor air pollution": dict(f="LOOMIS", read=True, p=[
   ("traffic police, professional drivers and street vendors in polluted outdoor environments", [])]),
 "Tobacco smoke, secondhand": dict(f="LOOMIS", read=True, p=[
   ("restaurants, bars, casinos and aircraft where smoking occurs", [])]),
 "Welding fumes": dict(f="LOOMIS", read=True, p=[
   ("various work environments where welding is performed", [])]),
 "UV emissions from welding": dict(f="LOOMIS", read=True, p=[
   ("various work environments where welding is performed (eye and skin)", [])]),
 "Ionizing radiation (all types)": dict(f="LOOMIS", read=True, p=[
   ("outdoor work involving sun exposure (as listed by Loomis for the radiation class); nuclear fuel production and use; air travel; mining; human and veterinary medicine", [])]),
 "Radionuclides, alpha-particle-emitting, internally deposited": dict(f="LOOMIS", read=True, p=[
   ("mining and processing of uranium and other minerals; nuclear industry workers; human and veterinary medicine", [])]),
 "Hepatitis C virus (chronic)": dict(f="mono2/mono100B-8_new.txt", read=True, p=[
   ("occupational exposure to blood (primarily contaminated needles)", ["occupational exposure to blood"])]),
 "Human immunodeficiency virus type 1": dict(f="mono2/mono100B-10_new.txt", read=True, p=[
   ("health-care workers: skin injury with needles (documented occupational transmission)", ["needle","health care"])]),
 "Aflatoxins": dict(f="mono2/mono100F-23_new.txt", read=True, p=[
   ("processing and handling of contaminated grain, especially animal feed", ["processing and handling of contam"]),
   ("CAREX: education, research, food manufacturing, water transport, health and land transport workers", ["education services","food manufacturing"])]),
 "Talc (perineal use)": dict(f="mono2/C01-Mono01-Talc-136.txt", read=False),

 "Aluminium production": dict(f="mono/mono100F-22_new.txt", read=True, p=[
   ("primary aluminium electrolysis: potrooms with prebaked or Soderberg anodes", ["soderberg","pre-baked|prebake"]),
   ("carbon anode (electrode) manufacture for the aluminium industry", ["anode-manu|anode manu"]),
   ("exposure mainly to PAHs, also sulfur dioxide, fluorides, carbon monoxide, metals and heat", ["fluorides","polycyclic"])]),
 "Coke production": dict(f="mono/mono100F-18_new.txt", read=True, p=[
   ("coke ovens: topside workers (lidmen, tar chasers, larry-car operators)", ["lidmen","tar chasers"]),
   ("coke ovens: oven-side workers (coke-side machine operators, pushers, quenchers)", ["pushers","quenchers"]),
   ("exposure mainly to PAHs; also asbestos, silica, amines and metals", ["polycyclic","silica"])]),
 "Iron and steel founding": dict(f="mono/mono100F-34_new.txt", read=True, p=[
   ("iron and steel foundries: pattern-making, moulding and core-making, melting, pouring, shake-out and fettling", ["fettling","core-making"]),
   ("silica, carbon monoxide and PAH exposure in foundries", ["silica","carbon monoxide"])]),
 "Rubber manufacturing industry": dict(f="mono/mono100F-36_new.txt", read=True, p=[
   ("mill operators (fumes from heated compound); extruding and calendering", ["mill operator","calendering"]),
   ("component assembly with solvents; curing or vulcanising", ["solvent","vulcaniz"])]),
 "Soot (chimney sweeps)": dict(f="mono/mono100F-21_new.txt", read=True, p=[
   ("chimney sweeps ('black work' cleaning soot from oil- and solid-fuel installations; PAH exposure higher with solid fuels)", ["chimney sweeps","solid fuels"])]),
 "Carbon electrode manufacture": dict(f="mono/mono92-10.txt", read=True, p=[
   ("carbon electrode manufacture; calcium carbide production; thermoelectric power plants", ["electrode manufacture","calcium carbide"]),
   ("aluminium Soderberg process gives the highest benzo[a]pyrene exposures", ["soderberg"])]),
 "Carpentry and joinery": dict(f="mono/Suppl7-163.txt", read=True, p=[
   ("carpenters and joiners working with many wood types, impregnated wood and chemicals; furniture-industry work", ["impregnated wood"])]),
 "Printing processes": dict(f="mono/mono65-5.txt", read=True, p=[
   ("printing ink manufacture and the main printing processes (letterpress, litho, flexo, gravure, screen printing)", ["gravure","screen"])]),
 "Textile manufacturing industry": dict(f="mono/mono48-18.txt", read=True, p=[
   ("textile manufacture: spinning, weaving, knitting, dyeing and finishing of natural and synthetic fibres", ["spinning","dyeing"])]),
 "Cobalt metal (without tungsten carbide) and soluble cobalt(II) salts": dict(f="qa/131.txt", read=True, p=[
   ("hard-metal and cobalt powder production; cobalt pigments and driers; lithium-ion battery production and recycling", ["hard metal","lithium"]),
   ("cutting and grinding tools, coloured glass, electroplating, medical implants", ["grinding tools","electroplating"])],
   notes="Vol. 131 (2022): cobalt metal (without tungsten carbide or other alloys) and soluble cobalt(II) salts 2A, previously 2B (Vol. 52 and 86); see the Q&A. Cobalt metal with tungsten carbide stays 2A (Vol. 86)."),
 "Anthracene": dict(read=True), "Butyl methacrylate": dict(read=True), "Perfluorooctanesulfonic acid (PFOS)": dict(read=True),
}
