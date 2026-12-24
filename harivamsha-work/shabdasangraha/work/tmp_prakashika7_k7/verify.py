import json,collections
d=json.load(open('bh_pr/in/prakashika_sk01_part7.json',encoding='utf-8'))
m=collections.defaultdict(list)
for u in d: m[(u['adhyaya'],u['shloka'])].append(u['tika'])
rows=[json.loads(l) for l in open('bh_pr/out/prakashika_sk01_part7.jsonl',encoding='utf-8')]
K=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
bad=[r for r in rows if list(r)!=K or not r['vakya'] or not r['artha'] or not any(r['vakya'] in t for t in m[(r['adhyaya'],r['shloka'])])]
print(len(rows),'rows, failures',len(bad))
print(collections.Counter(r['type'] for r in rows))
for r in rows:
    if r['shabda'] in('मूर्धन्यं','आत्मबन्धून्','राज्ञ्याः'): print(r['artha'])
