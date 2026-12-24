import json,sys
sys.path.insert(0,'.')
exec(open('rows.py',encoding='utf8').read())
d=json.load(open('../ram_tilaka_bala/part7.json',encoding='utf8'))
out=[];drop=[]
for (k,t,s,a,q,ko,v) in R:
    ad,sh=k.split('|',1)
    us=[u for u in d if str(u['adhyaya'])==ad and u['shloka']==sh]
    if not us: drop.append((k,'nounit',v));continue
    ok=None
    for u in us:
        if v in u['tika'] and all('\n' not in v for _ in [0]): ok=u;break
    if not ok: drop.append((k,'nosub',v));continue
    out.append({"adhyaya":ok['adhyaya'],"shloka":ok['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":q,"kosha":ko,"vakya":v})
with open('../out/ramtilakabala_part7.jsonl','w',encoding='utf8') as f:
    for o in out:f.write(json.dumps(o,ensure_ascii=False)+'\n')
print(len(out),len(drop))
for x in drop:print(x)
