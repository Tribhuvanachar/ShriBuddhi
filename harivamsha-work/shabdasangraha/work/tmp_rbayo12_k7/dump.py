import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part12.json',encoding='utf-8'))
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_rbayo12_k7/dump.txt','w',encoding='utf-8') as f:
    for i,u in enumerate(d):
        f.write('#%d %s %s | %s\n'%(i,u['adhyaya'],u['shloka'],u['tika'].replace('\n','⏎')))
