import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_kish/part9.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part9.jsonl'
def emit(rows):
    # rows: (idx,type,shabda,artha,kq,kosha,vakya)
    bad=[(r[0],r[6]) for r in rows if r[6] not in D[r[0]]['tika'] or '\n' in r[6]]
    assert not bad,bad
    with open(OUT,'a',encoding='utf-8') as f:
        for i,t,s,a,kq,k,v in rows:
            u=D[i]
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":kq,"kosha":k,"vakya":v},ensure_ascii=False)+'\n')
    print('ok',len(rows))
A='artha';V='vyakarana';N='nirukti';K='kosha'
