import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part17.json',encoding='utf-8'))
out=open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbara_part17.jsonl','a',encoding='utf-8')
n=0
for ln in open(sys.argv[1],encoding='utf-8'):
    ln=ln.rstrip('\n')
    if not ln.strip(): continue
    i,t,sh,ar,q,k,v=ln.split('|')
    u=d[int(i)]
    ok=v in u['tika'] and '\n' not in v
    if not ok: print('BAD',i,v)
    if not ok: continue
    out.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":q,"kosha":k,"vakya":v},ensure_ascii=False)+'\n');n+=1
print(n)
