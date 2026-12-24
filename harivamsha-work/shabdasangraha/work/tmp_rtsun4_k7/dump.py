import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_sun/part4.json',encoding='utf-8'))
a,b=int(sys.argv[1]),int(sys.argv[2])
for i,u in enumerate(d[a:b],a):
    print(f"#{i} [{u['adhyaya']}|{u['shloka']}]");print(u['tika'])
