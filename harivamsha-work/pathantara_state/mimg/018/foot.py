json.dump(out,open(P+'mout018.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
d=json.load(open(P+'mout018.json',encoding='utf-8'))
print(len(d),[ (g['id'],[(x['rid'],x['status']) for x in g['occ']]) for g in d])
