import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part28.json',encoding='utf8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part28.jsonl'
def emit(rows,mode='a'):
    with open(OUT,mode,encoding='utf8') as f:
        for i,t,sh,ar,kq,k,v in rows:
            u=D[i]
            if not(v in u['tika'] and '\n' not in v):
                print('FAIL',i,v);continue
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":sh,"artha":ar,"kosha_quote":kq,"kosha":k,"vakya":v},ensure_ascii=False)+"\n")
