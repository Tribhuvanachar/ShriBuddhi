import json,sys
sys.stdout.reconfigure(encoding='utf-8')
d=json.load(open('C:/GitHub/Vyakhyana_shabdasangraha/work/ram_b_ara/part1.json',encoding='utf-8'))
A='artha';K='kosha';V='vyakarana';N='nirukti'
R=[]
def r(i,t,s,a,v,kq='',k=''):
    R.append((i,t,s,a,kq,k,v))
