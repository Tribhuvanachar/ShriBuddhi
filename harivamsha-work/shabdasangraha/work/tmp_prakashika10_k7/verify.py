import json
B='C:/GitHub/Vyakhyana_shabdasangraha/work/bh_pr/'
d=json.load(open(B+'in/prakashika_sk01_part10.json',encoding='utf-8'))
rows=[json.loads(l) for l in open(B+'out/prakashika_sk01_part10.jsonl',encoding='utf-8')]
f=[r for r in rows if not any(r['adhyaya']==u['adhyaya'] and r['shloka']==u['shloka'] and r['vakya'] in u['tika'] for u in d)]
print(len(rows),len(f))
for r in rows:
    if r['shabda'] in ('क्षयम्','अनलम्','उद्दामभावपिशुनामलवल्गुहासव्रीडावलोकविहतः','क्षितिभारजन्मनाम्'): print(r['shabda'],'|',r['vakya'])
