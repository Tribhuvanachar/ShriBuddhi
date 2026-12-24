import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part7.json',encoding='utf-8'))
pos={}
for i,u in enumerate(d): pos.setdefault((u['adhyaya'],u['shloka']),i)
p='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part7.jsonl'
rows=[json.loads(l) for l in open(p,encoding='utf-8') if l.strip()]
rows.sort(key=lambda r:pos[(r['adhyaya'],r['shloka'])])
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
fail=0
for r in rows:
    u=d[pos[(r['adhyaya'],r['shloka'])]]
    if list(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in u['tika'] or r['type'] not in('kosha','artha','vyakarana','nirukti'): fail+=1;print(r)
open(p,'w',encoding='utf-8').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
print(len(d),len(rows),fail)
