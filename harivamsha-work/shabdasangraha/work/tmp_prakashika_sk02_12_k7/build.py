import json, sys, os, runpy
sys.stdout.reconfigure(encoding='utf-8')
W='C:/GitHub/Vyakhyana_shabdasangraha/work/'; T=W+'tmp_prakashika_sk02_12_k7/'
U=json.load(open(W+'bh_pr/in/prakashika_sk02_part12.json',encoding='utf-8'))
rows=[];bad=[]
for b in ('b1.py','b2.py'):
    for line in runpy.run_path(T+b)['R'].strip().split('\n'):
        i,t,s,a,v=line.split('|'); u=U[int(i)]
        if v not in u['tika']: bad.append((i,s,v))
        rows.append((int(i),dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=s,artha=a,kosha_quote="",kosha="",vakya=v)))
print('bad',len(bad))
for x in bad: print(x)
out=W+'bh_pr/out/prakashika_sk02_part12.jsonl'
with open(out,'w',encoding='utf-8',newline='\n') as f:
    for _,r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
# verify the written file
L=[json.loads(l) for l in open(out,encoding='utf-8')]
fail=sum(1 for r in L if not any(u['adhyaya']==r['adhyaya'] and u['shloka']==r['shloka'] and r['vakya'] in u['tika'] for u in U))
print('units',len(U),'rows',len(L),'fail',fail)
