import json
d=json.load(open('../bh_pr/in/prakashika_sk01_part14.json',encoding='utf-8'))
for i,k,n in [(0,'अर्था',60),(0,'मत्यन्त',60),(51,'मध्ये',60),(53,'एकपादम्',60),(53,'स्वात्मानं',40),(71,'मोक्षे',60),(71,'माहात्म्यज्ञान',60),(73,'कुलिशं',220),(73,'अतिक्रम्य',40),(75,'दपाहर',40),(106,'वैरूप्यं',90),(110,'मुत्सृज्य',40),(116,'जीवस्य',40),(55,'कुलाग',60)]:
    t=d[i]['tika']; j=t.find(k)
    print(i,k,ascii(t[max(0,j-30):j+n]) if False else repr(t[max(0,j-30):j+n]).encode('unicode_escape').decode().replace('\\\\u','\\u') if False else repr(t[max(0,j-30):j+n]))
    print('   odd:',[hex(ord(c)) for c in t[max(0,j-30):j+n] if not(0x900<=ord(c)<=0x97f) and c not in ' -।.'])
