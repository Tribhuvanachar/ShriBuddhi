import json
B='C:/GitHub/Vyakhyana_shabdasangraha/work/'
d=json.load(open(B+'vana/part4.json',encoding='utf-8'))
T={(x['adhyaya'],x['shloka']):x['tika'] for x in d}
T2={k:v.replace('\n',' ') for k,v in T.items()}
tm={'a':'artha','k':'kosha','n':'nirukti','v':'vyakarana'}
out=[];drop=0
for ln in open(B+'tmp_vana4_x1/rows.txt',encoding='utf-8'):
    ln=ln.rstrip('\n')
    if not ln.strip(): continue
    h,rest=ln.split('|',1)
    adh,shl,t=h.split(' ')
    p=rest.split('|')
    sh,ar=p[0],p[1]
    vk=p[2] if len(p)>2 else sh+' '+ar
    kq=p[3] if len(p)>3 else ''
    ko=p[4] if len(p)>4 else ''
    adh=int(adh);shl=int(shl)
    tk=T[(adh,shl)]
    if vk not in tk:
        print('FAIL',adh,shl,vk);drop+=1;continue
    out.append(dict(adhyaya=adh,shloka=shl,type=tm[t],shabda=sh,artha=ar,kosha_quote=kq,kosha=ko,vakya=vk))
with open(B+'out/vana_part4.jsonl','w',encoding='utf-8') as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
print(len(out),drop)
