import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_tilaka_ayo/part5.json',encoding='utf8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/ramtilakaayo_part5.jsonl'
def emit(rows):
    bad=[r for r in rows if '\n' in r[6] or r[6] not in D[r[0]]['tika']]
    if bad:
        for r in bad: print('BAD',r[0],r[6])
        return
    with open(OUT,'a',encoding='utf8') as f:
        for r in rows:
            i,t,s,a,kq,k,v=r
            u=D[i]
            assert '\n' not in v and v in u['tika'],(i,v)
            f.write(json.dumps(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=s,artha=a,kosha_quote=kq,kosha=k,vakya=v),ensure_ascii=False)+'\n')
    print(len(rows))
