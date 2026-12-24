import json
from lib import d,OUT
rows=[json.loads(l) for l in open(OUT,encoding='utf-8')]
def key(r):
    return next(i for i,u in enumerate(d) if (u['adhyaya'],u['shloka'])==(r['adhyaya'],r['shloka']))
# restore text order
rows.sort(key=lambda r:(key(r),d[key(r)]['tika'].find(r['vakya'])))
def ext(r):
    t=d[key(r)]['tika'];a=t.find(r['vakya'])
    while a>0 and t[a-1] not in ' \n-': a-=1
    r['vakya']=t[a:t.find(r['vakya'])+len(r['vakya'])]
for r in rows: ext(r)
with open(OUT,'w',encoding='utf-8',newline='\n') as f:
    for r in rows:f.write(json.dumps(r,ensure_ascii=False)+'\n')
bad=[r for r in rows if r['vakya'] not in d[key(r)]['tika']]
print(len(rows),'rows',len(bad),'failures',len(d),'units')
