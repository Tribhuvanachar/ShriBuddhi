import re,sys
f=sys.argv[1]; n0=int(sys.argv[2]); n1=int(sys.argv[3])
d=open(f,'rb').read().decode('latin1')
i=d.find('\\pard')
body=d[i:]
parts=re.split(r'\\par(?![a-z])',body)
print(len(parts))
for k,p in enumerate(parts[n0:n1],n0):
    print(k,'RAW:',p[:300].replace('\r\n',' '))
    t=re.sub(r'\\u(-?\d+) ?\??',lambda m:chr(int(m.group(1))%65536),p)
    t=re.sub(r'\\[a-z]+-?\d* ?|[{}]','',t)
    print('   TXT:',t.strip()[:150])
