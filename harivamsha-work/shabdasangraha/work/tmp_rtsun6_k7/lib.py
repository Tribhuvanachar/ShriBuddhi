import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_t_sun/part6.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rtsun_part6.jsonl'
def emit(rows):
    bad=[r for r in rows if '\n' in r[4] or r[4] not in D[r[0]]['tika']]
    if bad:
        print('BAD',bad);return
    with open(OUT,'a',encoding='utf-8') as f:
        for r in rows:
            i,t,sh,ar,vk=r[:5]; kq=r[5] if len(r)>5 else ''; k=r[6] if len(r)>6 else ''
            u=D[i]
            assert '\n' not in vk and vk in u['tika'],(i,vk)
            f.write(json.dumps({'adhyaya':u['adhyaya'],'shloka':u['shloka'],'type':t,'shabda':sh,'artha':ar,'kosha_quote':kq,'kosha':k,'vakya':vk},ensure_ascii=False)+'\n')
    print('ok',len(rows))
