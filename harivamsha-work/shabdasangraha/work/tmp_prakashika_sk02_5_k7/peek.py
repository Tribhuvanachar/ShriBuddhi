import json
d=json.load(open('../bh_pr/in/prakashika_sk02_part5.json',encoding='utf-8'))
for u,key in [(2,'ानं'),(2,'धियाऽन'),(17,'विशिष'),(22,'आत्म'),(51,'खिलात्म'),(60,'धःकृत'),(63,'आत्मन'),(63,'कर्म जीव'),(66,'परिणामरूप'),(68,'क्रिया')]:
    t=d[u]['tika'];i=t.find(key)
    print(u,key,repr(t[max(0,i-20):i+90]))
