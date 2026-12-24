import sys, json
src, out = sys.argv[1], sys.argv[2]
with open(src, encoding='utf8') as f, open(out, 'a', encoding='utf8') as o:
    for l in f:
        l = l.rstrip('\n')
        if not l.strip(): continue
        i, s = l.split('\t', 1)
        s = s.replace('\u200c', '').replace('\u200d', '')
        o.write(json.dumps({'id': int(i), 'split': s}, ensure_ascii=False) + '\n')
