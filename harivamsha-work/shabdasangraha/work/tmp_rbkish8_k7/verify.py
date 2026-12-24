import json
U=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_kish/part8.json',encoding='utf-8'))
m={(u['adhyaya'],u['shloka']):u['tika'] for u in U}
K={"adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"}
bad=0;n=0;units=set()
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part8.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1;units.add((r['adhyaya'],r['shloka']))
    if set(r)!=K or '\n' in r['vakya'] or r['vakya'] not in m[(r['adhyaya'],r['shloka'])] or r['type'] not in('kosha','artha','vyakarana','nirukti'):bad+=1
print(len(U),n,bad)
