import json, sys, os
base = 'C:/GitHub/Vyakhyana_shabdasangraha/work/'
d = json.load(open(base + 'ram_t_kish/part5.json', encoding='utf-8'))
src = sys.argv[1]
out = base + 'out/rtkish_part5.jsonl'
rows = []; bad = 0
for ln in open(src, encoding='utf-8'):
    ln = ln.rstrip('\n')
    if not ln.strip(): continue
    i, t, sh, ar, kq, ko, vk = ln.split('|')
    u = d[int(i)]
    if vk not in u['tika'] or '\n' in vk:
        print('BAD', i, vk); bad += 1; continue
    rows.append(dict(adhyaya=u['adhyaya'], shloka=u['shloka'], type=t, shabda=sh, artha=ar, kosha_quote=kq, kosha=ko, vakya=vk))
if '--dry' not in sys.argv:
    with open(out, 'a', encoding='utf-8') as f:
        for r in rows: f.write(json.dumps(r, ensure_ascii=False) + '\n')
print(len(rows), 'rows', bad, 'bad')
