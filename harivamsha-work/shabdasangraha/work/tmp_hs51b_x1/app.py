import sys,json
f=sys.argv[1]
with open('../hari_split/out/part51.jsonl','a',encoding='utf8') as o:
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if not l: continue
        i,s=l.split('|',1)
        o.write(json.dumps({'id':int(i) if i.isdigit() else i,'split':s},ensure_ascii=False)+'\n')
