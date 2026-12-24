import json
from common import D,OUT
rows=[json.loads(l) for l in open(OUT,encoding='utf-8')]
# stable sort by unit order
key={}
for i,u in enumerate(D): key.setdefault((u['adhyaya'],u['shloka']),i)
rows=[(key[(r['adhyaya'],r['shloka'])],n,r) for n,r in enumerate(rows)]
rows.sort(key=lambda x:(x[0],x[1]))
with open(OUT,'w',encoding='utf-8') as f:
    for _,_,r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
ks=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
tk={}
for u in D: tk.setdefault((u['adhyaya'],u['shloka']),u['tika'])
bad=0
for _,_,r in rows:
    if list(r)!=ks or '\n' in r['vakya'] or r['vakya'] not in tk[(r['adhyaya'],r['shloka'])] or r['type'] not in('kosha','artha','vyakarana','nirukti'): bad+=1; print(r)
print(len(D),len(rows),bad)
