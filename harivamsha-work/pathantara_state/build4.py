import json,re,itertools,unicodedata
d=json.load(open('final2.json',encoding='utf8'))
def dev(s): return re.sub(r'[^\u0900-\u097F]','',re.sub(r'[\u0964\u0965\u0966-\u096F०-९]','',s))
def grams(s,n=4):
    s=dev(s); return {s[i:i+n] for i in range(max(0,len(s)-n+1))}
def jac(a,b):
    if not a or not b: return 0
    return len(a&b)/len(a|b)
def wkey(label):
    h=label.split(',')[0]
    h=re.sub(r'[ \u200c\u200d\.\-\(\)]','',h)
    for a,b in [('ಞ್ಜ','ಂಜ'),('ೀ','ಿ'),('ೂ','ು'),('ೇ','ೆ'),('ೋ','ೊ'),('ಾ',''),('ನ್ನ','ನ'),('ಶ','ಷ'),('ಸ','ಷ')]:
        h=h.replace(a,b)
    return h
n=len(d)
par=list(range(n))
def f(x):
    while par[x]!=x:
        par[x]=par[par[x]]; x=par[x]
    return x
G=[grams(g['snip']) for g in d]
ok=[len(dev(g['snip']))>=15 for g in d]
for i in range(n):
    if not ok[i]: continue
    for j in range(i+1,n):
        if not ok[j]: continue
        ri,rj=d[i]['ref'],d[j]['ref']
        if ri and rj and ri!=rj: continue
        if jac(G[i],G[j])>=0.5: par[f(i)]=f(j)
cl={}
for i in range(n): cl.setdefault(f(i),[]).append(i)
merged=[c for c in cl.values() if len(c)>1]
print('groups',n,'clusters',len(cl),'merged clusters',len(merged),'groups merged away',sum(len(c)-1 for c in merged))
json.dump(list(cl.values()),open('clusters4.json','w'))

# ---- stage 2: merge clusters, re-dedupe occurrences
import collections
exec(open('dedupe1.py',encoding='utf8').read().split("def dedupe")[0].replace("d=json.load(open('parsed1.json'","pp=json.load(open('parsed1.json'").replace("c={int(k):v for k,v in d['cites']","c={int(k):v for k,v in pp['cites']").replace("G=d['groups']","G=pp['groups']"))
def ctxs(r):
    x=c[r]; return sh(x['pre'][-300:]+' '+x['post'][:300])
CTX={}
def sameocc(A,B):
    for a in A['rids']:
        for b in B['rids']:
            if a not in c or b not in c: continue
            if a not in CTX: CTX[a]=ctxs(a)
            if b not in CTX: CTX[b]=ctxs(b)
            ov=len(CTX[a]&CTX[b])/max(1,min(len(CTX[a]),len(CTX[b])))
            sb=c[a]['book']==c[b]['book']
            if (not sb and ov>=0.30) or (sb and ov>=0.80): return True
            if sb and c[a]['page']==c[b]['page'] and c[a]['page'] and 'ತಿಳಿಯಲಿಲ್ಲ' not in c[a]['page']: return True
    return False
def rank(o): return (o['certain'], o['src']=='img', o['src']=='txt', len(o['reading']))
newF=[]
for members in json.load(open("clusters4.json")):
    occs=[o for i in members for o in d[i]['occs']]
    p=list(range(len(occs)))
    def ff(x):
        while p[x]!=x: p[x]=p[p[x]]; x=p[x]
        return x
    for i in range(len(occs)):
        for j in range(i+1,len(occs)):
            if ff(i)!=ff(j) and sameocc(occs[i],occs[j]): p[ff(j)]=ff(i)
    grp=collections.defaultdict(list)
    for i in range(len(occs)): grp[ff(i)].append(occs[i])
    mo=[]
    for lst in grp.values():
        best=max(lst,key=rank)
        o=dict(best); o['rids']=sorted({r for x in lst for r in x['rids']})
        o['books']=sorted({b for x in lst for b in x['books']})
        o['certain']=any(x['certain'] for x in lst) and best['certain']
        mo.append(o)
    base=max((d[i] for i in members),key=lambda g:(bool(g['ref']),len(g['snip'])))
    g=dict(base); g['occs']=mo; g['old_ids']=[d[i]['id'] for i in members]
    g['old_ncert']=sum(sum(o['certain'] for o in d[i]['occs']) for i in members)
    newF.append(g)
def key(g):
    r=g['ref']
    dev=str.maketrans('०१२३४५६७८९','0123456789')
    if not r: return (2,0,0,g['snip'])
    app=r.startswith('APP:'); r=r.replace('APP:','').translate(dev)
    m=re.match(r'(\d+)\D+(\d+)',r)
    a,b=(int(m.group(1)),int(m.group(2))) if m else (9999,0)
    return (1 if app else 0,a,b,g['snip'])
newF.sort(key=key)
for i,g in enumerate(newF): g['id']=i
json.dump(newF,open('final3.json','w'),ensure_ascii=False)
oc=[o for g in newF for o in g['occs']]
print('groups',len(newF),'occ',len(oc),'certain',sum(o['certain'] for o in oc),'unc',sum(not o['certain'] for o in oc))
cert=[g for g in newF if any(o['certain'] for o in g['occs'])]
chg=[g for g in cert if len(g['old_ids'])>1 or sum(o['certain'] for o in g['occs'])!=g['old_ncert']]
print('cert groups',len(cert),'changed',len(chg))
