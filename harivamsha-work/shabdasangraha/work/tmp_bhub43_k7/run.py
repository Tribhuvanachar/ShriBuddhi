import json,sys,importlib
n=sys.argv[1]
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_bhushana_bala4/part3.json',encoding='utf8'))
R=importlib.import_module(n).R
out=open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushanab4_part3.jsonl','a',encoding='utf8')
bad=0
for r in R:
    i,t,s,a=r[:4]; v=r[-1]; kq=r[4] if len(r)==7 else ""; kk=r[5] if len(r)==7 else ""
    u=d[i]
    if v not in u['tika'] or '\n' in v: print('BAD',i,v);bad+=1;continue
    out.write(json.dumps(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=s,artha=a,kosha_quote=kq,kosha=kk,vakya=v),ensure_ascii=False)+'\n')
print('rows',len(R),'bad',bad)
