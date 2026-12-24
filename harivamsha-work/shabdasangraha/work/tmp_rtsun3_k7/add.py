import json, sys, importlib.util
spec = importlib.util.spec_from_file_location('rows', sys.argv[1])
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
base = 'C:/GitHub/Vyakhyana_shabdasangraha/work/'
units = json.load(open(base + 'ram_t_sun/part3.json', encoding='utf-8'))
bad=[r for r in m.ROWS if '\n' in r[6] or r[6] not in units[r[0]]['tika']]
if bad:
    print('BAD',[(b[0],b[6]) for b in bad]); sys.exit(1)
out = open(base + 'out/rtsun_part3.jsonl', 'a', encoding='utf-8')
n = 0
for r in m.ROWS:
    i, t, sh, ar, q, k, v = r
    u = units[i]
    assert '\n' not in v and v in u['tika'], (i, v)
    out.write(json.dumps({"adhyaya": u['adhyaya'], "shloka": u['shloka'], "type": t, "shabda": sh, "artha": ar, "kosha_quote": q, "kosha": k, "vakya": v}, ensure_ascii=False) + '\n')
    n += 1
print(n)
