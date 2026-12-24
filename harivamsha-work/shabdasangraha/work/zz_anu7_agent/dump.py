import json,sys
j=json.load(open(r'C:\GitHub\Vyakhyana_shabdasangraha\work\anushasana\part7.json',encoding='utf8'))
a,b=int(sys.argv[1]),int(sys.argv[2])
for u in j[a:b]:
    print(f"[{u['adhyaya']}.{u['shloka']}] {u['tika']}")
