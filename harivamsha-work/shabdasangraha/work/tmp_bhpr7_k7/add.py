import json,sys
d=json.load(open('../bh_pr/in/sk01_part7.json',encoding='utf-8'))
T={'s':'samasa','a':'artha','v':'vyakarana','n':'nirukti','k':'kosha'}
mode=sys.argv[2]
rows=[];bad=0
for line in open(sys.argv[1],encoding='utf-8'):
    line=line.rstrip('\n')
    if not line: continue
    p=line.split('~')
    i=int(p[0]);u=d[i]
    t,sh,ar,va=p[1],p[2],p[3],p[4]
    kq=p[5] if len(p)>5 else ''
    ko=p[6] if len(p)>6 else ''
    if va=='=': va=sh+' '+ar
    if va not in u['tika'] or (kq and kq not in u['tika']):
        bad+=1;print('FAIL',i,sh,'|',va)
    rows.append(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":T[t],"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":ko,"vakya":va},ensure_ascii=False))
open('../bh_pr/out/sk01_part7.jsonl',mode,encoding='utf-8',newline='\n').write(''.join(r+'\n' for r in rows))
print(len(rows),'rows',bad,'bad')
