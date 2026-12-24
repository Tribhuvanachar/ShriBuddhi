import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part10.json',encoding='utf-8'))
T={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
K=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
rows=[json.loads(l) for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part10.jsonl',encoding='utf-8')]
f=0
for r in rows:
    if list(r)!=K or '\n' in r['vakya'] or r['vakya'] not in T[(r['adhyaya'],r['shloka'])] or r['type'] not in('kosha','artha','vyakarana','nirukti'): f+=1;print(r)
print(len(d),len(rows),f)
