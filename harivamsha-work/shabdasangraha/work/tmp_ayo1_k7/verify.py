import json
from lib import U
rows=[json.loads(l) for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/ramtilakaayo_part1.jsonl',encoding='utf8')]
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
idx={}
for u in U: idx.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
bad=0
for r in rows:
    if list(r.keys())!=keys or '\n' in r['vakya'] or not any(r['vakya'] in t for t in idx[(r['adhyaya'],r['shloka'])]) or r['type'] not in('kosha','artha','vyakarana','nirukti') or not r['shabda'] or not r['artha']: bad+=1;print(r)
order=[ (r['adhyaya'],r['shloka']) for r in rows]
pos=[ [ (u['adhyaya'],u['shloka']) for u in U].index(k) for k in order]
print(len(U),len(rows),bad,pos==sorted(pos))
