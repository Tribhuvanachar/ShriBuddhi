from lib import *
t=d[236]['tika']
j=t.find('काङ्क्षन्'); k=t.find('इदानीमस्मि'); print(repr(t[j-3:j+22]))
a=t[t.find('कांक्ष')if 0 else j-1: j+len('काङ्क्षन्नपेक्षमाण')+1]
print(repr(a))
j2=t.find('उपागतः'); print(repr(t[j2-2:j2+12]))
