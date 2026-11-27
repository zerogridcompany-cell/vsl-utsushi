import json,subprocess,os
B='~/work/wandry_vsl_honex'; Y=B+'/yt/'; F='~/work/wandry_footage_1125/素材/'
W,H,FPS=1080,1350,30; BAND=300
VO=B+'/vo/Ojii_tight_v4.wav'
CUT,P=17.41,0.75  # 「叱る。」の後に足した間（vo4.py と同じ）
sh=lambda t: t if t<CUT else t+P
DUR=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',VO]))+0.45
VET=B+'/heygen/vet_talk2.mp4'; VOFF=0.8
S=[(0.00,3.84,B+'/hf4/veoE.mp4',0.00,0.5,'hook'),  # v4: 斜め後ろ・床の高さの新しい頭の絵
   (3.84,6.31,F+'03_床をかぐ・粗相/pexels_19770677_縦_1080x1920.mp4',0.3,0.5,'n'),
   (6.31,7.63,F+'01_犬の鼻/pexels_29486954_横_3840x2160.mp4',0.5,0.30,'n'),
   (7.63,8.61,'VET',7.63,0.5,'n'),
   (8.61,11.03,Y+'class_5kIRmSG9ttY.mp4',7.0,0.45,'n'),
   (11.03,12.58,Y+'class_BZkH85KrFmE.mp4',17.0,0.5,'n'),
   (12.58,15.29,Y+'class_JDFd2z4GRIA.mp4',3.0,0.55,'n'),
   (15.29,16.93,'VET',15.29,0.5,'n'),
   (16.93,19.05,F+'05_叱られた顔/pexels_30213272_縦_1080x1920.mp4',0.5,0.5,'n'),
   (19.05,20.58,F+'05_叱られた顔/pexels_19823143_縦_1080x1920.mp4',0.5,0.5,'n'),
   (20.58,21.97,F+'05_叱られた顔/pixabay_15305_横_1920x1080.mp4',0.5,0.66,'red'),
   (21.97,23.48,F+'05_叱られた顔/pexels_5624204_縦切り_1214x2160.mp4',1.0,0.5,'bw'),
   (23.48,DUR-P,'VET',23.48,0.5,'n')]
# 元の声の時刻で書いた並びを、間を足した後の時刻へ写す（VET の口パクは元の時刻で切り出す）
S=[(sh(a),sh(b) if b<DUR-P-1e-6 else DUR,src,(ss if src=='VET' else ss),cx,g) for a,b,src,ss,cx,g in S]
GR={'n':'eq=saturation=1.08:contrast=1.04','hook':'eq=contrast=1.15:saturation=1.45:gamma=0.92',
    'bw':'hue=s=0,eq=contrast=1.12','red':'colorchannelmixer=rr=1.0:gg=0.55:bb=0.55,eq=contrast=1.1'}
segs=[]
for i,(a,b,src,ss,cx,g) in enumerate(S):
    d=b-a; out=f'{B}/b4/seg{i:02d}.mp4'
    hook=g=='hook'; th=H-BAND if hook else H
    if src=='VET': src=VET; ss=ss+VOFF
    w,h=map(int,subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height','-of','csv=p=0',src]).decode().strip().splitlines()[0].strip(',').split(',')[:2])
    ar=W/th
    if w/h>ar: cw,ch=int(h*ar),h
    else: cw,ch=w,int(w/ar)
    x=int(min(max(cx*w-cw/2,0),w-cw)); y=int((h-ch)*(0.3 if hook else 0.35))
    zoom=0.0025 if src!=VET else 0.0
    vf=f"{'setpts=1.3*PTS,' if hook else ''}fps={FPS},crop={cw}:{ch}:{x}:{y},scale={W}:{th},zoompan=z='1+{zoom}*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{th}:fps={FPS},{GR[g]}"
    if hook: vf+=f",pad={W}:{H}:0:{BAND}:black"
    vf+=',setsar=1,format=yuv420p'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{ss:.3f}','-i',src,'-t',f'{d:.3f}','-vf',vf,'-an','-c:v','libx264','-crf','17','-preset','fast',out],check=True)
    segs.append(out)
args=[];[args.extend(['-i',f]) for f in segs]
fc=''.join(f'[{i}:v]fps=30,settb=1/30,setpts=N/30/TB,format=yuv420p[v{i}];' for i in range(len(segs)))+''.join(f'[v{i}]' for i in range(len(segs)))+f'concat=n={len(segs)}:v=1:a=0[o]'
subprocess.run(['ffmpeg','-v','error','-y',*args,'-filter_complex',fc,'-map','[o]','-c:v','libx264','-crf','16','-preset','fast',B+'/b4/base.mp4'],check=True)
json.dump({'S':[(a,b,os.path.basename(s),g) for a,b,s,ss,cx,g in S],'DUR':DUR},open(B+'/b4/edl.json','w'),ensure_ascii=False,indent=1)
print('ok',DUR)
