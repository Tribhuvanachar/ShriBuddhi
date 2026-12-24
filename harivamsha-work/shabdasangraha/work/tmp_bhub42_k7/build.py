import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_bhushana_bala4/part2.json',encoding='utf8'))
out=[];bad=0
for ln in open('rows.txt',encoding='utf8'):
    ln=ln.rstrip('\n')
    if not ln: continue
    p=ln.split('|')
    assert len(p)==7,(len(p),ln)
    i,t,sh,ar,vk,kq,k=p
    u=d[int(i)];tk=u['tika']
    if '§' in vk:
        a,b=vk.split('§');s=tk.find(a);e=tk.find(b,s)+len(b);vk=tk[s:e] if s>=0 and e>=len(b) else vk
    out.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=vk))
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushanab4_part2.jsonl','w',encoding='utf8') as f:
    for r in out: f.write(json.dumps(r,ensure_ascii=False)+'\n')
# verify
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
tm={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
for n,r in enumerate(out):
    if list(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in tm[(r['adhyaya'],r['shloka'])] or r['type'] not in('kosha','artha','vyakarana','nirukti'):
        bad+=1;print('FAIL',n,r['shabda'],r['vakya'][:50])
print(len(d),len(out),bad)
