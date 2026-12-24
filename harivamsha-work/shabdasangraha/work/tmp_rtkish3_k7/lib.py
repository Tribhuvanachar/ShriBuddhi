import json,sys
P='C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_kish/part3.json'
O='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtkish_part3.jsonl'
U=json.load(open(P,encoding='utf8'))
def add(rows):
    out=[];bad=0
    with open(O,'a',encoding='utf8') as f:
        for r in rows:
            i,t,s,a,v=r[:5];kq=r[5] if len(r)>5 else '';k=r[6] if len(r)>6 else ''
            u=U[i]
            if v not in u['tika'] or '\n' in v: print('BAD',i,v);bad+=1;continue
            f.write(json.dumps({'adhyaya':u['adhyaya'],'shloka':u['shloka'],'type':t,'shabda':s,'artha':a,'kosha_quote':kq,'kosha':k,'vakya':v},ensure_ascii=False)+'\n')
    print('bad',bad)
