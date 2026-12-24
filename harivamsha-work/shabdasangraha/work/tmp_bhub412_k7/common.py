import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_bhushana_bala4/part12.json',encoding='utf8'))
T={(u['adhyaya'],u['shloka']):u['tika'] for u in D}
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rambhushanab4_part12.jsonl'
def add(rows):
    bad=0;n=0
    with open(OUT,'a',encoding='utf8',newline='\n') as f:
        for r in rows:
            adh,sh,ty,sb,ar,vk=r[:6]; kq=r[6] if len(r)>6 else ''; k=r[7] if len(r)>7 else ''
            t=T[(adh,sh)]
            if vk not in t or '\n' in vk:
                print('BAD',adh,sh,vk);bad+=1;continue
            f.write(json.dumps(dict(adhyaya=adh,shloka=sh,type=ty,shabda=sb,artha=ar,kosha_quote=kq,kosha=k,vakya=vk),ensure_ascii=False)+'\n');n+=1
    print('written',n,'bad',bad)
