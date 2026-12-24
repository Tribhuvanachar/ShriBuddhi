import json
d=json.load(open('../bh_pr/in/sk01_part8.json',encoding='utf-8'))
T={}
for u in d: T.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
rows=[json.loads(l) for l in open('../bh_pr/out/sk01_part8.jsonl',encoding='utf-8')]
bad=[r for r in rows if not any(r['vakya'] in t for t in T[(r['adhyaya'],r['shloka'])])]
keys={tuple(r.keys()) for r in rows}
dup=len(rows)-len({json.dumps(r,sort_keys=True) for r in rows})
print(len(d),len(rows),len(bad),dup,keys)
