import json
from h import *
idx={}
for i,u in enumerate(D): idx.setdefault((u['adhyaya'],u['shloka']),i)
rows=[json.loads(l) for l in open(OUT,encoding='utf8')]
keys={'adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya'}
rows.sort(key=lambda r:(idx[(r['adhyaya'],r['shloka'])],D[idx[(r['adhyaya'],r['shloka'])]]['tika'].find(r['vakya'])))
bad=0
for r in rows:
    t=D[idx[(r['adhyaya'],r['shloka'])]]['tika']
    if set(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in t or r['type'] not in('kosha','artha','vyakarana','nirukti'): bad+=1;print(r)
with open(OUT,'w',encoding='utf8',newline='\n') as f:
    for r in rows:f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(D),len(rows),bad)
