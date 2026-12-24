from lib import *
rows=[json.loads(l) for l in open(OUT,encoding='utf8')]
idx={}
for i,u in enumerate(d): idx.setdefault((u['adhyaya'],u['shloka']),[]).append(i)
# order: assign by position; rows come tagged only by key -> stable sort by first index
order=lambda r: idx[(r['adhyaya'],r['shloka'])][0]
rows=sorted(rows,key=order)
fails=0
for r in rows:
    assert list(r.keys())==["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
    tks=[d[i]['tika'] for i in idx[(r['adhyaya'],r['shloka'])]]
    if '\n' in r['vakya'] or not any(r['vakya'] in t for t in tks): fails+=1;print('F',r)
with open(OUT,'w',encoding='utf8') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(d),len(rows),fails)
