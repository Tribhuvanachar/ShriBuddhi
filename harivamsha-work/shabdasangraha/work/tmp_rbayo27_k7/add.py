import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part27.json',encoding='utf8'))
out='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part27.jsonl'
rows=[];bad=0
for ln in open(sys.argv[1],encoding='utf8'):
    ln=ln.rstrip('\n')
    if not ln.strip(): continue
    p=ln.split('|')
    if len(p)!=7: print('BADLINE',ln[:60]);bad+=1;continue
    i,t,sh,ar,kq,ko,vk=p; u=d[int(i)]
    if vk not in u['tika'] or '\n' in vk: print('FAIL',i,vk[:60]);bad+=1;continue
    rows.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=ko,vakya=vk))
if bad: print('not appended');sys.exit()
with open(out,'a',encoding='utf8') as f:
    for r in rows:f.write(json.dumps(r,ensure_ascii=False)+'\n')
print('appended',len(rows))
