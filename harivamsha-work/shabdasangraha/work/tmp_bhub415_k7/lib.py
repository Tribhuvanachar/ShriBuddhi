import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_bhushana_bala4/part15.json',encoding='utf8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushanab4_part15.jsonl'
def emit(rows):
    out=[]
    if 1:
        for r in rows:
            idx,typ,sh,ar,start=r[:5]
            end=r[5] if len(r)>5 and r[5] else None
            kq=r[6] if len(r)>6 else ''
            ko=r[7] if len(r)>7 else ''
            u=D[idx];t=u['tika']
            i=t.index(start)
            if end:
                j=t.index(end,i)+len(end); v=t[i:j]
            else: v=start
            assert '\n' not in v,(idx,start)
            out.append(json.dumps(dict(adhyaya=u['adhyaya'],shloka=u['shloka'],type=typ,shabda=sh,artha=ar,kosha_quote=kq,kosha=ko,vakya=v),ensure_ascii=False)+'\n')
    open(OUT,'a',encoding='utf8').write(''.join(out))
    print('ok',len(rows))
