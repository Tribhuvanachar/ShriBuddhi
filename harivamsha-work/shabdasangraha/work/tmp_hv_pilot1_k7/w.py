import json
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/hv_ctx/pilot/part1.json',encoding='utf8'))
idx={c['id']:v['sloka'] for v in d for c in v['cands']}
R={9:"ಪುರಾವೃತ್ತ ಕಥನವೆಂಬ ಅರ್ಥ ಇಲ್ಲಿ ಹೊಂದುತ್ತದೆ",10:"ಕಥಾಪ್ರಬಂಧ ಎಂಬ ಅರ್ಥ ಇಲ್ಲಿ ಹೊಂದುತ್ತದೆ",11:"ಪೃಥು ಮೊದಲಾದವರ ಕಥಾಪ್ರಬಂಧ ಎಂದರ್ಥ",12:"ಕಥಾಪ್ರಬಂಧ ಎಂಬ ಅರ್ಥ ಹೊಂದುತ್ತದೆ",
32:"ಪೂತನೆಯ ಮರಣ ಎಂದರ್ಥ",37:"ರಿಷ್ಟಾಸುರನ ಮರಣ ಎಂದರ್ಥ",42:"ಕೇಶಿಯ ಮರಣ ಎಂದರ್ಥ",65:"ಕಂಸನ ಮರಣ ಎಂದರ್ಥ",109:"ರುಕ್ಮಿಯ ಮರಣ ಎಂದರ್ಥ",
101:"ಶೃಗಾಲನ ಮರಣ ಎಂದರ್ಥ",104:"ಕಾಲಯವನನ ಮರಣ ಎಂದರ್ಥ",121:"ನರಕಾಸುರನ ವಧೆ ಎಂದರ್ಥ",129:"ಶಂಬರನ ಮರಣ ಎಂದರ್ಥ",134:"ಹಂಸ-ಡಿಂಭಕರ ಮರಣ ಎಂದರ್ಥ",
108:"ದ್ವಾರಕೆಯ ರಚನೆ ಎಂದರ್ಥ",114:"ಪಾವನ ಎಂಬ ಅರ್ಥ ಹೊಂದುತ್ತದೆ",115:"ಪ್ರಶಸ್ತ ಎಂಬ ಅರ್ಥ ಹೊಂದುತ್ತದೆ",117:"ಪುಣ್ಯಪ್ರದ ಎಂಬ ಅರ್ಥ ಹೊಂದುತ್ತದೆ",127:"ಮೇಧ್ಯಕನ ಮರಣ ಎಂದರ್ಥ"}
# fix: 101 belongs to 3-134-19 (गोमन्त episode shows वधः of शृगाल)
with open('C:/GitHub/Vyakhyana_shabdasangraha/work/hv_ctx/out/pilot_part1.jsonl','w',encoding='utf8') as f:
  for i,r in R.items(): f.write(json.dumps({"sloka":idx[i],"id":i,"reason":r},ensure_ascii=False)+"\n")
# verify
rows=[json.loads(l) for l in open('C:/GitHub/Vyakhyana_shabdasangraha/work/hv_ctx/out/pilot_part1.jsonl',encoding='utf8')]
bad=sum(1 for r in rows if idx.get(r['id'])!=r['sloka'])+len(rows)-len({(r['sloka'],r['id']) for r in rows})
print(len(d),len(idx),len(rows),bad)
