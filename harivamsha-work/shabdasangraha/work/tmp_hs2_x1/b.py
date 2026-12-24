import json,difflib,re
src={u['id']:u['mula'] for u in json.load(open('../hari_split/part2.json',encoding='utf8'))}
def sk(t):
    t=t.replace('ं','म').replace('ः','').replace('ँ','')
    return ''.join(c for c in t if '\u0915'<=c<='\u0939')
for l in open('../hari_split/out/part2.jsonl',encoding='utf8'):
    r=json.loads(l);s=r['split']
    x=difflib.SequenceMatcher(None,sk(src[r['id']]),sk(s)).ratio()
    if x<0.93:print(r['id'],round(x,2))
