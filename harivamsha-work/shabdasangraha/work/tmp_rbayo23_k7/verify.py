import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part23.json',encoding='utf-8'))
m={}
for u in d: m.setdefault((u['adhyaya'],u['shloka']),'');m[(u['adhyaya'],u['shloka'])]+=u['tika']+'\n'
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
fail=0;n=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part23.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    ok=list(r)==keys and '\n' not in r['vakya'] and r['vakya'] in m[(r['adhyaya'],r['shloka'])] and r['type'] in('kosha','artha','vyakarana','nirukti') and r['shabda'] and r['artha']
    if not ok: fail+=1;print(r)
print(n,fail)
