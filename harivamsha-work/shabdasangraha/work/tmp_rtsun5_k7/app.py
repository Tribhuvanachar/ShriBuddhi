import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_sun/part5.json',encoding='utf-8'))
def run(rows):
    out=open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtsun_part5.jsonl','a',encoding='utf-8')
    bad=0
    for r in rows:
        i,t,sh,ar,v=r[:5]
        kq,k=(r[5],r[6]) if len(r)>5 else ("","")
        u=d[i]
        if v not in u['tika'] or '\n' in v:
            print('BAD',i,v);bad+=1;continue
        out.write(json.dumps(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=v),ensure_ascii=False)+'\n')
    out.close();print('done',len(rows),'bad',bad)
