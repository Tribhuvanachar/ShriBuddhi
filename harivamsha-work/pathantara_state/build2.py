import re,json,collections
exec(open('dedupe1.py',encoding='utf8').read().split("if __name__")[0])
KN=re.compile(r'[\u0C80-\u0CFF]')
STORY=re.compile(r'ಉದ್ಧೃತವಾಗಿಲ್ಲ|ಉಲ್ಲೇಖವಿಲ್ಲ|ಕಥೆಯ ಸೂಚನೆ|ಉದ್ಧರಿಸಿಲ್ಲ|ಶ್ಲೋಕವಿಲ್ಲ|ಶ್ಲೋಕ ಉದ್ಧೃತ')
for g in G:
    m=re.search(r'«(.*?)»',g['head']+'\n'+g['body'][:600]); g['snip']=m.group(1) if m else ''
    g['sh']=sh(g['snip'],4)
    g['solo']= (len(N(g['snip']))<20) or bool(KN.search(g['snip'])) or '[?]' in g['snip'] or '…' in g['snip']
    g['refs']=collections.Counter(c[int(r)]['ref'] for r in g['rd'] if int(r) in c)
par=list(range(len(G)))
def f(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
byref=collections.defaultdict(list)
for i,g in enumerate(G):
    for r in g['refs']:
        if r: byref[r].append(i)
for r,l in byref.items():
    for j in l[1:]: par[f(j)]=f(l[0])
inv=collections.defaultdict(set)
for i,g in enumerate(G):
    if not g['solo']:
        for s in g['sh']: inv[s].add(i)
for i,g in enumerate(G):
    if g['solo']: continue
    cand=collections.Counter()
    for s in g['sh']:
        for j in inv[s]:
            if j>i: cand[j]+=1
    for j,k in cand.items():
        if k/min(len(g['sh']),len(G[j]['sh']))>=0.6: par[f(j)]=f(i)
cl=collections.defaultdict(list)
for i in range(len(G)): cl[f(i)].append(i)
out=[]
for root,idx in cl.items():
    rd={}
    for i in idx:
        for r,x in G[i]['rd'].items():
            r=int(r)
            if r in c and r not in rd: rd[r]=x
    if not rd: continue
    occs=[]
    for mem in dedupe(list(rd)):
        def fin(r): x=rd[r]; return x['fix'] or x['orig']
        okm=[r for r in mem if '[?]' not in fin(r)]
        pool=okm or mem
        pool=sorted(pool,key=lambda r:(rd[r]['fixsrc']!='img', len(fin(r))*-1))
        rep=pool[0]
        occs.append({'rids':mem,'rep':rep,'certain':bool(okm),'reading':fin(rep),'label':rd[rep]['label'],
          'books':sorted({c[r]['book'] for r in mem}),'src':rd[rep]['fixsrc'],
          'story':bool(STORY.search(fin(rep)) or STORY.search(rd[rep]['orig']))})
    snips=[G[i]['snip'] for i in idx if not G[i]['solo']] or [G[i]['snip'] for i in idx]
    ref=collections.Counter(r for i in idx for r in G[i]['refs'] if r)
    locs=[c[int(r)]['loc'] for i in idx for r in G[i]['rd'] if int(r) in c and c[int(r)]['ref']]
    out.append({'snip':max(snips,key=len) if snips else '','ref':ref.most_common(1)[0][0] if ref else '','loc':locs[0] if locs else '',
      'our_text':next((c[int(r)]['our_text'] for i in idx for r in G[i]['rd'] if int(r) in c and c[int(r)]['ref']),''),'occs':occs})
json.dump(out,open('final1.json','w'),ensure_ascii=False)
oc=[o for g in out for o in g['occs']]
print('verse-groups',len(out),'occurrences',len(oc),'certain',sum(o['certain'] for o in oc),'unc',sum(not o['certain'] for o in oc),'story',sum(o['story'] for o in oc))
print('groups with >=1 certain',sum(any(o['certain'] for o in g['occs']) for g in out))
print('cert via img',sum(o['certain'] and o['src']=='img' for o in oc),'via txt',sum(o['certain'] and o['src']=='txt' for o in oc),'no fix',sum(o['certain'] and o['src'] is None for o in oc))
