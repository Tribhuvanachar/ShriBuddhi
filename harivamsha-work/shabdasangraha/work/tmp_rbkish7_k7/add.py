import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_kish/part7.json',encoding='utf-8'))
rows=[]
n=0
for ln in open(sys.argv[1],encoding='utf-8'):
    ln=ln.rstrip('\n')
    if not ln.strip(): continue
    f=ln.split('|')
    assert len(f)==7,ln
    i=int(f[0]);u=d[i]
    v=f[6].strip()
    assert v in u['tika'] and '\n' not in v,(i,v)
    rows.append(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":f[1],"shabda":f[2],"artha":f[3].strip(),"kosha_quote":f[4],"kosha":f[5],"vakya":v},ensure_ascii=False)+'\n');n+=1
print(n)
open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part7.jsonl','a',encoding='utf-8').writelines(rows)
