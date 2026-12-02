import re,sys,html
t=open(sys.argv[1],encoding='utf8').read()
t=re.sub(r'<(P|HD|DIV\d|SECTION)[^>]*>','\n',t); t=re.sub(r'<[^>]+>','',t); print(html.unescape(t))
