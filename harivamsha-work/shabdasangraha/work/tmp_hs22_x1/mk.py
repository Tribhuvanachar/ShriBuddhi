import json
rows=[]
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_hs22_x1/all.txt',encoding='utf8'):
    l=l.rstrip('\n')
    if not l.strip(): continue
    i,s=l.split(' ',1)
    rows.append({'id':int(i),'split':s})
inp=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/part22.json',encoding='utf8'))
t=type(inp[0]['id'])
for r in rows: r['id']=t(r['id'])
import os
os.makedirs('C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out',exist_ok=True)
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out/part22.jsonl','w',encoding='utf8') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(rows), set(x['id'] for x in inp)==set(r['id'] for r in rows))
