import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_kish/part13.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part13.jsonl'
def emit(rows):
    n=0
    for r in rows:
        assert '\n' not in r[6] and r[6] in D[r[0]]['tika'],(r[0],r[6])
    with open(OUT,'a',encoding='utf-8') as f:
        for r in rows:
            i,t,sh,ar,kq,ko,vk=r
            u=D[i]
            assert '\n' not in vk and vk in u['tika'],(i,vk)
            f.write(json.dumps(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=ko,vakya=vk),ensure_ascii=False)+'\n');n+=1
    print(n)
