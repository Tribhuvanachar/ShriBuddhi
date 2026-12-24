import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part9.json',encoding='utf8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part9.jsonl'
def emit(specs):
    rows=[];bad=[]
    for s in specs:
        i,t,sh,ar,kq,ko,a,b=s
        tk=D[i]['tika']
        p=tk.find(a)
        q=tk.find(b,p) if p>=0 else -1
        if q<0:
            bad.append((i,a,b));continue
        v=tk[p:q+len(b)]
        assert '\n' not in v,(i,v)
        rows.append(dict(adhyaya=D[i]['adhyaya'],shloka=D[i]['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=ko,vakya=v))
    if bad:
        print('BAD',bad);return
    with open(OUT,'a',encoding='utf8') as f:
        for r in rows:f.write(json.dumps(r,ensure_ascii=False)+'\n')
    print(len(rows))
