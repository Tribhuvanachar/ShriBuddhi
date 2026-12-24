import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part15.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part15.jsonl'
def add(rows):
    bad=0
    with open(OUT,'a',encoding='utf-8',newline='\n') as f:
        for r in rows:
            i,t,s,a,q,k,v=r
            u=d[i]
            if v not in u['tika'] or '\n' in v:
                print('BAD',i,v);bad+=1;continue
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":q,"kosha":k,"vakya":v},ensure_ascii=False)+'\n')
    print('bad',bad)
