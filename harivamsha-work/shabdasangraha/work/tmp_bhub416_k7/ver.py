import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_bhushana_bala4/part16.json',encoding='utf-8'))
T={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
K=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
bad=0;n=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushanab4_part16.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    if list(r)!=K or '\n' in r['vakya'] or r['vakya'] not in T.get((r['adhyaya'],r['shloka']),''):
        bad+=1;print(r)
print(len(d),n,bad)
