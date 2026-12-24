import json,sys
P='C:/GitHub/Vyakhyana_shabdasangraha/work/'
units=json.load(open(P+'ram_t_sun/part1.json',encoding='utf-8'))
OUT=P+'out/rtsun_part1.jsonl'
def emit(rows):
    bad=0;n=0
    with open(OUT,'a',encoding='utf-8') as f:
        for r in rows:
            i,t,s,a,kq,k,v=r
            u=units[i]
            if '\n' in v or v not in u['tika']:
                print('BAD',i,v);bad+=1;continue
            f.write(json.dumps({'adhyaya':u['adhyaya'],'shloka':u['shloka'],'type':t,'shabda':s,'artha':a,'kosha_quote':kq,'kosha':k,'vakya':v},ensure_ascii=False)+'\n');n+=1
    print('wrote',n,'bad',bad)
A,K,V,N='artha','kosha','vyakarana','nirukti'
