import json,sys
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_kish/part11.json',encoding='utf-8'))
def add(rows):
    with open('C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbkish_part11.jsonl','a',encoding='utf-8') as f:
        for i,t,s,a,v,kq,k in rows:
            u=d[i]
            assert v in u['tika'] and '\n' not in v,(i,v)
            f.write(json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":kq,"kosha":k},ensure_ascii=False).replace('}',',"vakya":'+json.dumps(v,ensure_ascii=False)+'}',1) if False else json.dumps({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":kq,"kosha":k,"vakya":v},ensure_ascii=False)+'\n')
