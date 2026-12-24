import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_kish/part4.json',encoding='utf8'))
m={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
n=f=0
keys={"adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"}
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part4.jsonl',encoding='utf8'):
    r=json.loads(l);n+=1
    if set(r)!=keys or r['vakya'] not in m.get((r['adhyaya'],r['shloka']),'') or '\n' in r['vakya'] or r['type'] not in('kosha','artha','vyakarana','nirukti'): f+=1;print(r)
print(len(d),n,f)
