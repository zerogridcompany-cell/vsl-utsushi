# base.mp4 の上に 帯・字幕・赤い印・飛び出す板(MG) を重ね、mix.wav と合わせて完成品へ
import json,subprocess,re,math,os,sys,html
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
B=os.path.expanduser('~/work/harineru_vsl_sleep'); WB=os.path.expanduser('~/work/wandry_vsl_honex'); ID='harineru_v2'; OUT=sys.argv[1] if len(sys.argv)>1 else None
D=f'{B}/b2'; E=json.load(open(D+'/edl.json')); S=json.load(open(D+'/shots_split.json'))
W,H,FPS=1080,1350,30; BAND=300; DUR=E['DUR']; HOOK=E['hook_end']
FH=WB+'/fonts/ヒラギノ角ゴシック W8.ttc'; FC=WB+'/fonts/ヒラギノ角ゴシック W7.ttc'; EMO='/System/Library/Fonts/Apple Color Emoji.ttc'
RED=(244,2,4); WHITE=(255,255,255); BLACK=(0,0,0); GREEN=(22,170,70)
def rgba_np(im): a=np.asarray(im.convert('RGBA')).astype(np.float32)/255.0; return a
def blend(fr,sp,x,y,al=1.0):
    # fr: HxWx3 float, sp: hxwx4 float、左上(x,y)
    h,w=sp.shape[:2]; x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    s=sp[y0-y:y1-y,x0-x:x1-x]; a=s[...,3:4]*al
    fr[y0:y1,x0:x1]=fr[y0:y1,x0:x1]*(1-a)+s[...,:3]*a
# ---- 帯（v4 と同じ：黒地・白と赤の太字・赤い座布団に黒字）
def band_img():
    h='<span class="r">眠れない</span>本当の理由と、<br><span class="p">今夜それを止める</span>方法。'
    rows=[]
    for part in h.split('<br>'):
        row=[]
        for m in re.finditer(r'<span class="(\w)">(.*?)</span>|([^<]+)',part):
            if m.group(3): row.append((html.unescape(m.group(3)),WHITE,0))
            elif m.group(1)=='r': row.append((m.group(2),RED,0))
            else: row.append((m.group(2),BLACK,1))
        rows.append(row)
    size=82
    while True:
        fb=ImageFont.truetype(FH,size)
        if max(sum(fb.getlength(t)+(24 if p else 0) for t,_,p in r) for r in rows)<=W-40: break
        size-=2
    im=Image.new('RGBA',(W,BAND),(0,0,0,255)); d=ImageDraw.Draw(im)
    ys=[62,165] if len(rows)==2 else [110]
    for row,y in zip(rows,ys):
        tw=sum(fb.getlength(t)+(24 if p else 0) for t,_,p in row); x=(W-tw)/2
        for t,c,p in row:
            w=fb.getlength(t)
            if p: d.rounded_rectangle((x,y-4,x+w+24,y+fb.size+10),radius=16,fill=RED); d.text((x+12,y),t,font=fb,fill=c); x+=w+24
            else: d.text((x,y),t,font=fb,fill=c); x+=w
    return rgba_np(im)
BANDNP=band_img()
# ---- 字幕（v4 と同じ：白の太字・黒ふち・影・下から・1枚に1〜2句）
fc=ImageFont.truetype(FC,58)
ph=[(p['s'],p['e'],p['t'].replace('」「',' ').replace('「','').replace('」','').rstrip('、。')) for p in E['phr']]
caps=[];i=0
def split2(t):
    if len(t)<=10: return [t]
    cand=[k+1 for k,c in enumerate(t[:-2]) if c in 'でのをはにがもと、けてばらず ' and k>=2 and t[k+1] not in 'でのをはにがもと']
    k=min(cand,key=lambda k:abs(k-len(t)/2)) if cand else len(t)//2
    return [t[:k],t[k:]]
while i<len(ph):
    a,b,t=ph[i]
    if i+1<len(ph) and len(t)+len(ph[i+1][2])<=16 and len(t)<=6 and len(ph[i+1][2])<=10:
        caps.append((a,ph[i+1][1],[t,ph[i+1][2]])); i+=2
    else: caps.append((a,b,split2(t))); i+=1
caps=[(a,(caps[j+1][0] if j+1<len(caps) else DUR),r) for j,(a,b,r) in enumerate(caps)]
caps=[c for c in caps if c[0]>=HOOK-0.05]
for r in caps:
    for row in r[2]: assert fc.getlength(row)<W-60,row
json.dump(caps,open(D+'/captions.json','w'),ensure_ascii=False)
def cap_img(rows):
    lh=78; im=Image.new('RGBA',(W,lh*len(rows)+40),(0,0,0,0)); d=ImageDraw.Draw(im)
    for k,r in enumerate(rows):
        x=(W-fc.getlength(r))/2; y=10+k*lh
        sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).text((x+2,y+4),r,font=fc,fill=(0,0,0,200)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)))
        d.text((x,y),r,font=fc,fill=WHITE,stroke_width=3,stroke_fill=BLACK)
    return rgba_np(im)
CI=[(a,b,cap_img(r)) for a,b,r in caps]; CAPY=1065
# ---- 赤い印
GLOW={}
def glow_sp(r):
    if r not in GLOW:
        # 四角く切れないよう、ぼかしの広がりより大きい板で作り、赤のまま透明度だけをぼかす（2026-11-25 Seiyo 指摘：四角いぼかしが見える）
        s=int(r*5.4); a=Image.new('L',(s,s),0); ImageDraw.Draw(a).ellipse((s/2-r,s/2-r,s/2+r,s/2+r),fill=255)
        a=a.filter(ImageFilter.GaussianBlur(r*0.45)); im=Image.new('RGBA',(s,s),(255,0,0,0)); im.putalpha(a)
        GLOW[r]=rgba_np(im)
    return GLOW[r]
def arrow_sp(x1,y1,x2,y2):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.line((x1,y1,x2,y2),fill=(255,20,20,255),width=16); a=math.atan2(y2-y1,x2-x1); L=46
    d.polygon([(x2+math.cos(a)*10,y2+math.sin(a)*10),(x2-L*math.cos(a-0.5),y2-L*math.sin(a-0.5)),(x2-L*math.cos(a+0.5),y2-L*math.sin(a+0.5))],fill=(255,20,20,255))
    bb=im.getbbox(); return rgba_np(im.crop(bb)),bb[0],bb[1]
MK=[]
for s in S:
    for m in s['marks']:
        if s.get('part',0)==1 and m['k']!='cast': m=dict(m,a=s['t'])
        if m['k']=='arrow': sp,x,y=arrow_sp(*m['p']); MK.append((max(m['a'],s['t']),min(m['b'],s['e']),'arrow',(sp,x,y)))
        else: MK.append((max(m['a'],s['t']),min(m['b'],s['e']),m['k'],m.get('p')))
def marks(fr,t):
    for a,b,k,p in MK:
        if not a<=t<b: continue
        u=t-a
        if k=='glow':
            x,y,r=p; kk=0.85+0.15*math.sin(t*10); sp=glow_sp(r); blend(fr,sp,int(x-sp.shape[1]/2),int(y-sp.shape[0]/2),0.62*kk*min(1,u/0.15))
        elif k=='blink':
            x,y,r=p; on=0.35+0.65*(0.5+0.5*math.sin(u*2*math.pi*1.6)); sp=glow_sp(r); blend(fr,sp,int(x-sp.shape[1]/2),int(y-sp.shape[0]/2),0.68*on)
        elif k=='arrow':
            sp,x,y=p; blend(fr,sp,x,y,min(1,u/0.12))
        elif k=='cast':
            kk=max(0.0,math.sin(math.pi*min(u/(b-a),1)*2)); al=0.43*kk
            fr[:]=fr*(1-al)+np.array([1.0,0,0])*al
# ---- 飛び出す板（MG）v2：形・大きさ・字・影・角丸・色を全部そろえる。同じ文の板はまとめて同時に消す
CH=168; RAD=34; PADX=40; GAPX=30; GAPY=24; FS=84; FN=124; FU=66
fT=ImageFont.truetype(FH,104); fS=ImageFont.truetype(FH,FS); fN=ImageFont.truetype(FH,FN); fU=ImageFont.truetype(FH,FU)
def emoji(ch,size):
    f=ImageFont.truetype(EMO,160); im=Image.new('RGBA',(220,220),(0,0,0,0)); ImageDraw.Draw(im).text((20,20),ch,font=f,embedded_color=True)
    im=im.crop(im.getbbox()); return im.resize((size,int(im.height*size/im.width)),Image.LANCZOS)
def clock_icon(k,size=104):
    s=4; S=size*s; im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im); c=S/2
    d.ellipse((s*3,s*3,S-s*3,S-s*3),fill=WHITE,outline=(30,30,30),width=s*7)
    for j in range(12):
        a=j/12*2*math.pi; d.line((c+S*.36*math.sin(a),c-S*.36*math.cos(a),c+S*.42*math.sin(a),c-S*.42*math.cos(a)),fill=(30,30,30),width=s*3)
    a=k/12*2*math.pi; d.line((c,c,c+S*.34*math.sin(a),c-S*.34*math.cos(a)),fill=RED,width=s*5)
    d.line((c,c,c,c-S*.25),fill=(30,30,30),width=s*6); d.ellipse((c-s*6,c-s*6,c+s*6,c+s*6),fill=(30,30,30))
    return im.resize((size,size),Image.LANCZOS)
def x_icon(size=96):
    im=Image.new('RGBA',(size,size),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse((0,0,size-1,size-1),fill=RED)
    r=size*.24; c=size/2; w=int(size*.13); d.line((c-r,c-r,c+r,c+r),fill=WHITE,width=w); d.line((c-r,c+r,c+r,c-r),fill=WHITE,width=w); return im
CLKI=[clock_icon(k) for k in range(12)]
ICON={'money':emoji('💰',104),'mail':emoji('✉️',104),'crowd':emoji('🏠',92),'x':x_icon(),'offer':emoji('🎁',92)}
UNITS=('倍','人','時間','日間','日','枚','つ','世帯以上','秒','分')
def parse_num(text):
    m=re.match(r'^(\D*?)([0-9]+(?:\.[0-9]+)?)(.*)$',text)
    if not m: return None
    pre,num,rest=m.groups()
    unit=next((u for u in UNITS if rest.startswith(u)),None)
    if unit is None: return None
    return pre,num,unit,rest[len(unit):]
def segs_for(m,u):
    """板の中の字の並び：[(文字, フォント, 色)]。数字は大きく赤、単位は小さく"""
    t=m['text']; P=parse_num(t) if m['kind'] in('num','big','crowd','offer') else None
    if P:
        pre,num,unit,post=P
        v=float(num); dec=len(num.split('.')[1]) if '.' in num else 0
        if (dec or v>=10 or unit=='倍') and m['kind']!='offer' and u<0.4: k=1-(1-u/0.4)**3; num=f'{v*k:.{dec}f}'
        out=[]
        if pre: out.append((pre,fU,BLACK))
        out+= [(num,fN,RED),(unit,fU,RED)]
        if post: out.append((post,fU,BLACK))
        return out
    out=[]
    for mm in re.finditer(r'([0-9０-９.,〜万千]+[倍人円時間日枚つ]*)|([^0-9０-９.,〜万千]+)',t):
        out.append((mm.group(0),fS,RED if mm.group(1) else BLACK))
    return out
def seg_w(sg): return sum(f.getlength(x) for x,f,_ in sg)
def icon_for(m,u):
    k=m['kind']
    if k=='clock': return CLKI[int(max(0,u)/0.5)%12]
    return ICON.get(k)
def card_w(m):
    sg=segs_for(m,9); ic=icon_for(m,0)
    return int(PADX*2+seg_w(sg)+((ic.width+18) if ic else 0))
def draw_card(m,u,w):
    """幅 w・高さ CH の板（影つき）を作る。字と絵は板の中で左右の真ん中に、絵は字の左"""
    sg=segs_for(m,u); ic=icon_for(m,u); M=24
    im=Image.new('RGBA',(w+M*2,CH+M*2),(0,0,0,0))
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((M,M+7,M+w,M+7+CH),radius=RAD,fill=(0,0,0,110)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d=ImageDraw.Draw(im); d.rounded_rectangle((M,M,M+w,M+CH),radius=RAD,fill=WHITE)
    cw=seg_w(sg)+((ic.width+18) if ic else 0); x=M+(w-cw)/2
    if ic: im.alpha_composite(ic,(int(x),int(M+(CH-ic.height)/2))); x+=ic.width+18
    base=M+CH/2+FN*0.36 if any(f is fN for _,f,_ in sg) else M+CH/2+FS*0.36   # そろえる線（字の下）
    for t,f,c in sg:
        asc=f.getbbox('0')[3] if t[0].isdigit() else f.getbbox('あ')[3]
        d.text((x,base-asc),t,font=f,fill=c); x+=f.getlength(t)
    return im
# 文（。？で終わる所）ごとにまとめる
PH=E['phr']
def sent_end(t):
    cand=[i for i,p in enumerate(PH) if p['s']-0.35<=t<=p['e']+0.1]
    for i in cand[-1:]:
            j=i
            while j<len(PH)-1 and not PH[j]['t'].endswith(('。','？')): j+=1
            return PH[j]['e'],j
    return t+1.5,-1
vet_iv=[(s['t'],s['e']) for s in S if s['src']=='SENSEI']
G={}
for m in E['mg']:
    if m['kind'] in('top','cta'): continue
    e,j=sent_end(m['t']); G.setdefault((m['line'],j),{'e':e,'items':[]})['items'].append(m)
GROUPS=sorted(G.values(),key=lambda g:g['items'][0]['t'])
for gi,g in enumerate(GROUPS):
    it=g['items']; t0=it[0]['t']; t1=it[-1]['t']
    end=max(g['e']+0.2,t1+1.1)
    if gi+1<len(GROUPS): end=min(end,GROUPS[gi+1]['items'][0]['t']-0.05)
    g['end']=end
    # 置き場所：獣医の顔が出ている間は胸の辺り、それ以外は上
    low=any(a<end and b>t0 for a,b in vet_iv)
    ws=[card_w(m) for m in it]; W1=max(ws)
    if len(it)==2 and ws[0]+ws[1]+GAPX<=1000:
        rows=[[0,1]]
    else: rows=[[k] for k in range(len(it))]
    # 横並びは各板の幅をそろえる（大きい方に）
    for r in rows:
        if len(r)==2: wr=max(ws[0],ws[1]); ws[0]=ws[1]=wr
    if len(rows)>1: wr=max(ws); ws=[wr]*len(ws)
    hT=len(rows)*CH+(len(rows)-1)*GAPY
    y0=(1035-hT) if low else (175 if t0>HOOK else 330)
    for ri,r in enumerate(rows):
        tw=sum(ws[k] for k in r)+GAPX*(len(r)-1); x=540-tw/2
        for k in r:
            it[k]['_cx']=x+ws[k]/2; it[k]['_cy']=y0+ri*(CH+GAPY)+CH/2; it[k]['_w']=ws[k]; it[k]['_end']=end; x+=ws[k]+GAPX
json.dump([{'items':[(m['text'],m['kind'],round(m['t'],3)) for m in g['items']],'end':round(g['end'],3),'low':any(a<g['end'] and b>g['items'][0]['t'] for a,b in vet_iv)} for g in GROUPS],open(D+'/mg_groups.json','w'),ensure_ascii=False)
def ease_pop(u,D=0.2):
    if u>=D: return 1.0,1.0
    x=u/D
    # 0.6 → 1.08 → 1.0 のなめらかな はずみ（back ease out）
    c1=1.70158*1.2; c3=c1+1; e=1+c3*(x-1)**3+c1*(x-1)**2
    return 0.6+0.4*e, min(1.0,x*1.6)
def ease_out(v,D=0.18):
    if v>=D: return 1.0,1.0
    x=1-max(0.0,v)/D; e=x*x*(3-2*x)
    return 1.0-0.15*e, 1.0-e   # 小さくなりながら消える
CACHE={}
def mg(fr,t):
    for m in E['mg']:
        k=m['kind']
        if k=='top':
            if not m['t']<=t<m['e']: continue
            u=t-m['t']; out=max(0.0,min(1.0,(m['e']-t)/0.18))
            n=min(len(m['text']),int(u/0.09)+1); txt=m['text'][:n]
            f=fT; tw=f.getlength(m['text']); x0=(W-tw-130)/2
            lay=Image.new('RGBA',(W,190),(0,0,0,0)); d=ImageDraw.Draw(lay); d.text((x0,30),txt,font=f,fill=WHITE,stroke_width=6,stroke_fill=BLACK)
            if n==len(m['text']) and u>len(m['text'])*0.09+0.1: lay.alpha_composite(check_icon(),(int(x0+tw+24),34))
            blend(fr,rgba_np(lay),0,90,out); continue
        if k=='cta':
            if not m['t']<=t<m['e']: continue
            u=t-m['t']; sc,al=ease_pop(u); sc*=1+0.03*math.sin(u*7)
            im=CTA[m['text']]; w,h=im.size; sw,sh_=int(w*sc),int(h*sc); px,py=540,780
            blend(fr,rgba_np(im.resize((sw,sh_),Image.LANCZOS)),int(px-sw/2),int(py-sh_/2),al)
            for j in range(3):
                yy=py+h/2+16+j*44+int(8*math.sin(u*6-j))
                ar=Image.new('RGBA',(84,40),(0,0,0,0)); ImageDraw.Draw(ar).polygon([(0,0),(84,0),(42,38)],fill=(255,214,0,255),outline=(0,0,0,255))
                blend(fr,rgba_np(ar),int(px-42),int(yy),al*(0.55+0.45*((j+int(u*4))%3==0)))
            continue
        if '_end' not in m or not m['t']<=t<m['_end']: continue
        u=t-m['t']; sc,al=ease_pop(u); s2,a2=ease_out(m['_end']-t); sc*=s2; al*=a2
        animated = k=='clock' or (u<0.42 and parse_num(m['text']) is not None and k!='offer')
        key=(id(m),int(u*30) if animated else -1)
        im=CACHE.get(key)
        if im is None:
            im=draw_card(m,u,int(m['_w']))
            if not animated: CACHE[key]=im
        if abs(sc-1)>0.004:
            w,h=im.size; im2=im.resize((max(1,int(w*sc)),max(1,int(h*sc))),Image.BILINEAR)
        else: im2=im
        sp=rgba_np(im2)
        blend(fr,sp,int(m['_cx']-sp.shape[1]/2),int(m['_cy']-sp.shape[0]/2),al)
def check_icon(size=110):
    im=Image.new('RGBA',(size,size),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse((0,0,size-1,size-1),fill=GREEN)
    d.line((size*.25,size*.52,size*.43,size*.7,size*.76,size*.32),fill=WHITE,width=int(size*.12),joint='curve'); return im
def cta_img(t):
    f=ImageFont.truetype(FH,72)
    w=int(f.getlength(t)+PADX*2); M=24; im=Image.new('RGBA',(w+M*2,CH+M*2),(0,0,0,0))
    sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((M,M+7,M+w,M+7+CH),radius=RAD,fill=(0,0,0,110)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d=ImageDraw.Draw(im); d.rounded_rectangle((M,M,M+w,M+CH),radius=RAD,fill=(255,214,0)); d.text((M+PADX,M+(CH-72*1.18)/2),t,font=f,fill=BLACK); return im
CTA={m['text']:cta_img(m['text']) for m in E['mg'] if m['kind']=='cta'}
# ---- 見本：PREVIEW="a,b" なら base の該当コマに重ねて 0.1 秒ごとの PNG を出すだけ
if os.environ.get('PREVIEW'):
    a_,b_=map(float,os.environ['PREVIEW'].split(',')); od=os.environ.get('PVDIR','/tmp/pv'); os.makedirs(od,exist_ok=True)
    dec=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{a_:.3f}','-i',D+'/base.mp4','-t',f'{b_-a_+0.2:.3f}','-vf','fps=10','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    k=0
    while True:
        raw=dec.stdout.read(W*H*3)
        if len(raw)<W*H*3: break
        t=a_+k/10; fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)/255.0
        marks(fr,t)
        for a,b,sp in CI:
            if a<=t<b: blend(fr,sp,0,CAPY)
        mg(fr,t)
        Image.fromarray((np.clip(fr,0,1)*255).astype(np.uint8)).resize((360,450)).save(f'{od}/{t:07.2f}.png'); k+=1
    sys.exit(0)
# ---- 1コマずつ重ねる
NF=round(DUR*FPS)
dec=subprocess.Popen(['ffmpeg','-v','error','-i',D+'/base.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
out=OUT or D+'/final_noaudio.mp4'
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',D+'/mix.wav',
    '-map','0:v','-map','1:a','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',f'{DUR:.3f}','-movflags','+faststart',out],stdin=subprocess.PIPE)
last=None
for n in range(NF):
    t=n/FPS
    raw=dec.stdout.read(W*H*3)
    if len(raw)<W*H*3: raw=last
    last=raw
    fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)/255.0
    marks(fr,t)
    if t<HOOK:
        blend(fr,BANDNP,0,0)
        pz=0.5+0.5*math.sin(t*2*math.pi*2.2)
        fr[BAND-10:BAND,:]=fr[BAND-10:BAND,:]*0+np.array([0.96,0.01,0.02])
        a=0.55*pz; th=14
        for sl in (np.s_[BAND:BAND+th,:],np.s_[H-th:H,:],np.s_[BAND:H,0:th],np.s_[BAND:H,W-th:W]): fr[sl]=fr[sl]*(1-a)+np.array([1.0,0,0])*a
    for a,b,sp in CI:
        if a<=t<b: blend(fr,sp,0,CAPY)
    mg(fr,t)
    enc.stdin.write((np.clip(fr,0,1)*255+0.5).astype(np.uint8).tobytes())
    if n%1500==0: print(ID,'frame',n,'/',NF,flush=True)
enc.stdin.close(); enc.wait(); dec.kill(); print('done',out)
