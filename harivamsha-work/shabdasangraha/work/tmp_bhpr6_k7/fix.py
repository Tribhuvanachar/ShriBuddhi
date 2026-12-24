import json,collections
from lib import U,OUT
rows=[json.loads(l) for l in open(OUT,encoding='utf-8')]
drop={'कर्हिचित्','कथम्','भूयः','अलम्','नूनम्','समम्','जातु','मनाक्','नैकधा','प्रतिदृशम्','अन्वर्तु','भवतापनः'}
n=len(rows);rows=[r for r in rows if r['shabda'] not in drop]
print('dropped',n-len(rows))
i=next(k for k,r in enumerate(rows) if r['shabda']=='उपारमत्')
rows.insert(i,dict(adhyaya=9,shloka=51,type='artha',shabda='आवेश्य',artha='निधाय',kosha_quote='',kosha='',vakya='एवेत्यावेश्य निधाय'))
with open(OUT,'w',encoding='utf-8',newline='\n') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
tk=collections.defaultdict(list)
for u in U: tk[(u['adhyaya'],u['shloka'])].append(u['tika'])
rows=[json.loads(l) for l in open(OUT,encoding='utf-8')]
fail=[r for r in rows if not any(r['vakya'] in t for t in tk[(r['adhyaya'],r['shloka'])])]
print('rows',len(rows),'fail',len(fail),collections.Counter(r['type'] for r in rows))
