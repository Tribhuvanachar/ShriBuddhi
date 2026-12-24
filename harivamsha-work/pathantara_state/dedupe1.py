import re,json,collections
d=json.load(open('parsed1.json',encoding='utf8'))
c={int(k):v for k,v in d['cites'].items()}; G=d['groups']
cl=json.load(open('clusters1.json'))
def N(s): return re.sub(r'[^\u0915-\u0939\u093e-\u094c\u0905-\u0914\u0902\u0903]','',s)
def sh(s,n=5): s=N(s); return {s[i:i+n] for i in range(max(1,len(s)-n+1))}
rd={}
for g in G:
    for r,x in [(int(r),x) for r,x in g["rd"].items()]:
        if r not in rd: rd[r]=x
def ctx(r): 
    x=c[r]; return sh(x['pre'][-300:]+' '+x['post'][:300])
def dedupe(rids):
    rids=sorted(rids); S={r:ctx(r) for r in rids}
    par={r:r for r in rids}
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for i,a in enumerate(rids):
        for b in rids[i+1:]:
            ov=len(S[a]&S[b])/max(1,min(len(S[a]),len(S[b])))
            same=c[a]['book']==c[b]['book']
            if (not same and ov>=0.30) or (same and ov>=0.80): par[f(b)]=f(a)
    out=collections.defaultdict(list)
    for r in rids: out[f(r)].append(r)
    return list(out.values())
if __name__=='__main__':
    tot_before=tot_after=0
    for v in cl:
        rids={r for i in v for r in map(int,G[i]["rd"]) if int(r) in c}
        tot_before+=len(rids); tot_after+=len(dedupe(rids))
    print(tot_before,tot_after)
    # example ref 62.44
    for v in cl:
        rids={r for i in v for r in map(int,G[i]["rd"]) if int(r) in c}
        if any(c[r]['ref']=='६२.४४' for r in rids):
            for k in dedupe(rids): print(len(k),[c[r]['book'][:50] for r in k][:3])
