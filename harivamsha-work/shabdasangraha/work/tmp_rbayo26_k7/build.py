import json,sys,importlib
sys.path.insert(0,'.')
d=json.load(open('../ram_b_ayo/part26.json',encoding='utf8'))
by={}
for u in d: by.setdefault(u['shloka'],u)
mod=importlib.import_module(sys.argv[1])
out=[];bad=0
for (lab,t,sh,ar,kq,k,s,e) in mod.R:
    u=by[lab];tk=u['tika']
    i=tk.find(s)
    if i<0: print('MISS',lab,s[:40]);bad+=1;continue
    if e: 
        j=tk.find(e,i)
        if j<0: print('MISSEND',lab,e[:40]);bad+=1;continue
        v=tk[i:j+len(e)]
    else: v=s
    assert '\n' not in v,(lab,s[:30])
    out.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=v))
print(len(out),'bad',bad)
if bad==0 and len(sys.argv)>2:
    with open('../out/rbayo_part26.jsonl','a',encoding='utf8') as f:
        for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
    print('appended')
