import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_bhushana_bala4/part3.json',encoding='utf8'))
idx={(u['adhyaya'],u['shloka']):i for i,u in enumerate(d)}
tk={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
p='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushanab4_part3.jsonl'
rows=[json.loads(l) for l in open(p,encoding='utf8')]
rows.sort(key=lambda r:idx[(r['adhyaya'],r['shloka'])])
open(p,'w',encoding='utf8').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
K={'adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya'}
f=0
for r in rows:
    if set(r)!=K or '\n' in r['vakya'] or r['vakya'] not in tk[(r['adhyaya'],r['shloka'])] or r['type'] not in('kosha','artha','vyakarana','nirukti'): f+=1;print(r)
print(len(d),len(rows),f)
