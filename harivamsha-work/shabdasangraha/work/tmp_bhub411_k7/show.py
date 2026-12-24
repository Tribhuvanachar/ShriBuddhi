import json,sys,re
d=json.load(open('ram_bhushana_bala4/part11.json',encoding='utf-8'))
a,b=int(sys.argv[1]),int(sys.argv[2])
for i,x in enumerate(d[a:b],a):
    t=x['tika'];ls=t.split('\n')
    k=0
    for j,l in enumerate(ls):
        if re.search(r'।। \d+\.\d+\.\d+',l): k=j+1;break
    print('##',i,x['adhyaya'],x['shloka']);print('\n'.join(ls[k:]))
