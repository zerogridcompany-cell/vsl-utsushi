#!/usr/bin/env python3
"""usage: check.py <video.mp4> [outdir]
ffprobe で開けるか確認し、始め・中ほど・終わりの3コマを横に並べた確認画像 <outdir>/<name>_3コマ.jpg を作る。
JSON (width,height,seconds,orientation,codec,size_mb,ok,frames) を出す。"""
import json, os, subprocess, sys
f = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(f), '_check')
os.makedirs(out, exist_ok=True)
try:
    p = json.loads(subprocess.run(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=width,height,codec_name:stream_side_data=rotation:format=duration,size','-of','json',f],capture_output=True,text=True,check=True).stdout)
    s = p['streams'][0]; w, h = s['width'], s['height']
    rot = 0
    for sd in s.get('side_data_list', []) or []:
        rot = abs(int(sd.get('rotation', 0) or 0))
    if rot in (90, 270): w, h = h, w
    dur = float(p['format']['duration'])
except Exception as e:
    print(json.dumps({'ok': False, 'error': str(e)})); sys.exit(1)
name = os.path.splitext(os.path.basename(f))[0]
img = os.path.join(out, name + '_3コマ.jpg')
ts = [min(0.5, dur*0.05), dur*0.5, max(dur-0.6, dur*0.9)]
tiles = []
for i, t in enumerate(ts):
    tp = os.path.join(out, f'.{name}_{i}.jpg')
    subprocess.run(['ffmpeg','-y','-v','error','-ss',f'{t:.2f}','-i',f,'-frames:v','1','-vf','scale=-2:480',tp],check=False)
    if os.path.exists(tp): tiles.append(tp)
if tiles:
    args = ['ffmpeg','-y','-v','error']
    for t in tiles: args += ['-i', t]
    args += ['-filter_complex', ''.join(f'[{i}]' for i in range(len(tiles))) + f'hstack=inputs={len(tiles)}' if len(tiles) > 1 else 'null', img]
    subprocess.run(args, check=False)
    for t in tiles: os.remove(t)
ori = '縦' if h > w else ('横' if w > h else '正方形')
print(json.dumps({'ok': True, 'width': w, 'height': h, 'seconds': round(dur,2), 'orientation': ori, 'codec': s.get('codec_name'), 'size_mb': round(os.path.getsize(f)/1e6,1), 'frames': img}, ensure_ascii=False))
