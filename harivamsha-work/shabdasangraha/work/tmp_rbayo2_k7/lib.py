import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part2.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part2.jsonl'
def find(t,s):
    for c in (s,s.replace('ः',':')):
        i=t.find(c)
        if i>=0:return i,c
    return -1,s
def build(rows):
    n=0
    with open(OUT,'a',encoding='utf-8',newline='\n') as f:
        for r in rows:
            idx,ty,sh,ar,kq,ko,st,en=r
            t=D[idx]['tika']
            i,c=find(t,st)
            if i<0: print('NOSTART',idx,st);continue
            if en is None: e=i+len(c)
            else:
                j,c2=find(t[i:],en)
                if j<0: print('NOEND',idx,en);continue
                e=i+j+len(c2)
            v=t[i:e]
            if '\n' in v: print('NL',idx,st);continue
            f.write(json.dumps({'adhyaya':D[idx]['adhyaya'],'shloka':D[idx]['shloka'],'type':ty,'shabda':sh,'artha':ar,'kosha_quote':kq,'kosha':ko,'vakya':v},ensure_ascii=False)+'\n');n+=1
    print('wrote',n)
