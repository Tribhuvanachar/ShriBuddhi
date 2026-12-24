import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_tilaka_bala/part8.json',encoding='utf8'))
out=[];bad=[]
for ln in open('C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_rtb8_x1/rows.txt',encoding='utf8'):
    ln=ln.rstrip('\n')
    if not ln: continue
    i,t,s,a,v=ln.split('|')
    i=int(i)
    for k in (0,-1,1,-2,2,-3,3):
        if 0<=i+k<len(d) and v in d[i+k]['tika']: i+=k;break
    u=d[i]
    if v not in u['tika'] or '\n' in v: bad.append((i,v)); continue
    out.append({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":"","kosha":"","vakya":v})
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/ramtilakabala_part8.jsonl','w',encoding='utf8') as f:
    for r in out: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(out),len(bad))
for b in bad:print(b)
