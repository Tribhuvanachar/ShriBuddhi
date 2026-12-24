import json
exec(open('rows.py',encoding='utf-8').read())
d=json.load(open('../bh_pr/in/prakashika_sk02_part5.json',encoding='utf-8'))
def span(t,st,en):
    i=t.find(st)
    if i<0: return None
    j=t.find(en,i)
    if j<0: return None
    return t[i:j+len(en)]
out=[];bad=[]
for u,t,sh,ar,st,en,q,k in R:
    tk=d[u]['tika']
    vk=span(tk,st,en)
    if isinstance(ar,tuple): ar=span(tk,*ar)
    if vk is None or ar is None: bad.append((u,sh,st,en,vk is None,ar is None));continue
    ar=ar.replace('-','')
    out.append(dict(adhyaya=d[u]['adhyaya'],shloka=d[u]['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=q,kosha=k,vakya=vk))
with open('../bh_pr/out/prakashika_sk02_part5.jsonl','w',encoding='utf-8',newline='\n') as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
print(len(out),len(bad))
for b in bad: print(b)
for o in out:
    print(o['shloka'],o['shabda'],'|',o['artha'],'|',o['vakya'][:300].replace('\n',' '))
