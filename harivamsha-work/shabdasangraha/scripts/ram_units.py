import re,json,glob,sys,os
# usage: ram_units.py <srcdir> <kanda_no> <outdir> <chars_per_part>
src,kno,out,cap=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4])
units=[]
for f in sorted(glob.glob(src+'/sarga_*.txt')):
    sg=int(re.search(r'sarga_(\d+)',f).group(1))
    buf=[]
    for line in open(f,encoding='utf8').read().split('\n'):
        if not line.strip(): continue
        buf.append(line)
        m=re.search(r'।। %d\.%d\.([\d,\-]+) ।।\s*$'%(kno,sg),line)
        if m: units.append({'adhyaya':sg,'shloka':m.group(1),'tika':'\n'.join(buf)});buf=[]
    if buf: print('LEFTOVER',sg,len(buf))
if len(sys.argv)>6 and sys.argv[6]=='merge':
    mm={};order=[]
    for u in units:
        k=(u['adhyaya'],u['shloka'])
        if k in mm: mm[k]['tika']+='\n'+u['tika']
        else: mm[k]=u;order.append(k)
    units=[mm[k] for k in order]
import os
sk=set()
for r in os.environ.get('SKIP','').split(','):
    if r:
        a,_,b=r.partition('-');sk|=set(range(int(a),int(b or a)+1))
units=[u for u in units if u['adhyaya'] not in sk]
mn=int(sys.argv[5]) if len(sys.argv)>5 else 1
units=[u for u in units if u['adhyaya']>=mn]
parts=[];cur=[];n=0
for u in units:
    if cur and n+len(u['tika'])>cap: parts.append(cur);cur=[];n=0
    cur.append(u);n+=len(u['tika'])
if cur: parts.append(cur)
for i,p in enumerate(parts,1): json.dump(p,open(f'{out}/part{i}.json','w',encoding='utf8'),ensure_ascii=False)
print(len(units),'units',len(parts),'parts',sum(len(u['tika']) for u in units),'chars')
