import json,sys
src=sys.argv[1]
ids={str(x['id']):x['id'] for x in json.load(open('../hari_split/part44.json',encoding='utf8'))}
with open('../hari_split/out/part44.jsonl','a',encoding='utf8') as o:
    for l in open(src,encoding='utf8'):
        l=l.strip()
        if not l: continue
        i,s=l.split(' ',1)
        o.write(json.dumps({'id':ids[i],'split':' '.join(s.split())},ensure_ascii=False)+'\n')
