import json,sys
d=json.load(open('../ram_b_ayo/part17.json',encoding='utf8'))
src,mode=sys.argv[1],sys.argv[2]
rows=[];bad=0
for ln in open(src,encoding='utf8'):
    ln=ln.rstrip('\n')
    if not ln.strip(): continue
    p=ln.split('\t')
    if len(p)!=7: print('FIELDS',len(p),ln[:60]);bad+=1;continue
    i,t,sh,ar,kq,ko,vk=p
    u=d[int(i)]
    if vk not in u['tika']: print('BAD',i,vk);bad+=1;continue
    rows.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=ko,vakya=vk))
print(len(rows),'bad',bad)
if bad==0:
    with open('../out/rbayo_part17.jsonl',mode,encoding='utf8') as f:
        for r in rows:f.write(json.dumps(r,ensure_ascii=False)+'\n')
