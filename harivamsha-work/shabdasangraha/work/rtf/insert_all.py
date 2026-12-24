import parse,re,json,glob,openpyxl
base='C:/GitHub/Vyakhyana_shabdasangraha/'
P={}
for f in ('Harivamsha_Bhavishya1-10_kathinashabdartha_v1_paras.json','Harivamsha_Bhavishya11-135_kathinashabdartha_v1_paras.json'):
    P.update(json.load(open(base+f,encoding='utf-8')))
exec(open('match_all.py',encoding='utf-8').read().split("keys=list(mula)")[0].split("ws=")[0])
ws=openpyxl.load_workbook(base+'Harivamsha_padavibhaga.xlsx',read_only=True)['ಶ್ಲೋಕವಾರು']
mula={r[0]:r[4] for i,r in enumerate(ws.iter_rows(values_only=True)) if i and r[1]==3}
def norm(s):
    s=re.sub(r'[०-९0-9]','',s or ''); s=re.sub(r'[^ऀ-ॿ]','',s)
    s=re.sub(r'[।॥‌‍]','',s); return s.replace('ं','म्').replace('ऽ','')
srcs={n:glob.glob('C:/GitHub/Vyakhyana/HARIVAMSHA_BACKUPS/HARIVAMSHA_ORIGINAL_BACKUP/%d*.rtf'%n)[0] for n in (3,4)}
docs={n:parse.load(srcs[n]) for n in (3,4)}
maps={n:{int(k):v for k,v in json.load(open(f'map_all_{n}.json')).items()} for n in (3,4)}
maps[3][8243]='3-5-27'; maps[3][8348]='3-7-3'
done=set(maps[3].values())|set(maps[4].values()); extra=[]
for s in P:
    if s in done: continue
    w=norm(mula[s])[:16]; hit=[]
    for n in (3,4):
        h,p,t=docs[n]
        hit+=[(n,k) for k,x in enumerate(t) if (n==4 or k>=7739) and w and w in norm(x)]
    if len(hit)==1 and hit[0][1] not in maps[hit[0][0]]: maps[hit[0][0]][hit[0][1]]=s; extra.append(s)
def enc(s):
    o=[]
    for ch in s:
        c=ord(ch)
        if ch in '\\{}': o.append('\\'+ch)
        elif c<128: o.append(ch)
        else: o.append('\\u%d ?'%(c if c<32768 else c-65536))
    return ''.join(o)
placed=set()
for n in (3,4):
    raw=open(srcs[n],'rb').read().decode('latin1'); i=raw.find('\\pard'); head=raw[:i]; parts=re.split(r'\\par(?![a-z])',raw[i:])
    ppr=next(m.group(1).rstrip() for m in (re.match(r'\s*\}(\\pard\\plain \\s8[^{]*)',x) for x in parts) if m)
    mk=lambda runs:' }'+ppr+'\r\n'+runs
    new=[];ins=0;added=set()
    for k,x in enumerate(parts):
        new.append(x); s=maps[n].get(k)
        if s and s in P:
            added.update({len(new),len(new)+1})
            new.append(mk('{\\f0\\fs30\\cf1 '+enc('कठिनशब्दार्थः'))); new.append(mk('{\\fs34 '+enc(P[s]))); placed.add(s); ins+=1
    res=head+'\\par'.join(new)
    out=base+f'Harivamsha_Bhavishya_file{n}_kathinashabdartha_COPY_v2.rtf'
    open(out,'wb').write(res.encode('latin1'))
    rest=[x for j,x in enumerate(new) if j not in added]
    print('file',n,'inserted',ins,'original unchanged',head+'\\par'.join(rest)==raw,'braces',res.count('{')-res.count('}')-(raw.count('{')-raw.count('}')))
miss=[s for s in P if s not in placed]
print('paras',len(P),'placed',len(placed),'extra',len(extra),'not placed',miss)
