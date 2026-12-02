import re,sys,os
BASE=os.path.dirname(os.path.abspath(__file__))
def norm(s):
    s=re.sub('\u00ad\\s*','',s).replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('–','-').replace('‑','-')
    s=re.sub(r'-\s+(?=[a-z])','',s) if False else s
    s=re.sub(r'\s+',' ',s)
    return s.strip().lower()
_cache={}
def text(path):
    if path not in _cache:
        _cache[path]=norm(open(os.path.join(BASE,path),encoding='utf8',errors='ignore').read())
    return _cache[path]
def check(path,quote):
    q=norm(quote)
    t=text(path)
    if q in t: return True
    # tolerate hyphenated line-break artefacts
    t2=t.replace('- ','-').replace('-  ','-')
    return norm(quote).replace('- ','-') in t2
if __name__=='__main__':
    path=sys.argv[1]
    for q in sys.argv[2:]:
        print(check(path,q),'|',q)
