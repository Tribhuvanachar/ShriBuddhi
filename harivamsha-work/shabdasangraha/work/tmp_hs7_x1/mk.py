import json,io
rows={}
for f in ['a.txt','b.txt']:
    for l in io.open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if not l: continue
        i,s=l.split('|',1); rows[int(i)]=' '.join(s.split())
src=json.load(io.open('../hari_split/part7.json',encoding='utf8'))
with io.open('../hari_split/out/part7.jsonl','w',encoding='utf8',newline='\n') as o:
    for r in src:
        o.write(json.dumps({'id':r['id'],'split':rows[r['id']]},ensure_ascii=False)+'\n')
print(len(src),len(rows))
