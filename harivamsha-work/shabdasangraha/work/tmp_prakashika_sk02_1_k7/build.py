# hand-selected rows; helper only locates each vakya verbatim in the tika (line-break hyphens tolerated)
import json,re,sys
d=json.load(open('../bh_pr/in/prakashika_sk02_part1.json',encoding='utf-8'))
K={'s':'samasa','a':'artha','n':'nirukti','v':'vyakarana','k':'kosha'}
def locate(v,t):
    pat='-?'.join(re.escape(c) for c in v)
    m=re.search(pat,t)
    return m.group(0) if m else None
rows=[];bad=[]
for line in open('rows.txt',encoding='utf-8'):
    line=line.rstrip('\n')
    if not line: continue
    p=line.split('|')
    i,ty,sh,ar,vk=p[:5]
    u=d[int(i)]
    q,ko=(p[5],p[6]) if len(p)>5 else ('','')
    r=locate(vk,u['tika'])
    if r is None: bad.append(line); continue
    rows.append({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":K[ty],"shabda":sh,"artha":ar,"kosha_quote":q,"kosha":ko,"vakya":r})
with open('../bh_pr/out/prakashika_sk02_part1.jsonl','w',encoding='utf-8',newline='\n') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(rows),len(bad)); print('\n'.join(bad))
# verification
out=[json.loads(l) for l in open('../bh_pr/out/prakashika_sk02_part1.jsonl',encoding='utf-8')]
fail=sum(not any(u['adhyaya']==r['adhyaya'] and u['shloka']==r['shloka'] and r['vakya'] in u['tika'] for u in d) for r in out)
print('verify fail',fail,'units',len(d))
