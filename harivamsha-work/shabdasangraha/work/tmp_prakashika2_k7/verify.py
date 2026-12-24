import json
d=json.load(open('bh_pr/in/prakashika_sk01_part2.json',encoding='utf-8'))
n=f=0
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
for l in open('bh_pr/out/prakashika_sk01_part2.jsonl',encoding='utf-8'):
    r=json.loads(l); n+=1
    if list(r)!=keys or not any(u['adhyaya']==r['adhyaya'] and u['shloka']==r['shloka'] and r['vakya'] in u['tika'] for u in d): f+=1; print('FAIL',n)
print('units',len(d),'rows',n,'failures',f)
