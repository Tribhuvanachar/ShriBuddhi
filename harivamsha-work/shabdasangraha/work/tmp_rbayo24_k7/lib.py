import json,re
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part24.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part24.jsonl'
def fx(s): return re.sub(r'(?<=[\u0900-\u097f]):','ः',s)
def emit(rows):
    bad=[(i,v) for (i,t,sh,ar,kq,k,v) in rows if v not in D[i]['tika'] or '\n' in v]
    if bad: print('BAD',bad); return
    with open(OUT,'a',encoding='utf-8') as f:
        for (i,t,sh,ar,kq,k,v) in rows:
            u=D[i]
            assert v in u['tika'] and '\n' not in v,(i,v)
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":fx(sh),"artha":fx(ar),"kosha_quote":fx(kq),"kosha":k,"vakya":v},ensure_ascii=False)+'\n')
