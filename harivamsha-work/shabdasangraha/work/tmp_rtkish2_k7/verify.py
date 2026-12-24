from lib import *
rows=[json.loads(l) for l in open(OUT,encoding='utf-8')]
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
m={}
for u in d: m.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
bad=0
for r in rows:
    if list(r.keys())!=keys or '\n' in r['vakya'] or not any(r['vakya'] in t for t in m.get((r['adhyaya'],r['shloka']),[])): bad+=1; print(r)
print(len(d),len(rows),bad)
