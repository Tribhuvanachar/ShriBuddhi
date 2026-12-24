import json,sys,io
base='C:/GitHub/Vyakhyana_shabdasangraha/work/'
d={}
for c in ('c1','c2','c3'):
    for l in open(base+'tmp_hs16_x1/'+c+'.txt',encoding='utf-8'):
        l=l.rstrip('\n')
        if not l: continue
        i,s=l.split('\t',1)
        d[int(i)]=s
src=json.load(open(base+'hari_split/part16.json',encoding='utf-8'))
with open(base+'hari_split/out/part16.jsonl','w',encoding='utf-8') as f:
    for r in src:
        f.write(json.dumps({'id':r['id'],'split':d[r['id']]},ensure_ascii=False)+'\n')
print(len(src),len(d))
for i,s in d.items():
    for t in s.split():
        if t.endswith('ं'): print('anusvara',i,t)
