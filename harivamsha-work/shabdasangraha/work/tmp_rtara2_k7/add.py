import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_ara/part2.json',encoding='utf8'))
out='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtara_part2.jsonl'
n=0;bad=0
with open(sys.argv[1],encoding='utf8') as f, open(out,'a',encoding='utf8') as o:
    for line in f:
        line=line.rstrip('\n')
        if not line.strip(): continue
        p=line.split('|')
        assert len(p)==7,line
        i,t,sh,ar,kq,k,v=p;u=d[int(i)]
        if v not in u['tika'] or '\n' in v:
            print('BAD',i,v);bad+=1;continue
        o.write(json.dumps(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=v),ensure_ascii=False)+'\n');n+=1
print(n,bad)
