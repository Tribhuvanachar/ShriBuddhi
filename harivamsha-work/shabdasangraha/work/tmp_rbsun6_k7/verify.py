import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_sun/part6.json',encoding='utf-8'))
T={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
bad=0;n=0
for i,l in enumerate(open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbsun_part6.jsonl',encoding='utf-8')):
    r=json.loads(l);n+=1
    if list(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in T.get((r['adhyaya'],r['shloka']),''):
        bad+=1;print(i,r['shabda'],r['vakya'])
print(n,bad)
