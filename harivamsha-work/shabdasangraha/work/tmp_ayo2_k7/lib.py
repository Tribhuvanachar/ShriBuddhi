import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_tilaka_ayo/part2.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/ramtilakaayo_part2.jsonl'
def emit(rows):
    bad=0
    with open(OUT,'a',encoding='utf-8') as f:
        for r in rows:
            i,t,s,a,v=r[:5]; kq=r[5] if len(r)>5 else ''; k=r[6] if len(r)>6 else ''
            u=D[i]
            if v not in u['tika'] or '\n' in v:
                print('BAD',i,v);bad+=1;continue
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":kq,"kosha":k,"vakya":v},ensure_ascii=False)+'\n')
    print('bad',bad)
