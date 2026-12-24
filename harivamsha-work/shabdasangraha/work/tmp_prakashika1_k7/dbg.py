import json
d=json.load(open('../bh_pr/in/prakashika_sk01_part1.json',encoding='utf-8'))
for i,key in [(0,'अवरुद्ध'),(3,'पक्षिविशेष'),(3,'अमृताय'),(3,'अमृततुल्यो'),(3,'आलयं मो'),(17,'उपद्रुता'),(19,'आत्मा परमात्मा'),(25,'आपन्नः प्रा'),(45,'उपचक्रमे उप'),(48,'अपेतमपगतं'),(51,'अखिलश्रुतीनां'),(51,'आत्मनं'),(51,'अतितितीर्षताम')]:
    k=d[i]['tika'];x=k.find(key)
    print(i,x,ascii(k[x:x+200]) if 0 else repr(k[x:x+160]) if x>=0 else None)
