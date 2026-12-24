import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_kish/part6.json',encoding='utf8'))
m={}
for u in d: m.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
K={'adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya'}
bad=0;n=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtkish_part6.jsonl',encoding='utf8'):
    r=json.loads(l);n+=1
    ok=set(r)==K and '\n' not in r['vakya'] and any(r['vakya'] in t for t in m[(r['adhyaya'],r['shloka'])])
    if not ok: bad+=1;print('BAD',r)
print(len(d),n,bad)
