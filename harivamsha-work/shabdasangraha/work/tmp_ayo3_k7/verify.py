import json
from lib import U,OUT
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
rows=[json.loads(l) for l in open(OUT,encoding='utf8')]
m={}
for u in U: m.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
bad=0
for r in rows:
    ok=list(r.keys())==keys and '\n' not in r['vakya'] and any(r['vakya'] in t for t in m[(r['adhyaya'],r['shloka'])]) and r['type'] in('kosha','artha','vyakarana','nirukti')
    if not ok: bad+=1;print(r)
print(len(U),len(rows),bad)
