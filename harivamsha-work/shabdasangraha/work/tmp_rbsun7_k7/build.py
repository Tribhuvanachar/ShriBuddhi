import json,sys
sys.path.insert(0,'.')
from rows import R
d=json.load(open('../ram_b_sun/part7.json',encoding='utf-8'))
idx={}
for i,u in enumerate(d): idx.setdefault((str(u['adhyaya']),str(u['shloka'])),[]).append(i)
out=[];bad=0
for k,t,s,a,kq,ko,v in R:
    ii=idx.get(k)
    if not ii: print('nokey',k);bad+=1;continue
    u=d[ii[0]]
    if v not in u['tika'] and v==s+' '+a:
        ws=(s+' '+a).split(' ')
        for cand in (' '.join([w[:-2]+'ं' if w.endswith('म्') else w for w in ws[:-1]]+ws[-1:]), ' '.join(w[:-2]+'ं' if w.endswith('म्') else w for w in ws)):
            if cand in u['tika']: v=cand;break
    if v not in u['tika'] or '\n' in v: print('BAD',k,s,'|',v);bad+=1;continue
    out.append((ii[0],{'adhyaya':u['adhyaya'],'shloka':u['shloka'],'type':t,'shabda':s,'artha':a,'kosha_quote':kq,'kosha':ko,'vakya':v}))
out.sort(key=lambda x:x[0])
with open('../out/rbsun_part7.jsonl','w',encoding='utf-8') as f:
    for _,r in out: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(d),len(out),bad)
