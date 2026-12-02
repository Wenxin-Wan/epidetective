import re,html,sys
t=open(sys.argv[1],errors='ignore').read()
t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(re.sub(r'\s+',' ',t))
print(t)
