import json, os
OUT='/home/user/epidetective/research/workplace/d3-links'
def src(citation,url,locator,quote=None,verified=True):
    return {"citation":citation,"url":url,"locator":locator,"quote":quote,"verified":verified}
C={
'100F35':("IARC Monographs Vol. 100F (2012), Occupational exposure as a painter (earlier evaluations Vol. 47, 1989; Vol. 98, 2010)","https://publications.iarc.who.int/download/mono100F-35_new.pdf"),
'103':("IARC Monographs Vol. 103 (2013), Bitumens and Bitumen Emissions","https://publications.iarc.who.int/download/mono103-006-Bitumens.pdf"),
'100F17':("IARC Monographs Vol. 100F (2012), Coal-tar pitch","https://publications.iarc.who.int/download/mono100F-17_new.pdf"),
'100CASB':("IARC Monographs Vol. 100C (2012), Asbestos","https://publications.iarc.who.int/download/013-asbestos-100C.pdf"),
'100CSIL':("IARC Monographs Vol. 100C (2012), Silica dust, crystalline, in the form of quartz or cristobalite","https://publications.iarc.who.int/download/mono100C-14-new.pdf"),
'100CWOOD':("IARC Monographs Vol. 100C (2012), Wood dust","https://publications.iarc.who.int/download/mono100C-15-new.pdf"),
'100CCR':("IARC Monographs Vol. 100C (2012), Chromium (VI) compounds","https://publications.iarc.who.int/download/mono100C-9-new.pdf"),
'100D':("IARC Monographs Vol. 100D (2012), Solar and ultraviolet radiation","https://publications.iarc.who.int/download/mono100D-6_new.pdf"),
'105':("IARC Monographs Vol. 105 (2014), Diesel and gasoline engine exhausts, Section 5","https://publications.iarc.who.int/download/mono105-005-Diesel-S5-S6.pdf"),
'107':("IARC Monographs Vol. 107 (2016), Polychlorinated biphenyls, Section 5","https://publications.iarc.who.int/download/mono107-006-PCBs-S5-S6.pdf"),
'118':("IARC Monographs Vol. 118 (2018), Welding, Molybdenum Trioxide, and Indium Tin Oxide, Section 1","https://publications.iarc.who.int/download/mono118-C01.pdf"),
'100F29':("IARC Monographs Vol. 100F (2012), Formaldehyde","https://publications.iarc.who.int/download/mono100F-29_new.pdf"),
'S7CARP':("IARC Monographs Supplement 7 (1987), Carpentry and joinery","https://publications.iarc.who.int/download/Suppl7-163.pdf"),
'117PCP':("IARC Monographs Vol. 117 (2018), Pentachlorophenol","https://publications.iarc.who.int/download/117-008-Pentachlorophenol.pdf"),
'WES':("EU-OSHA (Cavet, Matsushima, Sanchez 2025), Occupational cancer risk factors in Europe: overview of the findings of the Workers' Exposure Survey (2022-23)","https://osha.europa.eu/sites/default/files/documents/occupational-cancer-risk-factors-europe-overview-findings-WES_771_EN.pdf"),
'AWES':("Carey RN et al. (2014), Estimated prevalence of exposure to occupational carcinogens in Australia (2011-2012), Occup Environ Med 71:55-62 (Australian Work Exposures Study)","https://doi.org/10.1136/oemed-2013-101651"),
'FAZIO':("Fazio JC et al. (2025), A review of silicosis and other silica-related diseases in the engineered stone countertop processing industry, J Occup Med Toxicol 20:11","https://pmc.ncbi.nlm.nih.gov/articles/PMC11917111/"),
}
CX={ # CAREX Canada
'asb':("CAREX Canada, Asbestos: occupational exposures","https://www.carexcanada.ca/profile/asbestos-occupational-exposures/"),
'sil':("CAREX Canada, Silica (crystalline): occupational exposures","https://www.carexcanada.ca/profile/silica_crystalline-occupational-exposures/"),
'bit':("CAREX Canada, Bitumens: occupational exposures","https://www.carexcanada.ca/profile/bitumens-occupational-exposures/"),
'coal':("CAREX Canada, Coal tar profile","https://www.carexcanada.ca/profile/coal_tar/"),
'sol':("CAREX Canada, Solar UV radiation profile","https://www.carexcanada.ca/profile/uv_radiation_solar/"),
'wood':("CAREX Canada, Wood dust profile","https://www.carexcanada.ca/profile/wood_dust/"),
'lead':("CAREX Canada, Lead: occupational exposures","https://www.carexcanada.ca/profile/lead-occupational-exposures/"),
'dcm':("CAREX Canada, Dichloromethane: occupational exposures","https://www.carexcanada.ca/profile/dichloromethane-occupational-exposures/"),
'tce':("CAREX Canada, Trichloroethylene profile","https://www.carexcanada.ca/profile/trichloroethylene/"),
'weld':("CAREX Canada, Welding fumes profile","https://www.carexcanada.ca/profile/welding-fumes/"),
'form':("CAREX Canada, Formaldehyde: occupational exposures","https://www.carexcanada.ca/profile/formaldehyde-occupational-exposures/"),
}
def S(k,loc,q=None,v=True):
    c,u=C[k]; return src(c,u,loc,q,v)
def X(k,loc,q=None,v=True):
    c,u=CX[k]; return src(c,u,loc,q,v)
def AW(loc,q=None):
    c,u=C['AWES']
    return src(c,u,loc+" (value as transcribed in the repo's exposure-atlas/data/sectors.json; the paper is not open access, only its abstract was read)",q,False)
def P(band,basis,source=None):
    return {"band":band,"basis":basis,"source":source}
NQ=P("not_quantified","No figure for this job or its sector in the sources read.",None)
def T(*a): return [{"id":i,"en":e,"zh":z} for i,e,z in a]
def PR(*a): return [{"en":e,"zh":z} for e,z in a]
def item(job,agent,type_,tier,prev,period,tasks,products,how_en,how_zh,conf,sources,notes=""):
    return {"job":job,"agent":agent,"type":type_,"tier":tier,"prevalence":prev,"period":period,"tasks":tasks,"products":products,"how":{"en":how_en,"zh":how_zh},"confidence":conf,"sources":sources,"notes":notes}
def write(job,about,jobinfo,tasks,items,cni):
    d={"_about":about,"job":jobinfo,"tasks":tasks,"items":items,"considered_not_included":[{"agent":a,"reason":r} for a,r in cni]}
    json.dump(d,open(f"{OUT}/{job}.json","w"),ensure_ascii=False,indent=1)
ABOUT="D3 job x agent links, batch 'construction', written 2 Dec 2026 by research agent D3-construction (Claude) from IARC Monograph texts, EU-OSHA WES 2022-23 (read in full PDF), AWES figures via exposure-atlas/data/sectors.json, CAREX Canada profile pages and peer-reviewed reviews. Sector-level prevalence bands are sector figures, not job figures. Not yet human-reviewed."
WESLOC_SECT="Section on sector differences, paragraph before Table 50"
