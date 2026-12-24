import sys,json,gzip,urllib.parse,subprocess,os
D='C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/mimg/023/'
items={'uGFT':('uGFT_radha-bhakti-manjusha-by-gopal-das-ji-maharaj-trans.-by-dulichand-sharma-computer-craft-press','Radha Bhakti Manjusha by Gopal Das ji Maharaj Trans. by Dulichand Sharma - Computer Craft Press ',['गवामेव','गोलोको','हरिवंशोक्ते']),
'GjTE':('GjTE_shri-sadhan-dipika-of-shrimad-radha-krishna-goswami-pad-edited-by-shri-hari-das-','Shri Sadhan Dipika Of Shrimad Radha Krishna Goswami Pad Edited By Shri Hari Das Shastri - Shri Hari Das Shastri, Gada Dhar Gaur Hari Press, Vrindavan',['किलेन्द्रो','गवामिन्द्रतां'])}
for k,(iid,base,words) in items.items():
    for suf in ['_hocr_searchtext.txt.gz','_hocr_pageindex.json.gz']:
        fn=D+k+suf
        if not os.path.exists(fn) or os.path.getsize(fn)<1000:
            url='https://archive.org/download/'+iid+'/'+urllib.parse.quote(base+suf)
            for t in range(2):
                subprocess.run(['curl','-sL','-m','120','-o',fn,url])
                if os.path.exists(fn) and os.path.getsize(fn)>1000: break
    txt=gzip.open(D+k+'_hocr_searchtext.txt.gz').read()
    idx=json.load(gzip.open(D+k+'_hocr_pageindex.json.gz'))
    print(k,len(txt),len(idx),idx[:2])
    for w in words:
        b=w.encode('utf-8');p=0
        while True:
            p=txt.find(b,p)
            if p<0: break
            pg=[i for i,e in enumerate(idx) if e[0]<=p<e[1]]
            print(' ',w,p,pg,txt[max(0,p-60):p+150].decode('utf-8','replace').replace('\n',' '))
            p+=1
