# v4 の音。v3 の mix.py は同じラベル [d0][o0] を4回使っていて、2回目以降が空いた入力として
# 「声のファイル（入力0）」に勝手につながり、声がゆっくり伸ばされてもう1本鳴っていた（声が二重の原因）。
# ここでは部品ごとに別ファイルで作ってから、大きさを測って合わせ、最後に1回だけ混ぜる。
import json,subprocess,re,os
B='~/work/wandry_vsl_honex'; ST=B+'/ref780/stems/'; T=B+'/b4/aud/'; os.makedirs(T,exist_ok=True)
DUR=json.load(open(B+'/b4/edl.json'))['DUR']; P=0.75
VO_T=-12.6
def ff(*a): subprocess.run(['ffmpeg','-v','error','-y',*a],check=True)
def lufs(f):
    o=subprocess.run(['ffmpeg','-nostats','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
ST2='aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo'
# 1 声
ff('-i',B+'/vo/Ojii_tight_v4.wav','-af',ST2,T+'vo.wav')
# 2 頭の「ウオーン」とライザー（参考 drums 0〜3.25秒＝見出しの場面の終わりで切れる形）→ こちらの見出し 0〜3.84秒に合わせる
ff('-i',ST+'drums.mp3','-af',f'{ST2},atrim=0:3.25,asetpts=PTS-STARTPTS,atempo={3.25/3.84:.4f},afade=t=out:st=3.66:d=0.18',T+'riser.wav')
# 3 頭の絵の音（Veo が作った液の音。絵と同じく 1.3倍ゆっくり）
ff('-i',B+'/hf4/veoE.mp4','-vn','-af',f'{ST2},atrim=0:2.96,asetpts=PTS-STARTPTS,atempo=0.7692,afade=t=out:st=3.6:d=0.24',T+'pee.wav')
# 4 BGM：参考の曲（Shazam で Earning Mystery Story / cleanmindsounds と判定）を声を抜いた other から。
#   参考の「ドン」（効果音）が入っている所を避けて、きれいな所だけをつなぐ
CLEAN=[(1.8,7.95),(11.2,12.85),(13.35,15.3),(16.95,25.65),(26.45,28.45),(2.2,7.95)]
ins=[];fc=[]
for i,(a,b) in enumerate(CLEAN): fc.append(f'[0]{ST2},atrim={a}:{b},asetpts=PTS-STARTPTS[c{i}]')
cur='c0'
for i in range(1,len(CLEAN)):
    fc.append(f'[{cur}][c{i}]acrossfade=d=0.25:c1=tri:c2=tri[x{i}]'); cur=f'x{i}'
L=DUR-2.0
fc.append(f'[{cur}]apad,atrim=0:{L},afade=t=in:d=1.0,afade=t=out:st={L-0.5}:d=0.5[o]')
ff('-i',ST+'other.mp3','-filter_complex',';'.join(fc),'-map','[o]',T+'bgm.wav')
# 5 効果音
ff('-i',B+'/ref780/stems/bed.wav','-af',f'{ST2},atrim=8.05:8.6,asetpts=PTS-STARTPTS,afade=t=out:st=0.35:d=0.2',T+'hit.wav')    # 参考の赤い印と一緒に鳴る「ドン」
ff('-i',ST+'drums.mp3','-af',f'{ST2},atrim=21.05:21.75,asetpts=PTS-STARTPTS,afade=t=in:d=0.05,afade=t=out:st=0.5:d=0.2',T+'whoosh.wav')  # 参考の白黒に変わる所の音
ff('-i',B+'/sfx/sniff.mp3','-af',ST2,T+'sniff.wav')
ff('-i',B+'/sfx/kuun1.mp3','-af',f'{ST2},atrim=0:0.72,afade=t=out:st=0.55:d=0.17',T+'kuun.wav')
ff('-i',B+'/sfx/kuun1.mp3','-af',f'asetrate=44100*1.08,{ST2},atrim=0:0.75,afade=t=out:st=0.55:d=0.2',T+'kuun_fear.wav')
# 置き場所：(ファイル, 開始秒, 目標の大きさ LUFS, 理由)
H=-24.0
PLACE=[('vo',0,VO_T,'声'),
 ('riser',0,-25.5,'頭のウオーン＋ライザー（参考 0〜3.2秒と同じ形・声より約12dB下＝参考と同じ差）'),
 ('pee',0,-27.0,'頭の絵の液の音'),
 ('bgm',2.0,-31.0,'参考と同じ曲・声より18dB下'),
 ('sniff',3.84,-30.0,'床をかぐ犬'),
 ('hit',4.91,H,'鼻に赤い光と矢印が出る'),
 ('hit',6.31,H,'鼻の点滅1'),('hit',6.97,H-3,'鼻の点滅2'),
 ('hit',10.61,H,'「通いません」の赤い色かぶり'),
 ('kuun',17.38,-25.0,'「叱る。」の直後の間に クゥン'),
 ('hit',18.354+P,H,'「逆効果」の赤い色かぶり'),
 ('whoosh',22.52,-27.0,'白黒の怯えた犬に変わる所'),
 ('kuun_fear',23.284+P,-31.0,'「こわがって」で小さく鳴く')]
args=[];fc=[];labs=[]
for i,(f,t,tgt,_) in enumerate(PLACE):
    g=tgt-lufs(T+f+'.wav'); args+=['-i',T+f+'.wav']
    fc.append(f'[{i}]volume={g:.2f}dB,adelay={int(t*1000)}:all=1[p{i}]'); labs.append(f'[p{i}]')
fc.append(''.join(labs)+f'amix=inputs={len(PLACE)}:normalize=0:duration=longest,apad,atrim=0:{DUR},alimiter=limit=0.80:level=0[out]')
ff(*args,'-filter_complex',';'.join(fc),'-map','[out]','-ar','48000',B+'/b4/mix.wav')
json.dump([(f,t,tgt,why) for f,t,tgt,why in PLACE],open(B+'/b4/sfx_place.json','w'),ensure_ascii=False,indent=1)
ff('-i',B+'/b4/base.mp4','-i',B+'/b4/overlay.mov','-i',B+'/b4/mix.wav',
 '-filter_complex','[0:v]format=rgba[b];[b][1:v]overlay=0:0,format=yuv420p[o]','-map','[o]','-map','2:a',
 '-c:v','libx264','-crf','18','-preset','medium','-c:a','aac','-b:a','192k','-t',f'{DUR:.3f}','-movflags','+faststart',B+'/ワンドライ_VSL頭_v4.mp4')
print('done',DUR)
