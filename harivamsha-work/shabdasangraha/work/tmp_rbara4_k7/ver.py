import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part4.json',encoding='utf-8'))
m={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
keys={"adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"}
f=0;n=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part4.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    if set(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in m[(r['adhyaya'],r['shloka'])] or r['type'] not in('kosha','artha','vyakarana','nirukti'):f+=1;print(r)
print(len(d),len(m),n,f)
