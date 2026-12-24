import json,glob,re,collections,sys,openpyxl,docx
# usage: hv_final.py <partsdir> <ctxprefix> <synprefix> <nsynparts> <synpartsdir> <outbase> <title> <parva> <a0> <a1>
d,pre,spre,nsyn,sd,outbase,title,parva,a0,a1=sys.argv[1:11]; nsyn=int(nsyn); parva=int(parva);a0=int(a0);a1=int(a1)
P={1:'आदि',2:'सभा',3:'वन',4:'विराट',5:'उद्योग',6:'भीष्म',7:'द्रोण',8:'कर्ण',9:'शल्य',10:'सौप्तिक',11:'स्त्री',12:'शान्ति',13:'अनुशासन',14:'आश्वमेधिक',15:'आश्रमवासिक',16:'मौसल',17:'महाप्रस्थानिक',18:'स्वर्गारोहण'}
K={1:'बालकाण्डम्',2:'अयोध्याकाण्डम्',3:'अरण्यकाण्डम्',4:'किष्किन्धाकाण्डम्',5:'सुन्दरकाण्डम्'}
def loc(ref):
    m=re.match(r'(MBh-नीलकण्ठ|रामायण-तिलक|रामायण-भूषण) (\d+)-(\d+)-(.+)',ref); s,a,b,c=m.groups(); a=int(a)
    if s.startswith('MBh'): return 'महाभारतम् — '+P[a]+f'पर्व — नीलकण्ठीयम् {a}-{b}-{c}'
    return 'रामायणम् — '+K[a]+(' — तिलकम् ' if 'तिलक' in s else ' — भूषणम् ')+f'{a}-{b}-{c}'
# accepted candidates with reason
acc=[]
for pf in sorted(glob.glob(f'{d}/part*.json'),key=lambda p:int(re.findall(r'part(\d+)',p)[0])):
    n=re.findall(r'part(\d+)',pf)[0]; idx={}
    for u in json.load(open(pf,encoding='utf-8')):
        for c in u['cands']: idx[c['id']]=(u,c)
    for l in open(f'work/hv_ctx/out/{pre}_part{n}.jsonl',encoding='utf-8'):
        if l.strip():
            r=json.loads(l); u,c=idx[r['id']]; acc.append((u['sloka'],u['mula'],c,r['reason']))
keepset=None
keepset={}   # (sloka,word) -> set of cids kept
for i in range(1,nsyn+1):
    for l in open(f'work/hv_ctx/out/{spre}_part{i}.jsonl',encoding='utf-8'):
        if l.strip():
            r=json.loads(l); keepset[(r['sloka'],r['word'])]=set(r['keep'])
# all shlokas in range
allsl=collections.OrderedDict()
ws=openpyxl.load_workbook('Harivamsha_padavibhaga.xlsx',read_only=True)['ಶ್ಲೋಕವಾರು']
for i,r in enumerate(ws.iter_rows(values_only=True)):
    if i and r[1]==parva and a0<=r[2]<=a1: allsl[r[0]]=r[4]
groups=collections.OrderedDict()
for s,m,c,why in acc:
    kind={'ವ್ಯಾಕರಣ':'व्याकरणम्','ನಿರ್ವಚನ':'निरुक्तिः'}.get(c['typ'],'')
    g=groups.setdefault(s,collections.OrderedDict()).setdefault(c['word'],collections.OrderedDict())
    it=g.setdefault((kind,c['artha']),{'cid':c['id'],'kind':kind,'artha':c['artha'],'cites':{},'rows':[]})
    if c['kosha_quote']:
        q=c['kosha_quote']; key=re.sub(r"[\s'’‘\"“”]","",q)
        cur=it['cites'].get(key)
        if cur is None or (not cur[1] and c['kosha']): it['cites'][key]=(q,c['kosha'] or '')
    it['rows'].append((c,why))
def fmt(cites): return '; '.join(f"{q} इति {n}" if n else q for q,n in sorted(cites.values()))
STOP2=set('स्वयम् किञ्चन किंचन कश्चन कश्चित् किञ्चित् किंचित् सर्वदा सदा सम्यक् यत्र तत्र अत्र कुत्र सर्वत्र नूनम् एवम् इत्थम् तथा यथा भूयः पुनः शनैः अलम् अन्यथा सर्वथा सह विना ऋते'.split())
def nt(a): return re.sub(r'म्(?=\s|$)','ं',a).replace(' ','')
def entry(w,items):
    first=items[0]; rest=items[1:]
    ft=first['artha'].split()[0]
    def strip(a):
        t=a.split(); return ' '.join(t[1:]) if len(t)>1 and re.sub(r'म्$','ं',t[0])==re.sub(r'म्$','ं',ft) else a
    mid=[x for x in rest if not x['cites']]; kos=[x for x in rest if x['cites']]
    txt=first['artha']+((' ('+fmt(first['cites'])+')') if first['cites'] else '')
    seg=[txt]; prev=nt(first['artha'])+''.join(nt(x['artha']) for x in mid)
    alts=[strip(x['artha']) for x in mid]; quotes=[]
    for x in kos:
        if nt(x['artha']).rstrip('ं') not in prev: alts.append(x['artha'])
        quotes.append(fmt(x['cites'])); prev+=nt(x['artha'])
    if alts: seg.append(', '.join(alts)+' इति वा')
    out=[];seenq=set()
    for qs in quotes:
        for part in qs.split('; '):
            k=re.sub(r"[\s'’‘\"“”]|इति.*$","",part)
            if k in seenq: continue
            seenq.add(k); out.append(part)
    seg+=out
    return f'{w} — '+'; '.join(seg)
def grp(x): return 2 if x['cites'] else (1 if x['kind']=='निरुक्तिः' else (1.5 if x['kind'] else 0))
d1=docx.Document(); d1.add_heading(title,1)
d2=docx.Document(); d2.add_heading(title+' — आकरसहितम् (परीक्षार्थम्)',1)
wbx=openpyxl.Workbook(); wx=wbx.active; wx.title='ಉಲ್ಲೇಖ'
wx.append(['ಹರಿವಂಶ ಪರ್ವ-ಅಧ್ಯಾಯ-ಶ್ಲೋಕ','ಹರಿವಂಶದ ಪದ','ನೀಡಿದ ಅರ್ಥ / ವ್ಯಾಕರಣ / ನಿರುಕ್ತಿ','ಬಗೆ','ಕೋಶ ಉದ್ಧರಣೆ','ಕೋಶ','ವ್ಯಾಖ್ಯಾನದ ವಾಕ್ಯ (ಮೂಲ)','ವ್ಯಾಖ್ಯಾನ ಮತ್ತು ಸ್ಥಳ','ಹರಿವಂಶ ಪ್ರಸಂಗಕ್ಕೆ ಹೊಂದುವ ಕಾರಣ','ಓದುವ ಕಡತದಲ್ಲಿ ಬಳಕೆ'])
bad=0;nsl=0;nent=0;nwords=0;paras={}
for s,mula in allsl.items():
    d1.add_paragraph().add_run(mula).bold=True
    if s not in groups: continue
    nsl+=1
    chunks=[];akara=[]
    for w,g in groups[s].items():
        if w in STOP2: continue
        items=[x for x in g.values() if x['artha'].strip() not in ('अव्ययम्','अव्ययः','सर्वनाम','सर्वनामशब्दः')]
        if not items: continue
        ks=keepset.get((s,w))
        kept=[x for x in items if ks is None or x['cid'] in ks] if len(items)>=2 else items
        if not kept: kept=items[:1]; bad+=1
        kept.sort(key=grp)   # stable
        nk=[]
        for x in kept:
            if (not x['cites']) and any(y is not x and not y['cites'] and y['kind']==x['kind'] and nt(x['artha']).rstrip('ं') in nt(y['artha']) and len(nt(y['artha']))>len(nt(x['artha'])) for y in kept): continue
            nk.append(x)
        kept=nk
        chunks.append(entry(w,kept)); nwords+=1
        kc={x['cid'] for x in kept}
        for x in items:
            used=x['cid'] in kc
            for c,why in x['rows']:
                for ref in c['refs']:
                    wx.append([s,w,c['artha'],c['typ'],c['kosha_quote'],c['kosha'],c['vakya'],loc(ref),why,'ಬಳಸಿದೆ' if used else 'ಸಮಾನಾರ್ಥವಾದ್ದರಿಂದ ಬಿಟ್ಟಿದೆ'])
            if used: akara.append((w,x))
    d1.add_paragraph().add_run('कठिनशब्दार्थः').bold=True
    para=' | '.join(chunks); paras[s]=para; d1.add_paragraph(para); d1.add_paragraph('')
    # automatic check: >=2 meanings (';' segments) must contain 'इति वा' unless 2nd seg is a quote
    for e in chunks:
        segs=e.split(' — ',1)[1].split('; ')
        if len(segs)>1 and not segs[1].startswith("'") and 'इति वा' not in e: bad+=1; print('CHECK FAIL',s,e)
    d2.add_paragraph().add_run(f'[{s}]  '+mula).bold=True
    d2.add_paragraph().add_run('कठिनशब्दार्थः').bold=True
    d2.add_paragraph(para)
    d2.add_paragraph().add_run('आकराः — कुतः कुतः गृहीतम् (परीक्षार्थम्)').bold=True
    for w,x in akara:
        d2.add_paragraph(f"• {w} — {x['artha']}"+(' ('+fmt(x['cites'])+')' if x['cites'] else ''))
        seen=set()
        for c,why in x['rows']:
            for ref in c['refs']:
                k=(c['vakya'],ref)
                if k in seen: continue
                seen.add(k); d2.add_paragraph('   “'+c['vakya']+'”  — '+loc(ref))
    d2.add_paragraph('')
d1.save(outbase+'.docx'); d2.save(outbase+'_akara.docx'); wbx.save(outbase+'_ullekha.xlsx')
json.dump(paras,open(outbase+'_paras.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
print('shlokas',len(allsl),'with content',nsl,'words',nwords,'problems',bad)
