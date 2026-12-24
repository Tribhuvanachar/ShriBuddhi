import json,sys,importlib
sys.path.insert(0,'.')
mod=sys.argv[1]
R=importlib.import_module(mod).R
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part13.json',encoding='utf-8'))
out=open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part13.jsonl','a',encoding='utf-8')
bad=0
for i,t,s,a,kq,k,v in R:
    u=d[i]
    if v not in u['tika'] or '\n' in v: print('BAD',i,v);bad+=1;continue
    out.write(json.dumps(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=s,artha=a,kosha_quote=kq,kosha=k,vakya=v),ensure_ascii=False)+'\n')
print(len(R),bad)
