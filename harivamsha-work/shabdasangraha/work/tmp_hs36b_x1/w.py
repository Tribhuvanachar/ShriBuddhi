import json,sys,os
src=sys.argv[1]
os.makedirs('../hari_split/out',exist_ok=True)
with open('../hari_split/out/part36.jsonl','a',encoding='utf8') as f:
    for l in open(src,encoding='utf8'):
        l=l.rstrip('\n')
        if not l:continue
        i,s=l.split('\t',1)
        f.write(json.dumps({'id':int(i) if i.isdigit() else i,'split':s},ensure_ascii=False)+'\n')
