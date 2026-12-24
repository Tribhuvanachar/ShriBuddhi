import json,sys
U=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_tilaka_ayo/part1.json',encoding='utf8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/ramtilakaayo_part1.jsonl'
def add(rows):
    n=0
    bad=[(i,v) for i,t,s_,a,q,k,v in rows if '\n' in v or v not in U[i]['tika']]
    if bad: print('BAD',bad); sys.exit(1)
    with open(OUT,'a',encoding='utf8',newline='\n') as f:
        for i,t,s,a,q,k,v in rows:
            u=U[i]
            assert '\n' not in v and v in u['tika'],(i,v)
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":q,"kosha":k,"vakya":v},ensure_ascii=False)+"\n");n+=1
    print('added',n)
def R(i,t,s,a,v): return (i,t,s,a,"","",v)
