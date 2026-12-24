import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_sun/part2.json',encoding='utf-8'))
out=[];bad=0
for ln in open('C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_rbsun2_k7/rows.txt',encoding='utf-8'):
    ln=ln.rstrip('\n')
    if not ln: continue
    p=ln.split('|')
    assert len(p)==7,ln
    i,t,sh,ar,kq,ko,vk=p
    u=d[int(i)]
    if vk not in u['tika'] or '\n' in vk:
        bad+=1;print('BAD',i,vk)
    out.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=ko,vakya=vk))
print(len(d),len(out),bad)
if '--write' in sys.argv:
    with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbsun_part2.jsonl','w',encoding='utf-8') as f:
        for r in out: f.write(json.dumps(r,ensure_ascii=False)+'\n')
