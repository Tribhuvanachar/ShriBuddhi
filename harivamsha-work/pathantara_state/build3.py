import re,json,collections
d=json.load(open('parsed1.json',encoding='utf8')); c={int(k):v for k,v in d['cites'].items()}
F=json.load(open('final1.json',encoding='utf8'))
dev=str.maketrans('०१२३४५६७८९','0123456789')
def key(g):
    r=g['ref']
    if not r: return (2,0,0,g['snip'])
    app=r.startswith('APP:'); r=r.replace('APP:','').translate(dev)
    m=re.match(r'(\d+)\D+(\d+)',r)
    a,b=(int(m.group(1)),int(m.group(2))) if m else (9999,0)
    return (1 if app else 0,a,b,g['snip'])
F.sort(key=key)
for i,g in enumerate(F): g['id']=i
json.dump(F,open('final2.json','w'),ensure_ascii=False)
cert=[g for g in F if any(o['certain'] for o in g['occs'])]
print(len(F),len(cert))
cnt=collections.Counter(sum(o['certain'] for o in g['occs']) for g in cert); print(sorted(cnt.items())[:15],max(cnt))
def short(s,n): return s if len(s)<=n else s[:n]+'…'
items=[]
for g in cert:
    oc=[]
    for k,o in enumerate([o for o in g['occs'] if o['certain']],1):
        r=o['rep']; x=c[r]
        oc.append({'n':k,'rid':r,'books':[short(b,90) for b in o['books'][:3]]+(['(+%d ಇತರ ಆವೃತ್ತಿ)'%(len(o['books'])-3)] if len(o['books'])>3 else []),
          'page':x['page'],'reading':short(o['reading'],320),'before':short(x['pre'][-220:],220),'after':short(x['post'][:150],150)})
    items.append({'id':g['id'],'loc':g['loc'] or 'ಸ್ಥಳ ತಿಳಿಯಲಿಲ್ಲ','verse':short(g['snip'],200),'our_text':short(g['our_text'].strip(),200),'occ':oc})
B=25
for b in range(0,len(items),B):
    json.dump(items[b:b+B],open(f'in{b//B:03d}.json','w'),ensure_ascii=False)
import os
print('batches',(len(items)+B-1)//B,'bytes batch0',os.path.getsize('in000.json'), 'avg',sum(os.path.getsize(f'in{b//B:03d}.json') for b in range(0,len(items),B))//((len(items)+B-1)//B))
