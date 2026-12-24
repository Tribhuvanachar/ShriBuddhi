import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part29.json',encoding='utf8'))
m={}
for u in d: m.setdefault((u['adhyaya'],u['shloka']),'')
for u in d: m[(u['adhyaya'],u['shloka'])]+=u['tika']
K=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
n=bad=0
for ln in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part29.jsonl',encoding='utf8'):
    r=json.loads(ln);n+=1
    if list(r)!=K or '\n' in r['vakya'] or r['vakya'] not in m.get((r['adhyaya'],r['shloka']),''): bad+=1;print(r)
print(len(d),n,bad)
