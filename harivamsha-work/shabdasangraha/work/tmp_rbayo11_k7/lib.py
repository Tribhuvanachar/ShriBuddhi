import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part11.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part11.jsonl'
def emit(rows):
    bad=0
    with open(OUT,'a',encoding='utf-8') as f:
        for (i,t,sh,ar,q,k,v) in rows:
            u=D[i]
            if v not in u['tika'] or '\n' in v:
                print('BAD',i,v);bad+=1;continue
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":q,"kosha":k,"vakya":v},ensure_ascii=False)+'\n')
    print('done',len(rows),'bad',bad)
