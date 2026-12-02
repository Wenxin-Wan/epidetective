import json,re,glob
M='/home/user/epidetective/research/workplace/d1-agents/work/mono/'
W='/home/user/epidetective/research/workplace/d3-links/work/construction/'
amap={
'mono100F-35_new.pdf':W+'raw/mono100F-35_new.txt','mono103-006-Bitumens.pdf':W+'raw/mono103-006-Bitumens.txt','mono100F-17_new.pdf':W+'raw/mono100F-17_new.txt',
'013-asbestos-100C.pdf':W+'raw/013-asbestos-100C.txt','mono100C-14-new.pdf':W+'raw/mono100C-14-new.txt','mono100C-15-new.pdf':W+'raw/mono100C-15-new.txt','mono100C-9-new.pdf':W+'raw/mono100C-9-new.txt',
'mono100D-6_new.pdf':W+'raw/mono100D-6_new.txt','mono105-005-Diesel-S5-S6.pdf':W+'raw/mono105-005-Diesel-S5-S6.txt','mono107-006-PCBs-S5-S6.pdf':W+'raw/mono107-006-PCBs-S5-S6.txt',
'mono118-C01.pdf':W+'raw/mono118-C01.txt','mono100F-29_new.pdf':W+'raw/mono100F-29_new.txt','Suppl7-163.pdf':W+'raw/Suppl7-163.txt','117-008-Pentachlorophenol.pdf':W+'raw/117-008-Pentachlorophenol.txt',
'occupational-cancer-risk-factors-europe-overview-findings-WES_771_EN.pdf':W+'raw/wes.txt','PMC11917111':W+'PMC11917111.txt',
'asbestos-occupational-exposures':W+'cxp-asbestos-occupational-exposures.txt','silica_crystalline-occupational-exposures':W+'cxp-silica_crystalline-occupational-exposures.txt',
'bitumens-occupational-exposures':W+'cxp-bitumens-occupational-exposures.txt','coal_tar':W+'cxp-coal_tar.txt','uv_radiation_solar':W+'cxp-uv_radiation_solar.txt','wood_dust':W+'cxp-wood_dust.txt',
'lead-occupational-exposures':W+'cxp-lead-occupational-exposures.txt','dichloromethane-occupational-exposures':W+'cxp-dichloromethane-occupational-exposures.txt',
'trichloroethylene':W+'carex-trichloroethylene.txt','welding-fumes':W+'carex-welding-fumes.txt','formaldehyde-occupational-exposures':W+'cxp-formaldehyde-occupational-exposures.txt'}
def norm(s):
    s=s.replace('­','').replace('­','').replace('’',"'").replace('‘',"'")
    s=s.replace('-','').replace('\u2010','').replace('\u2011','')
    s=re.sub(r'\s+','',s)
    return s.lower()
cache={}
def txt(u):
    for k,v in amap.items():
        if k in u:
            if v not in cache: cache[v]=norm(open(v,encoding='utf8',errors='ignore').read())
            return cache[v]
for f in sorted(glob.glob(W+'../../*.json')):
    d=json.load(open(f))
    for it in d['items']:
        for s in it['sources']+[it['prevalence'].get('source')] if it['prevalence'].get('source') else it['sources']:
            q=s.get('quote')
            if not q or not s['verified']: continue
            t=txt(s['url'])
            if t is None: print('NOSRC',s['url']);continue
            if norm(q) not in t: print(f.split('/')[-1],it['agent'],'| FAIL:',q[:110])
