import json,re
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/bhishma/part12.json',encoding='utf8'))
T={(x['adhyaya'],x['shloka']):x['tika'] for x in d}
def conv(s): return re.sub(r'म्(?=\s|$)','ं',s)
out=[];drop=[]
for ln in open('rows.txt',encoding='utf8'):
    ln=ln.strip()
    if not ln: continue
    a,s,t,rest=ln.split(' ',3)
    f=rest.split('|')
    sh,ar=f[0],f[1]
    tika=T[(int(a),int(s))]
    kq=k=''
    if t=='kosha': kq,k=f[3],f[4]
    cands=[]
    for (x,y) in [(sh,ar),(conv(sh),conv(ar)),(sh,conv(ar)),(conv(sh),ar)]:
        v=f[2] if len(f)>2 else x+' '+y
        cands.append((x,y,v))
    ok=None
    for x,y,v in cands:
        if v in tika: ok=(x,y,v);break
    if not ok:
        # try default vakya with conv
        for x,y,v in cands:
            v2=x+' '+y
            if v2 in tika: ok=(x,y,v2);break
    if not ok: drop.append(ln);continue
    x,y,v=ok
    out.append(dict(adhyaya=int(a),shloka=int(s),type=t,shabda=x,artha=y,kosha_quote=kq,kosha=k,vakya=v))
open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/bhishma_part12.jsonl','w',encoding='utf8').write(''.join(json.dumps(o,ensure_ascii=False)+'\n' for o in out))
print(len(out),len(drop))
for l in drop: print(l)
