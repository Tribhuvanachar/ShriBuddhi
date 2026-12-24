import json
out=[]
for f in 'abcd':
    for l in open(f'C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_hs18_x1/{f}.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if not l: continue
        i,s=l.split('\t',1)
        out.append({'id':int(i) if i.isdigit() else i,'split':s.strip()})
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/part18.json',encoding='utf8'))
print(type(d[0]['id']), len(out))
if isinstance(d[0]['id'],str):
    for o in out:o['id']=str(o['id'])
import os
os.makedirs('C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out',exist_ok=True)
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out/part18.jsonl','w',encoding='utf8') as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
