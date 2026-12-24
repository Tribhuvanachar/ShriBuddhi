import json
base='C:/GitHub/Vyakhyana_shabdasangraha/work/'
d=json.load(open(base+'ram_t_kish/part5.json',encoding='utf-8'))
m={}
for u in d: m.setdefault((u['adhyaya'],u['shloka']),[]).append(u['tika'])
K={'adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya'}
n=f=0
for l in open(base+'out/rtkish_part5.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    ok=set(r)==K and '\n' not in r['vakya'] and any(r['vakya'] in t for t in m.get((r['adhyaya'],r['shloka']),[])) and r['type'] in('kosha','artha','vyakarana','nirukti')
    if not ok:f+=1;print(r)
print(len(d),'units',n,'rows',f,'fail')
