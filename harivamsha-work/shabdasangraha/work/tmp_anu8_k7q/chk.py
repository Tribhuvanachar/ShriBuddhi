import json
d=json.load(open(r'C:\GitHub\Vyakhyana_shabdasangraha\work\anushasana\part8.json',encoding='utf-8'))
T={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
bad=0;n=0
for l in open(r'C:\GitHub\Vyakhyana_shabdasangraha\work\out\anushasana_part8.jsonl',encoding='utf-8'):
    o=json.loads(l);n+=1
    if o['vakya'] not in T[(o['adhyaya'],o['shloka'])]: bad+=1;print(o)
print(n,bad)
