import json,sys,io
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_sun/part1.json',encoding='utf-8'))
by={}
for u in d: by.setdefault(u['shloka'],[]).append(u)
assert all(len(v)==1 for v in by.values())
which=sys.argv[1]
ns={}; exec(open(f'rows_{which}.py',encoding='utf-8').read(),ns)
out=open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbsun_part1.jsonl','a' if which!='a' else 'w',encoding='utf-8')
bad=0
for (lab,t,sh,ar,kq,k,vk) in ns['R']:
    u=by[lab][0]
    if vk not in u['tika'] or '\n' in vk: print('BAD',lab,vk); bad+=1
    out.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":k,"vakya":vk},ensure_ascii=False)+'\n')
print(len(ns['R']),bad)
