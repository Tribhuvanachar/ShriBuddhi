import json
rows=[]
for f in ['data1.txt','data2.txt']:
    for l in open(f,encoding='utf-8'):
        l=l.rstrip('\n')
        if not l: continue
        i,s=l.split('|',1)
        rows.append({"id":int(i),"split":s})
with open('../hari_split/out/part12.jsonl','w',encoding='utf-8') as o:
    for r in rows: o.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(rows))
