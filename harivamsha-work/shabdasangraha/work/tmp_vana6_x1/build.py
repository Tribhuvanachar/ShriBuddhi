import json,sys
src=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/vana/part6.json',encoding='utf-8'))
T={(x['adhyaya'],x['shloka']):x['tika'] for x in src}
out=[];drop=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_vana6_x1/rows.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if not l.strip(): continue
    h,rest=l.split(' ',2)[0:2],l.split(' ',2)[2]
    a,s=int(h[0]),int(h[1])
    p=[x.strip() for x in rest.split('|')]
    ty=p[0];sh,ar,kq,ko,vk=p[1:6]
    if vk=='~': vk=None
    t=T[(a,s)]
    def vs(w): return [w]+([w[:-2]+'ं'] if w.endswith('म्') else [])
    cands=[vk] if vk else [a_+' '+b_ for a_ in vs(sh) for b_ in vs(ar)]
    if not vk:
        for a_ in vs(sh):
            for b_ in vs(ar):
                if a_ in t and b_ in t and (a_+' '+b_) in t: sh,ar=a_,b_
    v=next((c for c in cands if c and c in t),None)
    if v is None: drop+=1;print('DROP',a,s,sh,ar);continue
    out.append(dict(adhyaya=a,shloka=s,type=ty,shabda=sh,artha=ar,kosha_quote=kq,kosha=ko,vakya=v))
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/vana_part6.jsonl','w',encoding='utf-8') as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
print(len(out),drop)
