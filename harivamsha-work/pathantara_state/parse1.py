import re,json,glob
D='C:/GitHub/Vyakhyana/HARIVAMSHA/KOSHA_ULLEKHA/'
cites={}  # rid -> dict
chunks=[]
for f in sorted(glob.glob('C:/Users/Pradeep/AppData/Local/Temp/claude/s/367189710694/scratchpad/full_in/chunk*.json')):
    for it in json.load(open(f,encoding='utf8')):
        for c in it['cites']:
            cites.setdefault(c['rid'],{}).update(c); cites[c['rid']]['ref']=it['ref']; cites[c['rid']]['loc']=it['loc']; cites[c['rid']]['our_text']=it['our_text']
print('full_in cites',len(cites))
groups=[]
for fn in ['bhaga1','bhaga1b','bhaga2']:
    t=open(D+f'harivamsha_samuhika_tippani_{fn}.md',encoding='utf8').read()
    parts=re.split(r'(?m)^## ',t)[1:]
    for p in parts:
        head,_,body=p.partition('\n')
        rd={}
        lines=body.split('\n')
        cur=None
        for ln in lines:
            m=re.match(r'- ಉಲ್ಲೇಖ (\d+) \((.*?)\): (.*)',ln)
            if m:
                cur=int(m.group(1)); rd[cur]={'label':m.group(2),'orig':m.group(3),'fix':None,'fixsrc':None}; continue
            m=re.match(r'\s+- ✔ (.*?ಪಾಠ[^:]*): (.*)',ln)
            if m and cur is not None:
                fx=m.group(2); fx=re.sub(r'\s*_\(ಟಿಪ್ಪಣಿ:.*\)_\s*$','',fx)
                rd[cur]['fix']=fx; rd[cur]['fixsrc']='img' if 'ಪುಟಚಿತ್ರದಿಂದ' in m.group(1) else 'txt'
        groups.append({'file':fn,'head':head,'body':body,'rd':rd})
print('groups',len(groups))
allr=[r for g in groups for r in g['rd']]
print('quotes',len(allr),'unique',len(set(allr)),'notin full_in',len([r for r in set(allr) if r not in cites]))
json.dump({'groups':groups,'cites':{str(k):v for k,v in cites.items()}},open('parsed1.json','w'),ensure_ascii=False)
# certainty
cert=unc=0
for g in groups:
    for r,d in g['rd'].items():
        fin=d['fix'] if d['fix'] else d['orig']
        d['final']=fin
        if '[?]' in fin: unc+=1
        else: cert+=1
print('certain',cert,'uncertain',unc)
