import json
from lib import D,OUT
rows=[json.loads(l) for l in open(OUT,encoding='utf-8')]
key={(u['adhyaya'],u['shloka']):i for i,u in enumerate(D)}
assert len(key)==len(D)
for n,r in enumerate(rows): r['_k']=(key[(r['adhyaya'],r['shloka'])],D[key[(r['adhyaya'],r['shloka'])]]['tika'].find(r['vakya']),n)
rows.sort(key=lambda r:r['_k'])
K=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
bad=0
with open(OUT,'w',encoding='utf-8') as f:
    for r in rows:
        r.pop('_k')
        u=D[key[(r['adhyaya'],r['shloka'])]]
        if list(r.keys())!=K or '\n' in r['vakya'] or r['vakya'] not in u['tika'] or r['type'] not in('kosha','artha','vyakarana','nirukti') or not isinstance(r['adhyaya'],int): bad+=1
        f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(D),len(rows),bad)
