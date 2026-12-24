import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_sun/part7.json',encoding='utf8'))
U={(u['adhyaya'],u['shloka']):u['tika'] for u in D}
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtsun_part7.jsonl'
def add(rows):
    bad=0
    with open(OUT,'a',encoding='utf8',newline='\n') as f:
        for r in rows:
            a,s,t,sh,ar,kq,k,v=r
            if (a,s) not in U or v not in U[(a,s)] or '\n' in v:
                print('BAD',a,s,v);bad+=1;continue
            f.write(json.dumps(dict(adhyaya=a,shloka=s,type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=v),ensure_ascii=False)+'\n')
    print('bad',bad,'rows',len(rows))
def R(a,s,t,sh,ar,v,kq='',k=''): return (a,s,t,sh,ar,kq,k,v)
