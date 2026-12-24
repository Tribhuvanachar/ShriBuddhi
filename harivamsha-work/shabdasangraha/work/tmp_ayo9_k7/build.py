import json,sys
sys.path.insert(0,'.')
from rows import R
d=json.load(open('../ram_tilaka_ayo/part9.json',encoding='utf8'))
bad=0;out=[]
for (i,t,sh,ar,q,k,v) in sorted(R,key=lambda r:r[0]):
    u=d[i]
    if v not in u['tika'] or '\n' in v: print('FAIL',i,v);bad+=1;continue
    out.append({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":q,"kosha":k,"vakya":v})
print(len(out),bad)
if bad==0:
    with open('../out/ramtilakaayo_part9.jsonl','w',encoding='utf8') as f:
        for o in out:f.write(json.dumps(o,ensure_ascii=False)+'\n')
