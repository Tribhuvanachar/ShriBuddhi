import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_sun/part5.json',encoding='utf-8'))
p='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtsun_part5.jsonl'
rows=[json.loads(l) for l in open(p,encoding='utf-8') if l.strip()]
# order: by unit index; map via order of appearance (labels may repeat)
lab={}
for i,u in enumerate(d): lab.setdefault((u['adhyaya'],u['shloka']),[]).append(i)
dup=[k for k,v in lab.items() if len(v)>1];print('dup labels',dup)
def key(r):
    idxs=lab[(r['adhyaya'],r['shloka'])]
    best=min((i for i in idxs if r['vakya'] in d[i]['tika']),default=idxs[0])
    return (best,d[best]['tika'].find(r['vakya']))
rows.sort(key=key)
K=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
fail=0
for r in rows:
    ok=list(r.keys())==K and isinstance(r['adhyaya'],int) and '\n' not in r['vakya'] and any(r['vakya'] in u['tika'] for u in d if (u['adhyaya'],u['shloka'])==(r['adhyaya'],r['shloka']))
    if not ok: fail+=1;print('FAIL',r)
open(p,'w',encoding='utf-8').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
print(len(d),len(rows),fail)
