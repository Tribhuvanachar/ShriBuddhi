import json,re
d=json.load(open('bh_pr/in/prakashika_sk01_part2.json',encoding='utf-8'))
OUT='bh_pr/out/prakashika_sk01_part2.jsonl'
T={'a':'artha','s':'samasa','v':'vyakarana','n':'nirukti','k':'kosha'}
def add(rows,mode='a'):
    bad=0
    with open(OUT,mode,encoding='utf-8',newline='\n') as f:
        for r in rows:
            i,t,s,a,v=r[:5]; kq,k=(r[5],r[6]) if len(r)>5 else ('','')
            u=d[i]
            if v not in u['tika']: print('BAD',i,s,v[:60]); bad+=1
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":T[t],"shabda":s,"artha":a,"kosha_quote":kq,"kosha":k,"vakya":v},ensure_ascii=False)+'\n')
    print(len(rows),'rows',bad,'bad')
def V(i,start,end=None):
    t=d[i]['tika']; p=t.index(start)
    if end is None: return start
    q=t.index(end,p); return t[p:q+len(end)]
