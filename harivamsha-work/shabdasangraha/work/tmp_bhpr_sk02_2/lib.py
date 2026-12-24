import json,re,sys
d=json.load(open('../bh_pr/in/sk02_part2.json',encoding='utf-8'))
OUT='../bh_pr/out/sk02_part2.jsonl'
T={'a':'artha','k':'kosha','v':'vyakarana','n':'nirukti','s':'samasa'}
def find(t,s,pos=0):
    return re.compile(r'\s+'.join(map(re.escape,s.split()))).search(t,pos)
def run(block,mode):
    rows=[];bad=[]
    for line in block.strip().split('\n'):
        p=line.split('|')
        i,ty,sh,ar,an=int(p[0]),p[1],p[2],p[3],p[4]
        kq,k=(p[5],p[6]) if len(p)>5 else ('','')
        u=d[i];t=u['tika']
        a,b=(an.split('~')+[None])[:2]
        m=find(t,a)
        if not m: bad.append(line);continue
        e=m.end()
        if b:
            m2=find(t,b,m.start())
            if not m2: bad.append(line);continue
            e=m2.end()
        rows.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=T[ty],shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=t[m.start():e]))
    with open(OUT,mode,encoding='utf-8',newline='\n') as f:
        for r in rows:f.write(json.dumps(r,ensure_ascii=False)+'\n')
    print(len(rows),'written; bad:',bad)
