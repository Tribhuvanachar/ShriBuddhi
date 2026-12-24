import sys,json
src,out=sys.argv[1],sys.argv[2]
with open(out,'a',encoding='utf-8') as f:
    for l in open(src,encoding='utf-8'):
        l=l.rstrip('\n')
        if not l.strip(): continue
        p=l.split('|')
        assert len(p)==8,l
        r=dict(adhyaya=int(p[0]),shloka=p[1],type=p[2],shabda=p[3],artha=p[4],kosha_quote=p[5],kosha=p[6],vakya=p[7])
        f.write(json.dumps(r,ensure_ascii=False)+'\n')
