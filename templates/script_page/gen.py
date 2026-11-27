import html
R=6.8  # 参考の秒×字数の目安
S=[]  # (番号, 段の名前, 参考の時刻, 段の役目, [rows])
def row(rid,ref_ja,ref_en,sec,voice,ji,e,cite='',new=False): return dict(rid=rid,rja=ref_ja,ren=ref_en,sec=sec,v=voice,ji=ji,e=e,cite=cite,new=new)
S.append(('01','フック','0:00–0:07','眠れないの「本当の理由」と「今夜から」を言い、答えは「私ならこうする」で最後まで待たせる',[
row('1-1','いびきをかく本当の理由と、今夜それを止める方法。','The real reason you snore and how to fix it tonight.',2.6,'眠れない本当の理由と、今夜それを止める方法。','眠れない本当の理由と／今夜それを止める方法','暗い寝室で天井を見つめて目を開けたままの60代の女性 → 枕元の時計が2:47',''),
row('1-2','もし今夜、寝る前にいびきを止めなきゃいけないなら、私はこうします。','If I needed to stop snoring before bed tonight, here\'s exactly what I\'d do.',4.0,'もし私が、今夜眠れないとしたら、寝る前にこうします。','私なら、寝る前にこうする','マイクの前の専門家（体のケアの講師・白衣なし）')]))
S.append(('02','他の手が効かない訳（3つ）','0:07–0:32','相手が思いつく手を3つ、短く切る。3つ目で「問題は体の中にある」と言う',[
row('2-1','まず、鼻テープにお金は使いません。鼻の穴は広がります。でも、いびきは鼻ではなく喉で起きるんです。','First, I wouldn\'t waste money on those nasal strips. They open up your nostrils just fine. Problem is, snoring doesn\'t happen in your nose. It happens in your throat.',8.9,'まず、高い枕やマットレスに何万円も使いません。寝心地は良くなります。でも、眠れないのは寝具のせいではなく、体の中で起きているんです。','✕ 高い枕・マットレス','寝具売り場で枕を押す手 → 新しい枕でも目を開けたままの寝顔'),
row('2-2','口テープも試しません。鼻が詰まっていたら、息を苦しくするだけ。それは解決ではなく、手間をかけた窒息です。','I also wouldn\'t try mouth tape. Because if you have allergies or a stuffy nose, you\'re just making it harder to breathe. That\'s not a fix. That\'s suffocation with extra steps.',9.1,'寝酒にも頼りません。寝つきは早くなります。でも夜中に目が覚めて、眠りは浅くなるだけ。それは眠りではなく、手間をかけた気絶です。','✕ 寝酒','グラスに注がれるお酒 → 夜中3時に目を覚まして水を飲む男性'),
row('2-3','特別な枕も何も変えません。問題は寝る姿勢ではなく、喉の中で起きている事だからです。','And those special pillows wouldn\'t change a damn thing. Because the problem isn\'t your position. It\'s what\'s happening inside your throat.',7.1,'眠りの音楽や睡眠アプリも、何も変えません。問題は耳でも頭でもなく、固まったままの体の中で起きている事だからです。','✕ 睡眠アプリ・音楽','スマホで波の音を流して目を閉じる → 眉間にしわ、肩が上がったまま')]))
S.append(('03','医者の答えが届かない訳','0:32–0:50','いちばん強い代わりの手（医者がすすめる物）を「効くけど一生続く」で切る',[
row('3-1','医者は CPAP をすすめるかもしれません。確かに効きます。口に送風機を付けて寝て、掃除して、毎月何万円も部品を買って、どこへでも持ち歩くなら。それは不便ではなく、一生の刑です。しかも、いびきの原因は何も直りません。','Now, your doctor might tell you to get a CPAP machine. And sure, those work. If you don\'t mind sleeping with a blower strapped to your mouth... That\'s not inconvenience. That\'s a life sentence. And it doesn\'t even fix what\'s causing the snoring in the first place.',18.7,'お医者さんは、睡眠薬を出すかもしれません。確かに、眠くはなります。でも、研究で分かっている事は、薬で延びる実質の睡眠時間は、たったの25分。夜中にふらついて、股の骨を折る危険は2.4倍。それを毎晩、何年も飲み続ける。それは、不便ではなく、一生の刑です。一生、地獄行きの刑です。しかも、眠れない原因は何も変わりません。','睡眠薬：延びるのは25分・骨折2.4倍','処方袋から錠剤を出す手 → 夜中の廊下でふらつく足元（白黒）','睡眠薬のまとめ（前回の調べ）')]))
S.append(('04','眠れない夜の体の中','0:50–1:13','体の中を見せて「問題は眠れない事ではない」とひっくり返す。仕組みを1段ずつ',[
row('4-1','これが、眠っている時のあなたの気道です。これを、こうしたい。あの激しい震えが、いびきの音です。でも、音は問題ではありません。これが、いびきがどれほど危険かです。','This is your airway when you sleep. We want to take that from this to this. That violent vibration you hear, that\'s the snoring. But the sound isn\'t the problem. This is how dangerous snoring is.',10.7,'これが、眠れない夜のあなたの体です。布団に入っても、首・肩・背中の筋肉は、昼間のまま固まっています。でも、眠れない事そのものが問題ではありません。本当に怖いのは、この先です。','布団に入っても、体は昼間のまま','横たわる人の体の CG。首から腰までの筋肉が赤く固まって光る'),
row('4-2','ここから始まります。あごが後ろへ下がると、舌の奥の気道が細くなり、空気が無理やり通って、奥の柔らかい所が震えます。','And here\'s where it starts. When your jaw slides back, the airway behind your tongue narrows to a slit. Air has to force its way through. And the soft tissue back there starts to vibrate. That vibration is the sound.',11.2,'眠れない夜は、4人に3人が1年以上続きます。そして、眠れない人は、脳卒中が1.55倍。脳卒中で倒れた人の2人に1人は、その日から歩けません。日本でいちばん重い寝たきり、要介護5の原因の1位は、脳卒中です。','74%が1年以上 → 脳卒中1.55倍 → 2人に1人が歩けない → 要介護5の原因1位','カレンダーが何か月もめくれる → 脳の血管の CG が赤く詰まる → 車いすの手すり → 介護ベッド（白黒）','カナダ388人／25本のまとめ／コペンハーゲン804人／国民生活基礎調査2025',True)]))
S.append(('05','眠れないのは、あなたひとりでは済まない','1:13–1:50','害を家族と毎日の暮らしに広げ、「払っているのはあなた」と言う',[
row('5-1','そして音は喉にとどまらず、部屋を満たします。奥さんが聞き、子どもが壁越しに聞く。ある夜から奥さんは何も言わなくなり、枕を持って別の部屋へ。それが当たり前になり、2人とも話さなくなる。','And it doesn\'t stay in your throat. It fills the room. Your wife hears it... She just takes her pillow and goes to the spare room or the couch. And that becomes normal. And neither of you talks about it anymore.',15.0,'そして、眠れない夜は、あなたの中にとどまりません。寝返りのたびに、隣で寝る家族が目を覚まします。ある夜から、家族は何も言わなくなり、そっと別の部屋で寝るようになる。それが当たり前になり、誰もそのことを口にしなくなります。','眠れない夜は、家族にも','寝返りの音で目を開ける隣の夫 → 枕を持って寝室を出る背中 → 2つの別々の部屋の明かり'),
row('5-2','多くの人がつなげていない事があります。音を出しているのはあなた。でも、代償を払っているのもあなたです。体は一晩中、空気を動かすために働いている。8時間寝ても頭痛で目覚め、口が乾き、始まる前から疲れ切っている。昼過ぎにはもう限界。それを年のせいにする。','Now here\'s what most people never connect. You\'re the one making the noise. But you\'re also the one paying for it... By mid-afternoon, you\'re gone. And you blame your age.',17.5,'多くの人がつなげていない事があります。眠れないのはあなた。でも、その代わりを払っているのも、あなたです。体は一晩中、力を抜けないまま起きている。朝は頭が重く、首も肩も固いまま、1日が始まる前から疲れ切っている。昼過ぎにはもう限界。そして、それを年のせいにするんです。','払っているのは、あなた','朝の洗面所で首をさする → 昼のソファでうとうと → 鏡の前でため息')]))
S.append(('06','あなたのせいではない・仕組み','1:50–2:10','責めない。「性格でも年でもなく、体の仕組み」と言い切る',[
row('6-1','はっきり言っておきたい。ほとんどの患者さんが同じ事を言います。これは性格の欠点でも、意志の弱さでも、体重のせいでもない。30ポンド痩せて、前よりいびきが大きくなった人もいる。仕組みの問題です。筋肉がゆるむと、あごが後ろへ下がる。気合いでも、ダイエットでも、どうにもならない。','I want to be clear about something... This isn\'t a character flaw. It isn\'t discipline. And it isn\'t your weight... It\'s mechanical. Your jaw slides back when the muscles relax. You can\'t will that away. And you can\'t diet it away.',18.6,'はっきり言っておきます。ほとんどの患者さんが同じ事を言います。でも、これは気持ちの弱さでも、年のせいでもありません。体の仕組みです。昼間の緊張で固まった筋肉は、布団に入っただけでは、ゆるまない。眠ろうと頑張るほど、体は起きる側に傾きます。気合いでも、羊を数えても、どうにもならないんです。','気持ちでも、年でもない。体の仕組み','目を閉じて羊を数える → 眉間にしわ。体の CG で筋肉の赤が消えない')]))
S.append(('07','答えの形','2:10–2:25','答えを1つにする。「固まった体を、毎晩、時間をかけてほぐす」',[
row('7-1','では、実際にどうするか。眠っている間、あごが後ろへ下がらないようにする。あごが前、気道が開く。震えなし、音なし。体はやっと休める。奥さんはベッドに戻り、あなたは本当に眠った人のように目覚める。','So what do you actually do about it? You keep the jaw from sliding backward while you sleep... She comes back to bed. And you wake up like someone who actually slept.',15.1,'では、実際にどうするか。眠ろうと頑張るのをやめて、1日で固まった体を、毎晩、時間をかけてほぐすんです。筋肉がほぐれる。体が休む側に切り替わる。眠りは、向こうからやって来る。家族は同じ部屋に戻り、あなたは、本当に休めた人の顔で目を覚まします。','答え：固まった体を、毎晩、時間をかけてほぐす','筋肉の赤が背中から首へ順に青く変わる CG → 朝日の中で伸びをする')]))
S.append(('08','似た物が届かない訳（2つ）','2:25–3:15','「考え方は正しいのに届かない物」を2つ。1つ目は国も知っているのに続かない、2つ目は逆の働きの物',[
row('8-1','医者は何十年も前から知っています。だから歯医者は専用の装置を作る。それは効きます。問題は値段。約2,000ドルと通院、型取り、何か月もの待ち、保険はきかない。多くの人はその数字を聞いて、元の眠り方に戻ります。','Doctors have known this for decades. That\'s why dentists make custom devices for it... Around $2,000 plus appointments... Most people hear that number and go right back to sleeping the way they were.',22.6,'これは、国も知っています。厚生労働省の睡眠ガイドは「寝る前の1時間はリラックスを」。日本睡眠学会は「薬の前に、寝る前の過ごし方を変える」。体の力を順に抜いていく方法は、眠りの点数をはっきり良くしました。ただし、くり返しの練習が要る。マッサージに通えば、1回数千円を週に何回も。ほとんどの人は続かず、元の夜に戻ります。','厚労省「寝る前の1時間はリラックスを」','厚労省の睡眠ガイドの表紙の寄り → マッサージ店の待合 → 財布から出るお札','健康づくりのための睡眠ガイド2023 p.28〜29／日本睡眠学会ガイドライン／31試験・2,277人'),
row('8-2','だから皆ネットで探す。ここで警告しておきたい。ほとんどは形だけまねて、原理をまねていない。多くは歯ぎしり用で、正反対の仕事。歯ぎしりはあごを止め、いびきはあごを前へ動かす必要がある。同じ口の中のプラスチックでも、まったく違う仕事です。','So they look online instead. And this is where I have to warn you. Most of what you\'ll find copies the shape of a MAD without copying the principle... Completely different task. And one of them does nothing for the noise.',20.0,'だから、皆ネットで探します。ここで、警告しておきたい。ほとんどの電動マッサージ器や、つぼ押しグッズは、形はまねても、原理をまねていません。研究では、ほどよい圧は体を休む側に切り替えました。でも、軽くなでるような刺激は、逆に体を起こす側に傾けたんです。強い振動も同じ。同じ「押す」でも、まったく逆の仕事です。','同じ「押す」でも、逆の仕事','電動マッサージ器の振動の寄り → 目がさえて天井を見る → 体の CG が赤に戻る','ほどよい圧と軽くなでる刺激の比べ（PMID 19283590）')]))
S.append(('09','3つの条件','3:15–3:40','選ぶ時に大事な事を3つ言い、次の商品の段で1つずつ満たす',[
row('9-1','試すなら、大事な事は3つ。本当にあごを前に出す事。薄くて柔らかい事。分厚い物は夜中に外れる。そして箱から出してその夜に使える事。煮る必要なし、型取りなし。原理は30年正しかった。間違っていたのは届け方です。','So if you\'re going to try, three things matter. It has to actually advance the jaw... It has to be thin and flexible... And it should work the first night straight out of the box... The principle has been right for 30 years. What\'s been wrong is how it gets delivered.',26.7,'試すなら、大事な事は3つ。1つ目、なでるのでも振動でもなく、ほどよい圧が、体の面に同時にかかる事。2つ目、背中だけでなく、首の付け根まで届く事。首が固いままでは、体はゆるみません。3つ目、練習も電気もいらず、寝ころぶだけでその夜からできる事。考え方は、ずっと正しかった。間違っていたのは、届け方です。','①ほどよい圧を面で ②首の付け根まで ③寝ころぶだけ','3つの条件が1つずつ札で出る')]))
S.append(('10','商品','3:40–4:36','最後の壁を壊す物として出し、3つの条件を1つずつ満たす',[
row('10-1','だから Honex があります。1つ目、あごを動かす。気道が開く角度に下あごを前で保つ。歯医者が2,000ドルで作るのと同じ位置。','That\'s exactly why Honex exists. Start with the first one it moves the jaw... That\'s the same jaw positioning a dentist charges $2,000 to build for you.',16.7,'だから、ハリネルがあります。1つ目、ほどよい圧を面で。約7,992本のトゲの先が、あなたの体重を細かく分けて、背中全体に同じ圧をかけます。なでるのでも、振動でもありません。自分の体重だけです。','約7,992本のトゲの先が、体重を分ける','マットの寄り、蓮の花のトゲ → 寝ころぶと背中の面に圧が広がる CG','トゲの数：商品の事実'),
row('10-2','2つ目、薄い。2.3ミリ、クレジットカードより薄い。朝、床で見つける事もない。口を開け、話し、水も飲め、どんな向きでも眠れる。ほとんどの人は数分で気にならなくなる。','Second thin. 2.3 millimeters. Thinner than a credit card... Most people stop noticing it within a few minutes.',17.3,'2つ目、首の付け根まで。専用の首の枕が、首のくぼみに沿って、背中と同時に首を支えます。チクチクは、最初の30秒がいちばん強く、そのあと落ち着いていきます。ほとんどの人は、数分でじんわり温かさを感じます。','首の枕で、首の付け根まで','首の枕に頭を乗せる → 首のくぼみの CG','30秒で山を越える（Olsson 2011）'),
row('10-3','3つ目、今夜使える。医療用の熱可塑性樹脂が数秒で口に合う。煮ない、型取りトレーなし、一発勝負なし。箱から出して入れるだけ。2,000ドルと何か月もの通院の代わりに、今夜。','Third, it works tonight... You take it out of the box and you put it in. That\'s the whole setup. Everything a dentist gives you after months of appointments and $2,000. Tonight.',16.6,'3つ目、寝ころぶだけ。練習もいらない。電気もいらない。袋から出して、布団の上に広げて、寝る前の10分、寝ころぶだけ。国が勧める「寝る前の力抜き」が、今夜から毎晩の習慣になります。','寝ころぶだけ。今夜から','袋から出して布団に広げる → 寝ころぶ → 時計が10分進む'),
row('10-4','朝には効いたか分かる。あなたか隣の人が。効かなければ60日で全額返金。返品不要、理由も聞かない。最悪でも一晩試すだけ。','You\'ll know by morning whether it works... you\'ve got 60 nights to get every cent back... Worst case, you\'re out one night finding out.',13.2,'朝起きた時の体の軽さで、分かります。もし合わなければ、30日間の返金保証があります。最悪でも、何晩か試すだけです。','30日間 返金保証','朝、首を回して軽さに気づく顔','保証：店の条件（15日使った後・到着から30日以内）',True)]))
S.append(('11','使った後の経過','4:36–5:40','使った日から順に、良くなっていく事を言う',[
row('11-1','1日目、いびきが止まり、彼女は朝まであなたのベッドで眠る。2〜3日目、頭痛なしで目覚める。1週目、すでに休めた状態で起きる。2週目、また同じ部屋で寝られる。1か月目、家の空気が変わり、体は8時間の労働ではなく8時間の休息を得る。','Night 1. The snoring stops... Night 2-3. You wake up without the headache... Week 1... Week 2... Month 1. The tension at home goes with it... And your body\'s finally getting 8 hours of rest instead of 8 hours of work.',48.6,'1日目。寝る前の10分で、固まった背中と首が、じんわりほぐれていくのが分かります。2〜3日目。朝の首と肩の重さが違います。1週目。布団に入るのが、怖くなくなります。2週目。家族と、また同じ部屋で眠れる。1か月目。眠れない夜の数が減り、体は、一晩中起きている代わりに、一晩中休めるようになります。それが、私がいちばん大事にしている所です。','1日目 → 1週目 → 1か月目','夜の寝室・10分のタイマー → 朝の伸び → 家族と並んだ布団')]))
S.append(('12','証拠と保証','5:40–6:23','使った人の声と保証で、最後の疑いをつぶす',[
row('12-1','200万人以上がいびきを止めた。（客の声3人）60日返金保証。完全に止まらなければメールで全額返金。','Over 2 million people have used Honex... (3 customer voices) ...60 day money back guarantee.',39.8,'すでに多くの方が、寝る前の10分にハリネルを使っています。（客の声）「寝る前に寝ころぶのが、1日でいちばん楽しみになった」「首の枕が、ちょうど首のくぼみにはまる」「チクチクは最初だけ。すぐ温かくなる」。30日間の返金保証つき。合わなければ、全額お返しします。','30日間 返金保証','客の声の自撮り風 3人（60代女性・50代男性・70代女性）','客の声は作った値（技術テスト）',True)]))
S.append(('13','オファーと締め','6:23–6:54','今買う訳 → 「もし〇〇なら」を3つ → 行動は1つ',[
row('13-1','今なら1つ買うともう1つ無料。1つは家に、1つは旅行かばんに。ただ、医療用の素材なので作れる数が限られ、前回は6日で売り切れた。','Right now they\'re running a buy one get one deal... Last time they ran this offer, sold out in 6 days.',20.6,'今なら、マットと首の枕と収納袋の3点セットが、23,800円。収納袋に丸めれば、旅行先でも使えます。ただ、先に言っておきます。作れる数が限られていて、前回は6日で売り切れました。','3点セット 23,800円','3点を並べた商品撮影 → 丸めて収納袋へ','値段：店の今の値段。「6日で売り切れ」は作った値'),
row('13-2','もし8時間ベッドにいて3時間しか寝ていない気がするなら。どんなに早く寝ても疲れているなら。元気も、頭のさえも、人生も取り戻したいなら、今すぐ下を。今夜 Honex を試して。毎晩の窒息を止めて、眠りを取り戻して。また売り切れる前に。','If you\'ve been spending 8 hours in bed and waking up feeling like you got 3 hours of sleep... Click now before they sell out again.',18.2,'もし、布団に入っても、何時間も天井を見ているなら。何時間寝ても、休めた気がしないなら。朝の軽さも、昼のはっきりした頭も、これからの元気な毎日も取り戻したいなら。今夜、ハリネルに寝ころんでください。眠れない夜を、今夜で終わりにしてください。また売り切れる前に、今すぐ下の商品リンクから在庫を確かめてみてください。','今夜、寝ころんでください','最初の天井を見つめる女性 → 同じ人がハリネルの上で目を閉じ、力が抜けた顔')]))
OVR={
'2-1':'まず、高い枕やマットレスに何万円も使いません。寝心地は良くなる。でも、眠れないのは、外的要因ではなく、内的要因で起きているんです。',
'2-3':'睡眠アプリや眠りの音楽も、何も変えません。問題は耳ではなく、固まった体の中にあるからです。',
'4-1':'これが、眠れない夜のあなたの体です。布団に入っても、首・肩・背中は昼間のまま固まっている。でも、眠れない事が問題なのではありません。怖いのは、この先です。',
'4-2':'眠れない夜は、4人に3人が1年以上続く。眠れない人は、脳卒中が1.55倍。倒れた人の2人に1人は、その日から歩けない。いちばん重い寝たきりの原因の1位は、脳卒中です。',
'5-1':'そして、眠れない夜が与える影響は、あなただけにとどまりません。寝返りのたびに、隣の奥さんが目を覚ます。ある夜から奥さんは何も言わなくなり、そっと別の部屋で寝るようになる。それが当たり前になり、2人とも口にしなくなります。',
'5-2':'多くの人がつなげていない事があります。眠れないのはあなた。でも、その代償を払うのも、あなたです。体は一晩中、固まったまま起きている。8時間寝ても、朝は頭が重く、首も肩も固いまま、始まる前から疲れ切っている。昼過ぎにはもう限界。そして、年のせいにするんです。',
'6-1':'はっきり言っておきます。ほとんどの患者さんが同じ事を言います。でも、これは気持ちの弱さでも、年のせいでもない。体の仕組みです。昼間に固まった筋肉は、布団に入っただけではゆるまない。眠ろうと頑張るほど、体は起きる側に傾く。気合いでも、羊を数えても、どうにもならないんです。',
'7-1':'では、どうするか。眠ろうと頑張るのをやめて、1日で固まった体を、毎晩、時間をかけてほぐすんです。体が休む側に切り替わり、眠りは向こうからやって来る。家族は同じ部屋に戻り、あなたは本当に休めた顔で目を覚まします。',
'8-2':'だから、皆ネットで探します。ここで、警告しておきたい。ほとんどの電動マッサージ器やつぼ押しグッズは、体をほぐせるような形はまねても、原理をまねていません。軽くなでる刺激や強い振動は、体を休ませるどころか、逆に起こしてしまう。同じ「押す」でも、まったく逆の仕事なんです。',
'13-2':'もし、布団に入っても、何時間も天井を見ているなら。何時間寝ても、休めた気がしないなら。朝の軽さも、元気な毎日も取り戻したいなら。今夜、ハリネルに寝ころんでください。また売り切れる前に、今すぐ下の商品リンクから在庫を確かめてみてください。'}
NOCITE={'8-2'}
for _a in S:
    for _r in _a[4]:
        if _r['rid'] in OVR: _r['v']=OVR[_r['rid']]
        if _r['rid'] in NOCITE: _r['cite']=''
HOOKS=[('A（本文の1-1・決定）','<span class="r">眠れない</span>本当の理由と、<br><span class="p">今夜それを止める</span>方法。','眠れない本当の理由と、今夜それを止める方法。','参考1の1行目「The real reason you snore and how to fix it tonight.」をそのまま写した形'),
('E（脳卒中）','眠れない夜を<span class="p">放っておくと</span><br><span class="r">脳卒中が1.55倍</span>。','眠れない夜を、年のせいにしていませんか。それを放っておくと、脳卒中は1.55倍です。','怖い鎖の頭を、そのまま数字で言い切る'),
('B（参考2の形）','<span class="r">睡眠薬</span>でも<span class="r">枕</span>でもない。<br>眠れないのは<span class="p">体がほぐれていない</span>問題。','眠れない夜を、今夜から変える方法。睡眠薬でも、サプリでも、高い枕でもありません。眠れないのは、実は「体が固まったまま、ほぐれていない」問題です。','参考2（かかとの痛み）の「〇〇でも〇〇でもない。実は△△の問題」'),
('C（寝たきり）','<span class="r">寝たきり</span>の原因の1位は脳卒中。<br>その入口が<span class="p">毎晩の眠れない</span>。','日本でいちばん重い寝たきり、要介護5の原因の1位は、脳卒中です。そして、その入口に、毎晩の「眠れない」があります。','終わりの怖さから入り、自分の毎晩につなげる'),
('D（家族）','眠れないあなたの<span class="p">隣で</span>、<br>家族も<span class="r">眠れていない</span>。','あなたが眠れない夜、隣で寝る家族も、目を覚ましています。','参考1の「奥さんが部屋を出ていく」を頭に出す')]
def esc(x): return html.escape(x)
secs=''
tot=0;reft=0
for no,name,tc,job,rows in S:
    rr=''
    for r in rows:
        n=len(r['v']); tot+=n; reft+=r['sec']; aim=round(r['sec']*R)
        cls='ok' if n<=aim*1.15 else 'hi'
        cite=f'<span class="cite">{esc(r["cite"])}</span>' if r['cite'] else ''
        rr+=f'''<div class="row{' new' if r['new'] else ''}"><div class="rid">{r['rid']}</div>
<div class="c ref"><p class="ja">{esc(r['rja'])}</p><p class="en">{esc(r['ren'])}</p><p class="bud">{r['sec']}秒</p></div>
<div class="c ours"><p class="voice">{esc(r['v'])}{cite}</p><p class="bud"><span>目安 {aim}字</span><span class="{cls}">今 {n}字</span></p><p class="meta"><span class="tag">字</span>{esc(r['ji'])}</p><p class="meta"><span class="tag">絵</span>{esc(r['e'])}</p></div></div>'''
    secs+=f'''<section class="sec"><div class="sec-h"><span class="no">{no}</span><h2>{name}</h2><span class="tc">参考 {tc}</span><span class="job">{job}</span></div>
<div class="head"><div></div><div>参考 Honex（訳。下に英語と秒数）</div><div>ハリネル 眠れない（声・字数・字・絵）</div></div>{rr}</section>'''
hooks=''.join(f'<div class="hk"><div class="band">{b}</div><div class="hb"><span class="tag">{i}</span><p class="voice">{esc(v)}</p><p class="bud">{esc(w)}</p></div></div>' for i,b,v,w in HOOKS)
tpl=open('tpl.html').read().replace('%%SECS%%',secs).replace('%%HOOKS%%',hooks).replace('%%TOT%%',str(tot)).replace('%%MIN%%',f'{tot/6.6/60:.1f}')
open('harineru_sleep_vsl.html','w').write(tpl); print(tot, round(reft))
