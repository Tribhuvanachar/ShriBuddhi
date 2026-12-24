import json,sys,re,difflib
# usage: hari_skeleton_check.py <part.json> <out.jsonl> [threshold]
part,out=sys.argv[1],sys.argv[2];th=float(sys.argv[3]) if len(sys.argv)>3 else 0.88
def skel(t,split=False):
    t=t.replace('ं','म')
    if split: t=t.replace('ः','स')
    return ''.join(c for c in t if '\u0915'<=c<='\u0939')
src={u['id']:u['mula'] for u in json.load(open(part,encoding='utf8'))}
got={};dup=0
for l in open(out,encoding='utf8'):
    if l.strip():
        r=json.loads(l)
        if set(r)!={'id','split'}: print('BAD KEYS',r);continue
        if r['id'] in got: dup+=1
        got[r['id']]=r['split']
missing=sorted(set(src)-set(got));extra=sorted(set(got)-set(src))
low=[]
for i,s in got.items():
    if i in src:
        sk=difflib.SequenceMatcher(None,skel(src[i]),skel(s,True)).ratio()
        if sk<th: low.append((i,round(sk,2)))
print('rows',len(got),'missing',missing[:10],len(missing),'extra',extra[:10],'dups',dup,'low-similarity',len(low),low[:15])
