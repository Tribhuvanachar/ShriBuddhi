import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part20.json',encoding='utf8'))
m={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
f=fl=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part20.jsonl',encoding='utf8'):
    o=json.loads(l);fl+=1
    if list(o)!=keys or '\n' in o['vakya'] or o['vakya'] not in m[(o['adhyaya'],o['shloka'])]: f+=1;print(o)
print(fl,f)
