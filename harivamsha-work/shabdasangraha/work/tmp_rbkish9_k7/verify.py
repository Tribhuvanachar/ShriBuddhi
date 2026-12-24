import json
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_kish/part9.json',encoding='utf-8'))
T={(u['adhyaya'],u['shloka']):u['tika'] for u in D}
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
n=f=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part9.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    if list(r)!=keys or r['type'] not in('kosha','artha','vyakarana','nirukti') or '\n' in r['vakya'] or r['vakya'] not in T[(r['adhyaya'],r['shloka'])]: f+=1;print(r)
print(len(D),n,f)
