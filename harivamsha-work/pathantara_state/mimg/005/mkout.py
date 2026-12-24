import json
S="C:/Users/Pradeep/AppData/Local/Temp/claude/s/573782736392/scratchpad/"
d=json.load(open(S+"mv005.json",encoding="utf8"))
G={g["id"]:g for g in d}
L=lambda g,r:[o for o in G[g]["occ"] if o["rid"]==r][0]["link"]
B="https://archive.org/details/%s/page/n%d/mode/1up"
out=[]
# 26
out.append({"id":26,"para":G[26]["para"],"occ":[{"rid":615,"status":"fixed",
 "reading":"१. 'यदा माता पिता चैव संयुक्तौ कालकर्मणा । तदा धनूंषि ते त्यक्त्वा वने प्राणानवासृजत् ॥' इति हरिवंशसंवादात् 'पानीये' इत्यस्य 'मरणोत्तरजलाञ्जलिदानकर्मणि' इत्यर्थो बोध्यः. २. 'कालाञ्जरे' इति हरिवंशे. ३, ४. 'मरु' इति हरिवंशे. 'मरुर्निर्जलो देशः' इति तद्व्याख्या. ५. 'कालाञ्जर' इति हरिवंशे.",
 "link":L(26,615),"link_changed":False,"printed_page":"732","hv_named":True,
 "note":"Only change: after बोध्यः the print has a full stop, not a danda. Verse itself matched (कालकर्मणा, प्राणानवासृजत्). Printed page is 732 (recorded 737 was wrong). Running header: काव्यमाला; footnote to Bharatamanjari Harivamsha section, verses 148-150 on page."}]})
# 27
p27=("ಈ ಶ್ಲೋಕ «सप्त व्याधा दशार्णेषु मृगाः कालंजरे गिरौ । चक्रवाकाः सरिद्द्वीपे यूयं तेभ्योऽवसीदथ ॥» ("+G[27]["loc"]+") ವನ್ನು ಈ ಗ್ರಂಥದಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: "
 "ಹೇಮಾದ್ರಿಯ ಚತುರ್ವರ್ಗಚಿಂತಾಮಣಿ, ಶ್ರಾದ್ಧಕಲ್ಪ (ವಿಶ್ವನಾಥ ಸೂರಿ ಸಂಪಾದಿತ) – ಶ್ರಾದ್ಧವಿಧಿಫಲಪ್ರಶಂಸಾ ಪ್ರಕರಣದಲ್ಲಿ, “ಹರಿವಂಶಾದಿಷು ತು” ಎಂದು ಹೇಳಿ, ಈ ಶ್ಲೋಕವನ್ನು ಪೂರ್ಣವಾಗಿ ಕೊಡದೆ “ಸಪ್ತವ್ಯಾಧಾ” ಎಂದು ಆರಂಭಿಸಿ “ಹಂಸಾಃ ಸರಸಿ ಮಾನಸೇ” ಎಂಬಲ್ಲಿಯವರೆಗೆ ಎಂದು ಪ್ರತೀಕಗಳಿಂದ ಸೂಚಿಸಿ, ಅನಂತರ “ತೇಽಪಿ ಜಾತಾಃ ಕುರುಕ್ಷೇತ್ರೇ ಬ್ರಾಹ್ಮಣಾ ವೇದಪಾರಗಾಃ । ಪ್ರಸ್ಥಿತಾ ದೀರ್ಘಮಧ್ವಾನಂ ಯೂಯಂ ತೇಭ್ಯೋಽವಸೀದಥ” ಎಂಬ ವಾಕ್ಯಶೇಷವನ್ನು ಉದ್ಧರಿಸಲಾಗಿದೆ. "
 "ಪಾಠ: “ತೇಽಪಿ ಜಾತಾಃ” (ನಮ್ಮ ಪಠ್ಯದ ಅಧಿಕಪಾಠದಲ್ಲಿ “ತೇ ಸ್ಮ ಜಾತಾಃ”), “ದೀರ್ಘಮಧ್ವಾನಂ” (ನಮ್ಮ ಪಠ್ಯದ ಅಧಿಕಪಾಠದಲ್ಲಿ “ದೂರಮಧ್ವಾನಂ”).")
out.append({"id":27,"para":p27,"occ":[{"rid":122,"status":"fixed",
 "reading":"हरिवंशादिषु तु “सप्तव्याधा” इत्यारभ्य “हंसाः सरसि मानस” इत्युक्त्वा “तेऽपि जाताः कुरुक्षेत्रे ब्राह्मणा वेदपारगाः । प्रस्थिता दीर्घमध्वानं यूयं तेभ्योऽवसीदथे” ति वाक्यशेष उक्तः । पाद्ममात्स्ययोः । इत्याकर्ण्य नृपो वाक्यं स पपात शुचान्वितः । जातिस्मरत्वमगमत्तौ च मन्त्रिवरावुभौ ॥",
 "link":B%("kuqi-chaturvarga-chintamani-shraddha-kalpa-i-hemadri-vi",41),"link_changed":True,"printed_page":"21","hv_named":True,
 "note":"Page located (leaf n41, printed p. 21, header: श्राद्धकल्पे श्राद्धविधिफलप्रशंसाप्रकरणम्). Added the printed introducing words हरिवंशादिषु तु; print has मानस” इत्युक्त्वा (sandhi) and °ऽवसीदथे” ति. The last two lines (after पाद्ममात्स्ययोः) are from Padma/Matsya, not Harivamsha - the Kannada bracket remark that stood inside the reading was removed and is stated here instead. Print footnotes give variants for those two lines: नृपस्ताभ्यां स पपाताशु यानत इति; मन्त्रिवरात्मजाविति. Lower on the same page there is a separate quotation headed हरिवंशे । (एवमेतत् पुरावृत्तं…)."}]})
# 28
r824="मुक्तं हरिवंशे-(नेत्राभ्यां वारि सुस्राव दशधा द्योतयद्दिशः । तद्गर्भविधिना हृष्टा दिशो देव्यो दधुस्तदा ॥ समेत्य धारयामासुर्न च ताः समशक्नुवन् । स ताभ्यः सहसैवाथ दिग्भ्यो गर्भः प्रभावितः । पपात भासयंल्लोकाञ्छीतांशुः सर्वभावनः ॥ इति"
r827="चन्द्रस्यात्रिनेत्रोद्भूतत्वमुक्तं हरिवंशे—“नेत्राभ्यां वारि सुस्राव दशधा द्योतयद् दिशः । तद्गर्भविधिना हृष्टा दिशो देव्यो दधुस्तदा ॥ समेत्य धारयामासुर्न च ताः समशक्नुवन् । स ताभ्यः सहसैवाथ दिग्भ्यो गर्भः प्रभान्वितः ॥ पपात भासयंल्लोकाञ्छीतांशुः सर्वभावनः ॥” इति ।"
r828="हरिवंशे–“नेत्राभ्यां वारि सुस्राव दशधा द्योतयद् दिशः । तद्गर्भविधिना हृष्टा दिशो देव्यो दधुस्तदा ॥ समेत्य धारयामासुर्न च ताः समशक्नुवन् । स ताभ्यः सहसैवाथ दिग्भ्यो गर्भः प्रभान्वितः ॥ पपात भासयंल्लोकाञ्छीतांशुः सर्वभावनः ॥” इति ।"
r2479="हरिवंशे—“नेत्राभ्यां वारि सुस्राव दशधा द्योतयद् दिशः । तद्गर्भविधिना हृष्टा दिशो देव्यो दधुस्तदा ॥ समेत्य धारयामासुर्न च ताः समशक्नुवन् । स ताभ्यः सहसैवाथ दिग्भ्यो गर्भः प्रभान्वितः ॥ पपात भासयंल्लोकाञ्छीतांशुः सर्वभावनः ।” इति ।"
p28=("ಈ ಶ್ಲೋಕ «ऊर्ध्वमाचक्रमे तस्य सोमत्वं भावितात्मनः । नेत्राभ्यां वारि सुस्राव दशधा द्योतयद्दिशः ॥» ("+G[28]["loc"]+") ವನ್ನು ಈ ಗ್ರಂಥಗಳಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: "
 "(1) ಕಾಳಿದಾಸನ ರಘುವಂಶ ಮಹಾಕಾವ್ಯ – ಮಲ್ಲಿನಾಥನ ಸಂಜೀವಿನೀ ಟೀಕೆ – ದ್ವಿತೀಯ ಸರ್ಗದ ಕೊನೆಯ ಶ್ಲೋಕದ (“ಅಥ ನಯನಸಮುತ್ಥಂ ಜ್ಯೋತಿರತ್ರೇರಿವ ದ್ಯೌಃ”) ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ, ಚಂದ್ರನು ಅತ್ರಿಯ ನೇತ್ರದಿಂದ ಹುಟ್ಟಿದನೆಂಬುದಕ್ಕೆ “ಉಕ್ತಂ ಹರಿವಂಶೇ” ಎಂದು ಹೇಳಿ ಈ ಶ್ಲೋಕದ ಉತ್ತರಾರ್ಧ “ನೇತ್ರಾಭ್ಯಾಂ ವಾರಿ ಸುಸ್ರಾವ…” ದಿಂದ “…ಸರ್ವಭಾವನಃ” ವರೆಗೆ ಉದ್ಧರಿಸಲಾಗಿದೆ; ಮುಂದಿನ ಶ್ಲೋಕದಲ್ಲಿ “ಪ್ರಭಾನ್ವಿತಃ” ಎಂಬುದಕ್ಕೆ “ಪ್ರಭಾವಿತಃ” ಎಂಬ ಪಾಠವಿದೆ. "
 "(2) ರಘುವಂಶ ಮಹಾಕಾವ್ಯ (ಮೋತೀಲಾಲ್ ಬನಾರಸೀದಾಸ್ ಪ್ರಕಟಣೆ) – ಅದೇ ಶ್ಲೋಕದ ಸಂಜೀವಿನೀ ಟೀಕೆಯಲ್ಲಿ “ಚಂದ್ರಸ್ಯಾತ್ರಿನೇತ್ರೋದ್ಭೂತತ್ವಮುಕ್ತಂ ಹರಿವಂಶೇ” ಎಂದು ಹೇಳಿ ಇದೇ ಭಾಗವನ್ನು ಉದ್ಧರಿಸಲಾಗಿದೆ. "
 "(3) ರಘುವಂಶ ಮಹಾಕಾವ್ಯ – ಮಲ್ಲಿನಾಥನ ಸಂಜೀವಿನೀ ಸಹಿತ (ಶ್ರೀಧರದತ್ತ ಮಿಶ್ರರ ಟಿಪ್ಪಣಿ, ಅನುವಾದ) – ಅದೇ ಶ್ಲೋಕದ ಸಂಜೀವಿನೀ ಟೀಕೆಯಲ್ಲಿ “ಚಂದ್ರಸ್ಯಾತ್ರಿನೇತ್ರೋದ್ಭೂತತ್ವಮುಕ್ತಂ ಹರಿವಂಶೇ” ಎಂದು ಹೇಳಿ ಈ ಭಾಗ ಉದ್ಧೃತವಾಗಿದೆ. "
 "(4) ಕಾಳಿದಾಸನ ಹೆಸರಿನಲ್ಲಿರುವ ಚಿದ್ಗಗನಚಂದ್ರಿಕಾ – ರಘುನಾಥ ಮಿಶ್ರರ ಕ್ರಮಪ್ರಕಾಶಿಕಾ ವ್ಯಾಖ್ಯಾನ – 201ನೇ ಶ್ಲೋಕದ ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ “ಅತ್ರೇರ್ನಯನಸಮುತ್ಥಂ ಜ್ಯೋತಿಶ್ಚಂದ್ರಃ” ಎಂಬ ಪೌರಾಣಿಕ ಕಥೆಯನ್ನು ನೆನಪಿಸಿ, “ಹರಿವಂಶೇ” ಎಂದು ಹೇಳಿ ಇದೇ ಭಾಗವನ್ನು ಉದ್ಧರಿಸಲಾಗಿದೆ. "
 "ಎಲ್ಲ ಗ್ರಂಥಗಳಲ್ಲೂ ಚಂದ್ರನು ಅತ್ರಿಯ ನೇತ್ರಗಳಿಂದ ಉತ್ಪನ್ನನಾದನೆಂಬುದಕ್ಕೆ ಹರಿವಂಶವನ್ನು ಪ್ರಮಾಣವಾಗಿ ಉದ್ಧರಿಸಿದ್ದಾರೆ.")
out.append({"id":28,"para":p28,"occ":[
 {"rid":824,"status":"fixed","reading":r824,"link":B%("vfxf_raghuvamsha-mahakavya-sanjivini-tika-by-mallinath-by-kalidas-sanskrit-kavya",75),"link_changed":True,"printed_page":"74","hv_named":True,
  "note":"Page located (leaf n75, printed p. 74, header रघुवंशकाव्यम् [द्वितीयः). The page opens with मुक्तं हरिवंशे-( : मुक्तं is the end of a word begun on the previous page (presumably °त्वमुक्तं; previous page not viewed). Print reads प्रभावितः (not प्रभान्वितः), भासयंल् with anusvara, an opening '(' instead of quotation marks with no closing mark, and इति runs on without danda."},
 {"rid":827,"status":"fixed","reading":r827,"link":B%("RaghuvanshaMahakavyaMotilalBanarsidas",60),"link_changed":True,"printed_page":"59","hv_named":True,
  "note":"Page located (leaf n60, printed p. 59, header द्वितीयः सर्गः; Sanjivini on Raghuvamsha 2.75). Fixes: द्योतयद् दिशः (halanta + space), भासयंल् with anusvara, ॥ after प्रभान्वितः. CAUTION: scan is soft; the first letter of भासयंल्लोकाञ्छीतांशुः prints like ना (नासयं…), taken as damaged भ, and प्रभान्वितः looks like प्रभान्विवः - these two words should be rechecked on a better copy before being used as variants."},
 {"rid":828,"status":"fixed","reading":r828,"link":L(28,828),"link_changed":False,"printed_page":"78","hv_named":True,
  "note":"Fixes: द्योतयद् दिशः, ॥ after प्रभान्वितः, भासयंल् with anusvara (not candrabindu). Just before the reading the print has चन्द्रस्यात्रिनेत्रोद्भूतत्वमुक्तं. Header रघुवंशमहाकाव्ये; Sanjivini on 2.75."},
 {"rid":2479,"status":"fixed","reading":r2479,"link":L(28,2479),"link_changed":False,"printed_page":"135","hv_named":True,
  "note":"Work is NOT a Raghuvamsha commentary: it is the Chidgaganachandrika (attributed to Kalidasa) with the Kramaprakashika commentary (header क्रमप्रकाशिकासंवलिता), commentary on verse 201. Fixes: द्योतयद् दिशः, ॥ after प्रभान्वितः, भासयंल् with anusvara, single danda before the closing quote. Before the reading the print has: चन्द्रस्य त्रिनेत्रोद्भूतत्वमुक्तं (sic)."}]})
# 29
r868="नेत्राभ्यां वारि सुस्राव दशधा द्योतयद्दिशः । तं गर्भं दशधा हृष्टा दिशो देव्यो दधुस्ततः । समेत्य धारयामासुर्न चैतास्तमशक्नुवन् । स ताभ्यः सहसैवाथ दिग्भ्यो गर्भः प्रभान्वितः । पपात भावयँल्लोकाञ्छीतांशुः सुरभावनः"
p29=("ಈ ಶ್ಲೋಕ «स ताभ्यः सहसैवाथ दिग्भ्यो गर्भः प्रभान्वितः । पपात भासयंल्लोकाञ्शीतांशुः सर्वभावनः ॥» ("+G[29]["loc"]+") ವನ್ನು ಈ ಗ್ರಂಥಗಳಲ್ಲಿ ಉಲ್ಲೇಖಿಸಲಾಗಿದೆ: "
 "(1) ಕಾಳಿದಾಸನ ರಘುವಂಶ ಮಹಾಕಾವ್ಯ, ಮಲ್ಲಿನಾಥನ ಸಂಜೀವಿನೀ ಟೀಕಾಸಹಿತ – ದ್ವಿತೀಯ ಸರ್ಗದ ಕೊನೆಯ ಶ್ಲೋಕದ ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ, ಚಂದ್ರನು ಅತ್ರಿಯ ನೇತ್ರಗಳಿಂದ ಹುಟ್ಟಿದವನೆಂಬುದಕ್ಕೆ “ಚಂದ್ರಸ್ಯಾತ್ರಿನೇತ್ರೋದ್ಭೂತತ್ವಮುಕ್ತಂ ಹರಿವಂಶೇ” ಎಂದು ಹೇಳಿ “ನೇತ್ರಾಭ್ಯಾಂ ವಾರಿ ಸುಸ್ರಾವ…” ಎಂದು ಆರಂಭವಾಗುವ ಶ್ಲೋಕಗಳ ಜೊತೆಗೆ ಇದನ್ನು ಉದ್ಧರಿಸಲಾಗಿದೆ; ಪಾಠ: “ಸರ್ವಭಾವಜಃ”. "
 "(2) ಕಾಳಿದಾಸನ ರಘುವಂಶ (ಮಲ್ಲಿನಾಥನ ಸಂಜೀವಿನೀ ಟೀಕೆ ಮತ್ತು ಇಂಗ್ಲಿಷ್ ಅನುವಾದ ಸಹಿತ) – ಅದೇ ಶ್ಲೋಕದ ವ್ಯಾಖ್ಯಾನದಲ್ಲಿ ಅದೇ ಮಾತಿನೊಂದಿಗೆ ಇದೇ ಶ್ಲೋಕಗಳನ್ನು ಕೊಡಲಾಗಿದೆ; ಪಾಠ: “ಭಾವಯಁಲ್ಲೋಕಾನ್”, “ಸುರಭಾವನಃ”. "
 "ಎರಡೂ ಕಡೆ ಚಂದ್ರನು ಅತ್ರಿಯ ನೇತ್ರದಿಂದ ಉದ್ಭವಿಸಿದನೆಂಬುದಕ್ಕೆ ಹರಿವಂಶವನ್ನು ಹೆಸರಿಸಿ ಈ ಶ್ಲೋಕವನ್ನು ಪ್ರಮಾಣವಾಗಿ ಉದ್ಧರಿಸಲಾಗಿದೆ.")
out.append({"id":29,"para":p29,"occ":[
 {"rid":826,"status":"ok","reading":L and [o for o in G[29]["occ"] if o["rid"]==826][0]["reading"],"link":L(29,826),"link_changed":False,"printed_page":"49","hv_named":True,
  "note":"Reading matches the print exactly (सर्वभावजः confirmed on enlargement). Attribution चन्द्रस्यात्रिनेत्रोद्भूतत्वमुक्तं हरिवंशे stands just before the reading. Header: सर्गः २.] सटीकम् (४९); colophon names only Mallinatha's Sanjivini - the page shows no Maniprabha/Hindi, so the scan may not be the 1952 Chaukhamba edition the title suggests."},
 {"rid":868,"status":"fixed","reading":r868,"link":L(29,868),"link_changed":False,"printed_page":"63","hv_named":True,
  "note":"Fix: print has हृष्टा, not दृष्ट्वा (तं गर्भं दशधा हृष्टा). भावयँल्लोकाञ्छीतांशुः सुरभावनः confirmed. Several visargas (दिशः, ताभ्यः, गर्भः, प्रभान्वितः) print as a single dot from worn type. Attribution चन्द्रस्यात्रिनेत्रोद्भूतत्वमुक्तं हरिवंशे— stands just before the reading; इति ॥ follows. Printed page ( ६३ ), second digit slightly unclear; recorded 'printed 11' was wrong. Page has end of Sarga 2 with Mallinatha's Sanjivini colophon and English translation below."}]})
json.dump(out,open(S+"mout005.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
o=json.load(open(S+"mout005.json",encoding="utf8"))
assert [g["id"] for g in o]==[g["id"] for g in d]
for a,b in zip(o,d): assert [x["rid"] for x in a["occ"]]==[x["rid"] for x in b["occ"]]
from collections import Counter
print(len(o),Counter(x["status"] for g in o for x in g["occ"]),sum(x["link_changed"] for g in o for x in g["occ"]))
print(o[4]["occ"][0]["reading"])
