import parse,re,json,openpyxl,difflib,glob,sys
f=glob.glob('C:/GitHub/Vyakhyana/HARIVAMSHA_BACKUPS/HARIVAMSHA_ORIGINAL_BACKUP/3.*')[0]
h,p,t=parse.load(f)
sty=[(re.search(r'\\s(\d+)',x) or [0,'-'])[1] if True else 0 for x in p]
def norm(s):
    s=re.sub(r'[०-९0-9]','',s); s=re.sub(r'[^\u0900-\u097F]','',s)
    s=re.sub(r'[।॥\u200c\u200d]','',s); s=s.replace('ं','म्').replace('ऽ','')
    return s
ws=openpyxl.load_workbook('C:/GitHub/Vyakhyana_shabdasangraha/Harivamsha_padavibhaga.xlsx',read_only=True)['ಶ್ಲೋಕವಾರು']
mula={}
for i,r in enumerate(ws.iter_rows(values_only=True)):
    if i and r[1]==3 and 1<=r[2]<=10: mula[r[0]]=r[4]
paras=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/Harivamsha_Bhavishya1-10_kathinashabdartha_v1_paras.json',encoding='utf-8'))
# rtf shlokas: s7 para (ends with number) + preceding s5 paras
start=7739; end=[k for k,x in enumerate(t) if 'भविष्यपर्वणि' in x and 'दशमोऽध्यायः' in x][0]
rs=[]
for k in range(start,end+1):
    if sty[k]=='7' and re.search(r'॥\s*[०-९]+\s*॥?\s*$',t[k]):
        j=k-1; txt=t[k]
        while j>start+1 and sty[j] in ('5','-') and k-j<4 and not t[j].endswith('॥'): txt=t[j]+' '+txt; j-=1
        rs.append((k,txt))
print('rtf shlokas',len(rs),'mula',len(mula))
keys=list(mula); pos=0; res={}; bad=0
for k,txt in rs:
    n=norm(txt); best=None
    for q in range(max(0,pos-2),min(len(keys),pos+6)):
        r=difflib.SequenceMatcher(None,n,norm(mula[keys[q]])).ratio()
        if best is None or r>best[0]: best=(r,q)
    if best[0]<0.8: bad+=1; print('LOW',k,round(best[0],2),keys[best[1]],txt[:60])
    else: res[k]=keys[best[1]]; pos=best[1]+1
print('matched',len(res),'bad',bad,'last pos',pos)
json.dump(res,open('map_b10.json','w'))
