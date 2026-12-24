import json,sys
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushanab4_part13.jsonl'
def emit(rows):
    with open(OUT,'a',encoding='utf8') as f:
        for (a,s,t,sh,ar,v,kq,k) in rows:
            f.write(json.dumps(dict(adhyaya=a,shloka=s,type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=v),ensure_ascii=False)+'\n')
