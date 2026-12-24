# compact candidate parts: dedupe identical meanings per word, one-line-per-word text for agents
import json,re,sys
raw,dst=sys.argv[1],sys.argv[2]
units=json.load(open(f'{raw}/part1.json',encoding='utf-8'))
def key(a): return re.sub(r'म्(?=\s|$)','ं',a or '').replace(' ','')
def short(s,n): s=' '.join((s or '').split()); return s if len(s)<=n else s[:n]+'…'
parts=[];cur=[];txt=[];sz=0;n=0
for u in units:
    words={}
    for c in u['cands']:
        d=words.setdefault(c['word'],{})
        k=key(c['artha'])
        if k not in d or (c['kosha_quote'] and not d[k]['kosha_quote']): d[k]=c
    keep=[]; lines=['@%s  %s'%(u['sloka'],' '.join(u['mula'].split()))]
    for w,d in words.items():
        cs=sorted(d.values(),key=lambda c:(not c['kosha_quote'],-len(c['refs'])))[:10]
        keep+=cs
        lines.append(' '+w+': '+' ; '.join('%d)%s'%(c['id'],short(c['artha'] or '',90))+('' if c['typ']=='ಅರ್ಥ' else '{%s}'%c['typ'])+(' «%s»'%short(c['vakya'],60) if len(c['vakya'] or '')>len(c['artha'] or '')+len(w)+12 else '') for c in cs))
    n+=len(keep); u['cands']=keep
    t='\n'.join(lines)
    if cur and sz+len(t)>45000: parts.append((cur,txt));cur=[];txt=[];sz=0
    cur.append(u);txt.append(t);sz+=len(t)
parts.append((cur,txt))
for i,(c,t) in enumerate(parts,1):
    json.dump(c,open(f'{dst}/part{i}.json','w',encoding='utf-8'),ensure_ascii=False)
    open(f'{dst}/part{i}.txt','w',encoding='utf-8').write('\n'.join(t)+'\n')
print('cands',n,'parts',len(parts),'chars',sum(len('\n'.join(t)) for _,t in parts))
