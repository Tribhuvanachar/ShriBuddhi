import sys,json
src,out=sys.argv[1],sys.argv[2]
with open(src,encoding='utf8') as f, open(out,'a',encoding='utf8') as o:
    for l in f:
        l=l.strip()
        if not l: continue
        i,s=l.split('|',1)
        o.write(json.dumps({"id":int(i),"split":s.strip()},ensure_ascii=False)+"\n")
