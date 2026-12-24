import json,sys
d=json.load(open('bh_pr/in/prakashika_sk01_part2.json',encoding='utf-8'))
a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a,min(b,len(d))):
    u=d[i]
    print(f"### [{i}] {u['adhyaya']}.{u['shloka']} {u['shlokas']}\nM: {u['mula']}\nT: {u['tika']}\n")
