import json,sys
n=sys.argv[1]
d=json.load(open(f'C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part{n}.json',encoding='utf-8'))
m={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
bad=0;rows=0
for i,l in enumerate(open(f'C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part{n}.jsonl',encoding='utf-8')):
    r=json.loads(l);rows+=1
    if list(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in m.get((r['adhyaya'],r['shloka']),''):
        bad+=1;print('BAD',i+1,r['adhyaya'],r['shloka'],r['vakya'])
print(len(d),rows,bad)
