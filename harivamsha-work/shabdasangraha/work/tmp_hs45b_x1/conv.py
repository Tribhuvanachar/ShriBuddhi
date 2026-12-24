import json,sys
b=sys.argv[1]
with open('hari_split/out/part45.jsonl','a',encoding='utf8') as o:
    for l in open(f'tmp_hs45b_x1/{b}.tsv',encoding='utf8'):
        l=l.rstrip('\n')
        if not l: continue
        i,s=l.split('\t',1)
        o.write(json.dumps({'id':int(i),'split':s},ensure_ascii=False)+'\n')
