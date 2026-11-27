# v2 の割り付けの共通：素材の場所・文ごとの表・使い回しの数え
import json,os,glob,subprocess,re
B=os.path.expanduser('~/work/harineru_vsl_sleep'); SZ=B+'/素材'
_IDX=None
def idx():
    global _IDX
    if _IDX is None:
        _IDX={}
        for f in glob.glob(SZ+'/*/*.mp4')+glob.glob(B+'/hf/*.mp4')+glob.glob(B+'/hf2/*.mp4')+glob.glob(B+'/assets/assets/video/*.mp4'):
            _IDX.setdefault(os.path.basename(f),f)
    return _IDX
def F(name):
    if name=='SENSEI' or isinstance(name,list): return name
    if name.startswith('/'): return name
    i=idx()
    if name in i: return i[name]
    c=[k for k in i if k.startswith(name)]
    assert len(c)==1,(name,c[:5])
    return i[c[0]]
_D={}
def dur(f):
    if f not in _D: _D[f]=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
    return _D[f]
def kind(src):
    s=str(src)
    if src=='SENSEI': return 'HeyGen'
    if isinstance(src,list): return '写真'
    if '/hf' in s: return '生成'
    if '/assets/assets/video/' in s: return '商品の自前動画'
    return '実写素材'
def reuse(shots,fps=30):
    """同じ素材の同じ区間（0.3秒以上重なる）を2回使っていないか。SENSEI は声と同じ時刻なので重ならない"""
    use={}
    for s in shots:
        if s['src']=='SENSEI' or isinstance(s['src'],list): continue
        d=s['e']-s['t']; sp=s.get('sp',1.0); f=F(s['src']); D=dur(f)
        need=d*sp; ss=s['ss']
        if ss+need>D: ss=max(0,D-need)
        use.setdefault(f,[]).append((ss,ss+min(need,D),s))
    hits=[]
    for f,L in use.items():
        L.sort(key=lambda x:x[0])
        for i in range(len(L)):
            for j in range(i+1,len(L)):
                ov=min(L[i][1],L[j][1])-max(L[i][0],L[j][0])
                if ov>0.3: hits.append((os.path.basename(f),round(L[i][0],1),round(L[j][0],1),round(ov,2),L[i][2]['t'],L[j][2]['t']))
    return hits,use
