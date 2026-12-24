import json,io,sys
d=json.load(open('../bh_pr/in/sk02_part2.json',encoding='utf-8'))
out=''
for i,u in enumerate(d):
    out+=f"\n### {i} [{u['adhyaya']}.{u['shloka']}] {u.get('shlokas')}\nM: {u['mula']}\nT: {u['tika']}\n"
n=0;k=0;buf=''
for line in out.split('\n'):
    while line:
        room=11000-len(buf)
        if len(line)<=room: buf+=line+'\n';line=''
        else:
            cut=line.rfind(' ',0,room)
            if cut<=0: cut=room
            buf+=line[:cut]+'\n';line=line[cut:]
            open(f'c{n}.txt','w',encoding='utf-8').write(buf);n+=1;buf=''
open(f'c{n}.txt','w',encoding='utf-8').write(buf)
print(len(d),n+1,len(out))
