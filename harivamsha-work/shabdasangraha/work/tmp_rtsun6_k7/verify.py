import json
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_sun/part6.json',encoding='utf-8'))
T={(u['adhyaya'],u['shloka']):u['tika'] for u in D}
K=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
f=0;n=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtsun_part6.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    if list(r)!=K or '\n' in r['vakya'] or r['vakya'] not in T.get((r['adhyaya'],r['shloka']),'') or r['type'] not in('kosha','artha','vyakarana','nirukti'):f+=1;print(r)
print(len(D),n,f)
