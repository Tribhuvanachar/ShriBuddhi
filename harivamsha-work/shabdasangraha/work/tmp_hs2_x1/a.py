import json
rows=[]
for i in range(1,7):
    for l in open(f'c{i}.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if l: a,b=l.split('\t');rows.append((int(a),b))
fix={346:('प्रजा राजन्','प्रजाः राजन्'),347:('स्थिता राजन्','स्थिताः राजन्'),349:('प्रजा नृप','प्रजाः नृप'),350:('प्रजा धारयितुम्','प्रजाः धारयितुम्')}
with open('../hari_split/out/part2.jsonl','w',encoding='utf8') as f:
    for i,s in rows:
        if i in fix: s=s.replace(*fix[i])
        f.write(json.dumps({'id':i,'split':s},ensure_ascii=False)+'\n')
print(len(rows))
