import json,sys
B='C:/GitHub/Vyakhyana_shabdasangraha/work/bh_pr/'
U=json.load(open(B+'in/sk01_part4.json',encoding='utf-8'))
OUT=B+'out/sk01_part4.jsonl'
T={'a':'artha','k':'kosha','v':'vyakarana','n':'nirukti','s':'samasa'}
def run(data,mode):
    rows=[];bad=[]
    u=None
    for line in data.strip().split('\n'):
        if line.startswith('#'):
            u=U[int(line[1:])];continue
        f=line.split('|')
        t,sh,ar,v=f[:4]
        kq=f[4] if len(f)>4 else ''; k=f[5] if len(f)>5 else ''
        tk=u['tika']
        if '~' in v:
            a,b=v.split('~')
            i=tk.find(a); j=tk.find(b,i) if i>=0 else -1
            if i<0 or j<0: bad.append((u['shloka'],sh,v));continue
            v=tk[i:j+len(b)]
        elif v not in tk: bad.append((u['shloka'],sh,v));continue
        rows.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=T[t],shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=v))
    with open(OUT,mode,encoding='utf-8',newline='\n') as h:
        for r in rows: h.write(json.dumps(r,ensure_ascii=False)+'\n')
    print(len(rows),'written')
    for x in bad: print('BAD',x)
