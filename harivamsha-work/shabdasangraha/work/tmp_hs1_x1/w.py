import json,glob
base='C:/GitHub/Vyakhyana_shabdasangraha/work/'
rows={}
for f in ['d1','d2','d3']:
    for l in open(base+'tmp_hs1_x1/'+f+'.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        if not l: continue
        i,s=l.split('|',1); rows[int(i)]=s
ids=[r['id'] for r in json.load(open(base+'hari_split/part1.json',encoding='utf-8'))]
print(len(ids),len(rows),set(ids)-set(rows))
with open(base+'hari_split/out/part1.jsonl','w',encoding='utf-8') as o:
    for i in ids: o.write(json.dumps({'id':i,'split':rows[i]},ensure_ascii=False)+'\n')
