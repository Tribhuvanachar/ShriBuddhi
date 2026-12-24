import json,sys,importlib
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_kish/part3.json',encoding='utf8'))
mod=importlib.import_module(sys.argv[1])
L=[]
n=0
for r in mod.R:
    i,t,sh,ar,kq,k,v=r
    u=d[i]
    assert '\n' not in v and v in u['tika'],(i,v)
    L.append(json.dumps(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=v),ensure_ascii=False)+'\n');n+=1
print(n)
open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part3.jsonl',sys.argv[2],encoding='utf8').writelines(L)
