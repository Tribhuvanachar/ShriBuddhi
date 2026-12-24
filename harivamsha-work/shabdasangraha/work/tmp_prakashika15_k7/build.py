import json,sys
d=json.load(open('../bh_pr/in/prakashika_sk01_part15.json',encoding='utf-8'))
rows=[];fail=[]
T={'a':'artha','s':'samasa','v':'vyakarana','n':'nirukti','k':'kosha'}
for ln in open('rows.tsv',encoding='utf-8'):
    ln=ln.rstrip('\n')
    if not ln.strip(): continue
    f=ln.split('|')
    i=int(f[0]);t=T[f[1]];sh,ar,va=f[2],f[3],f[4]
    kq=f[5] if len(f)>5 else '';k=f[6] if len(f)>6 else ''
    u=d[i]
    tk=u['tika']
    if va not in tk: fail.append((i,sh,va))
    rows.append((i,{"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":k,"vakya":va}))
print('rows',len(rows),'fail',len(fail))
for x in fail: print(x)
with open('../bh_pr/out/prakashika_sk01_part15.jsonl','w',encoding='utf-8',newline='\n') as o:
    for _,r in rows: o.write(json.dumps(r,ensure_ascii=False)+'\n')
