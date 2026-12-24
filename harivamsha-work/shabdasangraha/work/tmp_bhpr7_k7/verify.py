import json
d=json.load(open('../bh_pr/in/sk01_part7.json',encoding='utf-8'))
m={}
for u in d: m.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
rows=[json.loads(l) for l in open('../bh_pr/out/sk01_part7.jsonl',encoding='utf-8')]
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
f=sum(1 for r in rows if list(r)!=keys or not any(r['vakya'] in t for t in m.get((r['adhyaya'],r['shloka']),[])))
print('rows',len(rows),'fail',f,'units',len(d),'adhyayas',sorted({u['adhyaya'] for u in d}),'dups',len(rows)-len({(r['adhyaya'],r['shloka'],r['shabda'],r['artha']) for r in rows}))
