import re,html,sys
t=open(sys.argv[1],errors='ignore').read()
t=re.sub(r'(?s)<(script|style|nav|header|footer).*?</\1>',' ',t); t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(re.sub(r'\s+',' ',t))
n=int(sys.argv[2]) if len(sys.argv)>2 else 3000
s=int(sys.argv[3]) if len(sys.argv)>3 else 0
print(len(t)); print(t[s:s+n])
