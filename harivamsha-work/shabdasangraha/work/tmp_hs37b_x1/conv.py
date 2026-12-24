import sys,json
src,out=sys.argv[1],sys.argv[2]
with open(out,'a',encoding='utf-8') as o:
    for l in open(src,encoding='utf-8'):
        l=l.rstrip('\n')
        if not l.strip(): continue
        i,s=l.split('\t',1)
        o.write(json.dumps({"id":int(i),"split":s.strip()},ensure_ascii=False)+"\n")
