import json,sys
d=json.load(open('../bh_pr/in/sk01_part2.json',encoding='utf-8'))
U={(str(u['adhyaya']),str(u['shloka'])):u for u in d}
T={'a':'artha','s':'samasa','v':'vyakarana','n':'nirukti','k':'kosha'}
out=[];bad=0
for line in open(sys.argv[1],encoding='utf-8'):
    line=line.rstrip('\n')
    if not line: continue
    if line.startswith('@'):
        a,s=line[1:].split(); u=U[(a,s)]; continue
    f=line.split('|')
    t,sh,ar,vk=f[:4]; kq,ko=(f[4],f[5]) if len(f)>4 else ('','')
    if vk not in u['tika']: print('BAD',a,s,sh,vk); bad+=1; continue
    out.append({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":T[t],"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":ko,"vakya":vk})
with open('../bh_pr/out/sk01_part2.jsonl','a',encoding='utf-8',newline='\n') as fh:
    for o in out: fh.write(json.dumps(o,ensure_ascii=False)+'\n')
print(len(out),'bad',bad)
