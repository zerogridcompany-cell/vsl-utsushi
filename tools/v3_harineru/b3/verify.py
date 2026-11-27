# 確かめ：黒い画面・止まった絵・尺・文字起こし（台本と1字ずつ）・締めの一文・声以外に言葉が無いか・音量
import json,subprocess,re,os,sys,difflib
import numpy as np
B=os.path.expanduser('~/work/harineru_vsl_sleep'); D=B+'/b3'; F=sys.argv[1]
E=json.load(open(D+'/edl.json')); R={}
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',F]))
o=subprocess.run(['ffmpeg','-i',F,'-vf','blackdetect=d=0.1:pix_th=0.08','-an','-f','null','-'],capture_output=True,text=True).stderr
R['black']=re.findall(r'black_start:([\d.]+) black_end:([\d.]+)',o)
o=subprocess.run(['ffmpeg','-i',F,'-vf','freezedetect=n=0.002:d=1.0','-an','-f','null','-'],capture_output=True,text=True).stderr
fz=re.findall(r'freeze_duration: ([\d.]+)',o); R['freeze_n']=len(fz); R['freeze_max']=max(map(float,fz)) if fz else 0; R['freeze_total']=round(sum(map(float,fz)),2)
S=json.load(open(D+'/shots_split.json'))
R['still_sec']=round(sum(s['e']-s['t'] for s in S if isinstance(s['src'],list)),2); R['still_pct']=round(R['still_sec']/dur*100,1)
R['dur']=round(dur,3); R['voice_end']=round(E['vend'],3); R['tail']=round(dur-E['vend'],3)
def lufs(f):
    p=subprocess.run(['ffmpeg','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',p)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+) dBFS',p)[-1]),float(re.findall(r'LRA:\s+(-?[\d.]+) LU',p)[-1])
R['loud_all']=lufs(F); R['loud_vo']=lufs(D+'/stem_vo.wav')[0]; R['loud_bgm']=lufs(D+'/stem_bgm.wav')[0]; R['loud_sfx']=lufs(D+'/stem_sfx.wav')[0]
import pykakasi; kk=pykakasi.kakasi()
def hira(t): t=re.sub(r'（[^）]*）','',t); t=re.sub(r'[、。？！「」『』,.?!\s・〜ー…：:]','',t); return ''.join(x['hira'] for x in kk.convert(t))
def tr(f,tag):
    w=f'/tmp/hv_{tag}'
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ar','16000','-ac','1',w+'.wav'],check=True)
    subprocess.run(['whisper-cli','-m',os.path.expanduser('~/work/_whisper_models/ggml-small.bin'),'-l','ja','-f',w+'.wav','-np','-oj','-of',w,'-t','8'],capture_output=True)
    return json.loads(open(w+'.json','rb').read().decode('utf-8','replace'))['transcription']
segs=tr(F,'final'); txt=''.join(s['text'] for s in segs)
open(D+'/transcript_final.txt','w').write('\n'.join(f"{s['timestamps']['from']} {s['text']}" for s in segs))
Sx=hira(''.join(json.load(open(B+'/script/lines.json')))); T=hira(txt)
sm=difflib.SequenceMatcher(None,Sx,T,autojunk=False); R['ratio']=round(sm.ratio(),3)
R['diffs']=[(op,Sx[a1:a2][:30],T[b1:b2][:30]) for op,a1,a2,b1,b2 in sm.get_opcodes() if op!='equal']
R['big_diffs']=[d for d in R['diffs'] if max(len(d[1]),len(d[2]))>=6]
# 声そのものも同じ物差しで（完成品の食い違いが声の読み・文字起こしの癖かを見分ける）
vt=hira(''.join(s['text'] for s in tr(B+'/vo/harineru_sleep_vo.mp3','vo'))); R['ratio_vo_only']=round(difflib.SequenceMatcher(None,Sx,vt,autojunk=False).ratio(),3)
R['final_vs_vo']=round(difflib.SequenceMatcher(None,vt,T,autojunk=False).ratio(),3)
subprocess.run(['ffmpeg','-v','error','-y','-sseof','-20','-i',F,'-vn','/tmp/hv_e20src.wav'],check=True)
end=''.join(s['text'] for s in tr('/tmp/hv_e20src.wav','end')); R['end_text']=end
R['closing_ok']=all(k in hira(end) for k in [hira('また売り切れる前に'),hira('商品リンク'),hira('確かめてみてください')])
subprocess.run(['ffmpeg','-v','error','-y','-i',D+'/stem_bgm.wav','-i',D+'/stem_sfx.wav','-filter_complex','amix=inputs=2:normalize=0','/tmp/hv_nvsrc.wav'],check=True)
R['nonvoice_ja']=''.join(s['text'] for s in tr('/tmp/hv_nvsrc.wav','nv'))[:300]
json.dump(R,open(D+'/verify.json','w'),ensure_ascii=False,indent=1)
print(json.dumps({k:v for k,v in R.items() if k!='diffs'},ensure_ascii=False))
