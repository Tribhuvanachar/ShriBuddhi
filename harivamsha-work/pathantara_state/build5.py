import json,re,collections
pp=json.load(open('parsed1.json',encoding='utf8')); c={int(k):v for k,v in pp['cites'].items()}
F=json.load(open('final3.json',encoding='utf8'))
def short(s,n): return s if len(s)<=n else s[:n]+'…'
cert=[g for g in F if any(o['certain'] for o in g['occs'])]
chg=[g for g in cert if len(g['old_ids'])>1 or sum(o['certain'] for o in g['occs'])!=g['old_ncert']]
items=[]
for g in chg:
    oc=[]
    for k,o in enumerate([o for o in g['occs'] if o['certain']],1):
        r=o['rep']; x=c[r]
        oc.append({'n':k,'rid':r,'books':[short(b,90) for b in o['books'][:3]]+(['(+%d ಇತರ ಆವೃತ್ತಿ)'%(len(o['books'])-3)] if len(o['books'])>3 else []),
          'page':x['page'],'reading':short(o['reading'],320),'before':short(x['pre'][-220:],220),'after':short(x['post'][:150],150)})
    items.append({'id':g['id'],'loc':g['loc'] or 'ಸ್ಥಳ ತಿಳಿಯಲಿಲ್ಲ','verse':short(g['snip'],200),'our_text':short(g['our_text'].strip(),200),'occ':oc})
B=18
for b in range(0,len(items),B): json.dump(items[b:b+B],open(f'inc{b//B:02d}.json','w'),ensure_ascii=False)
print(len(items),(len(items)+B-1)//B)
