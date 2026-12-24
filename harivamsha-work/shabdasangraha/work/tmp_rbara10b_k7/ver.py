import json
u=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part10.json',encoding='utf8'))
T={(x['adhyaya'],x['shloka']):x['tika'] for x in u}
K=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
bad=0;n=0;cov=set()
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part10.jsonl',encoding='utf8'):
    r=json.loads(l);n+=1
    if list(r)!=K and set(r)!=set(K) or '\n' in r['vakya'] or r['vakya'] not in T.get((r['adhyaya'],r['shloka']),'') or r['type'] not in('kosha','artha','vyakarana','nirukti'): bad+=1;print(r)
    cov.add((r['adhyaya'],r['shloka']))
print(n,bad,len(cov))
