import parse,re,json,openpyxl,difflib,glob
ws=openpyxl.load_workbook('C:/GitHub/Vyakhyana_shabdasangraha/Harivamsha_padavibhaga.xlsx',read_only=True)['ಶ್ಲೋಕವಾರು']
mula={}
for i,r in enumerate(ws.iter_rows(values_only=True)):
    if i and r[1]==3: mula[r[0]]=r[4]
def norm(s):
    s=re.sub(r'[०-९0-9]','',s or ''); s=re.sub(r'[^ऀ-ॿ]','',s)
    s=re.sub(r'[।॥‌‍]','',s); return s.replace('ं','म्').replace('ऽ','')
keys=list(mula); nm=[norm(mula[k]) for k in keys]
pos=0; out={}; used=set()
for fn,start in ((3,7739),(4,0)):
    f=glob.glob('C:/GitHub/Vyakhyana/HARIVAMSHA_BACKUPS/HARIVAMSHA_ORIGINAL_BACKUP/%d*.rtf'%fn)[0]
    h,p,t=parse.load(f)
    sty=[(re.search(r'\\s(\d+)',x) or [0,'-'])[1] for x in p]
    res={}; low=[]
    for k in range(start,len(p)):
        if not (sty[k]=='7' and re.search(r'॥\s*[०-९]+\s*[abAB]?\s*॥?\s*$',t[k])): continue
        j=k-1; txt=t[k]
        while j>start and sty[j] in ('5','-') and k-j<4 and not t[j].endswith('॥'): txt=t[j]+' '+txt; j-=1
        n=norm(txt)
        def best_in(a,b):
            b_=None
            for q in range(max(0,a),min(len(keys),b)):
                if q in used: continue
                sm=difflib.SequenceMatcher(None,n,nm[q])
                if b_ and sm.quick_ratio()<b_[0]: continue
                r=sm.ratio()
                if b_ is None or r>b_[0]: b_=(r,q)
            return b_
        b=best_in(pos-5,pos+15)
        if b is None or b[0]<0.8: b=best_in(0,len(keys))
        if b and b[0]>=0.75: res[k]=keys[b[1]]; used.add(b[1]); pos=b[1]+1
        else: low.append((k,round(b[0],2) if b else None,txt[:60]))
    json.dump(res,open(f'map_all_{fn}.json','w'))
    print('file',fn,'matched',len(res),'low',len(low))
    for x in low[:8]: print(x)
un=[k for i,k in enumerate(keys) if i not in used]
print('mula',len(keys),'unmatched',len(un),un[:20])
json.dump(un,open('unmatched.json','w'))
