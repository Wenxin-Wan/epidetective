import json,urllib.request,urllib.parse,sys
Q={
"painter":["painter","industrial painter","spray painter","decorator"],
"roofer":["roofer","roof waterproofing"],
"asbestos":["asbestos removal worker","demolition worker","insulation worker","building insulation installer"],
"stone":["stonemason","stone cutter","stone carver"],
"labourer":["construction labourer","building construction labourer"],
"electrician":["building electrician","electrician"],
"plumber":["plumber","pipefitter","pipe fitter"],
"carpenter":["carpenter","joiner"],
"paver":["road paver","asphalt paver","road construction worker","paving"],
"welder":["welder","brazer"],
"foundry":["foundry moulder","foundry worker","metal casting"],
"machinist":["machinist","metal machining","tool and die"],
"aluminium":["aluminium smelter","metal smelting furnace operator","metal production process controller"],
"coke":["coke oven","steel plant operator","blast furnace","metal rolling mill"],
"plater":["electroplater","metal plating","galvanizer"],
"battery":["battery assembler","recycling worker","waste sorter"],
"shipyard":["shipbuilder","ship plater","boat builder","structural metal erector"],
"chem":["chemical plant operator","chemical processing plant","chemical products plant controller"],
"rubber":["rubber products machine operator","tyre builder","tyre fitter"],
"plastics":["plastic products machine operator","injection moulding","composites"],
"dye":["dyeing","pigment","paint manufacturing","colour mixer"],
"lab":["chemical laboratory technician","laboratory technician","chemistry technician"],
"miner":["miner","underground miner","mining plant operator","mine worker"],
"quarry":["quarry worker","quarrier","mineral processing plant operator"],
"refinery":["petroleum refinery operator","oil and gas refining plant controller"],
"fuel":["service station attendant","fuel tanker driver","petrol station attendant"],
"nuclear":["nuclear power plant operator","radiation protection technician","nuclear technician"],
"driver":["heavy truck driver","bus driver","lorry driver","taxi driver"],
"mechanic":["motor vehicle mechanic","car mechanic","vehicle repair"],
"hair":["hairdresser","barber"],
"beauty":["beautician","manicurist","nail technician"],
"drycl":["dry cleaner","laundry worker","launderer"],
"cook":["cook","chef","fast food cook"],
"fire":["firefighter"],
"nurse":["nurse","nursing professional","night nurse"],
"radiog":["radiographer","medical imaging technician","radiotherapy technician"],
"onconurse":["oncology nurse","hospital pharmacist","pharmacy technician"],
"hcw":["phlebotomist","medical laboratory technician","dental assistant","surgeon"],
"farmer":["farmer","crop farmer","pesticide applicator","agricultural worker"],
"outdoor":["gardener","landscaper","lifeguard","postal worker"],
"forest":["forestry worker","logger","sawmill operator","wood processing plant operator"],
"furniture":["furniture maker","cabinet maker","wood machinist","furniture finisher"],
"shoe":["shoemaker","leather worker","tanner","footwear manufacturing worker"],
"textile":["textile worker","sewing machine operator","spinner","weaver","garment worker"],
"electronics":["electronic equipment assembler","semiconductor technician","electronic assembler"],
"printer":["printer","printing machine operator","prepress technician"],
"sweep":["chimney sweep"],
"cleaner":["cleaner","domestic cleaner","janitor","industrial cleaner"],
"glass":["glass maker","glass blower","ceramic worker","brick maker"],
}
only=sys.argv[1:] 
out={}
for k,v in Q.items():
    if only and k not in only: continue
    out[k]={}
    for t in v:
        u="https://ec.europa.eu/esco/api/search?"+urllib.parse.urlencode({"text":t,"language":"en","type":"occupation","limit":5})
        try:
            r=json.load(urllib.request.urlopen(u,timeout=40))
        except Exception as e:
            print(k,t,"ERR",e);continue
        out[k][t]=[(x['code'],x['title'],x['uri'].split('/')[-1]) for x in r['_embedded']['results']]
json.dump(out,open('esco_search.json','w'),indent=0)
for k,d in out.items():
    print("##",k)
    for t,l in d.items():
        print(" ",t,":", "; ".join(f"{c} {n}" for c,n,_ in l))
