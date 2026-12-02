import json,sys,subprocess,urllib.parse,re
for pid in sys.argv[1:]:
    u="https://www.ebi.ac.uk/europepmc/webservices/rest/search?"+urllib.parse.urlencode({"query":pid,"format":"json","resultType":"core"})
    d=json.loads(subprocess.run(["curl","-sS","-m","60",u],capture_output=True,text=True).stdout)
    for r in d['resultList']['result'][:1]:
        print(pid,r['title'],'|',r.get('journalTitle'),r['pubYear'],'| doi',r.get('doi'))
        print(re.sub(r'<[^>]+>','',r.get('abstractText',''))[:2200]); print()
