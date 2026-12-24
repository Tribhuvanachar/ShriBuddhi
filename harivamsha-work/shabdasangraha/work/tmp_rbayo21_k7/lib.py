import json, sys
D = json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ayo/part21.json', encoding='utf-8'))
OUT = 'C:/GitHub/Vyakhyana_shabdasangraha/work/out/rbayo_part21.jsonl'
rows = []
IDX={}
for _n,_u in enumerate(D):
    IDX.setdefault((_u['adhyaya'],_u['shloka']),_n)
def r(i, typ, shabda, artha, vakya, kq="", k=""):
    i = IDX[tuple(i)] if isinstance(i,(tuple,list)) else i
    u = D[i]
    rows.append({"adhyaya": u['adhyaya'], "shloka": u['shloka'], "type": typ, "shabda": shabda,
                 "artha": artha, "kosha_quote": kq, "kosha": k, "vakya": vakya, "_i": i})
def flush():
    bad = 0
    with open(OUT, 'a', encoding='utf-8') as f:
        for x in rows:
            i = x.pop('_i')
            if x['vakya'] not in D[i]['tika'] or '\n' in x['vakya']:
                print('BAD', i, x['vakya']); bad += 1; continue
            f.write(json.dumps(x, ensure_ascii=False) + '\n')
    print('written', len(rows) - bad, 'bad', bad)
