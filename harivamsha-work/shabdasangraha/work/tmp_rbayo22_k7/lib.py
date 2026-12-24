import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part22.json',encoding='utf8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part22.jsonl'
def emit(rows):
    bad=0
    with open(OUT,'a',encoding='utf8',newline='\n') as f:
        for i,t,s,a,kq,k,v in rows:
            u=D[i]
            if v not in u['tika'] or '\n' in v: print('BAD',i,v); bad+=1; continue
            f.write(json.dumps(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=s,artha=a,kosha_quote=kq,kosha=k,vakya=v),ensure_ascii=False)+'\n')
    print('bad',bad,'rows',len(rows))
