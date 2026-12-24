import json,sys
d=json.load(open('../ram_t_ayo2/part3.json',encoding='utf-8'))
rows=[];bad=0
for line in open(sys.argv[1],encoding='utf-8'):
    line=line.rstrip('\n')
    if not line.strip(): continue
    i,t,s,a,kq,k,v=line.split('|')
    u=d[int(i)]
    if v not in u['tika']:
        for c in ([v[:-1]] if v.endswith('्') else [])+([v[:-2]+'ं'] if v.endswith('म्') else []):
            if c in u['tika']: v=c;break
    if not(v in u["tika"] and "\n" not in v): print("FAIL",i,v); bad=1; continue
    rows.append(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":kq,"kosha":k,"vakya":v},ensure_ascii=False)+'\n')
if bad: raise SystemExit('FAILS - nothing written')
open('../out/rtayo2_part3.jsonl','a',encoding='utf-8').writelines(rows)
print(len(rows))
