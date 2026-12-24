import json,sys,os
N=29
d=json.load(open(f'C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part{N}.json',encoding='utf8'))

out=f'C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part{N}.jsonl'
rows=[]
for ln in open(sys.argv[1],encoding='utf8'):
    ln=ln.rstrip('\n')
    if not ln.strip(): continue
    p=ln.split('|')
    if len(p)!=7: print('BAD',ln);continue
    i=int(p[0]);u=d[i]
    v=p[6]
    # fallback: vakya may need trailing char extension
    if v not in u['tika']: print('MISS',i,v)
    rows.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=p[1],shabda=p[2],artha=p[3],kosha_quote=p[4],kosha=p[5],vakya=v))
if os.environ.get("DRY")!="1":
  with open(out,'a',encoding='utf8') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(rows))
