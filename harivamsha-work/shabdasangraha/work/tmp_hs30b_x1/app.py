import json,sys
f=sys.argv[1]
with open('hari_split/out/part30.jsonl','a',encoding='utf8') as o:
    for l in open(f,encoding='utf8'):
        l=l.strip()
        if not l: continue
        i,s=l.split('|',1)
        o.write(json.dumps({'id':json.loads(i) if False else int(i),'split':s},ensure_ascii=False)+'\n')
