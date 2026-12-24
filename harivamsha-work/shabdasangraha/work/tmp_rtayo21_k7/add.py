import json,sys
N=1
d=json.load(open(f'ram_t_ayo2/part{N}.json',encoding='utf8'))
out=f'out/rtayo2_part{N}.jsonl'
rows=[];bad=0
for ln in open(sys.argv[1],encoding='utf8'):
    ln=ln.rstrip('\n')
    if not ln.strip():continue
    p=ln.split('|')
    if len(p)!=7: print('BADLINE',ln);bad+=1;continue
    i,t,sh,ar,q,k,v=p
    u=d[int(i)]
    if sh==ar: continue
    if v not in u['tika'] or '\n' in v: print('NOSUB',i,v);bad+=1;continue
    rows.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=q,kosha=k,vakya=v))
if bad: sys.exit(1)
with open(out,'a',encoding='utf8') as f:
    for r in rows:f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(rows))
