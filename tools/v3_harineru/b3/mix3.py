# v2 の音：声1本 ＋ BGM（段ごとに曲を替える・声より約15dB下・最初から最後まで）＋ 頭のライザー ＋ 効果音
# 部品ごとに大きさを測って合わせ、numpy で1回だけ足す。声を抜いた音（BGM＋効果音）も書き出す
import json,subprocess,re,os
import numpy as np
B=os.path.expanduser('~/work/harineru_vsl_sleep'); D=B+'/b3'; M=B+'/音/'
WB=os.path.expanduser('~/work/wandry_vsl_honex'); ST=WB+'/ref780/stems/'
E=json.load(open(D+'/edl.json')); S=json.load(open(D+'/shots_split.json')); DUR=E['DUR']; SR=48000
def load(f,ss=None,to=None,af=None):
    a=['ffmpeg','-v','error']+(['-ss',str(ss)] if ss is not None else [])+(['-to',str(to)] if to is not None else [])+['-i',f]
    if af: a+=['-af',af]
    r=subprocess.run(a+['-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).copy()
def lufs(x):
    p=subprocess.run(['ffmpeg','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',p)[-1])
def to_lufs(x,t):
    if len(x)<SR*0.45: x2=np.concatenate([x,np.zeros((int(SR*0.5),2),np.float32)]); L=lufs(np.tile(x2,(3,1)))
    else: L=lufs(x)
    return x*10**((t-L)/20)
N=int(round(DUR*SR)); mixs={'vo':np.zeros((N,2),np.float32),'bgm':np.zeros((N,2),np.float32),'sfx':np.zeros((N,2),np.float32)}
def put(track,x,t,g=1.0):
    i=int(t*SR); j=min(N,i+len(x))
    if j>i: mixs[track][i:j]+=x[:j-i]*g
LOG=[]
VO_T=-12.6
vo=to_lufs(load(B+'/vo/harineru_sleep_vo.mp3'),VO_T); put('vo',vo,0); LOG.append(('声',0,VO_T,'確定の声 harineru_sleep_vo.mp3 を1回'))
# ---- BGM：段ごとの曲（Pixabay・商用可）。曲の頭の静かな所・終わりの無音は使わない。軽く圧縮して小さい所も鳴っているようにする
BG={'dark':('1暗い_documentary-suspense_375268.mp3',2.0,116.0,-27.8),
    'tense':('2緊張_documentary-tension_256156.mp3',1.0,104.0,-28.3),
    'mid':('3解説_technology-technology-music_602443.mp3',1.0,127.5,-27.8),
    'bright':('4希望_inspiring-emotional-uplifting-piano_112623.mp3',1.0,155.0,-28.0),
    'thick':('5締め_upbeat-happy-corporate_487426.mp3',0.5,120.0,-28.0)}
COMP='acompressor=threshold=-24dB:ratio=3:attack=20:release=400:makeup=2'
def bed(name,length):
    f,a,b,t=BG[name]; src=load(M+'bgm/'+f,af=COMP)[int(a*SR):int(b*SR)]
    parts=[];tot=0
    while tot<length+1:
        parts.append(src); tot+=len(src)/SR-1.0
    n=int(1.0*SR); out=parts[0]
    for p in parts[1:]:
        r=np.linspace(0,1,n)[:,None]; out=np.concatenate([out[:-n],out[-n:]*(1-r)+p[:n]*r,p[n:]])
    return to_lufs(out[:int(length*SR)],t)
secs=E['secs']; XF=1.2
for i,(name,t) in enumerate(secs):
    t0=0.0 if i==0 else t-XF/2; t1=(secs[i+1][1]+XF/2) if i+1<len(secs) else DUR
    x=bed(name,t1-t0); n=int(XF*SR); r=np.linspace(0,1,n)[:,None]
    if i>0: x[:n]*=r
    else: x[:int(0.25*SR)]*=np.linspace(0,1,int(0.25*SR))[:,None]
    if i+1<len(secs): x[-n:]*=1-r
    else: x[-int(0.6*SR):]*=np.linspace(1,0,int(0.6*SR))[:,None]
    put('bgm',x,t0); LOG.append(('BGM '+name,round(t0,2),BG[name][3],BG[name][0]))
# 頭はライザーを聞かせるため BGM を少し下げて、見出しの終わりで戻す
HE=E['hook_end']; i1=int(HE*SR); env=np.ones(N); env[:i1]=0.55; env[i1:i1+int(0.4*SR)]=np.linspace(0.55,1,int(0.4*SR)); mixs['bgm']*=env[:,None]
# ---- 効果音
SF={}
FILES={'riser':M+'sfx/riser_cinematic-riser-03_414575.mp3','riserhit':M+'sfx/riser_riser-hit-sfx-001_289802.mp3',
 'boom':M+'sfx/boom_cinematic-impact-boom-05_352465.mp3','lowhit':M+'sfx/boom_cinematic-low-hit_291095.mp3','kick':M+'sfx/boom_low-thumpy-kick-reverb-hit_494833.mp3',
 'whoosh':M+'sfx/whoosh_simple-whoosh_382724.mp3','whoosh2':M+'sfx/whoosh_swoosh-015_383769.mp3','whooshL':M+'sfx/whoosh_whoosh-cinematic_376875.mp3',
 'clock':M+'sfx/clock_slow-cinematic-clock-ticking_357979.mp3','beep':M+'sfx/digibeep_digital-alarm-beep-sfx_497068.mp3',
 'rustle':M+'sfx/bedsheet_comforter-rustle_45194.mp3','sheets':M+'sfx/bedsheet_sheets-rustling_46794.mp3',
 'heartbeat':M+'sfx/heartbeat_thudding-heartbeat_372487.mp3','sparkle':M+'sfx/sparkle_sound-effect-twinkle-sparkle_115095.mp3','shimmer':M+'sfx/sparkle_fairy-dust-shimmer-1_175611.mp3',
 'chime':M+'sfx/chime_clear-bell-chime_487898.mp3','type':M+'sfx/typing_fast-typing-1_393910.mp3','check':M+'sfx/success_ui-success-chime_513565.mp3',
 'pop':M+'sfx/pop_pop_402324.mp3','coin':M+'sfx/cash_cash-register-kaching_376867.mp3','tick':M+'sfx/clock_clock-ticking-sfx_467486.mp3',
 'hit':(ST+'bed.wav',8.05,8.6),
 'pour':B+'/sfx/pour.mp3','pill':B+'/sfx/pill.mp3','buzz':B+'/sfx/buzz.mp3','door':B+'/sfx/door.mp3','sigh':B+'/sfx/sigh.mp3','exhale':B+'/sfx/exhale.mp3',
 'unroll':B+'/sfx/unroll.mp3','zip':B+'/sfx/zip.mp3','birds':B+'/sfx/birds.mp3','wrong':B+'/sfx/wrong.mp3'}
CUT={'clock':3.0,'rustle':2.2,'sheets':2.0,'heartbeat':2.6,'shimmer':2.0,'type':1.6,'tick':2.0,'birds':3.0,'beep':1.4}
def sfx(name):
    if name in SF: return SF[name]
    f=FILES[name]; x=load(*f) if isinstance(f,tuple) else load(f)
    if name in CUT: x=x[:int(CUT[name]*SR)]
    n=int(0.06*SR); x[-n:]*=np.linspace(1,0,n)[:,None]; SF[name]=x; return x
LVS={'hit':-23,'boom':-23,'lowhit':-24,'kick':-25,'whoosh':-28,'whoosh2':-28,'whooshL':-27,'coin':-25,'tick':-27,'pop':-26,'check':-26,'type':-28,
     'sparkle':-27,'shimmer':-28,'chime':-27,'clock':-27,'beep':-26,'rustle':-28,'sheets':-28,'heartbeat':-26,
     'pour':-28,'pill':-27,'buzz':-28,'door':-28,'sigh':-29,'exhale':-29,'unroll':-28,'zip':-28,'birds':-30,'wrong':-27}
def ev(name,t,why,db=None):
    db=LVS[name] if db is None else db; x=to_lufs(sfx(name),db); put('sfx',x,max(0,t)); LOG.append((name,round(t,2),db,why))
# 頭：ライザー（0秒から見出しの終わりまでで盛り上がる）＋ 見出しの終わりでドン（ワンドライ v4 と同じ置き方。今回は聞こえる大きさに）
x=load(FILES['riser'],af=f'atempo={4.03/HE:.4f}'); n=int(0.12*SR); x[-n:]*=np.linspace(1,0,n)[:,None]
put('sfx',to_lufs(x,-22.0),0); LOG.append(('riser',0,-22.0,'頭のライザー（0〜見出しの終わりで盛り上がる）'))
x=load(ST+'drums.mp3',0,3.25,f'atempo={3.25/HE:.4f}'); x[-n:]*=np.linspace(1,0,n)[:,None]; put('sfx',to_lufs(x,-24.0),0); LOG.append(('ウオーン',0,-24.0,'ワンドライ v4 と同じ頭のウオーン'))
ev('boom',HE-0.05,'見出しが終わる所でドン',-21)
for name,t in secs[1:]:
    ev('lowhit',t-0.05,f'段の頭（{name}）で曲が替わる')
    if name=='bright': ev('shimmer',t+0.15,'商品の段：明るく')
# 場面の切り替え：文の頭で絵が替わる所にシュッ（2.5秒あけて、ワンドライと同じくらいの密度）
last=-9; k=0
for s in S:
    if s.get('part')==1 or s['t']<HE+0.5: continue
    for name,dt,*db in s.get('sfx',[]): ev(name,s['t']+dt,'絵の音：'+s.get('why','')[:20],db[0] if db else None)
    if s.get('cut') and s['t']-last>=2.5:
        ev(['whoosh','whoosh2'][k%2],s['t']-0.12,'場面の切り替え'); last=s['t']; k+=1
    for m in s['marks']:
        if m['k'] in('glow','blink','arrow','cast'):
            if m['k']=='arrow' and any(mm['k']=='glow' for mm in s['marks']): continue
            ev('hit',m['a'],f"赤い印（{m['k']}）が出る")
    if s['g']=='bw': ev('whooshL',s['t']-0.2,'白黒に変わる')
    if s['g']=='red' and not s['marks']: ev('hit',s['t'],'赤い色かぶり')
for s in S[:]:
    if s['t']<HE:
        for name,dt,*db in s.get('sfx',[]): ev(name,s['t']+dt,'頭の絵の音',db[0] if db else None)
for m in E['mg']:
    k=m['kind']; t=m['t']
    if k=='money': ev('coin',t,f"「{m['text']}」で チャリン")
    elif k=='clock': ev('tick',t,f"「{m['text']}」で 時計の針")
    elif k in('num','name'): ev('pop',t,f"「{m['text']}」の板")
    elif k=='big': ev('pop',t,f"「{m['text']}」の板"); ev('hit',t,'数字を強く')
    elif k=='x': ev('wrong',t,f"「{m['text']}」に赤い×")
    elif k=='top': ev('type',t,f"「{m['text']}」を打つ"); ev('check',t+len(m['text'])*0.09+0.1,'緑のチェック')
    elif k=='cta': ev('pop',t,'ボタン'); ev('chime',t+0.1,'ボタン')
# ---- v3：怖い所の効果音（trauma.py）
import sys; sys.path.insert(0,D); import trauma; TAB=[]
trauma.add(load,put,mixs['vo'],LOG,SR,TAB); json.dump(TAB,open(D+'/trauma_tab.json','w'),ensure_ascii=False,indent=0)
out=mixs['vo']+mixs['bgm']+mixs['sfx']
def wr(x,f,lim=False):
    a=['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-']+(['-af','alimiter=limit=0.80:level=0'] if lim else [])+['-c:a','pcm_s16le',f]
    subprocess.run(a,input=(x if lim else np.clip(x,-1,1)).astype(np.float32).tobytes(),check=True)
for k in mixs: wr(mixs[k],f'{D}/stem_{k}.wav')
wr(mixs['bgm']+mixs['sfx'],D+'/novoice.wav')
wr(out,D+'/mix.wav',True)
json.dump(LOG,open(D+'/sound_log.json','w'),ensure_ascii=False,indent=0)
print('mix ok','events',len(LOG),'overall',lufs(load(D+'/mix.wav')),'vo',lufs(mixs['vo']),'bgm',lufs(mixs['bgm']),'sfx',lufs(mixs['sfx']))
