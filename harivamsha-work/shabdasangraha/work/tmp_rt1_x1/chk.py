import json,sys,importlib
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_tilaka_pilot/part1.json',encoding='utf8'))
m=importlib.import_module(sys.argv[1])
bad=0
for row in m.R:
    if row[6] not in d[row[0]]['tika'] or '\n' in row[6]:
        bad+=1;print('BAD',row[0],row[6][:60])
print(len(m.R),bad)
