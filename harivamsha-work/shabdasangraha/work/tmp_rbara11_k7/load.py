import json,sys
N=11
d=json.load(open(f'C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part{N}.json',encoding='utf8'))
out=f'C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part{N}.jsonl'
f=sys.argv[1]; bad=0; rows=[]
for ln in open(f,encoding='utf8'):
    ln=ln.rstrip('\n')
    if not ln.strip(): continue
    p=ln.split('|')
    if len(p)!=7: print('FIELDS',ln); bad+=1; continue
    i,t,s,a,kq,k,v=p; u=d[int(i)]
    if v not in u['tika']: print('BAD',i,v); bad+=1; continue
    rows.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=s,artha=a,kosha_quote=kq,kosha=k,vakya=v))
if bad: print('not written'); sys.exit(1)
with open(out,'a',encoding='utf8') as o:
    for r in rows:o.write(json.dumps(r,ensure_ascii=False)+'\n')
print('wrote',len(rows))
