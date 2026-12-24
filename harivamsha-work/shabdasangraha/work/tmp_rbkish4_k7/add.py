import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_kish/part4.json',encoding='utf8'))
rows=json.load(open(sys.argv[1],encoding='utf8'))
out=open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part4.jsonl','a',encoding='utf8')
bad=0
for i,t,s,a,kq,k,v in rows:
    u=d[i]
    if isinstance(v,list):
        a0=u['tika'].find(v[0]); a1=u['tika'].find(v[1],a0)
        if a0<0 or a1<0: print('BAD',i,v);bad+=1;continue
        v=u['tika'][a0:a1+len(v[1])]
    if v not in u['tika'] or '\n' in v: print('BAD',i,v);bad+=1;continue
    out.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":kq,"kosha":k,"vakya":v},ensure_ascii=False)+'\n')
print('done',len(rows),'bad',bad)
