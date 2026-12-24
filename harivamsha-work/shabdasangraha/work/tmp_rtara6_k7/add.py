import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_ara/part6.json',encoding='utf-8'))
def add(rows):
    bad=[(r[0],r[6]) for r in rows if r[6] not in d[r[0]]['tika'] or '\n' in r[6]]
    assert not bad,bad
    out=[]
    for r in rows:
        i,t,s,a,kq,k,v=r
        u=d[i]
        assert v in u['tika'] and '\n' not in v,(i,v)
        out.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=s,artha=a,kosha_quote=kq,kosha=k,vakya=v))
    with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtara_part6.jsonl','a',encoding='utf-8') as f:
        for o in out:
            f.write(json.dumps(o,ensure_ascii=False)+'\n')
    return
    if 0:
        for r in rows:
            f.write(json.dumps(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=s,artha=a,kosha_quote=kq,kosha=k,vakya=v),ensure_ascii=False)+'\n')
