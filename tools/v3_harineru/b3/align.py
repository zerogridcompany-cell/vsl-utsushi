# 声の文字起こし（whisper の区切り時刻）を台本の句（、。で区切る）に写す。句の頭は近くの無音の終わりに合わせる
import json,re,subprocess,difflib,os
import pykakasi
B=os.path.expanduser('~/work/harineru_vsl_sleep'); kk=pykakasi.kakasi()
L=json.load(open(B+'/script/lines.json'))
def hira(t):
    t=re.sub(r'（[^）]*）','',t); t=re.sub(r'[、。？！「」『』（）()〜,.?!\s・…：:]','',t)
    return ''.join(x['hira'] for x in kk.convert(t))
tr=json.loads(open(B+'/b/vo_tr.json','rb').read().decode('utf-8','replace'))['transcription']
# 文字ごとの時刻（区切りの中は字数で割る）
TH=[];TT=[]
for s in tr:
    a=s['offsets']['from']/1000; b=s['offsets']['to']/1000; h=hira(s['text'])
    for i,c in enumerate(h): TH.append(c); TT.append((a+(b-a)*i/len(h),a+(b-a)*(i+1)/len(h)))
TH=''.join(TH)
# 台本の句
PH=[]
for li,l in enumerate(L):
    for m in re.finditer(r'[^、。？]+[、。？]?',l):
        t=m.group(0)
        if not hira(t): PH[-1]['t']+=t; continue
        PH.append({'li':li,'line':str(li),'t':t})
SH=''; idx=[]
for k,p in enumerate(PH):
    h=hira(p['t']); p['a']=len(SH); SH+=h; p['b']=len(SH)
sm=difflib.SequenceMatcher(None,SH,TH,autojunk=False)
mp=[None]*len(SH)
for a,b,n in sm.get_matching_blocks():
    for i in range(n): mp[a+i]=b+i
def tstart(i):
    j=i
    while j<len(mp) and mp[j] is None: j+=1
    if j>=len(mp): return TT[-1][1]
    # 合っていない文字はその分前へ
    return TT[mp[j]][0]-(j-i)*0.12
def tend(i):
    j=i
    while j>=0 and mp[j] is None: j-=1
    return TT[mp[j]][1]+(i-j)*0.12
o=subprocess.run(['ffmpeg','-nostats','-i',B+'/vo/harineru_sleep_vo.mp3','-af','silencedetect=n=-38dB:d=0.10','-f','null','-'],capture_output=True,text=True).stderr
SIL=[(float(a),float(b)) for a,b in re.findall(r'silence_start: ([\d.]+).*?\n.*?silence_end: ([\d.]+)',o)]
for p in PH:
    p['s']=round(tstart(p['a']),3); p['e']=round(tend(p['b']-1),3)
    # 句の頭：近い無音の終わり（±0.45秒）に合わせる
    c=[b for a,b in SIL if abs(b-p['s'])<0.45]
    if c: p['s']=round(min(c,key=lambda b:abs(b-p['s'])),3)
    c=[a for a,b in SIL if abs(a-p['e'])<0.45]
    if c: p['e']=round(min(c,key=lambda a:abs(a-p['e'])),3)
for i in range(1,len(PH)):
    if PH[i]['s']<PH[i-1]['s']+0.2: PH[i]['s']=round(PH[i-1]['s']+0.2,3)
    if PH[i-1]['e']>PH[i]['s']: PH[i-1]['e']=PH[i]['s']
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',B+'/vo/harineru_sleep_vo.mp3']))
vend=max(a for a,b in SIL) if SIL and SIL[-1][1]>=dur-0.05 else dur
json.dump({'phr':PH,'vend':round(vend,3),'dur':dur,'ratio':round(sm.ratio(),3)},open(B+'/b/phr.json','w'),ensure_ascii=False,indent=0)
print('phr',len(PH),'ratio',round(sm.ratio(),3),'vend',vend)
cur=None
for p in PH:
    if p['li']!=cur: cur=p['li']; print(f"\n[{cur}]",end=' ')
    print(f"{p['s']:.1f}:{p['t']}",end=' ')
