import json,sys
sys.path.insert(0,'.')
from rows import R
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_tilaka_bala/part5.json',encoding='utf8'))
out=[];drop=0
for i,t,s,a,v in R:
    u=d[i]
    if v not in u['tika'] or any('\n' in x for x in [v]):
        print('FAIL',i,v);drop+=1;continue
    out.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=s,artha=a,kosha_quote='',kosha='',vakya=v))
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/ramtilakabala_part5.jsonl','w',encoding='utf8') as f:
    for o in out:f.write(json.dumps(o,ensure_ascii=False)+'\n')
print(len(out),drop)
