p='../bh_pr/out/prakashika_sk02_part4.jsonl'
import json
seen=set();out=[]
for l in open(p,encoding='utf-8'):
    r=json.loads(l);k=(r['adhyaya'],r['shloka'],r['shabda'],r['artha'])
    if k not in seen: seen.add(k);out.append(l)
open(p,'w',encoding='utf-8',newline='\n').write(''.join(out))
