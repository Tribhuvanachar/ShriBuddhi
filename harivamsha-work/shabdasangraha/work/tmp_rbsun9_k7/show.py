import json,sys,re
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_sun/part9.json',encoding='utf-8'))
a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a,min(b,len(d))):
    u=d[i];t=u['tika']
    lines=t.split('\n')
    # find end of mula: first line with '।। 5.' 
    k=0
    for j,l in enumerate(lines):
        if re.search(r'।। \d+\.\d+\.[\d,]+ ।।\s*$',l): k=j;break
    rest=[l for l in lines[k+1:] if not l.startswith('इत्यार्षे')]
    if rest: print(i,u['adhyaya'],u['shloka']);print('\n'.join(rest))
