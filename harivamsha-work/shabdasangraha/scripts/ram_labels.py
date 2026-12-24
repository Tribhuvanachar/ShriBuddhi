import json,re
def fix_map(parts_glob_files):
    """map (sarga, raw label) -> display label; raw all-digit labels that are glued ranges (hyphen lost in source) are split by sequence"""
    seq=[]
    for f in parts_glob_files:
        for u in json.load(open(f,encoding='utf8')): seq.append((u['adhyaya'],u['shloka']))
    m={};prev={}
    for a,l in seq:
        p=prev.get(a,0)
        disp=l
        if re.fullmatch(r'\d{3,}',l) and int(l)!=p+1:
            for cut in range(1,len(l)):
                x,y=int(l[:cut]),int(l[cut:])
                if x==p+1 and y>x: disp=f'{x}-{y}';break
        m[(a,l)]=disp
        nums=[int(n) for n in re.findall(r'\d+',disp)]
        prev[a]=max(nums) if nums else p
    return m
