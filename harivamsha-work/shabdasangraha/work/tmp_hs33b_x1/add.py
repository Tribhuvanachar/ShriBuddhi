import json,sys
src=json.load(open('../hari_split/part33.json',encoding='utf8'))
ids={x['id'] for x in src}
out='../hari_split/out/part33.jsonl'
import os
have=set()
if os.path.exists(out):
    have={json.loads(l)['id'] for l in open(out,encoding='utf8') if l.strip()}
n=0
with open(out,'a',encoding='utf8') as f:
    for l in open(sys.argv[1],encoding='utf8'):
        l=l.strip()
        if not l: continue
        i,s=l.split(' ',1)
        i=int(i) if isinstance(next(iter(ids)),int) else i
        assert i in ids and i not in have,i
        have.add(i)
        f.write(json.dumps({'id':i,'split':' '.join(s.split())},ensure_ascii=False)+'\n');n+=1
print(n)
