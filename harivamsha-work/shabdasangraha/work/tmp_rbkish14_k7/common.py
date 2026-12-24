import json,sys
D=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_kish/part14.json',encoding='utf-8'))
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part14.jsonl'
def emit(rows):
    with open(OUT,'a',encoding='utf-8',newline='\n') as f:
        for i,t,s,a,kq,k,v in rows:
            u=D[i]
            assert '\n' not in v and v in u['tika'],(i,v)
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":kq,"kosha":k,"vakya":v},ensure_ascii=False)+'\n')
    print(len(rows))
