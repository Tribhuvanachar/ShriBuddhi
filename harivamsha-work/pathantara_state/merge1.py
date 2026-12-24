import re,json,collections
d=json.load(open('parsed1.json',encoding='utf8'))
c={int(k):v for k,v in d['cites'].items()}; G=d['groups']
def N(s): 
    s=re.sub(r'[^\u0915-\u0939\u093e-\u094c\u0905-\u0914\u0902\u0903]','',s)  # consonants, vowels, matras (no virama)
    return s
def sh(s,n=4): s=N(s); return {s[i:i+n] for i in range(max(1,len(s)-n+1))}
for i,g in enumerate(G):
    m=re.search(r'«(.*?)»',g['head']+'\n'+g['body'][:600])
    g['snip']=m.group(1) if m else ''
    g['i']=i
    g['refs']=collections.Counter(c[r]['ref'] for r in g['rd'] if r in c)
    g['sh']=sh(g['snip'])
print(sum(1 for g in G if not g['snip']),'groups no snippet')
# union-find
par=list(range(len(G)))
def f(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
byref=collections.defaultdict(list)
for g in G:
    for r in g['refs']:
        if r: byref[r].append(g['i'])
for r,l in byref.items():
    for j in l[1:]: par[f(j)]=f(l[0])
# snippet-based merge for all groups (inverted index on 4-grams)
inv=collections.defaultdict(set)
for g in G:
    for s in g['sh']: inv[s].add(g['i'])
cnt=0
for g in G:
    if len(g['sh'])<8: continue
    cand=collections.Counter()
    for s in g['sh']:
        for j in inv[s]:
            if j>g['i']: cand[j]+=1
    for j,k in cand.items():
        o=G[j]
        if len(o['sh'])<8: continue
        ov=k/min(len(g['sh']),len(o['sh']))
        if ov>=0.6 and f(j)!=f(g['i']): par[f(j)]=f(g['i']); cnt+=1
print('merges',cnt)
cl=collections.defaultdict(list)
for g in G: cl[f(g['i'])].append(g['i'])
print('clusters',len(cl),'of',len(G))
sizes=collections.Counter(len(v) for v in cl.values()); print(sorted(sizes.items())[:12], max(sizes))
json.dump([v for v in cl.values()],open('clusters1.json','w'))
# show a few merged clusters
import random; random.seed(1)
big=[v for v in cl.values() if len(v)>=3]
for v in random.sample(big,5): print([G[i]['snip'][:50] for i in v])
