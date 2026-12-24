import re,sys
def load(f):
    d=open(f,'rb').read().decode('latin1')
    i=d.find('\\pard'); head=d[:i]; body=d[i:]
    parts=re.split(r'\\par(?![a-z])',body)
    def txt(p):
        t=re.sub(r'\\u(-?\d+) ?\??',lambda m:chr(int(m.group(1))%65536),p)
        t=re.sub(r"\\'[0-9a-f]{2}",'',t)
        t=re.sub(r'\\[a-z]+-?\d* ?|[{}*]','',t)
        return re.sub(r'\s+',' ',t).strip()
    return head,parts,[txt(p) for p in parts]
if __name__=='__main__':
    h,p,t=load(sys.argv[1])
    for k,x in enumerate(t):
        if 'पर्वणि' in x or re.search(r'-[०-९]{3}$',x): print(k,x[:100])
