import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_kish/part6.json',encoding='utf8'))
m={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtkish_part6.jsonl',encoding='utf8'):
    r=json.loads(l);t=m[(r['adhyaya'],r['shloka'])];v=r['vakya']
    if v not in t:
        w=v.split()[0][:6]
        i=t.find(w)
        print(r['shabda'],'=>',repr(t[max(i,0):i+60]))
