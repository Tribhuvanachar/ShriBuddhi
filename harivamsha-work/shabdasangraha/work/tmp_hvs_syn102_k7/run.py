import json
drop=set("""2458 2463 2539 2547 2548 2573 2602 2603 2669 2672 2673 2687x 2693 2689 2705 2719 2727 2729 2734 2774 2775 2777 2781 2782 2783 2784 2785 2787 2797 2799 2851 2848 2852 2853 2854 2858 2862 2864 2867 2929x 2939 2942 2943 2944 2945 2959 2960 2965 2968 2988 2991 3011 3032 3035 3036 3037 3100 3107 3146 3234 3241 3278 3299 3306 3335x 3494 3525 3541 3546 3551 3554 3556 3574 3581 3620 3636 3640 3694 3706 3718 3742 3756 3758 3789 3790 3817 3818 3836 3840 3851 3853 3862 3893 3927 3935 3944 3949 3955 3960 3966 3978 3979 3980 3988 3999 4006 4013 4022 4063 4067 4079 4101 4143 4182 4187 4189 4204 4227 4235 4266 4274 4287 4289 4322 4330 4355 4357 4379 4400 4413 4417 3461 3999 4001 3583 2886x""".replace('x','').split())
# fix: those marked x were mistaken; remove
drop-= {'2687','2929','3335','2886'}
d=json.load(open('hv_ctx/syn10/part2.json',encoding='utf8'))
out=[]
for g in d:
    keep=[it['cid'] for it in g['items'] if str(it['cid']) not in drop or it['kosha_quote']]
    if not keep: keep=[g['items'][0]['cid']]
    out.append({"sloka":g['sloka'],"word":g['word'],"keep":keep})
with open('hv_ctx/out/syn10_part2.jsonl','w',encoding='utf8') as f:
    for o in out: f.write(json.dumps(o,ensure_ascii=False)+'\n')
# verify
o=[json.loads(l) for l in open('hv_ctx/out/syn10_part2.jsonl',encoding='utf8')]
fail=0
if len(o)!=len(d): fail+=1
for a,g in zip(o,d):
    ids={i['cid'] for i in g['items']}
    if a['sloka']!=g['sloka'] or a['word']!=g['word'] or not a['keep'] or not set(a['keep'])<=ids: fail+=1
print(len(o),sum(len(g['items']) for g in d),sum(len(a['keep']) for a in o),fail)
