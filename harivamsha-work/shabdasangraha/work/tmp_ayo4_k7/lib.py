import json,sys
P='C:/GitHub/Vyakhyana_shabdasangraha/work/ram_tilaka_ayo/part4.json'
O='C:/GitHub/Vyakhyana_shabdasangraha/work/out/ramtilakaayo_part4.jsonl'
D=json.load(open(P,encoding='utf8'))
def emit(rows):
    bad=[r for r in rows if '\n' in r[6] or r[6] not in D[r[0]]['tika']]
    if bad:
        print('BAD',bad); sys.exit(1)
    with open(O,'a',encoding='utf8',newline='\n') as f:
        for r in rows:
            i,t,s,a,kq,k,v=r
            u=D[i]
            assert '\n' not in v and v in u['tika'],(i,v)
            f.write(json.dumps({'adhyaya':u['adhyaya'],'shloka':u['shloka'],'type':t,'shabda':s,'artha':a,'kosha_quote':kq,'kosha':k,'vakya':v},ensure_ascii=False)+'\n')
    print(len(rows))
