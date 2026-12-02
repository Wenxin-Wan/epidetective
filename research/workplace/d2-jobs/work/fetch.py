import json,urllib.request,urllib.parse
S=json.load(open('esco_search.json'))
idx={}
for k,d in S.items():
    for t,l in d.items():
        for c,n,u in l: idx[(n)]=(c,u)
C={
"painter":["construction painter","transport equipment painter","lacquer spray gun operator"],
"roofer":["roofer"],
"asbestos":["asbestos abatement worker","demolition worker","insulation worker"],
"stone":["stonemason","stone engraver"],
"labourer":["building construction worker"],
"electrician":["building electrician","industrial electrician"],
"plumber":["plumber","pipe welder"],
"carpenter":["carpenter"],
"paver":["road construction worker","asphalt plant operator"],
"welder":["welder"],
"foundry":["foundry operative","foundry moulder"],
"machinist":["milling machine operator","fitter and turner","tool and die maker"],
"aluminium":["metal furnace operator"],
"coke":["coking furnace operator","metal rolling mill operator","metal furnace operator"],
"plater":["electroplating machine operator","dip tank operator"],
"battery":["battery assembler","recycling worker"],
"shipyard":["shipwright","structural ironworker"],
"chem":["chemical processing plant controller","chemical mixer"],
"rubber":["rubber products machine operator","tyre builder","tyre vulcaniser"],
"plastics":["injection moulding operator","blow moulding machine operator"],
"dye":["textile dyer","paint mixer","colour sampling operator"],
"lab":["chemistry technician"],
"miner":["underground miner","underground heavy equipment operator"],
"quarry":["mineral processing operator","stone splitter","stone driller"],
"refinery":["oil refinery control room operator","distillation operator"],
"fuel":["fuel station specialised seller","dangerous goods driver"],
"nuclear":["nuclear reactor operator","radiation protection technician","nuclear technician"],
"driver":["cargo vehicle driver","bus driver","taxi driver"],
"mechanic":["vehicle technician"],
"hair":["hairdresser","barber"],
"beauty":["aesthetician","manicurist"],
"drycl":["laundry worker","laundry ironer"],
"cook":["cook","chef"],
"fire":["firefighter"],
"nurse":["nurse responsible for general care","specialist nurse"],
"radiog":["radiographer","therapeutic radiographer"],
"onconurse":["hospital pharmacist","pharmacy technician"],
"hcw":["phlebotomist","dental chairside assistant"],
"farmer":["mixed farmer","pesticides sprayer","pest management worker"],
"outdoor":["landscape gardener","life guard","postman/postwoman"],
"forest":["forest worker","sawmill operator"],
"furniture":["cabinet maker","furniture finisher"],
"shoe":["shoemaker","tanner","leather goods machine operator"],
"textile":["sewing machine operator","spinning machine operator","weaving machine operator"],
"electronics":["electronic equipment assembler","semiconductor processor","printed circuit board assembler"],
"printer":["offset printer","screen printer","prepress technician"],
"sweep":["chimney sweep"],
"cleaner":["domestic cleaner","building cleaner"],
"glass":["glass-blower","brick and tile caster","ceramicist"],
}
out={}
for k,names in C.items():
    out[k]=[]
    for n in names:
        if n not in idx: print("MISSING",k,n); continue
        code,u=idx[n]
        uri="http://data.europa.eu/esco/occupation/"+u
        r=json.load(urllib.request.urlopen("https://ec.europa.eu/esco/api/resource/occupation?"+urllib.parse.urlencode({"uri":uri,"language":"en"}),timeout=40))
        alts=r.get('alternativeLabel',{}).get('en',[])
        isco=[(x.get('code'),x.get('title')) for x in r.get('_links',{}).get('hasIscoGroup',[])] if isinstance(r.get('_links',{}).get('hasIscoGroup'),list) else r.get('_links',{}).get('broaderIscoGroup')
        out[k].append({"uri":uri,"label":r['preferredLabel']['en'],"code":code,"alts":alts,"isco":r.get('_links',{}).get('broaderIscoGroup')})
        print(k,code,r['preferredLabel']['en'],"|",alts[:8],"|",[ (x.get('code'),x.get('title')) for x in (r.get('_links',{}).get('broaderIscoGroup') or [])])
json.dump(out,open('esco_picked.json','w'),indent=1,ensure_ascii=False)
