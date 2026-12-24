import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_tilaka_bala/part4.json',encoding='utf8'))
idx={}
for u in d: idx.setdefault((str(u['adhyaya']),u['shloka']),u)
out=[];bad=[]
for ln in open('C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_rtb4_x1/rows.tsv',encoding='utf8'):
    ln=ln.rstrip('\n')
    if not ln.strip(): continue
    p=ln.split('\t')
    if len(p)!=6: bad.append(('fmt',ln));continue
    a,s,t,sh,ar,vk=p
    u=idx.get((a,s))
    if u is None: bad.append(('nounit',ln));continue
    if vk not in u['tika'] or '\n' in vk: bad.append(('vakya',ln));continue
    out.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=sh,artha=ar,kosha_quote="",kosha="",vakya=vk))
for b in bad: print(b)
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/ramtilakabala_part4.jsonl','w',encoding='utf8') as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
print(len(out),len(bad))
