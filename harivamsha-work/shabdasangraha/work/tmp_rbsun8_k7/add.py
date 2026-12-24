import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_sun/part8.json',encoding='utf8'))
n=0;bad=0
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbsun_part8.jsonl','a',encoding='utf8') as o:
  for l in open(sys.argv[1],encoding='utf8'):
    l=l.rstrip('\n')
    if not l.strip():continue
    p=l.split('|',6)
    i=int(p[0]);u=d[i];v=p[6].strip()
    if v not in u['tika']:print('BAD',l);bad+=1;continue
    o.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":p[1],"shabda":p[2],"artha":p[3],"kosha_quote":p[4],"kosha":p[5],"vakya":v},ensure_ascii=False)+'\n');n+=1
print(n,bad)
