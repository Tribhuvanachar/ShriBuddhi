# widen vakya starts that begin inside an akshara to the preceding word boundary
import json
p='../bh_pr/out/prakashika_sk01_part1.jsonl'
d=json.load(open('../bh_pr/in/prakashika_sk01_part1.json',encoding='utf-8'))
out=[]
for l in open(p,encoding='utf-8'):
    r=json.loads(l)
    for u in d:
        k=u['tika']
        if u['adhyaya']==r['adhyaya'] and u['shloka']==r['shloka'] and r['vakya'] in k:
            x=k.find(r['vakya'])
            if x>0 and k[x-1] not in ' \n-\u2018':
                y=max(k.rfind(' ',0,x),k.rfind('\n',0,x))+1
                r['vakya']=k[y:x+len(r['vakya'])]
            break
    out.append(json.dumps(r,ensure_ascii=False)+'\n')
open(p,'w',encoding='utf-8',newline='\n').write(''.join(out))
