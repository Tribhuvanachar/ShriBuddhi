import json,io
d=json.load(open('../bh_pr/in/sk02_part5.json',encoding='utf-8'))
out=[]
for i,u in enumerate(d):
    out.append(f"#U{i} {u['adhyaya']}.{u['shloka']} {u['shlokas']}\nM: {u['mula']}\nT: {u['tika']}\n")
s=''.join(out)
chunks=[];c=''
for o in out:
    if len(c)+len(o)>13000 and c: chunks.append(c);c=''
    c+=o
chunks.append(c)
for i,c in enumerate(chunks): open(f'c{i}.txt','w',encoding='utf-8').write(c)
print(len(d),len(s),len(chunks),[len(c) for c in chunks])
