import json,sys
src,out=sys.argv[1],sys.argv[2]
with open(out,'a',encoding='utf8') as o:
    for l in open(src,encoding='utf8'):
        l=l.rstrip('\n')
        if not l.strip():continue
        i,s=l.split('\t',1)
        o.write(json.dumps({'id':int(i),'split':' '.join(s.split())},ensure_ascii=False)+'\n')
