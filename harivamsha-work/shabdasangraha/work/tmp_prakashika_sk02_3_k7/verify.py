import json
base='C:/GitHub/Vyakhyana_shabdasangraha/work/bh_pr/'
d=json.load(open(base+'in/prakashika_sk02_part3.json',encoding='utf-8'))
L=[json.loads(l) for l in open(base+'out/prakashika_sk02_part3.jsonl',encoding='utf-8')]
keys={"adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"}
bad=[x for x in L if set(x)!=keys or not any(u['adhyaya']==x['adhyaya'] and u['shloka']==x['shloka'] and x['vakya'] in u['tika'] for u in d) or (x['kosha_quote'] and x['kosha_quote'] not in x['vakya'])]
print('units',len(d),'rows',len(L),'failures',len(bad))
for x in bad: print(x['shabda'],x['vakya'])
