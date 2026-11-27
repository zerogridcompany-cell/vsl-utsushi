# 耳の代わり：声を抜いた音（BGM＋効果音）と BGM だけを測り、鳴っていない区間が2秒以上無いか・段ごとの大きさを出す
# 完成品の mp4 からも、声のファイルを引いて「声以外」を取り出して同じ事を確かめる（混ぜ間違いの見落とし防止）
import json,subprocess,re,os,sys
import numpy as np
B=os.path.expanduser('~/work/harineru_vsl_sleep'); D=B+'/b3'; SR=48000
E=json.load(open(D+'/edl.json')); DUR=E['DUR']
def load(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2)
def lufs_x(x):
    p=subprocess.run(['ffmpeg','-nostats','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128','-f','null','-'],input=x.astype(np.float32).tobytes(),capture_output=True).stderr.decode()
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',p)[-1])
def win_db(x,w=0.5):
    n=int(w*SR); k=len(x)//n; y=x[:k*n].reshape(k,n,2)
    return 20*np.log10(np.sqrt((y**2).mean(axis=(1,2)))+1e-9)
def gaps(db,th,w=0.5):
    out=[];st=None
    for i,v in enumerate(list(db)+[0]):
        if v<th and st is None: st=i
        if v>=th and st is not None:
            if (i-st)*w>=2.0: out.append((round(st*w,1),round(i*w,1)))
            st=None
    return out
R={}
bgm=load(D+'/stem_bgm.wav'); nv=load(D+'/novoice.wav'); vo=load(D+'/stem_vo.wav')
TH=-50.0   # これより小さい 0.5 秒が4つ続いたら「鳴っていない」
R['bgm_gaps']=gaps(win_db(bgm),TH); R['novoice_gaps']=gaps(win_db(nv),TH)
R['bgm_min_db_0.5s']=round(float(win_db(bgm)[:int((DUR-1)/0.5)].min()),1)
secs=E['secs']+[['end',DUR]]
rows=[]
for i,(name,t) in enumerate(E['secs']):
    a,b=int(t*SR),int(secs[i+1][1]*SR)
    lb=lufs_x(bgm[a:b]); lv=lufs_x(vo[a:b]); ln=lufs_x(nv[a:b])
    rows.append({'段':name,'秒':f'{t:.1f}〜{secs[i+1][1]:.1f}','BGM_LUFS':lb,'声_LUFS':lv,'声との差':round(lv-lb,1),'声以外_LUFS':ln})
R['sections']=rows
# 頭のライザー（0〜見出しの終わり）：声以外の音の大きさが上がっていくか
he=E['hook_end']; seg=nv[:int(he*SR)]; d=win_db(seg,0.25); R['hook_novoice_db_0.25s']=[round(float(v),1) for v in d]
R['hook_novoice_LUFS']=lufs_x(seg)
# 完成品から声を引いて確かめる
if len(sys.argv)>1:
    fin=load(sys.argv[1])[:len(vo)];
    # 完成品はリミッターがかかるので、声を最小二乗で合わせて引く
    g=float((fin*vo[:len(fin)]).sum()/((vo[:len(fin)]**2).sum()+1e-9)); res=fin-g*vo[:len(fin)]
    R['final_minus_voice_gain']=round(g,3); R['final_residual_gaps']=gaps(win_db(res),TH); R['final_residual_LUFS']=lufs_x(res)
json.dump(R,open(D+'/bgmcheck.json','w'),ensure_ascii=False,indent=1)
print(json.dumps({k:v for k,v in R.items() if k!='hook_novoice_db_0.25s'},ensure_ascii=False,indent=0)); print('hook',R['hook_novoice_db_0.25s'])
