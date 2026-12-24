import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_kish/part10.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part10.jsonl'
def emit(rows):
    with open(OUT,'a',encoding='utf-8') as f:
        for r in rows:
            i,t,s,a,q,k,v=r
            u=D[i]
            assert '\n' not in v
            if v not in u['tika']: print('BAD',i,v)
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":q,"kosha":k,"vakya":v},ensure_ascii=False)+'\n')
    print('rows',len(rows))
