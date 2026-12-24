import json,sys
# rows: adhyaya|shloka|type|shabda|artha|vakya[|kosha_quote|kosha]
def add(text):
    with open('../bh_pr/out/prakashika_sk02_part2.jsonl','a',encoding='utf-8',newline='\n') as f:
        for line in text.strip().split('\n'):
            p=line.split('|')
            p+=['','']
            f.write(json.dumps(dict(adhyaya=int(p[0]),shloka=int(p[1]),type=p[2],shabda=p[3],artha=p[4],kosha_quote=p[6],kosha=p[7],vakya=p[5]),ensure_ascii=False)+'\n')
