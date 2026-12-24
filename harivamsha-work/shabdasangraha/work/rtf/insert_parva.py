# usage: insert_parva.py <fileno> <parva> <paras.json> <outpath>
import sys,re,json,glob,difflib,openpyxl
sys.path.insert(0,'work/rtf'); import parse
n,parva=int(sys.argv[1]),int(sys.argv[2]); P=json.load(open(sys.argv[3],encoding='utf-8')); out=sys.argv[4]
END,BACK,CS={1:(('5','-'),('4','5','-'),'6'),2:(('7','-'),('5','-'),'8'),3:(('7','-'),('5','-'),'8')}[n]
ws=openpyxl.load_workbook('Harivamsha_padavibhaga.xlsx',read_only=True)['ಶ್ಲೋಕವಾರು']
mula={r[0]:r[4] for i,r in enumerate(ws.iter_rows(values_only=True)) if i and r[1]==parva}
def norm(s):
    s=re.sub(r'[०-९0-9]','',s or ''); s=re.sub(r'[^ऀ-ॿ]','',s)
    return re.sub(r'[।॥‌‍]','',s).replace('ं','म्').replace('ऽ','')
keys=list(mula); nm=[norm(mula[k]) for k in keys]
src=glob.glob('C:/GitHub/Vyakhyana/HARIVAMSHA_BACKUPS/HARIVAMSHA_ORIGINAL_BACKUP/%d*.rtf'%n)[0]
LIMIT=10**9
if n==3:
    src='Harivamsha_Bhavishya_file3_kathinashabdartha_COPY_v2.rtf'; LIMIT=7739
    P={k:v for k,v in P.items() if int(k.split('-')[1])>=70}
h,p,t=parse.load(src)
p,t=p,t
sty=[(re.search(r'\\s(\d+)',x) or [0,'-'])[1] for x in p]
res={};used=set();pos=0;low=[]
for k in range(min(len(p),LIMIT)):
    if not (sty[k] in END and re.search(r'॥\s*[०-९]+\s*[abAB]?\s*॥?\s*$',t[k])): continue
    j=k-1; txt=t[k]
    while j>=0 and sty[j] in BACK and k-j<4 and not re.search(r'॥\s*([०-९]+\s*॥)?\s*$',t[j]): txt=t[j]+' '+txt; j-=1
    q_=norm(txt)
    def best(a,b):
        r_=None
        for q in range(max(0,a),min(len(keys),b)):
            if q in used: continue
            sm=difflib.SequenceMatcher(None,q_,nm[q])
            if r_ and sm.quick_ratio()<r_[0]: continue
            r=sm.ratio()
            if r_ is None or r>r_[0]: r_=(r,q)
        return r_
    b=best(pos-5,pos+15)
    if b is None or b[0]<0.8: b=best(0,len(keys))
    if b and b[0]>=0.75: res[k]=keys[b[1]]; used.add(b[1]); pos=b[1]+1
    else: low.append(k)
done=set(res.values()); extra=0
for s in P:
    if s in done: continue
    w=norm(mula[s])[-24:]
    hit=[k for k,x in enumerate(t) if k<LIMIT and sty[k] in END and w and w in norm(x)]
    if len(hit)==1 and hit[0] not in res: res[hit[0]]=s; extra+=1
def enc(s):
    o=[]
    for ch in s:
        c=ord(ch)
        if ch in '\\{}': o.append('\\'+ch)
        elif c<128: o.append(ch)
        else: o.append('\\u%d ?'%(c if c<32768 else c-65536))
    return ''.join(o)
raw=open(src,'rb').read().decode('latin1'); i=raw.find('\\pard'); head=raw[:i]; parts=re.split(r'\\par(?![a-z])',raw[i:])
ppr=next(m.group(1).rstrip() for m in (re.match(r'\s*\}(\\pard\\plain \\s%s(?!\d)[^{]*)'%CS,x) for x in parts) if m)
mk=lambda runs:' }'+ppr+'\r\n'+runs
new=[];added=set();placed=set()
for k,x in enumerate(parts):
    new.append(x); s=res.get(k)
    if s and s in P:
        added.update({len(new),len(new)+1})
        new.append(mk('{\\f0\\fs30\\cf1 '+enc('कठिनशब्दार्थः'))); new.append(mk('{\\fs34 '+enc(P[s]))); placed.add(s)
r=head+'\\par'.join(new); open(out,'wb').write(r.encode('latin1'))
rest=[x for j,x in enumerate(new) if j not in added]
miss=[s for s in P if s not in placed]
json.dump({'not_placed':miss},open(out+'.missing.json','w'))
print('file',n,'mula',len(mula),'matched verses',len(res),'extra',extra,'paras',len(P),'placed',len(placed),'not placed',len(miss),miss[:25],'low',len(low))
print('original unchanged',head+'\\par'.join(rest)==raw,'braces',r.count('{')-r.count('}')-(raw.count('{')-raw.count('}')))
