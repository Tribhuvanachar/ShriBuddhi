import json,sys,io
sys.stdout.reconfigure(encoding='utf-8')
base='C:/GitHub/Vyakhyana_shabdasangraha/work/'
d=json.load(open(base+'bh_pr/in/prakashika_sk02_part6.json',encoding='utf-8'))
out=[];bad=[]
for line in open('rows.tsv',encoding='utf-8').read().splitlines():
    i,t,s,a,v=line.split('|')
    u=d[int(i)]
    if v not in u['tika']: bad.append((i,s,v))
    q=k=''
    if t=='kosha':
        q=v.split('’')[0]; k='नाममहोदधिः'
    out.append({"adhyaya":u['adhyaya'],"shloka":u['shloka'],"type":t,"shabda":s,"artha":a,"kosha_quote":q,"kosha":k,"vakya":v})
with open(base+'bh_pr/out/prakashika_sk02_part6.jsonl','w',encoding='utf-8',newline='\n') as f:
    for r in out: f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(len(out),len(bad))
for b in bad: print(b)
