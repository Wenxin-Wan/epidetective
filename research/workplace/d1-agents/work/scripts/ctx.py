import sys,re,os
sys.path.insert(0,os.path.dirname(__file__))
import spec,overrides,kw
B=kw.B
ids=set(sys.argv[1:])
for e in spec.E:
    o=overrides.O.get(e['id'])
    if o: e.update(o)
    if ids and e['id'] not in ids: continue
    f=e.get('f') or ''
    if not f.startswith(('mono/','mono2/')): continue
    raw=B+'monoraw/'+os.path.basename(f)
    if not os.path.exists(raw): continue
    t=re.sub(r'\s+',' ',open(raw).read())
    print('####',e['id'])
    for ph in e['p']:
        for k in ph[1][:2]:
            m=re.search(k,t,flags=re.I)
            if m:
                a=max(0,m.start()-130); print('  [%s] ...%s'%(ph[0][:40],t[a:m.end()+130]))
                break
