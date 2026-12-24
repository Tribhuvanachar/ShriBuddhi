import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_bhushana_bala4/part8.json',encoding='utf-8'))
idx={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
K=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
bad=0;n=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushanab4_part8.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    ok=list(r)==K and isinstance(r['adhyaya'],int) and '\n' not in r['vakya'] and r['vakya'] in idx.get((r['adhyaya'],r['shloka']),'')
    if not ok: bad+=1;print('BAD',r)
print(len(d),n,bad)
