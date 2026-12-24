import json,sys
src,out=sys.argv[1],sys.argv[2]
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part10.json',encoding='utf8'))
n=0
with open(out,'a',encoding='utf8',newline='\n') as f:
    for ln in open(src,encoding='utf8'):
        ln=ln.rstrip('\n')
        if not ln.strip(): continue
        p=ln.split('\t')
        assert len(p)==7,ln
        i,t,sh,ar,kq,ko,v=p
        u=d[int(i)]
        f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":ko,"vakya":v},ensure_ascii=False)+'\n');n+=1
print(n)
