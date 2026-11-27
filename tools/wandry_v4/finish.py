import json,subprocess,re,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
B='~/work/wandry_vsl_honex'
W,H,FPS=1080,1350,30; BAND=300
E=json.load(open(B+'/b4/edl.json')); DUR=E['DUR']
FH='~/work/wandry_vsl_honex/fonts/ヒラギノ角ゴシック W8.ttc'; FC='~/work/wandry_vsl_honex/fonts/ヒラギノ角ゴシック W7.ttc'
RED=(244,2,4); WHITE=(255,255,255); BLACK=(0,0,0)
# ---- 帯（頭だけ。参考と同じ：黒地・赤と白の太字2行・大事な語は赤い座布団に黒字）
fb=ImageFont.truetype(FH,82)
ROWS=[[('これで',RED,0),('愛犬の',WHITE,0),('トイレの',RED,0)],[('失敗',BLACK,1),('が今すぐ止まる。',WHITE,0)]]
band=Image.new('RGBA',(W,BAND),(0,0,0,255)); d=ImageDraw.Draw(band)
ys=[62,165]
for row,y in zip(ROWS,ys):
    tw=sum(fb.getlength(t)+(24 if p else 0) for t,_,p in row); x=(W-tw)/2
    for t,c,p in row:
        w=fb.getlength(t)
        if p:
            d.rounded_rectangle((x,y-4,x+w+24,y+fb.size+10),radius=16,fill=RED); d.text((x+12,y),t,font=fb,fill=c); x+=w+24
        else: d.text((x,y),t,font=fb,fill=c); x+=w
# ---- 字幕（参考：白の太字・細い黒ふち・影・2行・下から15%）
fc=ImageFont.truetype(FC,58)
chars=json.load(open(B+'/vo/Ojii_tight_v4_chars.json')); ks=''.join(c['c'] for c in chars)
kph=[(m.start(),m.end()-1) for m in re.finditer(r'[^、。？]+[、。？]',ks)]
L=json.load(open(B+'/script/lines.json')); txt=''.join(l['text'] for l in L[:4])
dph=re.findall(r'[^、。？]+[、。？]?',txt)
ph=[(chars[a]['s'],chars[b]['e'],t.rstrip('、。')) for (a,b),t in zip(kph,dph)]
# 参考は1枚の字幕に1〜2句。短い句は次とまとめる
caps=[];i=0
while i<len(ph):
    a,b,t=ph[i]
    if i+1<len(ph) and len(t)+len(ph[i+1][2])<=16 and len(t)<=6:
        caps.append((a,ph[i+1][1],[t,ph[i+1][2]])); i+=2
    else:
        if len(t)>9:
            cand=[k+1 for k,c in enumerate(t[:-2]) if c in 'でのをはにがもと' and k>=2 and t[k+1] not in 'でのをはにがもと']
            k=min(cand,key=lambda k:abs(k-len(t)/2)) if cand else len(t)//2
            caps.append((a,b,[t[:k],t[k:]]))
        else: caps.append((a,b,[t]))
        i+=1
caps=[(a,(caps[j+1][0] if j+1<len(caps) else DUR),r) for j,(a,b,r) in enumerate(caps)]
caps=[c for c in caps if c[0]>=3.80]  # 頭は帯が字幕の代わり（参考と同じ）
json.dump(caps,open(B+'/b4/captions.json','w'),ensure_ascii=False)
def cap_img(rows):
    lh=78; im=Image.new('RGBA',(W,lh*len(rows)+40),(0,0,0,0)); d=ImageDraw.Draw(im)
    for k,r in enumerate(rows):
        x=(W-fc.getlength(r))/2; y=10+k*lh
        sh=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(sh).text((x+2,y+4),r,font=fc,fill=(0,0,0,200)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)))
        d.text((x,y),r,font=fc,fill=WHITE,stroke_width=3,stroke_fill=BLACK)
    return im
CI=[(a,b,cap_img(r)) for a,b,r in caps]
# ---- 赤い印（参考：赤い光・赤い矢印・赤い稲妻）
def glow(fr,cx,cy,r,t,alpha=150):
    k=0.85+0.15*math.sin(t*10); g=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g)
    gd.ellipse((cx-r*k,cy-r*k,cx+r*k,cy+r*k),fill=(255,0,0,alpha)); fr.alpha_composite(g.filter(ImageFilter.GaussianBlur(r*0.45)))
def arrow(d,x1,y1,x2,y2,w=16):
    d.line((x1,y1,x2,y2),fill=(255,20,20,255),width=w); a=math.atan2(y2-y1,x2-x1); L=46
    d.polygon([(x2+math.cos(a)*10,y2+math.sin(a)*10),(x2-L*math.cos(a-0.5),y2-L*math.sin(a-0.5)),(x2-L*math.cos(a+0.5),y2-L*math.sin(a+0.5))],fill=(255,20,20,255))
def bolt(d,x,y,s=1.0,ang=0):
    pts=[(0,0),(38,-14),(26,6),(64,-6),(16,30),(30,8),(-6,20)]
    ca,sa=math.cos(ang),math.sin(ang)
    d.polygon([(x+s*(px*ca-py*sa),y+s*(px*sa+py*ca)) for px,py in pts],fill=(255,25,25,255))
# v4：参考（Honex 頭30秒）のやり方に合わせ、言葉が指す所だけに付ける。表は v4_報告.md
# 参考の決まり：問題の場所（喉）に赤い光＋矢印／ダメな選択肢を言う所は赤い色かぶりを一瞬／医者が話す所は何も無し
P=0.75  # 「叱る。」の後に足した間
def redcast(fr,u,dur,top=0):
    # 参考 22.0秒（nasal strips を「annoying」と言う所）の赤い色かぶり。2回点滅
    k=max(0.0,math.sin(math.pi*min(u/dur,1)*2))
    fr.alpha_composite(Image.new('RGBA',(W,H-top),(255,0,0,int(110*k))),(0,top))
MARK=[(4.91,6.31,'sniff'),   # 「犬のトイレの失敗を直すなら」：失敗の元＝床をかぐ鼻に、赤い光と矢印（参考 4.25秒の喉への矢印）
      (6.31,7.63,'nose'),    # 鼻のアップ：鼻を点滅（参考 25.5秒「not the nose」の鼻の点滅）
      (10.61,11.21,'cast'),  # 「通いません」：赤い色かぶり（ダメな選択肢）
      (18.354+P,18.954+P,'cast')]  # 「逆効果」：赤い色かぶり
def marks(fr,t):
    d=ImageDraw.Draw(fr)
    for a,b,k in MARK:
        if not a<=t<b: continue
        u=t-a
        if k=='sniff':
            x=810+80*(t-3.84)/(6.31-3.84); glow(fr,x,690,110,t,160); arrow(d,x-300,450,x-60,640)
        if k=='nose': glow(fr,740,515,150,t,170)
        if k=='cast': redcast(fr,u,b-a)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','qtrle',B+'/b4/overlay.mov'],stdin=subprocess.PIPE)
for n in range(int(DUR*FPS)):
    t=n/FPS; fr=Image.new('RGBA',(W,H),(0,0,0,0))
    marks(fr,t)
    if t<3.84: fr.alpha_composite(band,(0,0))
    for a,b,im in CI:
        if a<=t<b: fr.alpha_composite(im,(0,1065))
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait(); print('overlay ok')
