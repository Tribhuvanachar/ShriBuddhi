import json,sys,io
sys.stdout.reconfigure(encoding='utf-8')
base='C:/GitHub/Vyakhyana_shabdasangraha/work/bh_pr/'
U=json.load(open(base+'in/sk01_part3.json',encoding='utf-8'))
T={'a':'artha','s':'samasa','v':'vyakarana','n':'nirukti','k':'kosha'}
def add(batch,mode='a'):
    rows=[];u=None
    for line in batch.strip().split('\n'):
        if line.startswith('#'): u=U[int(line[1:])];continue
        p=line.split('|')
        ty,sh,ar,vk=p[:4]
        t=u['tika']
        if '~' in vk:
            a,b=vk.split('~');i=t.find(a);j=t.find(b,i) if i>=0 else -1
            if j<0: print('FAIL',sh,vk);continue
            vk=t[i:j+len(b)]
        elif vk not in t: print('FAIL',sh,vk);continue
        rows.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=T[ty],shabda=sh,artha=ar,kosha_quote=p[4] if len(p)>4 else '',kosha=p[5] if len(p)>5 else '',vakya=vk))
    with open(base+'out/sk01_part3.jsonl',mode,encoding='utf-8',newline='\n') as f:
        for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
    print(len(rows))
