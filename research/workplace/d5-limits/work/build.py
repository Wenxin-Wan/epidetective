import json
d=json.load(open('/home/user/epidetective/data/workplace/explorer_agents.json'))
ids=[a['id'] for a in d['agents']]
occ=[a['id'] for a in d['agents'] if a['category']=='Occupational']
extra=['Benzene','Engine exhaust, diesel','X- and gamma-radiation','Radon-222 & decay products','Solar radiation','UV emissions from welding','Arsenic & inorganic arsenic compounds','Lead compounds, inorganic','Automotive gasoline','2,3,7,8-TCDD (dioxin)','Erionite','Uranium, mixture of isotopes','Polychlorinated biphenyls','Plutonium']
for e in extra: assert e in ids,e
rows=occ+extra
TODAY='2026-12-02'
AM1="https://www.nhc.gov.cn/fzs/c100048/202211/477f7ef490d345008fddfb0db3638b2e/files/1733125130945_79360.pdf"
SEC="https://files.chemicalwatch.com/GBZ2.1-2019.pdf"
LS_T="GBZ 2.1-2019, Table 1 (consolidated with Amendments 1 and 2 in force)"
base={}
def put(i,**k): base[i]=k
put('Benzene',sub='苯',cas='71-43-2',en='Benzene',
 vals=[dict(kind='PC-TWA',value=3,unit='mg/m3',fraction=None,note='Amended value; before Amendment 1 it was 6'),dict(kind='PC-STEL',value=6,unit='mg/m3',fraction=None,note='Amended value; before Amendment 1 it was 10')],
 nots=['skin (皮)','carcinogen G1'],row='Table 1 no. 12 as replaced by Amendment 1 (critical effects: nervous system damage; blood toxicity)',url=AM1,ver=True,
 af=None,tr='Amendment 1 to GBZ 2.1-2019 took effect on publication (NHC page dated 2022-11-28; the notice is dated 2022-11-08 per secondary sources). No transitional period found.',
 note='Official NHC copy of Amendment 1 read in full. MAC column is a dash (none).')
put('Vinyl chloride',sub='氯乙烯',cas='75-01-4',en='Vinyl chloride',vals=[dict(kind='PC-TWA',value=10,unit='mg/m3',fraction=None,note='')],nots=[],row='Table 1 no. 207 (as quoted by a search-engine summary of a mirrored copy)',url=SEC,ver=False,note='Value only seen through a web-search summary of a non-official mirror; PC-STEL and remark column (G1 mark expected as IARC Group 1) not seen.')
put('Trichloroethylene',sub='三氯乙烯',cas='79-01-6',en='Trichloroethylene',vals=[dict(kind='PC-TWA',value=30,unit='mg/m3',fraction=None,note='')],nots=['carcinogen G1','sensitiser (敏)'],row='Table 1 no. 251 (via search summary of mirrored copy)',url=SEC,ver=False,note='Critical effect: central nervous system damage. Not read directly.')
put('Tetrachloroethylene',sub='四氯乙烯',cas='127-18-4',en='Tetrachloroethylene',vals=[dict(kind='PC-TWA',value=200,unit='mg/m3',fraction=None,note='column alignment inferred from summary')],nots=['carcinogen G2A'],row='Table 1 no. 268 (via search summary of mirrored copy)',url=SEC,ver=False,note='Not read directly.')
put('Cadmium & cadmium compounds',sub='镉及其化合物（按Cd计）',cas='7440-43-9',en='Cadmium and its compounds (as Cd)',vals=[dict(kind='PC-TWA',value=0.01,unit='mg/m3',fraction=None,note=''),dict(kind='PC-STEL',value=0.02,unit='mg/m3',fraction=None,note='')],nots=['carcinogen G1'],row='Table 1 no. 113 (via search summary of scanned copies)',url=SEC,ver=False,note='Critical effect: kidney damage. One other summary showed a truncated PC-TWA; 0.01 judged more likely. Not read directly.')
put('Bis(chloromethyl)ether; chloromethyl methyl ether',sub='氯甲醚',cas='107-30-2',en='Chloromethyl methyl ether',vals=[dict(kind='MAC',value=0.005,unit='mg/m3',fraction=None,note='')],nots=['carcinogen G1 (unconfirmed: table layout garbled)'],row='Table 1 (number not seen); critical effect lung cancer',url=SEC,ver=False,note='Bis(chloromethyl) ether (CAS 542-88-1, 双氯甲醚) not found separately; check the standard.')
put('ortho-Toluidine',sub='邻甲苯胺',cas='95-53-4',en='o-Toluidine',vals=[],nots=['carcinogen G1'],row='Table 1 (number and values not seen)',url=SEC,ver=False,note='A summary stated the 2019 edition marks o-toluidine G1; no limit values retrieved.')
put('1,2-Dichloropropane',sub='1,2-二氯丙烷',cas='78-87-5',en='1,2-Dichloropropane',vals=[],nots=['carcinogen G1'],row='Table 1 (number and values not seen)',url=SEC,ver=False,note='G1 mark per a search summary; no values retrieved.')
put('Silica dust, crystalline (quartz/cristobalite)',sub='矽尘（游离SiO2含量10%~50%）',cas='14808-60-7',en='Silica dust (free SiO2 10-50%)',vals=[dict(kind='PC-TWA',value=1,unit='mg/m3',fraction='total dust',note='free SiO2 10%-50%'),dict(kind='PC-TWA',value=0.7,unit='mg/m3',fraction='respirable',note='free SiO2 10%-50%')],nots=[],row='Table 2 (dusts), 矽尘 rows by free-SiO2 content (via search summary of secondary sites)',url=SEC,ver=False,note='Rows for >50-80% and >80% free SiO2 and any G1 mark were not retrieved. Rule per summary: dusts with free SiO2 >=10% (asbestos excepted) follow the silica rows.')
put('Wood dust',sub='木粉尘',cas=None,en='Wood dust',vals=[dict(kind='PC-TWA',value=3,unit='mg/m3',fraction='total dust',note='per one secondary source'),dict(kind='PC-STEL',value=5,unit='mg/m3',fraction='total dust',note='per one secondary source')],nots=[],row='Table 2 (dusts) (via secondary source)',url=SEC,ver=False,note='Single secondary source; G1 mark not confirmed. Do not publish before checking the standard.')
dnote='No value retrieved: full text of GBZ 2.1-2019 Table 1 could not be read from any reachable host.'
out=[]
for i in rows:
    a=next(x for x in d['agents'] if x['id']==i)
    b=base.get(i)
    if b:
        it=dict(agent=i,substance_in_source=b['sub'],substance_en=b['en'],cas=b['cas'],values=b['vals'],notations=b['nots'],
          legal_source=dict(title=LS_T,row=b['row'],url=b['url']),applies_from=b.get('af'),transitional=b.get('tr'),last_checked=TODAY,verified=b['ver'],notes=b['note'])
    else:
        it=dict(agent=i,substance_in_source=None,substance_en=a['name']['en'],substance_zh_explorer=a['name']['zh'],cas=None,values=[],notations=[],
          legal_source=dict(title=LS_T,row=None,url="https://www.nhc.gov.cn/fzs/c100048/202211/477f7ef490d345008fddfb0db3638b2e/files/1733125130945_79360.pdf"),applies_from=None,transitional=None,last_checked=TODAY,verified=False,
          notes=dnote+' Many of these rows are exposure circumstances (processes/industries), not substances, and have no limit by nature.' if a['category']=='Occupational' and ('manufactur' in i.lower() or 'production' in i.lower() or 'work' in i.lower() or 'process' in i.lower() or 'occupational' in i.lower() or 'industry' in i.lower() or 'founding' in i.lower() or 'mining' in i.lower() or 'refining' in i.lower() or 'gasification' in i.lower() or 'distillation' in i.lower() or 'cleaning' in i.lower() or 'Carpentry' in i) else dnote)
    out.append(it)
json.dump(dict(_about="D5 China (agent D5b), 2026-12-02. Exposure limits from GBZ 2.1-2019 (Chemical hazardous agents) with Amendments 1 (2022) and 2 (2024, in force 2025-05-01). Only benzene was read from an official copy; other values come from web-search summaries of non-official mirrors and are verified:false. Rows with empty values were not retrievable, not 'no limit'. Radiation limits (GB 18871-2002) not checked against text; see summary_cn.md.",items=out),open('limits_cn.json','w'),ensure_ascii=False,indent=1)
print(len(out),sum(1 for o in out if o['values']))
