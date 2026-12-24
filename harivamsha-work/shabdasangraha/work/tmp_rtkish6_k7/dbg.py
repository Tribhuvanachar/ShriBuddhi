import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_kish/part6.json',encoding='utf8'))
m={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtkish_part6.jsonl',encoding='utf8'):
    r=json.loads(l);t=m[(r['adhyaya'],r['shloka'])];v=r['vakya']
    if v not in t:
        k=len(v)
        while k and v[:k] not in t:k-=1
        i=t.find(v[:k])
        print(r['shabda'],'|',ascii(v[k-2:k+3]),'|',ascii(t[i+k-2:i+k+3]))
