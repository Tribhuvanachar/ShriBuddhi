import json,glob
out=[]
for f in sorted(glob.glob('[a-f].txt')):
    for l in open(f,encoding='utf8'):
        l=l.strip()
        if not l: continue
        i,s=l.split(' ',1)
        out.append({'id':int(i),'split':' '.join(s.split())})
with open('../hari_split/out/part10.jsonl','w',encoding='utf8') as w:
    for o in out: w.write(json.dumps(o,ensure_ascii=False)+'\n')
print(len(out))
