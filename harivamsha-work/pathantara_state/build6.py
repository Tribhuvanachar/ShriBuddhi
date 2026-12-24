import json,re,glob
pp=json.load(open('parsed1.json',encoding='utf8')); c={int(k):v for k,v in pp['cites'].items()}
F=json.load(open('final3.json',encoding='utf8'))
t=open('C:/Users/Pradeep/AppData/Local/Temp/claude/s/367189710694/scratchpad/bib_backup_before_nonhv.md',encoding='utf8').read()
link={};book=None
for blk in re.split(r'(?m)^(?=## |\*\*\d+\.\*\* )',t):
    m=re.search(r'archive\.org/details/([^)\s\]/?]+)',blk)
    if blk.startswith('## '): book=m.group(1) if m else None; continue
    m=re.match(r'\*\*(\d+)\.\*\*',blk)
    if m:
        pg=re.search(r'/page/n(\d+)/',blk)
        link[int(m.group(1))]=(f'https://archive.org/details/{book}/page/n{pg.group(1)}/mode/1up' if pg and book else (f'https://archive.org/details/{book}' if book else ''))
oldp={}
for f in sorted(glob.glob('out[0-9]*.json')):
    for e in json.load(open(f,encoding='utf8')): oldp[e['id']]=e['para']
newp={}
for f in sorted(glob.glob('outc*.json')):
    for e in json.load(open(f,encoding='utf8')): newp[e['id']]=e['para']
items=[];nolink=0
for g in F:
    oc=[o for o in g['occs'] if o['certain']]
    if not oc: continue
    para=newp.get(g['id']) or oldp.get(g['old_ids'][0])
    L=[]
    for o in oc:
        r=o['rep']; x=c[r]; lk=link.get(r,'')
        if '/page/n' not in lk: nolink+=1
        L.append({'rid':r,'title':o['books'][0],'other_titles':o['books'][1:4],'page':x['page'],'link':lk,'reading':o['reading'],
                  'before':x['pre'][-200:],'after':x['post'][:120]})
    items.append({'id':g['id'],'loc':g['loc'] or 'ಸ್ಥಳ ತಿಳಿಯಲಿಲ್ಲ','our_text':g['our_text'].strip()[:300],'para':para,'occ':L})
batches=[];cur=[];n=0
for it in items:
    if n+len(it['occ'])>26 and cur: batches.append(cur);cur=[];n=0
    cur.append(it); n+=len(it['occ'])
if cur: batches.append(cur)
for i,b in enumerate(batches): json.dump(b,open(f'ver{i:02d}.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
print(len(items),len(batches),'nolink',nolink,[sum(len(x['occ']) for x in b) for b in batches][:10])
