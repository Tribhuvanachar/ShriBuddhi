import json
d=json.load(open('../ram_b_ara/part8.json',encoding='utf-8'))
pos={}
for i,u in enumerate(d): pos.setdefault((u['adhyaya'],u['shloka']),i)
p='../out/rbara_part8.jsonl'
rows=[json.loads(l) for l in open(p,encoding='utf-8') if l.strip()]
rows=sorted(rows,key=lambda r:pos[(r['adhyaya'],r['shloka'])])
with open(p,'w',encoding='utf-8') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
bad=0
for r in rows:
    u=d[pos[(r['adhyaya'],r['shloka'])]]
    if list(r.keys())!=keys or '\n' in r['vakya'] or r['vakya'] not in u['tika'] or r['type'] not in('kosha','artha','vyakarana','nirukti'): bad+=1;print(r)
print(len(d),len(rows),bad)
