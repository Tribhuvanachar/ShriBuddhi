import json,sys,glob
sys.path.insert(0,'C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_rbh2_x1')
ROWS=[]
for fn in sorted(glob.glob('C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_rbh2_x1/rows_*.py')):
    ns={}
    exec(open(fn,encoding='utf8').read(),ns)
    ROWS+=ns['ROWS']
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_bhushana_pilot/part2.json',encoding='utf8'))
def ok(u,v): return any(v in l for l in d[u]['tika'].split('\n'))
out=[];bad=[]
for (h,t,s,a,v,kq,k) in ROWS:
    cand=[h]+[i for i in range(len(d)) if i!=h]
    u=next((i for i in cand if ok(i,v)),None)
    if u is None: bad.append((s,v));continue
    out.append((u,len(out),dict(adhyaya=d[u]['adhyaya'],shloka=d[u]['shloka'],type=t,shabda=s,artha=a,kosha_quote=kq,kosha=k,vakya=v)))
out.sort(key=lambda x:(x[0],x[1]))
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushana_part2.jsonl','w',encoding='utf8') as f:
    for _,_,r in out: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(ROWS),len(out),len(bad))
for b in bad: print(b)
