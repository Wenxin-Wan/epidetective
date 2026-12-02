import json,sys,urllib.request,urllib.parse
q=sys.argv[1]; n=sys.argv[2] if len(sys.argv)>2 else '8'
u="https://www.ebi.ac.uk/europepmc/webservices/rest/search?"+urllib.parse.urlencode({"query":q,"format":"json","pageSize":n,"resultType":"lite","sort":"CITED desc"})
import subprocess
out=subprocess.run(["curl","-sS","-m","60",u],capture_output=True,text=True).stdout
d=json.loads(out)
print(d['hitCount'])
for r in d['resultList']['result']: print(r.get('pmid'),r.get('pmcid'),r['pubYear'],r['title'][:140],'|',r.get('journalTitle'),'|',r.get('citedByCount'))
