import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part10.json',encoding='utf-8'))
out='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part10.jsonl'
n=0;bad=0
with open(out,'a',encoding='utf-8') as f:
    for ln in open(sys.argv[1],encoding='utf-8'):
        ln=ln.rstrip('\n')
        if not ln.strip(): continue
        p=ln.split('|')
        if len(p)!=7: print('BADLINE',ln[:60]);bad+=1;continue
        i=int(p[0]);u=d[i]
        if p[6] not in u['tika']: print('NOSUB',i,p[6][:50]);bad+=1;continue
        f.write(json.dumps(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=p[1],shabda=p[2],artha=p[3],kosha_quote=p[4],kosha=p[5],vakya=p[6]),ensure_ascii=False)+'\n');n+=1
print(n,'written',bad,'bad')
