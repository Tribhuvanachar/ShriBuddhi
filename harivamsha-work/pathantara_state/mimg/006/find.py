import gzip,json,sys
D='C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/mimg/006/'
p=sys.argv[1]; words=sys.argv[2:]
t=gzip.open(D+p+'_st.gz').read().decode('utf8')
pi=json.loads(gzip.open(D+p+'_pi.gz').read())
print(len(t),len(pi),pi[:2])
for w in words:
    i=0
    while True:
        i=t.find(w,i)
        if i<0: break
        b=len(t[:i].encode('utf8'))
        pg=[k for k,x in enumerate(pi) if x[0]<=i<x[1]]
        pgb=[k for k,x in enumerate(pi) if x[0]<=b<x[1]]
        print(w,'char-page',pg,'byte-page',pgb,'|',t[max(0,i-80):i+120].replace('\n',' '))
        i+=1
