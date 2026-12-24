import json
d=json.load(open('../bh_pr/in/prakashika_sk01_part1.json',encoding='utf-8'))
n=bad=0
for l in open('../bh_pr/out/prakashika_sk01_part1.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    if not any(u['adhyaya']==r['adhyaya'] and u['shloka']==r['shloka'] and r['vakya'] in u['tika'] for u in d): bad+=1;print(r)
print(n,bad,len(d))
