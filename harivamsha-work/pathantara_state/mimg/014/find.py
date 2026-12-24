import sys,json,gzip,urllib.parse,subprocess
ID=sys.argv[1]; words=sys.argv[2:]
P='C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/mimg/014/'
def get(url,dst):
    for i in range(2):
        r=subprocess.run(['curl','-sL','-m','100','-o',dst,url])
        if r.returncode==0: return True
    return False
get('https://archive.org/metadata/%s/files'%ID,P+'meta.json')
fs=[f['name'] for f in json.load(open(P+'meta.json',encoding='utf-8'))['result']]
st=[f for f in fs if f.endswith('_hocr_searchtext.txt.gz')][0]; pi=[f for f in fs if f.endswith('_hocr_pageindex.json.gz')][0]
tag=ID[:6]
get('https://archive.org/download/%s/%s'%(ID,urllib.parse.quote(st)),P+tag+'_st.gz')
get('https://archive.org/download/%s/%s'%(ID,urllib.parse.quote(pi)),P+tag+'_pi.gz')
raw=gzip.open(P+tag+'_st.gz').read(); idx=json.load(gzip.open(P+tag+'_pi.gz'))
print(len(raw),len(idx),idx[:3])
for w in words:
    b=w.encode('utf-8'); pos=0
    while True:
        i=raw.find(b,pos)
        if i<0: break
        pg=[k for k,e in enumerate(idx) if e[0]<=i<e[1]]
        print(w,i,pg, raw[max(0,i-150):i+250].decode('utf-8','replace').replace('\n',' '))
        pos=i+1
