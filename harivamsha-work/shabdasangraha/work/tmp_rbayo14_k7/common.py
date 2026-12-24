import json,re,sys
P='C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part14.json'
O='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part14.jsonl'
D=json.load(open(P,encoding='utf8'))
def fix(s): return re.sub(r'(?<=[\u0900-\u097F]):',  'ः', s)
def emit(rows):
    for (i,t,sh,ar,kq,k,v) in rows:
        assert '\n' not in v and v in D[i]['tika'],(i,v)
    with open(O,'a',encoding='utf8') as f:
        for (i,t,sh,ar,kq,k,v) in rows:
            u=D[i]
            assert '\n' not in v and v in u['tika'],(i,v)
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":fix(sh),"artha":fix(ar),"kosha_quote":kq,"kosha":k,"vakya":v},ensure_ascii=False)+"\n")
    print(len(rows))
