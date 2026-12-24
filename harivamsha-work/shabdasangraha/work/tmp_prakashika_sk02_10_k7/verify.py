import json
B='C:/GitHub/Vyakhyana_shabdasangraha/work/bh_pr/'
d=json.load(open(B+'in/prakashika_sk02_part10.json',encoding='utf-8'))
rows=[json.loads(l) for l in open(B+'out/prakashika_sk02_part10.jsonl',encoding='utf-8')]
bad=[r for r in rows if not any(u['adhyaya']==r['adhyaya'] and u['shloka']==r['shloka'] and r['vakya'] in u['tika'] for u in d)]
keys={'adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya'}
print(len(d),'units',len(rows),'rows',len(bad),'vakya failures',sum(set(r)!=keys for r in rows),'key failures',len(rows)-len({(r['shloka'],r['adhyaya'],r['shabda'],r['artha']) for r in rows}),'dups')
for r in rows:
    if len(r['vakya'])>250: print('LONG',r['shabda'],len(r['vakya']))
