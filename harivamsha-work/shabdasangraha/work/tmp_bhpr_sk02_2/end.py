import json
from lib import d,OUT
rows=[json.loads(l) for l in open(OUT,encoding='utf-8')]
T={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
for r in rows:
    t=T[(r['adhyaya'],r['shloka'])];a=t.find(r['vakya']);e=a+len(r['vakya'])
    while e<len(t) and t[e] not in ' \n-।': e+=1
    r['vakya']=t[a:e]
with open(OUT,'w',encoding='utf-8',newline='\n') as f:
    for r in rows:f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(rows),sum(r['vakya'] not in T[(r['adhyaya'],r['shloka'])] for r in rows))
