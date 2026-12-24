import json,sys,gzip,subprocess,urllib.parse,os,bisect
item=sys.argv[1]; keys=sys.argv[2:]
T='C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/vimg/03/_tmp/'
def get(url,fn):
    p=T+fn
    if not os.path.exists(p) or os.path.getsize(p)<200:
        subprocess.run(['curl','-sL','-o',p,url],check=True)
    return open(p,'rb').read()
m=json.loads(get('https://archive.org/metadata/'+item,item[:40]+'_meta.json'))
st=[f['name'] for f in m['files'] if f['name'].endswith('_hocr_searchtext.txt.gz')][0]
pi=[f['name'] for f in m['files'] if f['name'].endswith('_hocr_pageindex.json.gz')][0]
txt=gzip.decompress(get('https://archive.org/download/%s/%s'%(item,urllib.parse.quote(st)),item[:40]+'_st.gz')).decode('utf-8','replace')
idx=json.loads(gzip.decompress(get('https://archive.org/download/%s/%s'%(item,urllib.parse.quote(pi)),item[:40]+'_pi.gz')))
starts=[x[0] for x in idx]
print('pages',len(idx),'chars',len(txt))
for k in keys:
    i=0;c=0
    while True:
        i=txt.find(k,i)
        if i<0 or c>25: break
        pg=bisect.bisect_right(starts,i)-1
        print(k,'-> n%d'%pg, '|', txt[max(0,i-60):i+100].replace('\n',' '))
        i+=1;c+=1
