# 0.5秒ごとのコマ一覧（1枚＝60秒、12列×10行、時刻入り）
import sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
f,outp=sys.argv[1],sys.argv[2]; W,H=160,200
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',f'fps=2,scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
n=len(raw)//(W*H*3); font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',16)
for p in range((n+119)//120):
    sh=Image.new('RGB',(W*12,H*10)); d=ImageDraw.Draw(sh)
    for k in range(120):
        i=p*120+k
        if i>=n: break
        im=Image.frombytes('RGB',(W,H),raw[i*W*H*3:(i+1)*W*H*3]); x,y=(k%12)*W,(k//12)*H; sh.paste(im,(x,y))
        d.rectangle((x,y,x+52,y+18),fill='black'); d.text((x+2,y+1),f'{i/2:.1f}',font=font,fill='yellow')
    sh.save(f'{outp}_{p}.jpg',quality=78)
print(n,'frames',(n+119)//120,'sheets')
