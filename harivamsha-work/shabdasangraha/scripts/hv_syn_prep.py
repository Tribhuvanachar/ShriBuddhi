import json,glob,re,collections,sys
d,pre,outd,cap=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
acc=[]  # accepted candidates in order
for pf in sorted(glob.glob(f'{d}/part*.json'),key=lambda p:int(re.findall(r'part(\d+)',p)[0])):
    n=re.findall(r'part(\d+)',pf)[0]; part=json.load(open(pf,encoding='utf-8')); idx={}
    for u in part:
        for c in u['cands']: idx[c['id']]=(u,c)
    for l in open(f'work/hv_ctx/out/{pre}_part{n}.jsonl',encoding='utf-8'):
        if l.strip():
            r=json.loads(l); u,c=idx[r['id']]; acc.append((u['sloka'],u['mula'],c))
json.dump([(s,m,c) for s,m,c in acc],open(f'{outd}/accepted.json','w',encoding='utf-8'),ensure_ascii=False)
groups=collections.OrderedDict()
for s,m,c in acc:
    g=groups.setdefault((s,c['word']),collections.OrderedDict())
    kind={'ವ್ಯಾಕರಣ':'व्याकरणम्','ನಿರ್ವಚನ':'निरुक्तिः'}.get(c['typ'],'')
    g.setdefault((kind,c['artha']),{'cid':c['id'],'kind':kind,'artha':c['artha'],'kosha_quote':c['kosha_quote'],'kosha':c['kosha']})
multi=[{'sloka':s,'word':w,'items':list(g.values())} for (s,w),g in groups.items() if len(g)>=2]
print('accepted',len(acc),'groups',len(groups),'multi',len(multi),'items in multi',sum(len(x['items']) for x in multi))
parts=[];cur=[];sz=0
for x in multi:
    t=len(json.dumps(x,ensure_ascii=False))
    if cur and sz+t>cap: parts.append(cur);cur=[];sz=0
    cur.append(x);sz+=t
if cur: parts.append(cur)
for i,p in enumerate(parts,1): json.dump(p,open(f'{outd}/part{i}.json','w',encoding='utf-8'),ensure_ascii=False)
print('syn parts',len(parts))
