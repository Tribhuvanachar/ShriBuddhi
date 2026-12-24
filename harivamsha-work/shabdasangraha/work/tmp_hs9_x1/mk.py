import json,sys
rows=[l.rstrip('\n') for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_hs9_x1/all.txt',encoding='utf8') if l.strip()]
import os
os.makedirs('C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out',exist_ok=True)
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out/part9.jsonl','w',encoding='utf8') as f:
    for r in rows:
        i,s=r.split(' ',1)
        f.write(json.dumps({'id':int(i) if i.isdigit() else i,'split':s},ensure_ascii=False)+'\n')
print(len(rows))
