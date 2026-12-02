import re,sys,os,glob
B='/home/user/epidetective/research/workplace/d1-agents/work/'
def load(path):
    t=open(path).read()
    return [re.sub(r'\s+',' ',p).lower() for p in t.split('\f')]
cache={}
def find(path,kws):
    if path not in cache: cache[path]=load(path)
    pages=cache[path]
    res={}
    for k in kws:
        r=re.compile(k.lower())
        res[k]=next((i+1 for i,p in enumerate(pages) if r.search(p)),None)
    return res
if __name__=='__main__':
    f=sys.argv[1]; print(find(f,sys.argv[2:]))
