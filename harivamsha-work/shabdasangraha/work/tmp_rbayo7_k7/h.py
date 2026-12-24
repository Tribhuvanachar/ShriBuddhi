import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part7.json',encoding='utf8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part7.jsonl'
def flush(rows):
    n=0;bad=0
    with open(OUT,'a',encoding='utf8',newline='\n') as f:
        for r in rows:
            i,t,s,a,kq,k,v=r
            u=D[i]
            if v not in u['tika'] or '\n' in v:
                print('BAD',i,v);bad+=1;continue
            f.write(json.dumps(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=s,artha=a,kosha_quote=kq,kosha=k,vakya=v),ensure_ascii=False)+'\n');n+=1
    print(n,'written',bad,'bad')
def A(i,s,a,v,t='artha'): return (i,t,s,a,'','',v)
