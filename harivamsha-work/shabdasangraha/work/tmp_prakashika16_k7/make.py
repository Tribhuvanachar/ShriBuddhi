import json,re
d=json.load(open('../bh_pr/in/prakashika_sk01_part16.json',encoding='utf-8'))
T={'a':'artha','k':'kosha','v':'vyakarana','n':'nirukti','s':'samasa'}
u=None;rows=[];bad=[]
for line in open('rows.txt',encoding='utf-8').read().splitlines():
    if not line: continue
    if line.startswith('#'): u=d[int(line[1:])];continue
    p=line.split('|');t,sh,ar,an=p[:4];tk=u['tika']
    a,_,b=an.partition('~')
    i=tk.find(a)
    if i<0: bad.append(line);continue
    if b:
        j=tk.find(b,i)
        if j<0: bad.append(line);continue
        v=tk[i:j+len(b)]
    else: v=a
    rows.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=T[t],shabda=sh,artha=ar,kosha_quote=p[4] if len(p)>4 else '',kosha=p[5] if len(p)>5 else '',vakya=v))
open('../bh_pr/out/prakashika_sk01_part16.jsonl','w',encoding='utf-8',newline='\n').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
print('rows',len(rows),'bad',len(bad));print('\n'.join(bad))
fail=0;long=[]
for r in map(json.loads,open('../bh_pr/out/prakashika_sk01_part16.jsonl',encoding='utf-8')):
    if not any(r['vakya'] in x['tika'] for x in d if (x['adhyaya'],x['shloka'])==(r['adhyaya'],r['shloka'])): fail+=1
    if len(r['vakya'])>220: long.append((r['shabda'],len(r['vakya'])))
    if r['kosha_quote'] and r['kosha_quote'] not in r['vakya']: print('quote',r['shabda'])
print('fail',fail,'long',long)
