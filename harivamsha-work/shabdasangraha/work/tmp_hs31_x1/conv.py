import json,sys
d='C:/GitHub/Vyakhyana_shabdasangraha/work/'
with open(d+'tmp_hs31_x1/data.txt',encoding='utf-8') as f, open(d+'hari_split/out/part31.jsonl','w',encoding='utf-8') as o:
    for l in f:
        l=l.rstrip('\n')
        if not l: continue
        i,s=l.split('|',1)
        o.write(json.dumps({'id':int(i),'split':' '.join(s.split())},ensure_ascii=False)+'\n')
