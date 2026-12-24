import json,collections
from lib import U,OUT
rows=[json.loads(l) for l in open(OUT,encoding='utf-8')]
rows=[r for r in rows if r['shabda']!='पिशङ्गवासाः']
def add(before,a,s,t,sh,ar,v):
    i=next(k for k,r in enumerate(rows) if r['shabda']==before and r['adhyaya']==a and r['shloka']==s)
    rows.insert(i,dict(adhyaya=a,shloka=s,type=t,shabda=sh,artha=ar,kosha_quote='',kosha='',vakya=v))
add('कृतिनः',10,44,'artha','अनुवृत्त्या','सेवालक्षणेन अनुवर्तनेन','तवानुवृत्या सेवालक्षणेन अनुवर्तनेन')
add('हर्म्याणि',10,61,'artha','आदधे','चकार','आदधे चकारेत्यन्वयः')
add('पिशुन',10,73,'artha','उद्दामभाव','उत्कृष्टशृङ्गारचेष्टितस्य','यासामुद्दामभावस्य उत्कृष्टशृङ्गारचेष्टितस्य')
# आदधे belongs to shloka of unit 67
for r in rows:
    if r['shabda']=='आदधे': r['adhyaya'],r['shloka']=U[67]['adhyaya'],U[67]['shloka']
with open(OUT,'w',encoding='utf-8',newline='\n') as f:
    for r in rows: f.write(json.dumps(r,ensure_ascii=False)+'\n')
tk=collections.defaultdict(list)
for u in U: tk[(u['adhyaya'],u['shloka'])].append(u['tika'])
rows=[json.loads(l) for l in open(OUT,encoding='utf-8')]
fail=[r for r in rows if not any(r['vakya'] in t for t in tk[(r['adhyaya'],r['shloka'])])]
print('rows',len(rows),'fail',len(fail),collections.Counter(r['type'] for r in rows))
keys={(r['adhyaya'],r['shloka']) for r in rows};print('shlokas with rows',len(keys))
