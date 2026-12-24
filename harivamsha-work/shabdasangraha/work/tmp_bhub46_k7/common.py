import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_bhushana_bala4/part6.json',encoding='utf8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushanab4_part6.jsonl'
def emit(rows):
    # rows: (idx,type,shabda,artha,kq,kosha,vakya)
    bad=0;f=open(OUT,'a',encoding='utf8')
    for r in rows:
        i,t,s,a,kq,k,v=r
        u=D[i]
        if v not in u['tika'] or '\n' in v: print('BAD',i,v[:50]);bad+=1;continue
        f.write(json.dumps({'adhyaya':u['adhyaya'],'shloka':u['shloka'],'type':t,'shabda':s,'artha':a,'kosha_quote':kq,'kosha':k,'vakya':v},ensure_ascii=False)+'\n')
    f.close();print('done',len(rows),'bad',bad)
