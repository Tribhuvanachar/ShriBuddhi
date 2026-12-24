import json,sys
U=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_tilaka_ayo/part3.json',encoding='utf8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/ramtilakaayo_part3.jsonl'
def add(rows):
    bad=0
    with open(OUT,'a',encoding='utf8') as f:
        for r in rows:
            i,t,s,a,kq,k,v=(list(r)+['','',''])[:7] if len(r)==7 else (None,)*7
            u=U[i]
            if v not in u['tika'] or '\n' in v: print('BAD',i,v); bad+=1; continue
            f.write(json.dumps({'adhyaya':u['adhyaya'],'shloka':u['shloka'],'type':t,'shabda':s,'artha':a,'kosha_quote':kq,'kosha':k,'vakya':v},ensure_ascii=False)+'\n')
    print('bad',bad)
