import json
p='../bh_pr/out/prakashika_sk02_part2.jsonl'
rows=[json.loads(l) for l in open(p,encoding='utf-8')]
for r in rows:
    if r['vakya']=='इच्छामनुसृत्य भवतीत्यनुभूरिति': r['vakya']='अनेनेच्छामनुसृत्य भवतीत्यनुभूरिति'
    elif r['shabda']=='आत्मघातः': r['vakya']='विषयसेवनाच्चात्मघात आत्मनः स्वस्य नाश इव'
    elif r['shabda'].startswith('अदीनलीला'):
        r['vakya']=r['vakya'].replace(' । तम्','');r['artha']=r['artha'].replace(' । तम्','')
    elif r['vakya'].startswith('उदानस्य गतिर्'): r['vakya']='चो'+r['vakya'][1:]
    elif r['shabda']=='अष्टाधिपत्यम्': r['vakya']='म'+'ष्टाधिपत्यान्यणिमाद्यैश्वर्याणि यस्मिंस्तं'
open(p,'w',encoding='utf-8',newline='\n').write(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
