import re,json,sys,collections
T='C:/Users/Pradeep/AppData/Local/Temp/bh_bala.txt'
OUT='C:/GitHub/Vyakhyana_shabdasangraha/work/ram_bhushana_bala'
L=open(T,encoding='utf8').read().split('\n')
dm=str.maketrans('०१२३४५६७८९','0123456789')
# sarga headings
heads=[]
for i,l in enumerate(L):
    m=re.match(r'^(\S+)\s+सर्ग[:ः]\s*॥\s*([०-९]+)\s*॥\s*$',l.strip())
    if m and i>1000 and m.group(1)!='रिंशः': heads.append(i)
assert len(heads)==77,len(heads)
start=[87]+heads[1:]            # sarga1 starts at the arrow line (index 88 is line 89)
start[0]=88
end=start[1:]+[8900]
MARK=re.compile(r'(?<!सर्गः )(?<!सर्ग: )॥\s*([०-९0-9]{1,3})\s*॥')
NOISE=re.compile(r'^(={5,}|--- Pages|\[ ?p\. ?\d+\]|वा\. ?रा\.|\[ ?पा० ?\]|सर्गः ॥|\s*$)')
EXC=re.compile(r'^\S{1,8}०')   # other commentators' excerpts start with a tag like तिल० शि० तीर्थ०
units=[];stats={}
for s,(a,b) in enumerate(zip(start,end),1):
    lines=[l.strip() for l in L[a:b]]
    # block structure
    paras=[];cur=[]
    for l in lines:
        if not l or NOISE.match(l):
            if cur: paras.append(cur);cur=[]
            continue
        cur.append(l)
    if cur: paras.append(cur)
    verses=[];stream=[];items=[]  # items: ('v',n,text) ('c',text)
    for p in paras:
        txt=' '.join(p)
        if EXC.match(txt) or txt.startswith('→'): continue
        if all(len(l)<=300 and re.search(r'॥\s*[०-९0-9]{1,3}\s*॥\s*$',l) and MARK.findall(l) and (l.count('॥')>=3 or l.count(' ')/len(l)>=0.11) and not re.search(r'सर्गः\s*॥\s*[०-९0-9]+\s*॥\s*$',l) for l in p):
            for l in p:
                n=int(MARK.findall(l)[-1].translate(dm));items.append(('v',n,l))
        else: items.append(('c',txt))
    seen=[n for k,*r in items if k=='v' for n in [r[0]]]
    vset=set(seen);prev=0;buf='';out=[];lastv=0
    def flush_tail():
        global buf
        if buf.strip(): out.append((None,buf.strip()));buf=''
    for it in items:
        if it[0]=='v':
            lastv=it[1]; flush_tail(); continue
        txt=it[1];pos=0
        for m in MARK.finditer(txt):
            n=int(m.group(1).translate(dm))
            seg=buf+' '+txt[pos:m.end()] if buf else txt[pos:m.end()]
            est=False
            if prev<n<=prev+12: lab=n
            elif n<=prev: continue_mark=True; buf=seg.strip()+' ';pos=m.end();continue
            else:
                lab=prev+1;est=True
            out.append((lab,seg.strip(),est));prev=lab;buf='';pos=m.end()
        buf=(buf+' '+txt[pos:]).strip()+' ' if pos<len(txt) else buf
    flush_tail()
    k=0
    for o in out:
        if o[0] is None: continue
        units.append({'adhyaya':s,'shloka':str(o[0]),'tika':o[1],'est':o[2]})
    stats[s]=(max(vset) if vset else 0,sum(1 for o in out if o[0] is not None),sum(1 for o in out if o[0] is None),sum(1 for o in out if len(o)>2 and o[2]))
print('units',len(units),'chars',sum(len(u['tika']) for u in units))
bad=[(s,v) for s,v in stats.items() if abs(v[0]-v[1])>max(3,v[0]*0.5)]
print('sarga: (max verse,units,tails,est)');print({s:v for s,v in stats.items() if s<=12 or s in(60,77)});print('suspicious',bad)
units=[u for u in units if u['adhyaya']>=4]
cap=int(sys.argv[1]) if len(sys.argv)>1 else 33000
parts=[];cur=[];n=0
for u in units:
    if cur and n+len(u['tika'])>cap: parts.append(cur);cur=[];n=0
    cur.append(u);n+=len(u['tika'])
if cur: parts.append(cur)
for i,p in enumerate(parts,1): json.dump(p,open(f'{OUT}/part{i}.json','w',encoding='utf8'),ensure_ascii=False)
print(len(parts),'parts')
