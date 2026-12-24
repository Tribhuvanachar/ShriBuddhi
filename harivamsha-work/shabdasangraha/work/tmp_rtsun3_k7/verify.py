import json
base='C:/GitHub/Vyakhyana_shabdasangraha/work/'
units=json.load(open(base+'ram_t_sun/part3.json',encoding='utf-8'))
tk={(u['adhyaya'],u['shloka']):u['tika'] for u in units}
keys={"adhyaya","shloka","type","shabda","artha","kosha_quote","kosha","vakya"}
bad=0;n=0
for l in open(base+'out/rtsun_part3.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    if set(r)!=keys or '\n' in r['vakya'] or r['vakya'] not in tk.get((r['adhyaya'],r['shloka']),'') or r['type'] not in('kosha','artha','vyakarana','nirukti'):bad+=1;print(r)
print(len(units),n,bad)
