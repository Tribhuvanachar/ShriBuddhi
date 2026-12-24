import json
B='C:/GitHub/Vyakhyana_shabdasangraha/work/'
d=json.load(open(B+'bhishma/part7.json',encoding='utf8'))
T={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
ok=[];bad=0
for l in open(B+'tmp_bh7_x1/rows.txt',encoding='utf8'):
    l=l.rstrip('\n')
    if not l: continue
    a,s,t,sh,ar,v=l.split('|')
    a=int(a);s=int(s)
    if v in T[(a,s)]:
        ok.append({"adhyaya":a,"shloka":s,"type":t,"shabda":sh,"artha":ar,"kosha_quote":"","kosha":"","vakya":v})
    else:
        bad+=1;print('BAD',a,s,sh,v)
with open(B+'out/bhishma_part7.jsonl','w',encoding='utf8',newline='\n') as f:
    for r in ok: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(ok),bad)
