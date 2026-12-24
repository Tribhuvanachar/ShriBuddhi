import json,sys
P='C:/GitHub/Vyakhyana_shabdasangraha/work/ram_bhushana_bala4/part14.json'
O='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushanab4_part14.jsonl'
D=json.load(open(P,encoding='utf-8'))
def emit(rows):
    for r in rows:
        assert r[4] in D[r[0]]['tika'] and '\n' not in r[4],(r[0],r[4])
    n=0
    with open(O,'a',encoding='utf-8') as f:
        for r in rows:
            i,t,s,a,v=r[:5]; kq=r[5] if len(r)>5 else ''; k=r[6] if len(r)>6 else ''
            u=D[i]
            assert v in u['tika'] and '\n' not in v,(i,v)
            f.write(json.dumps(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=s,artha=a,kosha_quote=kq,kosha=k,vakya=v),ensure_ascii=False)+'\n');n+=1
    print(n)
