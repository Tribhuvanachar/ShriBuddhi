import json
d=json.load(open('../ram_b_ayo/part26.json',encoding='utf8'))
by={}
for u in d: by[(u['adhyaya'],u['shloka'])]=u['tika']
keys={'adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya'}
n=f=0
for l in open('../out/rbayo_part26.jsonl',encoding='utf8'):
    o=json.loads(l);n+=1
    if set(o)!=keys or '\n' in o['vakya'] or o['vakya'] not in by[(o['adhyaya'],o['shloka'])] or o['type'] not in('kosha','artha','vyakarana','nirukti') or not isinstance(o['adhyaya'],int): f+=1;print(o)
print(len(d),n,f)
