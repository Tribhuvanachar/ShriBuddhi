import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part10.json',encoding='utf-8'))
a,b=int(sys.argv[1]),int(sys.argv[2])
for i,u in enumerate(d[a:b],a):
    print(i,u['adhyaya'],repr(u['shloka']),u['tika'].replace('\n','⏎'))
