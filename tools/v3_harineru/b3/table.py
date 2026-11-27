# 文ごとの表：秒・言っている文・当てた絵・なぜその絵か ＋ 素材の割合・使い回し
import json,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib2 import kind,reuse
E=json.load(open('edl.json')); P=E['phr']; S=E['shots']
rows=[]
for s in S:
    txt=''.join(p['t'] for p in P if p['s']<s['e']-0.05 and p['e']>s['t']+0.05)
    src='先生（HeyGen・口合わせ）' if s['src']=='SENSEI' else os.path.basename(s['src'])
    rows.append(f"| {s['t']:.1f}〜{s['e']:.1f} | {txt[:40]} | {src} | {kind(s['src'])} | {s['why']} |")
hits,use=reuse(S)
from collections import Counter
c=Counter()
for s in S: c[kind(s['src'])]+=s['e']-s['t']
tot=sum(c.values())
out=['| 秒 | 文（その間の声） | 当てた絵 | 種類 | なぜその絵か |','|---|---|---|---|---|']+rows
json.dump({'n':len(S),'reuse':len(hits),'kinds':{k:[round(v,1),round(v/tot*100,1)] for k,v in c.items()},'files':len(use)},open('stats.json','w'),ensure_ascii=False,indent=1)
open('文ごとの表.md','w').write('\n'.join(out)+'\n')
print(json.load(open('stats.json')))
