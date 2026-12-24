import sys;sys.path.insert(0,'C:/GitHub/Vyakhyana_shabdasangraha/work/tmp_rbayo2_k7')
from lib import *
A,K,V,N='artha','kosha','vyakarana','nirukti'
# insert order matters little; these are appended and then file re-sorted by script at end
R=[
(1,A,'गतक्लेशः','गतराज्यभरणक्लेशः','','','गतक्लेशः गतराज्यभरणक्लेश',None),
(2,A,'अनुरूपार्थम्','उचितप्रयोजनकम्','','','अनुरूपार्थं उचितप्रयोजनकं',None),
(3,A,'मध्यस्थानाम्','रागद्वेषरहितानाम्','','','मध्यस्थानां रागद्वेषरहितानां',None),
(10,A,'आयान्तम्','गच्छन्तम्','','','महागजेन शत्रुञ्जयेनायान्तं गच्छन्तमित्यनुभवसाक्षिकः',None),
]
build(R)
