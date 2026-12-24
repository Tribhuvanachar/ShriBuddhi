import json,sys
B='C:/GitHub/Vyakhyana_shabdasangraha/work/'
d=json.load(open(B+'ram_tilaka_bala/part3.json',encoding='utf8'))
out=[];drop=0
for ln in open(B+'tmp_rtb3_x1/rows.txt',encoding='utf8'):
    ln=ln.rstrip('\n')
    if not ln: continue
    p=ln.split('|')
    i=int(p[0]);t,sh,ar=p[1],p[2],p[3]
    vk=p[4] if len(p)>4 and p[4] else sh+' '+ar
    kq=p[5] if len(p)>5 else ''; k=p[6] if len(p)>6 else ''
    u=d[i]
    ok=vk in u['tika'] and '\n' not in vk
    if not ok:
        for a in range(0,3):
            for b in range(0,4):
                c=vk[a:len(vk)-b] if b else vk[a:]
                if len(c)>len(vk)-8 and c in u['tika'] and '\n' not in c:
                    vk=c;ok=True;break
            if ok:break
    if not ok:
        drop+=1;print('FAIL',i,vk);continue
    out.append((i,dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=vk)))
out.sort(key=lambda x:x[0])
with open(B+'out/ramtilakabala_part3.jsonl','w',encoding='utf8') as f:
    for _,r in out: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(out),drop)
