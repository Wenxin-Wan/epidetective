import re,sys
f,pat=sys.argv[1],sys.argv[2]
w=int(sys.argv[3]) if len(sys.argv)>3 else 250
n=int(sys.argv[4]) if len(sys.argv)>4 else 6
t=re.sub(r'\s+',' ',open(f).read())
t=t.replace('­ ','').replace('­','')
c=0
for m in re.finditer(pat,t,flags=re.I):
    print('>>',t[max(0,m.start()-w):m.end()+w]); print(); c+=1
    if c>=n: break
if c==0: print('NO MATCH')
