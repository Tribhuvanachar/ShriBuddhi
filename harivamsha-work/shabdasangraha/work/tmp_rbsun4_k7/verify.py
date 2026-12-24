import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_sun/part4.json',encoding='utf-8'))
m={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
keys=["adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"]
bad=0;n=0
for ln in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbsun_part4.jsonl',encoding='utf-8'):
    o=json.loads(ln);n+=1
    if list(o)!=keys or '\n' in o['vakya'] or o['vakya'] not in m[(o['adhyaya'],o['shloka'])] or o['type'] not in('kosha','artha','vyakarana','nirukti'):
        bad+=1;print('BAD',o['shabda'],o['vakya'])
print(len(d),n,bad)
