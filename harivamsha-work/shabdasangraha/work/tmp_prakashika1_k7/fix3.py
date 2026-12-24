import json,re
p='../bh_pr/out/prakashika_sk01_part1.jsonl'
d=json.load(open('../bh_pr/in/prakashika_sk01_part1.json',encoding='utf-8'))
out=[]
for l in open(p,encoding='utf-8'):
    r=json.loads(l)
    for u in d:
        k=u['tika']
        if u['adhyaya']==r['adhyaya'] and u['shloka']==r['shloka'] and r['vakya'] in k:
            e=k.find(r['vakya'])+len(r['vakya'])
            m=re.match(r'[^ \n।]*',k[e:])
            r['vakya']+=m.group(0)
            break
    out.append(json.dumps(r,ensure_ascii=False)+'\n')
open(p,'w',encoding='utf-8',newline='\n').write(''.join(out))
