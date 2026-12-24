import json,sys
d=json.load(open('../bh_pr/in/sk01_part8.json',encoding='utf-8'))
out=[]
for i,u in enumerate(d):
    out.append(f"=== [{i}] a{u['adhyaya']} s{u['shloka']} {u.get('shlokas')}\nM: {u['mula']}\nT: {u['tika']}\n")
s=''.join(out)
print(len(d),len(s),file=sys.stderr)
n=0;buf='';files=[]
for b in out:
    if buf and len(buf)+len(b)>9000: files.append(buf);buf=''
    buf+=b
files.append(buf)
for k,f in enumerate(files): open(f'c{k}.txt','w',encoding='utf-8').write(f)
print(len(files),[len(f) for f in files],file=sys.stderr)
