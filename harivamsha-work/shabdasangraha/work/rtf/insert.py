import parse,re,json,glob,sys,hashlib
src=glob.glob('C:/GitHub/Vyakhyana/HARIVAMSHA_BACKUPS/HARIVAMSHA_ORIGINAL_BACKUP/3.*')[0]
out='C:/GitHub/Vyakhyana_shabdasangraha/Harivamsha_Bhavishya_bhavadipa_kathinashabdartha_COPY_v1.rtf'
raw=open(src,'rb').read().decode('latin1')
i=raw.find('\\pard'); head=raw[:i]; parts=re.split(r'\\par(?![a-z])',raw[i:])
assert head+'\\par'.join(parts)==raw
m={int(k):v for k,v in json.load(open('map_b10.json')).items()}
m[8243]='3-5-27'; m[8348]='3-7-3'
paras=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/Harivamsha_Bhavishya1-10_kathinashabdartha_v1_paras.json',encoding='utf-8'))
def enc(s):
    o=[]
    for ch in s:
        c=ord(ch)
        if ch in '\\{}': o.append('\\'+ch)
        elif c<128: o.append(ch)
        else: o.append('\\u%d ?'%(c if c<32768 else c-65536))
    return ''.join(o)
ppr=re.match(r'\s*\}(\\pard\\plain \\s8[^{]*)',parts[7762]).group(1).rstrip()
ppr=ppr.replace('\\sb57\\sa113','\\sb57\\sa113')
def mk(runs): return ' }'+ppr+'\r\n'+runs
new=[];used=0;log=[]
for k,x in enumerate(parts):
    new.append(x)
    s=m.get(k)
    if s and s in paras:
        new.append(mk('{\\f0\\fs30\\cf1 '+enc('कठिनशब्दार्थः')))
        new.append(mk('{\\fs34 '+enc(paras[s])))
        used+=1; log.append((k,s))
res=head+'\\par'.join(new)
open(out,'wb').write(res.encode('latin1'))
print('inserted',used,'of',len(paras),'size',len(res))
json.dump(log,open('insert_log.json','w'))
