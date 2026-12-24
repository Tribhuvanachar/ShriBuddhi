import json
d='C:/GitHub/Vyakhyana_shabdasangraha/work/'
ids=[x['id'] for x in json.load(open(d+'hari_split/part28.json',encoding='utf-8'))]
rows={}
for l in open(d+'tmp_hs28_x1/data.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if not l: continue
    i,s=l.split('|',1); rows[int(i)]=s
print(len(rows),set(ids)-set(rows),set(rows)-set(ids))
with open(d+'hari_split/out/part28.jsonl','w',encoding='utf-8') as f:
    for i in ids: f.write(json.dumps({'id':i,'split':rows[i]},ensure_ascii=False)+'\n')
