s=open('rows.py',encoding='utf-8').read()
def rep(a,b):
    global s
    assert a in s,a; s=s.replace(a,b,1)
rep("('नित्यदा','ज्ञानवन्तं'),","'नित्यदा ज्ञानवन्तं',")
rep("'स्वज्ञापकैरधः','इति यावत्'","'स्वज्ञापकैरधः','पीति यावत्'")
rep("'विबुभूषुः बहुधा','बुभूषुः'","'विबुभूषुः बहुधा','धा बुभूषुः'")
rep("'ईशस्य तत्तद्वस्तु','निर्विकारस्या'","'ईशस्य तत्तद्वस्तु','निर्विकारस्याखिलात्मनो'")
open('rows.py','w',encoding='utf-8').write(s)
b=open('build.py',encoding='utf-8').read()
b=b.replace("    out.append(","    ar=ar.replace('-','')\n    out.append(")
open('build.py','w',encoding='utf-8').write(b)
