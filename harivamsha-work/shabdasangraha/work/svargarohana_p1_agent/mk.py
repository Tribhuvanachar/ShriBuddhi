import json
rows=[
(1,1,"kosha","विष्टपम्","भुवनम्","'विष्टपं भुवनं जगत्'","अमरः","'विष्टपं भुवनं जगत्' इत्यमरः"),
(1,8,"vyakarana","हताः अस्माभिः","सन्धिरार्षः","","","हताः अस्माभिः सन्धिरार्षः"),
(1,20,"vyakarana","सुहृद्","अदन्तः शब्दः","","","सुहृद् इत्यदन्तः शब्दः"),
]
K="adhyaya shloka type shabda artha kosha_quote kosha vakya".split()
d=json.load(open('../svargarohana/part1.json',encoding='utf-8'))
t={(u['adhyaya'],u['shloka']):u['tika'] for u in d}
bad=0
with open('../out/svargarohana_part1.jsonl','w',encoding='utf-8') as f:
    for r in rows:
        if r[7] not in t[(r[0],r[1])]: bad+=1; print('FAIL',r); continue
        f.write(json.dumps(dict(zip(K,r)),ensure_ascii=False)+"\n")
print('fail',bad)
