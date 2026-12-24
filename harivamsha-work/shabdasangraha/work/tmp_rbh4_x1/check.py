import json,sys
sys.path.insert(0,'C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_rbh4_x1')
from rows import R
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_bhushana_pilot/part4.json',encoding='utf8'))
bad=[];out=[]
for (u,v,t,s,a,kq,k) in R:
    tk=d[u]['tika']
    ok = v in tk and '\n' not in v
    if not ok: bad.append((u,v)); continue
    out.append(dict(adhyaya=d[u]['adhyaya'],shloka=d[u]['shloka'],type=t,shabda=s,artha=a,kosha_quote=kq,kosha=k,vakya=v))
for b in bad: print(b)
print(len(R),len(out),len(bad))
if '--write' in sys.argv:
    with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushana_part4.jsonl','w',encoding='utf8') as f:
        for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
