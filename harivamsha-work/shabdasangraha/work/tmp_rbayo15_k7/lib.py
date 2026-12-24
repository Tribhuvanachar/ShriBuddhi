import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part15.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part15.jsonl'
def v(s): return s.replace(':','ः')
def emit(rows):
    out=[];bad=[]
    for r in rows:
        i,t,sh,ar,kq,ko,vk=r
        u=D[i]; tk=u['tika']
        if '|||' in vk:
            a,b=vk.split('|||'); s=tk.find(a); assert s>=0,(i,a)
            e=tk.find(b,s); assert e>=0,(i,b); vk=tk[s:e+len(b)]
        if vk not in tk or '\n' in vk:
            bad.append((i,vk)); continue
        out.append(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":v(sh),"artha":v(ar),"kosha_quote":v(kq),"kosha":ko,"vakya":vk},ensure_ascii=False))
    if bad:
        print('BAD',bad); return
    with open(OUT,'a',encoding='utf-8',newline='\n') as f: f.write('\n'.join(out)+'\n')
    print(len(out))
