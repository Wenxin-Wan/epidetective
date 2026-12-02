import sys,os
sys.path.insert(0,os.path.dirname(__file__))
import spec,kw
B=kw.B
bad=0
for e in spec.E:
    f=e.get('f')
    for ph,kws,*ov in e['p']:
        fp=B+(ov[0] if ov else (f or ''))
        if not kws: continue
        if not f or not os.path.exists(fp): print('NOFILE',e['id'],f); bad+=1; continue
        r=kw.find(fp,kws)
        miss=[k for k,v in r.items() if v is None]
        if miss: print('MISS',e['id'],'|',ph[:50],'|',miss,f); bad+=1
print('bad',bad)
