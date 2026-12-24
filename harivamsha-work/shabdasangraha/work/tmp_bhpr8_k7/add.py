import json,sys
d=json.load(open('../bh_pr/in/sk01_part8.json',encoding='utf-8'))
OUT='../bh_pr/out/sk01_part8.jsonl'
T={'a':'artha','s':'samasa','k':'kosha','v':'vyakarana','n':'nirukti'}
def run(path,mode):
    bad=0;rows=[]
    for line in open(path,encoding='utf-8'):
        line=line.rstrip('\n')
        if not line: continue
        f=line.split('|')
        i=int(f[0]);u=d[i]
        r={"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":T[f[1]],"shabda":f[2],"artha":f[3],"kosha_quote":"","kosha":"","vakya":f[4]}
        if len(f)>5: r['kosha_quote']=f[5];r['kosha']=f[6]
        if r['vakya'] not in u['tika']: bad+=1;print('BAD',i,r['shabda'],r['vakya'])
        rows.append(r)
    with open(OUT,mode,encoding='utf-8',newline='\n') as o:
        for r in rows: o.write(json.dumps(r,ensure_ascii=False)+'\n')
    print(len(rows),'rows; bad',bad)
run(sys.argv[1],sys.argv[2])
