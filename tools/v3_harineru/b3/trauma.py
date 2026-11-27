# v3 で足す「怖い所の効果音」。声の文字起こしの秒に合わせ、音の立ち上がりを言葉に当てる。
# 大きさ：その場の声（前後0.5秒の瞬間の大きさの最大）より GAP dB 下に、1か所ずつ合わせる
import subprocess,re,numpy as np
X='~/work/harineru_vsl_sleep/sfx3/'
EV=[ # 秒, 音, 言葉, 何の音, 声との差dB, 切る長さ
(21.50,'tick','夜中に目が覚めて','時計の秒針（夜中の静けさ）',8,2.2),
(26.80,'collapse_sofa','手間をかけた気絶','体がソファに崩れ落ちるドサッ',7,1.0),
(41.70,'pills','薬で延びる','薬びんの錠剤がジャラジャラ',8,1.2),
(45.50,'stumble','夜中にふらついて','暗い床をよろける足音',8,1.6),
(47.05,'bone','股の骨を折る','骨が折れるボキッ',6,0.7),
(53.70,'cell','一生の刑','鉄の扉がガシャン（閉じ込め）',6,1.8),
(55.15,'hell','地獄行きの刑','地の底のうなり',7,2.4),
(63.60,'neck','首・肩・背中は固まっている','首の骨がポキポキ',7,1.2),
(69.05,'heart2','怖いのは、この先です','重い心臓のドクン',6,1.6),
(72.00,'tick','4人に3人が1年以上続く','時計の秒針',8,2.4),
(75.50,'stroke','脳卒中が1.55倍','血管がドクドク→耳鳴り',7,2.2),
(77.75,'fall','倒れた人の2人に1人は','人が床に倒れるドサッ',6,1.0),
(79.30,'wheelchair','その日から歩けない','車いすの車輪がきしむ',8,1.4),
(81.00,'monitor','いちばん重い寝たきり','病室の心電図ピッ…ピッ',8,1.9),
(82.95,'flatline','脳卒中です','心電図が止まるピーーー',8,1.6),
(86.60,'snore','あなただけにとどまりません','大きないびき',8,1.8),
(88.40,'creak','寝返りのたびに','ベッドがギシッ・布団の音',7,1.2),
(90.80,'wife_sigh','隣の奥さんが目を覚ます','奥さんのため息',8,1.2),
(98.45,'man_sigh','2人とも口にしなくなります','重いため息',8,1.3),
(107.00,'tick','固まったまま起きている','時計の秒針',8,1.6),
(111.00,'neck','首も肩も固いまま','首の骨がポキポキ',7,1.0),
(113.30,'man_sigh','始まる前から疲れ切っている','疲れたため息',8,1.3),
(131.20,'heart2','体は起きる側に傾く','重い心臓のドクン',7,1.3),
(326.50,'tick','何時間も天井を見ているなら','時計の秒針',8,1.8),
(330.20,'man_sigh','休めた気がしない','重いため息',8,1.3),
]
def mmax(x,SR):
    p=subprocess.run(['ffmpeg','-nostats','-v','verbose','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128=framelog=verbose','-f','null','-'],input=np.concatenate([x,np.zeros((int(0.5*SR),2),np.float32)]).astype(np.float32).tobytes(),capture_output=True).stderr.decode()
    v=[float(m) for m in re.findall(r'M:\s*(-?[\d.]+)',p)]
    return max(v) if v else -70
def prep(load,name,cut,SR):
    x=load(X+name+'.mp3'); env=np.sqrt(np.convolve((x**2).mean(1),np.ones(int(0.01*SR))/int(0.01*SR),'same'))+1e-9
    db=20*np.log10(env); pk=db.max(); i=int(np.argmax(db>pk-14))   # 最初にはっきり鳴る所＝立ち上がり
    i=max(0,i-int(0.03*SR)); x=x[i:i+int(cut*SR)].copy()
    n=int(0.12*SR); x[-n:]*=np.linspace(1,0,n)[:,None]; m=int(0.005*SR); x[:m]*=np.linspace(0,1,m)[:,None]
    return x
def add(load,put,vo,LOG,SR,TAB):
    for t,name,word,what,gap,cut in EV:
        x=prep(load,name,cut,SR)
        a=int((t-0.5)*SR); b=int((t+len(x)/SR+0.5)*SR); vm=mmax(vo[a:b],SR)
        sm=mmax(x,SR); g=10**(((vm-gap)-sm)/20); put('sfx',x,t,g)
        LOG.append((name,round(t,2),round(vm-gap,1),f'怖い所：「{word}」{what}'))
        TAB.append(dict(t=t,name=name,word=word,what=what,gap=gap,vm=vm,g=g,cut=cut,len=round(len(x)/SR,2)))
