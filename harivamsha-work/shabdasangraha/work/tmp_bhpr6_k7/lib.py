import json,sys
U=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/bh_pr/in/sk01_part6.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/bh_pr/out/sk01_part6.jsonl'
T={'a':'artha','s':'samasa','k':'kosha','v':'vyakarana','n':'nirukti'}
def run(data,mode='a'):
    rows=[];bad=[]
    cur=None
    for line in data.strip().split('\n'):
        if line.startswith('#'): cur=int(line[1:]); continue
        p=line.split('|')
        t,sh,ar,v=p[:4]; kq,k=(p[4],p[5]) if len(p)>4 else ('','')
        u=U[cur];tk=u['tika']
        if '~' in v:
            a,b=v.split('~');i=tk.find(a);j=tk.find(b,i) if i>=0 else -1
            if j<0: bad.append((cur,sh,v));continue
            v=tk[i:j+len(b)]
        if ar=='=': ar=v
        if v not in tk or ar not in tk and t!='s' and t!='a': pass
        if v not in tk: bad.append((cur,sh,v));continue
        if ar not in tk: print('artha-note',cur,sh,ar)
        rows.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=T[t],shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=v))
    with open(OUT,mode,encoding='utf-8',newline='\n') as f:
        for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
    print(len(rows),'written; bad:',bad)
