import json
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_kish/part12.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part12.jsonl'
def add(rows):
    n=0
    bad=[(r[0],r[6]) for r in rows if r[6] not in D[r[0]]['tika'] or '\n' in r[6]]
    if bad:
        print('BAD',*bad,sep='\n');raise SystemExit
    with open(OUT,'a',encoding='utf-8') as f:
        for r in rows:
            i,t,s,a,kq,k,v=r
            u=D[i]
            assert v in u['tika'] and '\n' not in v,(i,v)
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":kq,"kosha":k,"vakya":v},ensure_ascii=False)+'\n');n+=1
    print(n)
