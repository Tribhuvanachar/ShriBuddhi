import json,sys,re
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_tilaka_ayo/part7.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/ramtilakaayo_part7.jsonl'
def run(rows):
    bad=0;out=[]
    for r in rows:
        i,t,sh,ar,q,k,v=(list(r)+['','',''])[:7] if len(r)==5 else r
        u=D[i]
        if v not in u['tika']:
            pat=re.escape(v).replace('\\ ',' ')
            pat=re.sub(r'म्(?= |$)','(?:म्|ं)',pat)
            pat=re.sub(r'ं(?= |$)','(?:म्|ं)',pat)
            m=re.search(pat,u['tika'])
            if m: v=m.group(0)
        if v not in u['tika'] or '\n' in v:
            print('BAD',i,sh,v);bad+=1;continue
        out.append(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=t,shabda=sh,artha=ar,kosha_quote=q,kosha=k,vakya=v))
    with open(OUT,'a',encoding='utf-8') as f:
        for o in out:f.write(json.dumps(o,ensure_ascii=False)+'\n')
    print('written',len(out),'bad',bad)
