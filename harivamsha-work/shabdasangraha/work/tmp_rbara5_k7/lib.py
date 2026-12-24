import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part5.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part5.jsonl'
def emit(rows):
    bad=0
    with open(OUT,'a',encoding='utf-8') as f:
        for r in rows:
            i,t,s,a,kq,k,v=r
            u=D[i]
            if v not in u['tika'] or '\n' in v:
                print('BAD',i,v); bad+=1; continue
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":kq,"kosha":k,"vakya":v},ensure_ascii=False)+'\n')
    print('done bad',bad)
