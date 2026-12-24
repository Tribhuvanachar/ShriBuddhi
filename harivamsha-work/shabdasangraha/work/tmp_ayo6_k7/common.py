import json,sys
P=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_tilaka_ayo/part6.json',encoding='utf8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/ramtilakaayo_part6.jsonl'
def emit(rows):
    bad=[(x[0],x[6]) for x in rows if x[6] not in P[x[0]]['tika'] or '\n' in x[6]]
    if bad: print('BAD',bad); sys.exit(1)
    with open(OUT,'a',encoding='utf8',newline='\n') as f:
        for r in rows:
            i,t,s,a,kq,k,v=r
            u=P[i]
            assert v in u['tika'] and '\n' not in v,(i,v)
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":kq,"kosha":k,"vakya":v},ensure_ascii=False)+"\n")
    print(len(rows))
A='artha';V='vyakarana';N='nirukti'
def r(i,s,a,v,t=A):return (i,t,s,a,'','',v)
