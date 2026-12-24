import json,sys
src=sys.argv[1]
out='C:/GitHub/Vyakhyana_shabdasangraha/work/hari_split/out/part54.jsonl'
import os
os.makedirs(os.path.dirname(out),exist_ok=True)
with open(src,encoding='utf-8') as f, open(out,'a',encoding='utf-8') as o:
    for l in f:
        l=l.rstrip('\n')
        if not l: continue
        i,s=l.split('|',1)
        o.write(json.dumps({'id':int(i),'split':s},ensure_ascii=False)+'\n')
