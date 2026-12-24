import json
from common import U
t={(u['adhyaya'],u['shloka']):u['tika'] for u in U}
keys=['adhyaya','shloka','type','shabda','artha','kosha_quote','kosha','vakya']
n=0;bad=0
for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part1.jsonl',encoding='utf-8'):
    r=json.loads(l);n+=1
    if list(r)!=keys or r['vakya'] not in t[(r['adhyaya'],r['shloka'])] or '\n' in r['vakya'] or r['type'] not in('kosha','artha','vyakarana','nirukti'):
        bad+=1;print('BAD',r)
print(len(U),'units',n,'rows',bad,'fail')
