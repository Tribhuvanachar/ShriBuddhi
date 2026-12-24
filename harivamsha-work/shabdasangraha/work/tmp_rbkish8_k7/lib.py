import json,sys
U=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_kish/part8.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part8.jsonl'
def add(rows):
    bad=[r for r in rows if r[6] not in U[r[0]]['tika'] or '\n' in r[6]]
    if bad:
        for r in bad:print('BAD',r[0],r[6])
        sys.exit(1)
    with open(OUT,'a',encoding='utf-8') as f:
        for r in rows:
            i,t,s,a,kq,k,v=r
            u=U[i]
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":kq,"kosha":k,"vakya":v},ensure_ascii=False)+'\n')
