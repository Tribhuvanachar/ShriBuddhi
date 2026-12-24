import json
B='C:/GitHub/Vyakhyana_shabdasangraha/work/'
D=json.load(open(B+'bh_pr/in/sk01_part9.json',encoding='utf-8'))
OUT=B+'bh_pr/out/sk01_part9.jsonl'
T={'a':'artha','s':'samasa','n':'nirukti','v':'vyakarana','k':'kosha'}
def run(text,mode):
    rows=[];bad=[]
    u=None
    for line in text.strip().split('\n'):
        if line.startswith('#'): u=D[int(line[1:])]; continue
        p=line.split('|')
        ty,sh,ar,st=p[:4]; en=p[4] if len(p)>4 else ''
        kq=p[5] if len(p)>5 else ''; ko=p[6] if len(p)>6 else ''
        t=u['tika']; i=t.find(st)
        if i<0: bad.append(('start',u['adhyaya'],u['shloka'],line)); continue
        if en:
            j=t.find(en,i)
            if j<0: bad.append(('end',u['adhyaya'],u['shloka'],line)); continue
            vk=t[i:j+len(en)]
        else: vk=st
        rows.append({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":T[ty],"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":ko,"vakya":vk})
    with open(OUT,mode,encoding='utf-8',newline='\n') as f:
        for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
    print(len(rows),'written');
    for b in bad: print('BAD',b)
