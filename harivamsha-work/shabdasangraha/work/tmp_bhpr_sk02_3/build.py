import json
d=json.load(open('bh_pr/in/sk02_part3.json',encoding='utf-8'))
out=[];bad=[]
for ln in open('tmp_bhpr_sk02_3/rows.txt',encoding='utf-8').read().splitlines():
    p=ln.split('|'); i=int(p[0]); t,s,a,v=p[1:5]
    kq,k=(p[5],p[6]) if len(p)>5 else ('','')
    u=d[i]; tk=u['tika']
    if '~' in v:
        x,y=v.split('~'); st=tk.find(x); en=tk.find(y,st) if st>=0 else -1
        v=tk[st:en+len(y)] if st>=0 and en>=0 else None
    if v is None or v not in tk: bad.append(ln); continue
    out.append({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":kq,"kosha":k,"vakya":v})
with open('bh_pr/out/sk02_part3.jsonl','w',encoding='utf-8',newline='\n') as f:
    for r in out: f.write(json.dumps(r,ensure_ascii=False)+'\n')
rows=[json.loads(l) for l in open('bh_pr/out/sk02_part3.jsonl',encoding='utf-8')]
fails=sum(not any(r['vakya'] in u['tika'] for u in d if u['adhyaya']==r['adhyaya'] and u['shloka']==r['shloka']) for r in rows)
print(len(rows),fails,len(bad),max(len(r['vakya']) for r in rows))
for b in bad: print(b)
