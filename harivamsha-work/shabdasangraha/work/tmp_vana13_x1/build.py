import json
B='C:/GitHub/Vyakhyana_shabdasangraha/work/'
d=json.load(open(B+'vana/part13.json',encoding='utf8'))
T={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
out=[];drop=0
for l in open(B+'tmp_vana13_x1/rows.txt',encoding='utf8'):
    l=l.rstrip('\n')
    if not l: continue
    a,s,t,sh,ar,kq,k,v=l.split('|')
    a=int(a);s=int(s)
    if v not in T.get((a,s),''):
        drop+=1;print('DROP',a,s,sh);continue
    out.append(dict(adhyaya=a,shloka=s,type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=v))
with open(B+'out/vana_part13.jsonl','w',encoding='utf8') as f:
    for r in out: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(out),drop)
