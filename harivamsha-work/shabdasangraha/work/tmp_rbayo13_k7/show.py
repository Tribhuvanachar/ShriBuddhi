import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part13.json',encoding='utf-8'))
a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a,min(b,len(d))):
    u=d[i];t=u['tika'].split('\n')
    # drop mula lines if commentary follows
    print(i,u['adhyaya'],u['shloka'],'⏎'.join(t[2:] if len(t)>2 else t))
