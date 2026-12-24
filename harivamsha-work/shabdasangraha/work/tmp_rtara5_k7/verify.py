import json
U=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_ara/part5.json',encoding='utf-8'))
idx={}
for u in U: idx.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
K=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
bad=0;n=0;prev=-1;units=set()
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtara_part5.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    ok=list(r.keys())==K and isinstance(r['adhyaya'],int) and isinstance(r['shloka'],str) and '\n' not in r['vakya'] and r['type'] in('kosha','artha','vyakarana','nirukti') and any(r['vakya'] in t for t in idx.get((r['adhyaya'],r['shloka']),[]))
    if not ok: bad+=1;print('BAD',r)
    units.add((r['adhyaya'],r['shloka']))
print('units',len(U),'rows',n,'failures',bad,'units with rows',len(units))
