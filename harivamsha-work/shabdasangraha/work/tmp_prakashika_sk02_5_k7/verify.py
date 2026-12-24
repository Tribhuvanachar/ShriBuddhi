import json
d=json.load(open('../bh_pr/in/prakashika_sk02_part5.json',encoding='utf-8'))
L=[json.loads(l) for l in open('../bh_pr/out/prakashika_sk02_part5.jsonl',encoding='utf-8')]
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
fail=0
for o in L:
    T=[u['tika'] for u in d if (u['adhyaya'],u['shloka'])==(o['adhyaya'],o['shloka'])]
    if not any(o['vakya'] in t for t in T) or list(o)!=keys or (o['kosha_quote'] and o['kosha_quote'] not in o['vakya']): fail+=1;print(o)
print('units',len(d),'rows',len(L),'failures',fail,'dups',len(L)-len({(o['shloka'],o['adhyaya'],o['shabda'],o['artha']) for o in L}))
