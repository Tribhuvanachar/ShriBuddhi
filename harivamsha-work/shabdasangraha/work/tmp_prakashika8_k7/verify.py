import json
d=json.load(open('bh_pr/in/prakashika_sk01_part8.json',encoding='utf-8'))
n=f=0
for l in open('bh_pr/out/prakashika_sk01_part8.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    if not any(u['adhyaya']==r['adhyaya'] and u['shloka']==r['shloka'] and r['vakya'] in u['tika'] for u in d): f+=1
print(n,'rows',f,'failures',len(d),'units')
