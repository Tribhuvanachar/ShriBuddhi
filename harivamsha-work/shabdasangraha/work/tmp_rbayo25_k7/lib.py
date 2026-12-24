import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part25.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part25.jsonl'
def emit(rows):
    with open(OUT,'a',encoding='utf-8',newline='\n') as f:
        for (i,t,sh,ar,kq,k,v) in rows:
            u=D[i]
            if isinstance(v,tuple):
                a=u['tika'].index(v[0]); b=u['tika'].index(v[1],a)+len(v[1]); v=u['tika'][a:b]
            if v not in u['tika']: print('FAIL',i,v)
            f.write(json.dumps(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=v),ensure_ascii=False)+'\n')
