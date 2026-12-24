import json,glob
rows={}
for f in sorted(glob.glob('c/c*.txt')):
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if not l: continue
        i,s=l.split('|',1); rows[int(i)]=' '.join(s.split())
d=json.load(open('../hari_split/part26.json',encoding='utf8'))
ids=[x['id'] for x in d]
print(len(rows),[i for i in ids if i not in rows][:5],[i for i in rows if i not in ids][:5])
import os
os.makedirs('../hari_split/out',exist_ok=True)
with open('../hari_split/out/part26.jsonl','w',encoding='utf8') as o:
    for i in ids: o.write(json.dumps({'id':i,'split':rows[i]},ensure_ascii=False)+'\n')
