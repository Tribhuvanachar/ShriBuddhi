import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_sun/part4.json',encoding='utf-8'))
pos={}
for i,u in enumerate(d): pos.setdefault((u['adhyaya'],u['shloka']),[]).append(i)
p='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtsun_part4.jsonl'
rows=[json.loads(l) for l in open(p,encoding='utf-8') if l.strip()]
K=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
fail=0
for r in rows:
    ok=list(r.keys())==K and '\n' not in r['vakya'] and isinstance(r['adhyaya'],int) and r['type'] in('kosha','artha','vyakarana','nirukti') and any(r['vakya'] in d[i]['tika'] for i in pos[(r['adhyaya'],r['shloka'])])
    if not ok: fail+=1;print('FAIL',r)
rows.sort(key=lambda r:pos[(r['adhyaya'],r['shloka'])][0])
open(p,'w',encoding='utf-8').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
print(len(d),len(rows),fail,max(len(v) for v in pos.values()))
