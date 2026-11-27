# 割り付け表どおりに絵を切り出してつなぐ（base.mp4）。長い絵は後半を1.15倍の寄りに切り替える
import json,subprocess,os,sys,math
from concurrent.futures import ThreadPoolExecutor
B=os.path.expanduser('~/work/harineru_vsl_sleep'); WORK=int(sys.argv[1]) if len(sys.argv)>1 else 4
D=f'{B}/b3'; ID='harineru_v3'
import sys as _s; _s.path.insert(0,D); from lib2 import F as SRC; os.makedirs(D+'/seg',exist_ok=True)
E=json.load(open(D+'/edl.json')); W,H,FPS=1080,1350,30; BAND=300
ST=B+'/full/common/stills/'
GR={'n':'eq=saturation=1.08:contrast=1.04','hook':'eq=contrast=1.15:saturation=1.45:gamma=0.92','hookred':'colorchannelmixer=rr=1.0:gg=0.6:bb=0.6,eq=contrast=1.15:gamma=0.92',
    'bw':'hue=s=0,eq=contrast=1.12','red':'colorchannelmixer=rr=1.0:gg=0.55:bb=0.55,eq=contrast=1.1',
    'warm':'eq=saturation=1.12:contrast=1.03:brightness=0.02,colorbalance=rm=0.03:bm=-0.03','cool':'colorbalance=rs=-0.08:bs=0.12:rm=-0.05:bm=0.08,eq=saturation=1.1'}
def probe(f):
    o=subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height:format=duration','-of','json',f])
    j=json.loads(o); s=j['streams'][0]; return s['width'],s['height'],float(j['format'].get('duration',0) or 0)
# 先生：HeyGen に声を丸ごと渡したので、同じ時刻を切り出す（ずれは sensei_off.json）
SEN=B+'/sensei3/sensei_talk_v3.mp4'
SMAP=json.load(open(B+'/sensei3/map.json'))
VOFF=json.load(open(B+'/sensei3/off.json'))['off']
def vet_ss(t):
    # 先生の所だけをつないだ声（sensei3/voice_sensei.wav）の中の位置に直す
    p=[m for m in SMAP if m['a']-0.01<=t<=m['e']+0.01][0]
    return p['pos']+(t-p['a'])+VOFF
# 長い絵は2つに分ける
S=[]
for s in E['shots']:
    d=s['e']-s['t']
    if d>3.3 and s['src'] not in('GRID',):
        h=round(s['t']+d/2,3); S.append(dict(s,e=h,part=0)); S.append(dict(s,t=h,part=1))
    else: S.append(dict(s,part=0))
def job(i):
    s=S[i]; d=round(s['e']-s['t'],3); out=f'{D}/seg/{i:03d}.mp4'; NF=round(s['e']*FPS)-round(s['t']*FPS)
    sig=json.dumps({k:s.get(k) for k in ('src','ss','t','e','g','cx','cy','sp','rev','part')},sort_keys=True)
    if os.path.exists(out) and os.path.getsize(out)>1000 and os.path.exists(out+'.sig') and open(out+'.sig').read()==sig: return out
    if s['src']!='SENSEI': open(out+'.sig','w').write(sig)
    hook=s['g'] in('hook','hookred'); th=H-BAND if hook else H
    src=s['src']; ss=s['ss']; inp=[]; zoom=0.05
    yori=1.15 if s['part']==1 else 1.0
    if src=='SENSEI' and i>0 and S[i-1]['src']=='SENSEI' and s['part']==0 and abs(S[i-1]['e']-s['t'])<0.01: yori=1.15
    if s['part']==1: ss=ss+(S[i-1]['e']-S[i-1]['t'])*s.get('sp',1.0)
    if src=='GRID':
        A=[l.strip() for l in open(B+'/full/common/cat/a2.txt')]
        fs=E.get('grid') or [A[38],A[40],A[39],A[41]]
        fc=''.join(f'[{k}:v]fps={FPS},scale=540:676:force_original_aspect_ratio=increase,crop=540:676,setsar=1,tpad=stop_mode=clone:stop_duration=5[g{k}];' for k in range(4))
        fc+='[g0][g1][g2][g3]xstack=inputs=4:layout=0_0|540_0|0_676|540_676,crop=1080:1350:0:0,'+GR[s['g']]+',format=yuv420p[o]'
        args=[]; [args.extend(['-i',f]) for f in fs]
        subprocess.run(['ffmpeg','-v','error','-y',*args,'-filter_complex',fc,'-frames:v',str(NF),'-map','[o]','-an','-c:v','libx264','-crf','17','-preset','fast','-r',str(FPS),out],check=True); return out
    if isinstance(src,list) or src in('OFFER','OFFER6','OFFERPAGE'):
        if isinstance(src,list): img,box=src[1],src[2]
        else: img,box=ST+src+'.jpg',None
        w,h,_=probe(img); 
        if box: x0,y0,x1,y1=box; pre=f'crop={int((x1-x0)*w)}:{int((y1-y0)*h)}:{int(x0*w)}:{int(y0*h)},'; w,h=int((x1-x0)*w),int((y1-y0)*h)
        else: pre=''
        inp=['-loop','1','-framerate',str(FPS),'-t',f'{d:.3f}','-i',img]; ss=None; zoom=0.04; z0still=True
    elif src=='SENSEI':
        if not os.path.exists(SEN): return None
        f=SEN; w,h,dur=probe(f); ss=vet_ss(s['t']) ; inp=['-ss',f'{ss:.3f}','-i',f]; pre=''; zoom=0.0
    else:
        src=SRC(src); sp=s.get('sp',1.0)
        if not os.path.exists(src): return None
        w,h,dur=probe(src); pre=''
        need=(d+0.1)*sp; slow=1.0
        if ss+need>dur: ss=max(0.0,dur-need)
        if need>dur: slow=min(2.0,need/max(dur,0.1)); ss=0
        inp=['-ss',f'{ss:.3f}','-t',f'{need+0.2:.3f}','-i',src]
        if s.get('rev'): pre='reverse,'
        if slow>1.0: pre+=f'setpts={slow:.3f}*PTS,'
        if sp!=1.0: pre+=f'setpts=PTS/{sp},'
        if 'harineru-main' in src: pre+='crop=iw:ih*0.82:0:0,'; h=int(h*0.82)
    if isinstance(src,list) or src in('OFFER','OFFER6','OFFERPAGE'): yori=1.0+(0.02 if s['part']==1 else 0)
    ar=W/th
    if w/h>ar: cw,ch=int(h*ar),h
    else: cw,ch=w,int(w/ar)
    cx=s['cx']; x=int(min(max(cx*w-cw/2,0),w-cw)); y=int((h-ch)*s.get('cy',0.3 if hook else 0.35))
    # ゆっくり寄る（scale を毎コマ計算）→ まん中を切る
    z0=yori; z1=yori*(1+zoom)
    sc=f"scale=w='trunc({W}*({z0}+({z1}-{z0})*t/{d})/2)*2':h='trunc({th}*({z0}+({z1}-{z0})*t/{d})/2)*2':eval=frame,crop={W}:{th}"
    vf=f"{pre}fps={FPS},crop={cw}:{ch}:{x}:{y},scale={int(W*1.0)}:{th},{sc},{GR[s['g']]}"
    if hook: vf+=f",pad={W}:{H}:0:{BAND}:black"
    vf+=',setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=3'
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-vf',vf,'-frames:v',str(NF),'-an','-c:v','libx264','-crf','17','-preset','fast','-r',str(FPS),out],check=True)
    return out
with ThreadPoolExecutor(WORK) as ex: segs=list(ex.map(job,range(len(S))))
if None in segs: print('pre-pass done (vet missing)', segs.count(None)); sys.exit(0)
# つなぐ（各絵の長さはコマ単位で合わせる）
lst=D+'/seg/list.txt'
with open(lst,'w') as f:
    acc=0.0
    for i,s in enumerate(S):
        n=round(s['e']*FPS)-round(s['t']*FPS)
        f.write(f"file '{segs[i]}'\n")
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-vf',f'fps={FPS},format=yuv420p','-c:v','libx264','-crf','16','-preset','fast',D+'/base.mp4'],check=True)
json.dump([{k:v for k,v in s.items() if k!='marks'}|{'marks':s['marks']} for s in S],open(D+'/shots_split.json','w'),ensure_ascii=False)
print(ID,'base ok',len(S),subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',D+'/base.mp4']).decode().strip())
