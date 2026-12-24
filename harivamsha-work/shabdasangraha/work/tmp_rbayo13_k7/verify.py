import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part13.json',encoding='utf-8'))
idx={}
for i,u in enumerate(d): idx.setdefault((u['adhyaya'],u['shloka']),i)
p='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part13.jsonl'
rows=[json.loads(l) for l in open(p,encoding='utf-8')]
rows=sorted(rows,key=lambda r:idx[(r['adhyaya'],r['shloka'])])  # stable
open(p,'w',encoding='utf-8').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
f=0
for r in rows:
    t=d[idx[(r['adhyaya'],r['shloka'])]]['tika']
    if list(r)!=keys or r['vakya'] not in t or '\n' in r['vakya'] or r['type'] not in('kosha','artha','vyakarana','nirukti'): f+=1;print(r)
print(len(d),len(rows),f)
