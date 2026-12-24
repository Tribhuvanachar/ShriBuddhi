import json
drop={86,128,168,198,116,44,209,239,240,318,319,320,451,546,618,655,710,771,773,1748,1750,2418,2420,810,818,840,844,870,945,1274,1317,1318,1451,1455,1538,1546,1577,1592,1596,1787,1801,1809,1820,1894,1919,1923,1936,1947,1954,1955,2028,2033,2064,2066,2074,2103,2105,2108,2109,2200,2227,2233,2235,2258,2275,2276,2330,1872,1880,1877}
d=json.load(open('hv_ctx/syn10/part1.json',encoding='utf8'))
n=k=0;bad=0
with open('hv_ctx/out/syn10_part1.jsonl','w',encoding='utf8') as f:
    for g in d:
        cids=[i['cid'] for i in g['items']]
        keep=[c for c in cids if c not in drop]
        # never drop kosha items
        for i in g['items']:
            if i['kosha_quote'] and i['cid'] not in keep: keep.append(i['cid'])
        keep=[c for c in cids if c in keep]
        if not keep or not set(keep)<=set(cids): bad+=1
        n+=len(cids);k+=len(keep)
        f.write(json.dumps({"sloka":g['sloka'],"word":g['word'],"keep":keep},ensure_ascii=False)+"\n")
allc={i['cid'] for g in d for i in g['items']}
print("unknown drops",drop-allc)
L=[json.loads(x) for x in open('hv_ctx/out/syn10_part1.jsonl',encoding='utf8')]
print(len(d),len(L),n,k,bad,all(a['sloka']==b['sloka'] and a['word']==b['word'] for a,b in zip(d,L)))
