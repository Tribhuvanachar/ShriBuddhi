import json
U=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/bh_pr/in/prakashika_sk01_part13.json',encoding='utf-8'))
for i,k in [(1,'भार्या'),(7,'नन्तपारं'),(9,'राजन्यवर्या'),(9,'रथमण्डल'),(11,'निरूपितानि प्र'),(11,'महिमान्य'),(13,'वृतदृश'),(15,'मोक्षाय'),(17,'गम्भीरं'),(19,'तिरेका'),(21,'कर्तव्य'),(32,'सूक्ष्मा'),(36,'वचनानि'),(49,'नवरं'),(57,'विष्णावजु')]:
    t=U[i]['tika'];p=t.find(k);print(i,k,p,ascii(t[max(0,p-40):p+80]) if False else repr(t[max(0,p-50):p+80]))
