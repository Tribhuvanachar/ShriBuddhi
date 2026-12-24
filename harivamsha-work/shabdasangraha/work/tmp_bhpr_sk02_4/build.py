import json
d=json.load(open('bh_pr/in/sk02_part4.json',encoding='utf-8'))
T={'a':'artha','s':'samasa','v':'vyakarana','n':'nirukti','k':'kosha'}
rows=[];bad=[]
# Each row: unit|type|shabda|artha|start anchor|end anchor  (hand-judged while reading)
for line in open('tmp_bhpr_sk02_4/rows.txt',encoding='utf-8'):
    line=line.rstrip('\n')
    if not line.strip(): continue
    p=line.split('|')
    i,t,sh,ar,a,b=p[:6]; kq,k=(p[6],p[7]) if len(p)>6 else ('','')
    u=d[int(i)]; tk=u['tika']
    x=tk.find(a); y=tk.find(b or a,x) if x>=0 else -1
    if x<0 or y<0: bad.append(line); continue
    vk=tk[x:y+len(b or a)]
    ar=ar or vk
    rows.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=T[t],shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=vk))
with open('bh_pr/out/sk02_part4.jsonl','w',encoding='utf-8',newline='\n') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
fail=[r for r in rows if not any(r['vakya'] in u['tika'] for u in d if (u['adhyaya'],u['shloka'])==(r['adhyaya'],r['shloka']))]
nq=[r for r in rows if r['kosha_quote'] and r['kosha_quote'] not in r['vakya']]
print('rows',len(rows),'anchor_fail',len(bad),'verify_fail',len(fail),'quote_fail',len(nq))
for l in bad: print(l)
for r in nq: print(r['shabda'])
