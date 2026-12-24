import json,sys
sys.stdout.reconfigure(encoding='utf-8')
U=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/bh_pr/in/prakashika_sk02_part9.json',encoding='utf-8'))
for i,k in [(2,'नरकार्तिलिप्सु'),(2,'त्यक्तसन्मार्गं'),(2,'उन्मूलयति'),(7,'ऊढं'),(7,'ध्वनिविशेषै'),(12,'नाशित'),(12,'मध्ये गमनेन'),(14,'विहरणं'),(20,'विविधदुःखा'),(22,'रिरक्षि'),(24,'नेतु'),(30,'आविर्भूत'),(32,'पुरीभि'),(57,'आत्मनि स्वाधीन'),(57,'अनुग्रहदृष्टि'),(59,'नित्यसुख')]:
    t=U[i]['tika'];j=t.find(k);print(i,k,j,ascii(t[max(0,j-50):j+90]).encode().decode('unicode_escape'))
