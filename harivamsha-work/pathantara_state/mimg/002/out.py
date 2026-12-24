# -*- coding: utf-8 -*-
import json
SP = 'C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/'
inp = json.load(open(SP + 'mv002.json', encoding='utf-8'))
links = {o['rid']: o['link'] for g in inp for o in g['occ']}
paras = {g['id']: g['para'] for g in inp}

def occ(rid, status, reading, printed, hv, note='', link=None):
    return {"rid": rid, "status": status, "reading": reading, "link": link or links[rid],
            "link_changed": bool(link and link != links[rid]), "printed_page": printed,
            "hv_named": hv, "note": note}

out = []

out.append({"id": 10, "para":
 "ಈ ಶ್ಲೋಕ «अरण्यश्च प्रकाशश्च निर्मोहः सत्यवाक्कृतिः । रैवतस्य मनोः पुत्राः पञ्चमं चैतदन्तरम् ॥» (ಹರಿವಂಶಪರ್ವ, ಅಧ್ಯಾಯ 7 (ನಮ್ಮ ಪಠ್ಯದ ಕ್ರಮಸಂಖ್ಯೆ 7), ಶ್ಲೋಕ 25) ವನ್ನು ಈ ಗ್ರಂಥದಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: ಬುದ್ಧಚರಿತಂ (ಸಂಸ್ಕೃತ ಟೀಕೆಯೊಂದಿಗೆ) – ಎರಡನೆಯ ಸರ್ಗದ 15ನೇ ಶ್ಲೋಕದ “अरण्यस्य” ಪದದ ವಿವರಣೆಯಲ್ಲಿ, ಅರಣ್ಯನು ರೈವತ ಮನುವಿನ ಪುತ್ರನೆಂದು ತೋರಿಸಲು ಈ ಶ್ಲೋಕದ ಮೊದಲ ಮೂರು ಪಾದಗಳನ್ನು “इति हरिवंशे” ಎಂದು ಉದ್ಧರಿಸಲಾಗಿದೆ. ಪಾಠ: “सत्यवान् कृती”.",
 "occ": [occ(119, "fixed",
   "‘अरण्यश्च प्रकाशश्च निर्मोहः सत्यवान् कृती । रैवतस्य मनोः पुत्राः’ इति हरिवंशे ।",
   "४०", True, "Letters matched the print; only the printed quotation marks and final danda were added. Commentary on Buddhacarita 2.15.")]})

out.append({"id": 11, "para": paras[11],
 "occ": [occ(1568, "fixed",
   "सावर्णिश्छायासूनुः । आदिनार्ववीरादिग्रहः । “वीरजाश्चार्ववीरश्च निर्मोहस्सत्यवाक् कृतिः । विष्ण्वाद्याश्चैव तनयाः सावर्णेश्च मनोः स्मृताः” इति मार्कंडेयोक्तेः । हरिवंशे तु “वरीयांश्चावरीयांश्च संमतो धृतिमान् वसुः । चरिष्णुरप्यधृष्णुश्च वाजः सुमतिरेव च ॥ सावर्णस्य मनोः पुत्रा भविष्या दश भारत॥” इत्युक्तम् । नामभेदस्तु कल्पांतराभिप्रायको ज्ञेयः सर्वत्र ॥११॥",
   "१०८", True, "Third (lowest) commentary on the leaf, on Bhagavata 8.13.11; the commentary's name is not printed on this leaf. The repha cluster in आदिनार्ववीरादि / वीरजाश्चार्ववीरश्च is tightly printed (read as र्व+वी).")]})

out.append({"id": 12, "para":
 "ಈ ಶ್ಲೋಕ «तत्र भूतानि सर्वाणि दग्धान्यादित्यरश्मिभिः । ब्रह्माणमग्रतः कृत्वा सहादित्यगणैर्विभो ॥» (ಹರಿವಂಶಪರ್ವ, ಅಧ್ಯಾಯ 7 (ನಮ್ಮ ಪಠ್ಯದ ಕ್ರಮಸಂಖ್ಯೆ 7), ಶ್ಲೋಕ 53) ವನ್ನು ಈ ಗ್ರಂಥದಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: ಶ್ರೀಮದ್ಭಾಗವತ (ಅನೇಕ ವ್ಯಾಖ್ಯಾನಗಳೊಂದಿಗೆ) – ಪ್ರಥಮ ಸ್ಕಂಧದ ಆರನೆಯ ಅಧ್ಯಾಯದ 30ನೇ ಶ್ಲೋಕಕ್ಕೆ ಶುಕದೇವರ ಸಿದ್ಧಾಂತಪ್ರದೀಪ ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ, ಕಲ್ಪಾಂತ್ಯದಲ್ಲಿ ಬ್ರಹ್ಮನು ಹರಿಯಲ್ಲಿ ಪ್ರವೇಶಿಸುವುದನ್ನು ಹರಿವಂಶದಲ್ಲಿ ಹೇಳಿದೆ ಎಂದು (“कल्पान्ते ब्रह्मणो हरौ प्रवेश उक्तो हरिवंशे”) ಈ ವಾಕ್ಯವನ್ನು ಉದ್ಧರಿಸಲಾಗಿದೆ. ಅಲ್ಲಿ “ब्रह्माणमग्रतः कृत्वा” ಎಂಬ ಪಾದ ಮಾತ್ರ ನಮ್ಮ ಪಠ್ಯದಂತೆ ಇದೆ; ಉಳಿದದ್ದು ಬೇರೆ ಪಾಠ: “ब्रह्माणमग्रतः कृत्वा प्रभवं विश्वतो मुखम् । सर्वे देवगणाश्चैव त्रयस्त्रिंशच्च छंदजाः । प्रविशन्ति महायोगिं हरिं नारायणं प्रभुम्”.",
 "occ": [occ(1639, "fixed",
   "हरिवंशे “ब्रह्माणमग्रतः कृत्वा प्रभवं विश्वतो मुखम् । सर्वे देवगणाश्चैव त्रयस्त्रिंशच्च छंदजाः । प्रविशन्ति महायोगिं हरिं नारायणं प्रभुमि”ति ॥ ३० ॥",
   "३२५", True, "Harivamsha IS named: 'कल्पान्ते ब्रह्मणो हरौ प्रवेश उक्तो हरिवंशे' immediately before the quotation (earlier para wrongly said it was not named). Commentary: श्रीमच्छुकदेवकृतः सिद्धान्तप्रदीपः on Bhagavata 1.6.30. Print has महायोगिं (not महायोगिन्), छंदजाः, प्रभुमि”ति.")]})

# ---- further groups appended below ----
exec(open(SP + 'mimg/002/out2.py', encoding='utf-8').read()) if __import__('os').path.exists(SP + 'mimg/002/out2.py') else None

json.dump(out, open(SP + 'mout002.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
chk = json.load(open(SP + 'mout002.json', encoding='utf-8'))
print(len(chk), [g['id'] for g in chk], [o['status'] for g in chk for o in g['occ']])
