# 「叱る。」の後に間を足す（声の中身はそのまま）。文字時刻も同じだけずらす
import json,subprocess
B='~/work/wandry_vsl_honex'; CUT=17.41; P=0.75
subprocess.run(['ffmpeg','-v','error','-y','-i',B+'/vo/Ojii_tight.wav','-filter_complex',
 f'[0]asplit[a][b];[a]atrim=0:{CUT},asetpts=PTS-STARTPTS[x];[b]atrim={CUT},asetpts=PTS-STARTPTS[y];anullsrc=r=48000:cl=mono,atrim=0:{P}[s];[x][s][y]concat=n=3:v=0:a=1,aformat=channel_layouts=mono[o]',
 '-map','[o]','-ar','48000',B+'/vo/Ojii_tight_v4.wav'],check=True)
c=json.load(open(B+'/vo/Ojii_tight_chars.json'))
sh=lambda t: t if t<CUT else round(t+P,3)
json.dump([{'c':x['c'],'s':sh(x['s']),'e':sh(x['e'])} for x in c],open(B+'/vo/Ojii_tight_v4_chars.json','w'),ensure_ascii=False)
print('ok')
