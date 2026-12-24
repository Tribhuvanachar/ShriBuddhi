import json,sys
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushanab4_part8.jsonl'
def run(rows):
    with open(OUT,'a',encoding='utf-8') as f:
        for a,s,t,sh,ar,kq,k,v in rows:
            f.write(json.dumps(dict(adhyaya=a,shloka=s,type=t,shabda=sh,artha=ar,kosha_quote=kq,kosha=k,vakya=v),ensure_ascii=False)+'\n')
