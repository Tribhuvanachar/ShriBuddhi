import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_sun/part4.json',encoding='utf-8'))
out=open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtsun_part4.jsonl','a',encoding='utf-8')
n=0
for ln in open(sys.argv[1],encoding='utf-8'):
    ln=ln.rstrip('\n')
    if not ln.strip(): continue
    f=ln.split('|')
    assert len(f)==7,ln
    i,t,s,a,kq,k,v=f; u=d[int(i)]
    if v not in u['tika']: print('BAD',ln); continue
    out.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":kq,"kosha":k,"vakya":v},ensure_ascii=False)+'\n'); n+=1
print('added',n)
