import json,sys,re
P='C:/GitHub/Vyakhyana_shabdasangraha/work/'
d=json.load(open(P+'ram_b_ayo/part3.json',encoding='utf-8'))
fn=sys.argv[1]
out=open(P+'out/rbayo_part3.jsonl','a',encoding='utf-8')
fix=lambda s:re.sub(r'(?<=\S):',"ः",s)
n=0
for line in open(fn,encoding='utf-8'):
    line=line.rstrip('\n')
    if not line.strip(): continue
    f=line.split('¦')
    assert len(f)==7,line
    i=int(f[0]);u=d[i]
    v=f[6]
    ok = v in u['tika'] and '\n' not in v
    if not ok: print('FAIL',i,v)
    r={"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":f[1],"shabda":fix(f[2]),"artha":fix(f[3]),"kosha_quote":fix(f[4]),"kosha":f[5],"vakya":v}
    out.write(json.dumps(r,ensure_ascii=False)+'\n');n+=1
print('rows',n)
