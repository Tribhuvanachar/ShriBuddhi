import json,sys
d=json.load(open('../bh_pr/in/prakashika_sk01_part6.json',encoding='utf-8'))
T={'a':'artha','s':'samasa','v':'vyakarana','n':'nirukti','k':'kosha'}
def run(batch,mode):
    fails=[];out=[]
    u=None
    for line in open(batch,encoding='utf-8'):
        line=line.rstrip('\n')
        if not line.strip(): continue
        if line.startswith('#'): u=d[int(line[1:])]; continue
        p=line.split('|')
        t,sh,ar,st,en=p[:5]
        tk=u['tika']
        i=tk.find(st)
        j=tk.find(en,i) if i>=0 else -1
        if i<0 or j<0: fails.append((u['shloka'],sh,st,en)); continue
        v=tk[i:j+len(en)]
        out.append({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":T[t],"shabda":sh,"artha":ar or v,"kosha_quote":p[5] if len(p)>5 else "","kosha":p[6] if len(p)>6 else "","vakya":v})
    print(len(out),'rows;',len(fails),'fails',fails)
    with open('../bh_pr/out/prakashika_sk01_part6.jsonl',mode,encoding='utf-8',newline='\n') as f:
        for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
run(sys.argv[1],sys.argv[2])
