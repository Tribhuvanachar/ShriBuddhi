import json,io
d=json.load(open('../bh_pr/in/prakashika_sk02_part5.json',encoding='utf-8'))
out=[]
for i,u in enumerate(d):
    out.append(f"##### U{i} {u['adhyaya']}.{u['shloka']} {u.get('shlokas')}\nM: {u['mula']}\nT: {u['tika']}\n")
s=''.join(out)
chunks=[];cur=''
for o in out:
    if len(cur)+len(o)>9000 and cur: chunks.append(cur);cur=''
    cur+=o
chunks.append(cur)
for k,c in enumerate(chunks): open(f'c{k}.txt','w',encoding='utf-8').write(c)
print(len(d),len(s),[len(c) for c in chunks])
