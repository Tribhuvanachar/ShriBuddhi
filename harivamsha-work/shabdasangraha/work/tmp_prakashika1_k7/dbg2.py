import json,re,collections
d=json.load(open('../bh_pr/in/prakashika_sk01_part1.json',encoding='utf-8'))
c=collections.Counter(ch for u in d for ch in u['tika'] if not ('ऀ'<=ch<='ॿ'))
print([(ascii(a),n) for a,n in c.items()])
for i,key in [(0,'अवरु'),(3,'अमृताय'),(17,'उपद्रु'),(51,'आत्मनं'),(25,'आपन्न')]:
    k=d[i]['tika'];x=k.find(key); print(i,x,ascii(k[x:x+40]))
