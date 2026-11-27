import json,subprocess,re,numpy as np
SR=48000
def load(f):
    r=subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2)
def mmax(x):
    p=subprocess.run(['ffmpeg','-nostats','-v','verbose','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128=framelog=verbose','-f','null','-'],input=np.concatenate([x,np.zeros((SR//2,2),np.float32)]).tobytes(),capture_output=True).stderr.decode()
    v=[float(m) for m in re.findall(r'M:\s*(-?[\d.]+)',p)]; return max(v) if v else -70
V=load('stem_vo.wav');Sx=load('stem_sfx.wav');Bg=load('stem_bgm.wav')
T=json.load(open('trauma_tab.json')); R=[]
for e in T:
    a=int(e['t']*SR); b=int((e['t']+e['len'])*SR); a2=int((e['t']-0.5)*SR); b2=b+SR//2
    vm=mmax(V[a2:b2]); sm=mmax(Sx[a:b]); bm=mmax(Bg[a:b])
    R.append(dict(e,vm2=round(vm,1),sm=round(sm,1),bm=round(bm,1),d=round(vm-sm,1),over_bgm=round(sm-bm,1)))
    print(e['t'],e['name'],'声',round(vm,1),'効果音',round(sm,1),'差',round(vm-sm,1),'BGMより上',round(sm-bm,1))
json.dump(R,open('trauma_check.json','w'),ensure_ascii=False,indent=0)
