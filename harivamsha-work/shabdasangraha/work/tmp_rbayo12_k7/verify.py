import json
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part12.json',encoding='utf-8'))
K=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
idx={}
for u in D: idx.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
fail=0;n=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part12.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    ok=list(r)==K and '\n' not in r['vakya'] and r['type'] in('kosha','artha','vyakarana','nirukti') and any(r['vakya'] in t for t in idx.get((r['adhyaya'],r['shloka']),[]))
    if not ok: fail+=1;print('FAIL',r)
print(len(D),'units',n,'rows',fail,'fail')
