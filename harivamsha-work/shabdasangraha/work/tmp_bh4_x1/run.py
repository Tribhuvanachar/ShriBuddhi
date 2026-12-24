import json,sys
sys.path.insert(0,'C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_bh4_x1')
from rows import R
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/bhishma/part4.json',encoding='utf8'))
T={(x['adhyaya'],x['shloka']):x['tika'] for x in d}
out=[];drop=0
for a,s,t,sh,ar,v in R:
    if (a,s) in T and v in T[(a,s)]:
        out.append({'adhyaya':a,'shloka':s,'type':t,'shabda':sh,'artha':ar,'kosha_quote':'','kosha':'','vakya':v})
    else:
        drop+=1;print('DROP',a,s,sh,v)
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/bhishma_part4.jsonl','w',encoding='utf8') as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
print(len(out),drop)
