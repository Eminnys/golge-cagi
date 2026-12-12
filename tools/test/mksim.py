import re
g=open('/home/claude/golge-v5/index.html').read()
old=open('/tmp/sim/index.html').read()
i=old.index('window.__sim');st=old.rfind('\n',0,i)+1;j=old.index('S=null;renderStart();',i)
open('/tmp/sim/index.html','w').write(g.replace('S=null;renderStart();',old[st:j]+'S=null;renderStart();',1))
