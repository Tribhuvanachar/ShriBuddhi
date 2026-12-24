import json,sys
base='C:/GitHub/Vyakhyana_shabdasangraha/work/'
d=json.load(open(base+'udyoga/part5.json',encoding='utf-8'))
t={(x['adhyaya'],x['shloka']):x['tika'] for x in d}
out=[];drop=0
for l in open(base+'tmp_ud5_x1/rows.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if not l: continue
    a,s,ty,sh,ar,vk=l.split('|')
    a=int(a);s=int(s)
    if vk not in t.get((a,s),''):
        print('DROP',a,s,sh,vk);drop+=1;continue
    out.append(dict(adhyaya=a,shloka=s,type=ty,shabda=sh,artha=ar,kosha_quote='',kosha='',vakya=vk))
with open(base+'out/udyoga_part5.jsonl','w',encoding='utf-8',newline='\n') as f:
    for r in out: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(out),drop)
