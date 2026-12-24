import json
B='C:/GitHub/Vyakhyana_shabdasangraha/work/bh_pr/'
U={(u['adhyaya'],str(u['shloka'])):u['tika'] for u in json.load(open(B+'in/sk01_part4.json',encoding='utf-8'))}
R=[json.loads(l) for l in open(B+'out/sk01_part4.jsonl',encoding='utf-8')]
K={"adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"}
f=[r for r in R if r['vakya'] not in U[(r['adhyaya'],str(r['shloka']))] or set(r)!=K]
print('rows',len(R),'fail',len(f),'kq_not_in_vakya',[r['shabda'] for r in R if r['kosha_quote'] and r['kosha_quote'] not in r['vakya']])
