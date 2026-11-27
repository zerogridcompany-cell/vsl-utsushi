#!~/work/wandry_footage_1125/_scripts/.venv/bin/python
"""usage: sheet.py <行のフォルダ>  → <行>/_一覧.jpg  (各素材の中ほどのコマを並べ、ファイル名を下に書く)"""
import os, subprocess, sys, glob, json
from PIL import Image, ImageDraw, ImageFont
d = sys.argv[1]
vids = sorted(glob.glob(os.path.join(d, '*.mp4')))
if not vids: print('no videos'); sys.exit(0)
TH = 400; tiles = []
font = None
for fp in ['/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc', '/System/Library/Fonts/Hiragino Sans GB.ttc', '/System/Library/Fonts/Helvetica.ttc']:
    if os.path.exists(fp): font = ImageFont.truetype(fp, 14); break
for v in vids:
    dur = float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',v],capture_output=True,text=True).stdout.strip() or 1)
    tmp = '/tmp/_sheet_tile.jpg'
    subprocess.run(['ffmpeg','-y','-v','error','-ss',f'{dur/2:.2f}','-i',v,'-frames:v','1','-vf',f'scale=-2:{TH}',tmp])
    im = Image.open(tmp).convert('RGB')
    canvas = Image.new('RGB', (max(im.width, 230), TH + 22), 'white'); canvas.paste(im, (0, 0))
    ImageDraw.Draw(canvas).text((3, TH + 3), os.path.basename(v)[:40], fill='black', font=font)
    tiles.append(canvas)
W = 1900; rows = []; row = []; x = 0
for t in tiles:
    if x + t.width > W and row: rows.append(row); row = []; x = 0
    row.append(t); x += t.width + 6
if row: rows.append(row)
H = len(rows) * (TH + 28)
sheet = Image.new('RGB', (W, H), (230, 230, 230)); y = 0
for r in rows:
    x = 0
    for t in r: sheet.paste(t, (x, y)); x += t.width + 6
    y += TH + 28
sheet.save(os.path.join(d, '_一覧.jpg'), quality=82)
print(os.path.join(d, '_一覧.jpg'), len(vids))
