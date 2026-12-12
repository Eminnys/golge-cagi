python3 - <<'P'
s=open('/home/claude/golge-v5/index.html').read()
s=s.replace("S=null;renderStart();","window.__g={get S(){return S},I,SHOP_C,dim,RACES};S=null;renderStart();",1)
open('/tmp/botsite/index.html','w').write(s)
P
