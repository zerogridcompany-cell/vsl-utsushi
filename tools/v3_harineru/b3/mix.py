# 音（ワンドライ full/tools/mix.py と同じ決まり）：声1本 ＋ BGM（参考の曲。段ごと）＋ 効果音。部品ごとに大きさを測って合わせ、numpy で1回だけ足す
import json,subprocess,re,os,sys
import numpy as np
B=os.path.expanduser('~/work/harineru_vsl_sleep'); WB=os.path.expanduser('~/work/wandry_vsl_honex'); D=B+'/b'
E=json.load(open(D+'/edl.json')); S=json.load(open(D+'/shots_split.json')); DUR=E['DUR']; SR=48000
C=WB+'/full/common/'; ST=WB+'/ref780/stems/'; SFX=B+'/sfx/'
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
# 1 声（確定の声をそのまま1本）
vo=load(B+'/vo/harineru_sleep_vo.mp3'); vo=to_lufs(vo,-12.6); put('vo',vo,0); LOG.append(('声',0,-12.6,'確定の声 harineru_sleep_vo.mp3 を1回'))
# 2 BGM：ワンドライと同じ。暗い〜中は原曲（Earning Mystery Story）を1本の流れで、明るい・太いは参考の声抜き
bed=load(C+'bed_full.wav')
MOOD={'bright':(bed,[(103.3,140.0),(150.0,167.2),(167.6,174.2)]),'thick':(bed,[(175.4,210.2),(210.8,216.5)])}
LV={'dark':-31,'tense':-31,'mid':-31,'bright':-30.5,'thick':-30.5}
def xfade_cat(parts,xf=0.25):
    n=int(xf*SR); out=parts[0]
    for p in parts[1:]:
        r=np.linspace(0,1,n)[:,None]; out=np.concatenate([out[:-n],out[-n:]*(1-r)+p[:n]*r,p[n:]])
    return out
def mood(name,length):
    src,ch=MOOD[name]; parts=[];tot=0;k=0
    while tot<length+1:
        a,b=ch[k%len(ch)]; p=src[int(a*SR):int(b*SR)]; parts.append(p); tot+=len(p)/SR-0.25; k+=1
    x=xfade_cat(parts)[:int(length*SR)]; return to_lufs(x,LV[name])
secs=E['secs']; XF=0.8
orig=load(WB+'/ref/bgm_original/Earning_Mystery_Story_cleanmindsounds.mp3')
def ocut(a,b): return orig[int(a*SR):int(b*SR)]
def orig_stream(length):
    parts=[ocut(27.3,31.9),ocut(114.2,133.0)]; tot=4.6+18.8
    while tot<length+1: parts.append(ocut(37.0,133.0)); tot+=96.0
    n=int(0.03*SR); out=parts[0]
    for p in parts[1:]:
        r=np.linspace(0,1,n)[:,None]; out=np.concatenate([out[:-n],out[-n:]*(1-r)+p[:n]*r,p[n:]])
    return out[:int(length*SR)]
ib=[i for i,(n,_) in enumerate(secs) if n=='bright'][0]; tb=secs[ib][1]
L0=tb+XF-2.0; x=orig_stream(L0); x=to_lufs(x,-31.0)
env=np.ones(len(x)); env[:int(SR)]=np.linspace(0,1,int(SR)); n=int(XF*SR); env[-n:]=np.linspace(1,0,n)
for name,t in secs:
    if name=='mid':
        i1=int((t-2.0)*SR); m=int(4.5*SR); env[i1-m:i1]=np.linspace(1,0.45,m); env[i1:i1+int(0.6*SR)]=np.linspace(0.45,1,int(0.6*SR))
x*=env[:,None]; put('bgm',x,2.0); LOG.append(('BGM 原曲',2.0,-31.0,'Earning Mystery Story（ワンドライと同じ飛び方）'))
for i,(name,t) in enumerate(secs):
    if i<ib: continue
    t1=secs[i+1][1] if i+1<len(secs) else DUR
    x=mood(name,t1-t+XF); n=int(XF*SR); r=np.linspace(0,1,n)[:,None]; x[:n]*=r
    if i+1<len(secs): x[-n:]*=1-r
    else: x[-int(0.5*SR):]*=np.linspace(1,0,int(0.5*SR))[:,None]
    put('bgm',x,t); LOG.append(('BGM '+name,round(t,2),LV[name],'参考が替えている曲（参考の声抜き）'))
# 3 効果音
SF={}
def sfx(name):
    if name in SF: return SF[name]
    f={'hit':(WB+'/ref780/stems/bed.wav',8.05,8.6),'whoosh_ref':(ST+'drums.mp3',21.05,21.75)}.get(name)
    x=load(*f) if f else load(SFX+f'{name}.mp3')
    n=int(0.06*SR); x[-n:]*=np.linspace(1,0,n)[:,None]; SF[name]=x; return x
LVS={'hit':-24,'whoosh_ref':-27,'coin':-25,'tick':-26,'pop':-27,'check':-26,'wrong':-27,'type':-28,'whoosh':-27,'boom':-23,'shimmer':-27,'heartbeat':-27,
     'pour':-29,'pill':-28,'buzz':-29,'clock':-29,'rustle':-30,'unroll':-29,'door':-29,'sigh':-29,'exhale':-30,'zip':-29,'birds':-31}
def ev(name,t,why,db=None):
    db=LVS[name] if db is None else db; x=to_lufs(sfx(name),db); put('sfx',x,max(0,t)); LOG.append((name,round(t,2),db,why))
# 頭：ワンドライと同じ「ウオーン＋ライザー」（参考 drums 0〜3.25）を見出しの長さに合わせる ＋ 時計の音
HE=E['hook_end']
x=load(ST+'drums.mp3',0,3.25,f'atempo={3.25/HE:.4f}'); n=int(0.18*SR); x[-n:]*=np.linspace(1,0,n)[:,None]; put('sfx',to_lufs(x,-25.5),0); LOG.append(('riser',0,-25.5,'頭のウオーン＋ライザー（参考 0〜3.2秒）'))
for i,(name,t) in enumerate(secs[1:]):
    ev('boom',t+0.1,f'段の頭（{name}）で曲が替わる')
    if name=='bright': ev('shimmer',t+0.15,'商品の段：明るく')
SOUND={'/h2.mp4':('clock',0.1),'/h3.mp4':('rustle',0.2),'/a1.mp4':('pour',0.2),'/a2.mp4':('rustle',0.1),'/d2.mp4':('pill',0.3),'/n2.mp4':('buzz',0.1),
       '/f2.mp4':('door',0.8),'/m1.mp4':('sigh',0.3),'/m3.mp4':('sigh',0.3),'/b4.mp4':('heartbeat',0.1),'/q5.mp4':('unroll',0.4),'/q8.mp4':('zip',0.6),
       '/g1.mp4':('birds',0.0),'/q4.mp4':('exhale',0.4),'/z1.mp4':('exhale',0.6),'/c2.mp4':('heartbeat',0.1)}
used={}
for s in S:
    src=str(s['src']); t=s['t']
    if s.get('part')==1: continue
    for m in s['marks']:
        if m['k'] in('glow','blink','arrow','cast'):
            if m['k']=='arrow' and any(mm['k']=='glow' for mm in s['marks']): continue
            ev('hit',m['a'],f"赤い印（{m['k']}）が出る")
    if s['g']=='bw': ev('whoosh_ref',t-0.15,'白黒に変わる')
    if s['g']=='red' and not s['marks']: ev('hit',t,'赤い色かぶり')
    for key,(nm,dt) in SOUND.items():
        if src.endswith(key) and t-used.get(key,-99)>8: ev(nm,t+dt,'絵の音'); used[key]=t; break
for m in E['mg']:
    k=m['kind']; t=m['t']
    if k=='money': ev('coin',t,f"「{m['text']}」で お金の絵とチャリン")
    elif k=='clock': ev('tick',t,f"「{m['text']}」で 時計の針のチクチク")
    elif k in('num','name'): ev('pop',t,f"「{m['text']}」の板")
    elif k=='big': ev('pop',t,f"「{m['text']}」の板"); ev('hit',t,'数字を強く')
    elif k=='x': ev('wrong',t,f"「{m['text']}」に赤い×")
    elif k=='top': ev('type',t,f"「{m['text']}」を打つ"); ev('check',t+len(m['text'])*0.09+0.1,'緑のチェック')
    elif k=='cta': ev('pop',t,'ボタン')
out=mixs['vo']+mixs['bgm']+mixs['sfx']
for k in mixs: subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','pcm_s16le',f'{D}/stem_{k}.wav'],input=np.clip(mixs[k],-1,1).astype(np.float32).tobytes(),check=True)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','alimiter=limit=0.80:level=0','-c:a','pcm_s16le',D+'/mix.wav'],input=out.astype(np.float32).tobytes(),check=True)
json.dump(LOG,open(D+'/sound_log.json','w'),ensure_ascii=False,indent=0)
print('mix ok','events',len(LOG),'overall',lufs(load(D+'/mix.wav')),'vo',lufs(mixs['vo']),'bgm',lufs(mixs['bgm']),'sfx',lufs(mixs['sfx']))
