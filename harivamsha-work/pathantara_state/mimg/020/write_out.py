import json
B='C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/'
d=json.load(open(B+'mv020.json',encoding='utf-8'))
p1=("ಈ ಶ್ಲೋಕ «भक्ष्यं भोज्यं च पेयं च तत्सर्वमुपनीयताम् । भाजनानि च मांसस्य न्यस्यन्तामोदनस्य च । त्रिरात्रं चैव संदोहः सर्वघोषस्य गृह्यताम् ॥» (ವಿಷ್ಣುಪರ್ವ, ಅಧ್ಯಾಯ 31 (ಕ್ರಮಸಂಖ್ಯೆ 60), ಶ್ಲೋಕ 12) ವನ್ನು ಈ ಗ್ರಂಥದಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: "
"ಶ್ರೀಮದ್ಭಾಗವತ ದಶಮಸ್ಕಂಧ ಪೂರ್ವಾರ್ಧದ (ಅಧ್ಯಾಯ 24, ಶ್ಲೋಕ 26) ಮೇಲಿನ ಶ್ರೀಜೀವಗೋಸ್ವಾಮಿಗಳ ವೈಷ್ಣವತೋಷಿಣೀ ವ್ಯಾಖ್ಯಾನ – ಯಜ್ಞಕ್ಕೆ ಬೇಕಾದ ಪಾಕ ಮೊದಲಾದ ಸಿದ್ಧತೆಗಳನ್ನು ಹೇಳುವ “ಪಚ್ಯಂತಾಮ್” ಶ್ಲೋಕಗಳ ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ, “ಸರ್ವದೋಹ”ದ ವಿವರಣೆಗಾಗಿ “ಯಥಾ ಹರಿವಂಶೇ” ಎಂದು ಹೇಳಿ ಉದ್ಧರಿಸಲಾಗಿದೆ. ಇಲ್ಲಿ “ತ್ರಿರಾತ್ರಂ ಚೈವ ಸಂದೋಹಃ ಸರ್ವಘೋಷಸ್ಯ ಗೃಹ್ಯತಾಮ್” ಎಂಬ ಕೊನೆಯ ಅರ್ಧ ಮಾತ್ರ ಉದ್ಧೃತವಾಗಿದೆ.")
p2=("ಈ ಶ್ಲೋಕ «अहं वः प्रथमो देवः सर्वकामकरः शिवः । मम प्रभावाच्च गवामयुतान्येव भोक्ष्यथ ॥» (ವಿಷ್ಣುಪರ್ವ, ಅಧ್ಯಾಯ 31 (ಕ್ರಮಸಂಖ್ಯೆ 60), ಶ್ಲೋಕ 25) ವನ್ನು ಈ ಗ್ರಂಥದಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: "
"ಶ್ರೀಮದ್ಭಾಗವತ ದಶಮಸ್ಕಂಧ ಪೂರ್ವಾರ್ಧದ (ಅಧ್ಯಾಯ 24, ಶ್ಲೋಕ 37) ಮೇಲಿನ ಶ್ರೀಜೀವಗೋಸ್ವಾಮಿಗಳ ವೈಷ್ಣವತೋಷಿಣೀ ವ್ಯಾಖ್ಯಾನ – ಗೋಪರು ಮಾಡಿದ ನಮಸ್ಕಾರದ ವಿವರಣೆಯ ನಂತರ, ಬೃಹನ್ಮೂರ್ತಿಯು ಅವರಿಗೆ ನೀಡಿದ ಆದೇಶವನ್ನು ತೋರಿಸಲು “ಶ್ರೀಹರಿವಂಶೇ” ಎಂದು ಹೇಳಿ, “ಅದ್ಯ ಪ್ರಭೃತಿ…” ಎಂಬಲ್ಲಿಂದ “ಏವಂ ಮಮ ಪರಾ ಪ್ರೀತಿರ್ಭವಿಷ್ಯತಿ ನ ಸಂಶಯಃ” ಎಂಬಲ್ಲಿಯವರೆಗಿನ ಶ್ಲೋಕಗಳೊಂದಿಗೆ ಉದ್ಧರಿಸಲಾಗಿದೆ. ಪಾಠ: “सर्वकामकरः शुभः”, “गवाममृतान्येव”.")
out=[
 {"id":d[0]["id"],"para":p1,"occ":[{"rid":1878,"status":"ok","reading":d[0]["occ"][0]["reading"],"link":d[0]["occ"][0]["link"],"link_changed":False,"printed_page":"966","hv_named":True,
   "note":"Attribution «यथा हरिवंशे» is printed just before the quotation (outside the reading). The quotation is in Jiva Gosvami's Vaishnavatoshini (on Bhagavata 10.24.26) in a multi-commentary Bhagavata edition; only this half-verse is quoted."}]},
 {"id":d[1]["id"],"para":p2,"occ":[{"rid":1339,"status":"ok","reading":d[1]["occ"][0]["reading"],"link":d[1]["occ"][0]["link"],"link_changed":False,"printed_page":"982","hv_named":True,
   "note":"Attribution «श्रीहरिवंशे—» is printed just before the quotation (outside the reading). The quotation is in Jiva Gosvami's Vaishnavatoshini (on Bhagavata 10.24.37) in a multi-commentary Bhagavata edition, not a work by Krishnashankar Shastri himself (he is the editor per the title). Print has «प्रभृतिचेज्योऽहं» without a space."}]},
]
assert [o["rid"] for g in d for o in g["occ"]]==[1878,1339]
json.dump(out,open(B+'mout020.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(json.load(open(B+'mout020.json',encoding='utf-8'))))
