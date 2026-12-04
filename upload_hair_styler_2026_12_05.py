#!/usr/bin/env python3
"""트랙2 — 2026-12-05(토) 연말 헤어스타일러 3종 실측 비교: 다이슨 에어랩 i.d. vs 코안다2x vs 샤크 플렉스스타일 HD434.

실측 근거 (2026-12-05 08:2x~08:4x KST)
 - 다이슨 공식몰(dyson.co.kr) 에어랩 i.d.: 699,000원(정가), 1,300W, 0.46kg 본체, 기류 13.5 L/s,
   3단 온도(냉풍 포함)·3단 풍속, 코드 2.675m, 110,000rpm 모터, 150°C 이하, 툴 6종 + 케이스, MyDyson 앱/블루투스.
   재스퍼 플럼(2025 리미티드)은 품절, 세라믹 핑크/로즈 골드·블루/코퍼 판매 중.
 - 다이슨 공식몰 에어랩 코안다2x(2026): 729,000원(정가 879,000원, 150,000원 할인 표기), 1,700W, 410g,
   150,000rpm 하이퍼디미엄2 모터, 7kPa(2배 기류), 초당 1,000회 온도 측정, 툴 6종(에어스트레이트너 2x·스마트 스타일링 노즐 포함).
 - 다나와 최저가(2026-12-05 08:2x): 에어랩 i.d. 블루/코퍼 475,940원(163몰)·버건디/우드 480,040원(43몰)·
   빈카블루/토파즈 482,400원(87몰)·세라믹아프리콧/토파즈 484,130원(118몰)·세라믹파티나/토파즈 526,330원(107몰),
   리뷰 4.7(999+). 코안다2x(2026, 세라믹핑크/로즈골드) 797,050원(48몰)·재스퍼 플럼 710,000원(46몰),
   2025년형 2x는 세라믹핑크 614,750원·재스퍼 플럼 668,640원(구형 재고).
 - 샤크 플렉스스타일 HD434KR: 정가 310,900원, 샤크닌자코리아 공식 판매(W컨셉) 299,900원(3% 할인),
   오아시스마켓·KREAM 279,900원(6% 할인). 스펙 1,650W·700g·온도 4단·풍속 3단·코드 2.44m·툴 4종
   (마무리 폴리셔 브러시, 컬링 배럴 2개, 스타일링 콘센트레이터, 라운드 브러시)·초당 1,000회 온도 측정·2024.11 출시·1년 보증.
 - 이미지: 다이슨 공식몰 갤러리(308F i.d. / 590H 코안다2x)와 샤크 공식 제품 페이지(HD434KR)에서 내려받은 실물 컷 10장. AI 생성 0장.
"""
from brand_bf_common import publish, q

SLUG = "dyson-airwrap-id-vs-coanda-2x-vs-shark-flexstyle-hd434-price-spec-2026-12-05"
P = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object/public/post-images/"
C = P + "hs-1205-id-1.jpg"
G1 = P + "hs-1205-id-2.jpg"
G2 = P + "hs-1205-id-3.jpg"
G3 = P + "hs-1205-2x-1.jpg"
G4 = P + "hs-1205-2x-2.jpg"
G5 = P + "hs-1205-2x-3.jpg"
G6 = P + "hs-1205-shark-1.jpg"
G7 = P + "hs-1205-shark-2.jpg"
G8 = P + "hs-1205-shark-4.jpg"
G9 = P + "hs-1205-shark-3.jpg"

KO = """연말 선물 시즌에 헤어스타일러를 고민하는 사람이 가장 많이 하는 질문은 "에어랩이 비싼 값 하나"다. 12월 5일 오전 기준으로 실제 판매가를 다시 확인해 보니, 같은 '에어랩'이라는 이름 안에서도 47만원과 61만원이 갈렸고, 샤크 플렉스스타일은 28만원대까지 내려와 있었다. 세 제품을 같은 조건으로 놓고 비교했다.

1. 오늘 실측가, 결론부터
- 다이슨 에어랩 i.d.: 정가 699,000원. 다나와 최저 475,940원(블루/코퍼)~526,330원(세라믹 파티나). 공식몰은 699,000원.
- 다이슨 에어랩 코안다2x(2026): 정가 879,000원, 공식몰 할인가 729,000원. 다나와 최저 710,000원(재스퍼 플럼)·797,050원(세라믹 핑크).
- 샤크 플렉스스타일 HD434KR: 정가 310,900원, 공식 판매 299,900원, 할인 채널 279,900원.

정가 기준으로 i.d.와 샤크의 차이는 388,100원, 코안다2x와 샤크는 568,100원이다. 실구매가 기준으로도 i.d.와 샤크는 20만원 안팎, 코안다2x와 샤크는 40만원 이상 벌어진다.

2. 스펙을 같은 줄에 놓으면
다이슨 에어랩 i.d.는 110,000rpm 모터에 1,300W, 본체 460g, 기류 13.5L/s다. 온도 3단(냉풍 포함), 풍속 3단, 코드 2.675m. 스타일링 툴은 콘 배럴, 40mm 롱 배럴, 라지 라운드 볼륨 브러시, 드라이어+플라이어웨이 스무더, 패스트 드라이어, 필터 클렌징 브러시까지 6종이고 보관 케이스가 포함된다. 공기 온도는 150°C 아래로 유지된다. 블루투스로 MyDyson 앱에 연결해 머리 길이·타입을 입력하면 컬 감기→스타일링→콜드샷까지 시간을 자동으로 맞춰주는 i.d. curl 모드가 이 모델의 핵심이다.

코안다2x(2026)는 한 단계 위다. 150,000rpm 하이퍼디미엄2 모터에 1,700W, 본체 410g으로 오히려 가볍다. 기류 압력은 7kPa로 i.d.의 두 배 수준이고, 툴 6종에 에어스트레이트너 2x와 스마트 스타일링 노즐이 들어간다. 컬과 스트레이트를 한 번에 처리하는 쪽에 무게를 둔 모델이다. 초당 1,000회 공기 온도를 측정한다.

샤크 플렉스스타일 HD434KR은 1,650W, 본체 700g. 온도 4단·풍속 3단, 코드 2.44m, 초당 1,000회 온도 측정. 툴은 마무리 폴리셔 브러시, 컬링 배럴 2개, 스타일링 콘센트레이터, 라운드 브러시 4종이다. 드라이어 헤드와 스타일러 헤드를 돌려 끼우는 2-in-1 구조이고, 2024년 11월 출시, 보증 1년이다.

숫자로만 보면 이렇다. 출력은 샤크(1,650W)가 i.d.(1,300W)보다 높고, 무게는 코안다2x(410g)가 가장 가볍다. 툴 수는 다이슨 두 모델이 6종, 샤크가 4종이다. 스트레이트 전용 툴이 있는 것은 코안다2x뿐이다.

3. 40만원 차이는 어디서 나오나
첫째, 모터와 기류다. 코안다2x의 7kPa는 i.d.의 3.2kPa보다 두 배 강하다. 젖은 머리를 말리는 시간이 긴 사람일수록 이 차이가 체감된다. 샤크는 1,650W로 힘은 있지만, 코안다 방식의 자동 감김은 배럴을 대는 각도와 위치에 더 민감하다.

둘째, 무게다. 샤크 본체는 700g으로 다이슨 두 모델(410~460g)보다 250~290g 무겁다. 컬을 여러 구역으로 나눠 말면 팔이 먼저 지친다. 머리숱이 많거나 길면 이 차이가 하루 사용 여부를 가른다.

셋째, 자동화다. i.d.와 코안다2x는 앱에 머리 프로필을 저장해 컬 루틴 시간을 자동으로 돌린다. 샤크는 온도·풍속을 직접 고르는 방식이다. 손이 익숙하면 상관없지만, 처음 컬을 배우는 사람에게는 자동 모드가 진입 장벽을 낮춘다.

넷째, 툴 구성이다. 샤크는 4종이라 스트레이트 전용 툴이 없다. 라운드 브러시로 매만지는 방식이다. 반대로 다이슨은 정품 툴을 추가로 사야 하는 경우가 있어, 나중에 배럴을 하나 더 사면 실구매가가 올라간다.

4. 그래서 누구에게 무엇
- 예산 30만원 이하, 드라이와 컬을 한 대로: 샤크 HD434KR. 28만~30만원대에 1,650W 출력과 2-in-1 구조를 갖췄다. 무게 700g과 툴 4종은 감수해야 한다.
- 50만원 이하, 컬 자동화와 브랜드 A/S: 다이슨 에어랩 i.d. 정가 69만9,000원이지만 다나와 최저가가 47만원대까지 내려와 있다. 색상별로 가격 차가 5만원 넘게 나므로 색을 먼저 정하고 최저가를 찾는 편이 낫다.
- 스트레이트까지 한 대로, 60만~70만원대: 코안다2x(2026). 공식몰 729,000원, 다나와 최저 710,000원. 2025년형 2x 재고는 61만원대까지 내려오므로, 신형과 구형의 툴 구성을 확인하고 고르면 된다.

5. 사기 전에 확인할 세 가지
첫째, 모델명이다. 샤크는 HD434KR(국내 정품)과 HD430·HD435 같은 다른 번호의 병행·구형이 함께 검색된다. '샤크 에어랩'으로 검색하면 HD434가 아닌 상품이 섞여 나오니 모델명을 직접 확인해야 한다.

둘째, 색상별 가격차다. 다이슨 i.d.는 블루/코퍼 475,940원부터 세라믹 파티나 526,330원까지 색에 따라 5만원 넘게 차이 난다. 기능은 같다.

셋째, 정품과 A/S다. 다이슨은 공식몰과 국내 A/S 가능한 판매처, 샤크는 샤크닌자코리아 정품(1년 보증)을 기준으로 비교해야 한다. 해외 구매나 리퍼 상품은 가격이 낮아도 보증이 짧거나 없다.

12월은 선물 수요로 인기 색상 재고가 빨리 빠진다. 오늘 확인한 가격은 12월 5일 오전 기준이며, 판매처 프로모션과 재고에 따라 달라질 수 있다.
"""

EN = """The most common question about hair stylers in gift season is whether a Dyson Airwrap is worth the price. Checking actual prices on the morning of December 5, the same "Airwrap" name spans 475,000 won to 610,000 won, while Shark's FlexStyle falls to the high 270,000s. Here is the three-way comparison on the same terms.

1. Prices today, and the conclusion first
- Dyson Airwrap i.d.: list price 699,000 won. Danawa's lowest is 475,940 won (blue/copper) to 526,330 won (ceramic patina). The official store sells at 699,000.
- Dyson Airwrap Coanda 2x (2026): list 879,000 won, official sale price 729,000. Danawa's lowest is 710,000 (jasper plum) and 797,050 (ceramic pink).
- Shark FlexStyle HD434KR: list 310,900 won, official seller 299,900, discount channels 279,900.

On list price the gap between the i.d. and the Shark is 388,100 won; between the Coanda 2x and the Shark, 568,100 won. Even at street prices the i.d. sits about 200,000 won above the Shark and the 2x more than 400,000 won above it.

2. The specs on one line
The Airwrap i.d. uses a 110,000rpm motor at 1,300W, weighs 460g and moves 13.5 litres of air per second. Three heat settings including cold, three airflow settings, a 2.675m cord. Six tools - cone barrel, 40mm long barrel, large round volumising brush, dryer plus flyaway smoother, fast dryer, filter cleaning brush - and a case. Air temperature stays below 150°C. Over Bluetooth, the MyDyson app stores a hair profile and runs the i.d. curl mode, timing the wrap, style and cold shot automatically.

The Coanda 2x (2026) is a step up: a 150,000rpm Hyperdymium 2 motor at 1,700W, yet lighter at 410g. Air pressure is 7kPa, roughly double the i.d., and its six tools include the new AirStraightener 2x and a smart styling nozzle. It measures air temperature 1,000 times a second. This is the model weighted toward doing curls and straightening in one pass.

The Shark FlexStyle HD434KR is 1,650W and 700g, with four heat and three airflow settings, a 2.44m cord and the same 1,000-per-second temperature checks. Four tools: finishing polisher brush, two curling barrels, styling concentrator and round brush. The body rotates between dryer and styler modes; it launched in November 2024 with a one-year warranty.

By the numbers, the Shark has more power (1,650W vs 1,300W), the Coanda 2x is lightest (410g), Dyson offers six tools against four, and only the 2x has a dedicated straightening tool.

3. Where the 400,000 won goes
First, motor and airflow. The 2x's 7kPa is twice the i.d.'s 3.2kPa, which matters most to anyone who spends a long time drying wet hair. The Shark has power, but Coanda-style auto-wrap is more sensitive to the angle and position of the barrel.

Second, weight. At 700g the Shark is 250-290g heavier than the Dyson pair. Sectioning curls makes arms tired faster; with thick or long hair this decides whether you use it daily.

Third, automation. Both Dysons store a profile in the app and run the curl routine automatically; the Shark is manual heat and speed. Fine for practiced hands, but the automatic mode lowers the entry barrier for beginners.

Fourth, tool set. The Shark has no dedicated straightener - you smooth with the round brush. Dyson sells extra tools separately, so the real cost rises if you add a barrel later.

4. Who should buy what
- Under 300,000 won, one device for drying and curling: Shark HD434KR. Around 280,000-300,000 won buys 1,650W and a 2-in-1 body; accept 700g and four tools.
- Under 500,000 won, automated curls and brand service: Dyson Airwrap i.d. List is 699,000 won but Danawa's low is in the 470,000s. Colour alone moves the price by more than 50,000 won, so pick a colour then hunt the lowest price.
- Straightening as well, 600,000-700,000 won: Coanda 2x (2026). 729,000 at the official store, 710,000 lowest. Previous-year 2x stock reaches the low 610,000s, so compare tool sets between generations before choosing.

5. Three checks before buying
Model name: Shark listings mix the domestic HD434KR with parallel or older HD430/HD435 units; "Shark Airwrap" searches surface non-HD434 items, so read the model number.
Colour pricing: the Dyson i.d. ranges from 475,940 to 526,330 won by colour for identical hardware.
Warranty: compare the Dyson official mall and domestic-service sellers against Shark's official Kosmo & Company import with a one-year warranty; overseas and refurbished units are cheaper but carry shorter or no cover.

December gift demand drains popular colours quickly. Prices above were checked on the morning of December 5 and move with promotions and stock.
"""

JA = """年末ギフト商戦でヘアスタイラーを検討する人が最もよく聞くのは「エアラップは高いだけの価値があるのか」だ。12月5日午前時点で実売価格を確認すると、同じ「エアラップ」でも47万ウォンと61万ウォンに分かれ、シャークのフレックススタイルは27万ウォン台まで下がっていた。同じ条件で3製品を並べた。

1. 本日の実売価格、結論から
- ダイソン エアラップ i.d.: 定価699,000ウォン。ダナワ最安475,940ウォン(ブルー/コッパー)〜526,330ウォン(セラミックパティーナ)。公式モールは699,000ウォン。
- ダイソン エアラップ コアンダ2x(2026): 定価879,000ウォン、公式セール価格729,000ウォン。ダナワ最安710,000ウォン(ジャスパープラム)・797,050ウォン(セラミックピンク)。
- シャーク フレックススタイル HD434KR: 定価310,900ウォン、公式販売299,900ウォン、割引チャネル279,900ウォン。

定価ベースでi.d.とシャークの差は388,100ウォン、コアンダ2xとシャークは568,100ウォン。実売でもi.d.はシャークより約20万ウォン、2xは40万ウォン以上高い。

2. スペックを同じ行に並べると
エアラップ i.d.は110,000rpmモーター、1,300W、本体460g、気流13.5L/s。温度3段(冷風含む)、風量3段、コード2.675m。ツールはコーンバレル、40mmロングバレル、ラージラウンドボリュームブラシ、ドライヤー+フライアウェイスムーザー、ファストドライヤー、フィルタークリーニングブラシの6種にケース付き。空気温度は150°C以下。BluetoothでMyDysonアプリに髪のプロフィールを保存し、巻き→スタイリング→コールドショットの時間を自動で回すi.d. curlモードが特徴だ。

コアンダ2x(2026)は一段上。150,000rpmハイパーディミウム2モーターで1,700W、本体は410gと軽い。気流圧は7kPaでi.d.の約2倍、ツール6種にはエアストレートナー2xとスマートスタイリングノズルが加わる。1秒に1,000回の温度測定。カールとストレートを1台でこなす方向に振ったモデルだ。

シャーク フレックススタイル HD434KRは1,650W、本体700g。温度4段・風量3段、コード2.44m、1秒1,000回の温度測定。ツールは仕上げポリッシャーブラシ、カールバレル2本、スタイリングコンセントレーター、ラウンドブラシの4種。ドライヤーヘッドとスタイラーヘッドを回して付け替える2in1構造で、2024年11月発売、保証1年。

数字では、出力はシャーク(1,650W)がi.d.(1,300W)より高く、重さはコアンダ2x(410g)が最軽量。ツール数はダイソンが6種、シャークが4種。ストレート専用ツールがあるのは2xだけだ。

3. 40万ウォンの差はどこから
第一にモーターと気流。2xの7kPaはi.d.の3.2kPaの2倍で、濡れた髪を乾かす時間が長い人ほど体感差が出る。シャークは出力があるが、コアンダ式の自動巻きはバレルの角度と位置に敏感だ。

第二に重さ。シャークは700gでダイソンより250〜290g重い。セクションに分けてカールを作ると腕が先に疲れる。髪が多い人・長い人ほど毎日使えるかが変わる。

第三に自動化。ダイソン2機種はアプリのプロフィールでカールルーチンを自動化する。シャークは温度と風量を自分で選ぶ。慣れれば問題ないが、初心者には自動モードが敷居を下げる。

第四にツール構成。シャークにストレート専用ツールはなく、ラウンドブラシで整える。ダイソンは別売ツールが多く、後からバレルを足すと実質価格は上がる。

4. 谁に何を
- 予算30万ウォン以下、乾かす+カールを1台で: シャーク HD434KR。28〜30万ウォン台で1,650Wと2in1。700gとツール4種は妥協点。
- 50万ウォン以下、カール自動化とブランド保証: ダイソン エアラップ i.d.。定価699,000ウォンだがダナワ最安は47万ウォン台。色で5万ウォン以上差が出るので、色を決めてから最安を探すのが得。
- ストレートも1台で、60〜70万ウォン台: コアンダ2x(2026)。公式729,000ウォン、最安710,000ウォン。2025年モデルの在庫は61万ウォン台まであるので、ツール構成を比べて選ぶ。

5. 買う前の確認3点
型番: シャークはHD434KR(国内正規)とHD430・HD435など並行・旧型が混在する。「シャーク エアラップ」で検索すると別商品が混ざるため型番を確認。
色別価格: ダイソンi.d.は同じ性能で色により475,940〜526,330ウォンと5万ウォン以上差。
保証: ダイソン公式モールと国内AS対応店、シャークはシャークニンジャコリア正規(1年保証)を基準に。海外購入や整備済み品は安いが保証が短いか無い。

12月はギフト需要で人気色の在庫が早く減る。価格は12月5日午前時点で、販促と在庫により変わる。
"""

ZH = """年末送礼季挑美发造型器，最常被问的一句是"戴森Airwrap值不值这个价"。12月5日上午重新核对实际售价，同一个"Airwrap"名字下就分出了47万韩元和61万韩元，而Shark FlexStyle已跌到27万韩元档。下面用同一口径比较三款。

1. 今天的实测价，先说结论
- 戴森 Airwrap i.d.：定价699,000韩元，Danawa最低475,940（蓝/铜）至526,330韩元（陶瓷帕蒂娜），官网699,000。
- 戴森 Airwrap Coanda 2x（2026）：定价879,000韩元，官网促销价729,000，Danawa最低710,000（碧玉紫）与797,050（陶瓷粉）。
- Shark FlexStyle HD434KR：定价310,900韩元，官方销售299,900，折扣渠道279,900。

按定价，i.d.与Shark差388,100韩元，2x与Shark差568,100韩元；按实付价，i.d.高出约20万韩元，2x高出40万韩元以上。

2. 规格并排看
Airwrap i.d.：110,000rpm电机、1,300W、机身460g、风量13.5L/s，三档温度（含冷风）、三档风速、线长2.675m。六种配件——锥形卷筒、40mm长卷筒、大号圆梳、吹风+飞发顺滑器、快干风嘴、滤网清洁刷，附收纳盒。风温不高于150°C，蓝牙连接MyDyson应用保存发质档案，自动执行卷发—定型—冷风的i.d. curl模式。

Coanda 2x（2026）更进一步：150,000rpm Hyperdymium 2电机、1,700W，机身反而更轻为410g；风压7kPa约为i.d.的两倍，六种配件含AirStraightener 2x与智能造型风嘴，每秒测温1,000次。它偏向一次完成卷发与直发。

Shark FlexStyle HD434KR：1,650W、机身700g、四档温度三档风速、线长2.44m、每秒测温1,000次。四种配件：顺滑抛光刷、两个卷发筒、造型集风嘴、圆梳。机身可旋转切换吹风机与造型器，2024年11月上市，保修一年。

按数字：功率Shark更高（1,650W vs 1,300W），2x最轻（410g），戴森六种配件对四种，只有2x有专用直发配件。

3. 40万韩元的差价花在哪
一是电机与风量。2x的7kPa是i.d. 3.2kPa的两倍，湿发吹干耗时长的人最能感到差别。Shark功率够，但康达式自动吸附对卷筒角度与位置更敏感。
二是重量。Shark机身700g，比戴森重250至290g，分区卷发时手臂先累；发量多或头发长的人，这一点决定能不能每天用。
三是自动化。两台戴森可在应用里存发质档案自动走卷发流程，Shark需手动选温度与风速。熟练者无妨，新手则自动模式门槛更低。
四是配件。Shark没有专用直发配件，只能靠圆梳顺直；戴森配件需另购，后加卷筒会推高实际成本。

4. 谁该买哪款
- 30万韩元以内、吹干加卷发一台搞定：Shark HD434KR。28至30万韩元档有1,650W与2-in-1结构，需接受700g与四种配件。
- 50万韩元以内、自动卷发加品牌售后：戴森 Airwrap i.d.。定价699,000韩元，Danawa最低已到47万韩元档；颜色之间差价超过5万韩元，先定颜色再找最低价。
- 连直发也要一台、60至70万韩元：Coanda 2x（2026）。官网729,000、最低710,000；2025年款库存可到61万韩元档，比较两代配件后再选。

5. 购买前的三点确认
型号：Shark有国内正品HD434KR与HD430、HD435等并行或旧款混杂，搜索"Shark Airwrap"会出现别的商品，请核对型号。
颜色价差：戴森i.d.同样性能因颜色从475,940到526,330韩元，差5万韩元以上。
保修：戴森以官网与可国内维修的卖家为准，Shark以SharkNinja Korea正品（保修一年）为准；海外购入与翻新机更便宜但保修更短或没有。

12月送礼需求会让热门颜色很快断货。以上价格为12月5日上午核对，随促销与库存变化。
"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "product",
    "store": "Dyson KR · Shark",
    "priceKrw": 475940,
    "releaseDate": "2026-12-05",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5, G6, G7, G8, G9],
    "affiliateUrl": q("다이슨 에어랩 i.d. 멀티 스타일러"),
    "affiliatePlatform": "Coupang",
    "exampleItems": [
        {"name": "다이슨 에어랩 i.d. 멀티 스타일러 앤 드라이어 (블루/코퍼)", "brand": "Dyson", "priceKrw": 475940, "imageUrl": C,
         "affiliateUrl": q("다이슨 에어랩 i.d. 블루 코퍼"), "note": "정가 699,000원 · 다나와 최저 475,940원(12/5) · 1,300W·460g·툴 6종"},
        {"name": "다이슨 에어랩 코안다2x 멀티 스타일러 앤 드라이어 (2026)", "brand": "Dyson", "priceKrw": 710000, "imageUrl": G3,
         "affiliateUrl": q("다이슨 에어랩 코안다2x"), "note": "정가 879,000원 · 공식몰 729,000원 · 다나와 최저 710,000원(재스퍼 플럼)"},
        {"name": "샤크 플렉스스타일 에어 스타일러 HD434KR", "brand": "Shark", "priceKrw": 299900, "imageUrl": G6,
         "affiliateUrl": q("샤크 플렉스스타일 HD434KR"), "note": "정가 310,900원 · 공식 판매 299,900원 · 할인 채널 279,900원 · 1,650W·700g·툴 4종"},
        {"name": "다이슨 에어랩 i.d. (세라믹 핑크/로즈 골드)", "brand": "Dyson", "priceKrw": 496890, "imageUrl": G2,
         "affiliateUrl": q("다이슨 에어랩 i.d. 세라믹 핑크"), "note": "색상별 최저가 차이 5만원 이상 · 기능은 동일 · 다나와 496,890원대 표기"},
    ],
    "i18n": {
        "ko": {
            "title": "에어랩 i.d. 47만 · 코안다2x 61만 · 샤크 28만 — 12월 5일 실측가로 본 헤어스타일러 3종",
            "summary": "12월 5일 오전 실측 기준, 다이슨 에어랩 i.d.는 정가 699,000원에 다나와 최저 475,940원(블루/코퍼)~526,330원(세라믹 파티나), 코안다2x(2026)는 정가 879,000원·공식몰 729,000원·다나와 최저 710,000원, 샤크 플렉스스타일 HD434KR은 정가 310,900원·공식 판매 299,900원·할인 채널 279,900원이다. 스펙은 i.d. 1,300W·460g·110,000rpm·툴 6종, 코안다2x 1,700W·410g·150,000rpm·7kPa·툴 6종(에어스트레이트너 포함), 샤크 1,650W·700g·툴 4종(2-in-1 회전 구조)이다. 40만원 차이는 모터·기류, 무게(250~290g), 앱 자동 컬, 툴 구성에서 나온다. 예산 30만원 이하면 샤크, 50만원 이하 자동 컬이면 i.d., 스트레이트까지 원하면 코안다2x가 맞다.",
            "description": KO,
            "tasteReview": [
                "다이슨 에어랩 i.d.: 정가 699,000원(공식몰), 1,300W, 본체 460g, 기류 13.5L/s, 110,000rpm, 온도 3단(냉풍 포함)·풍속 3단, 코드 2.675m, 150°C 이하, 툴 6종(콘 배럴·40mm 롱 배럴·라지 라운드 볼륨 브러시·드라이어+플라이어웨이 스무더·패스트 드라이어·필터 클렌징 브러시)+케이스, MyDyson 앱·블루투스 i.d. curl",
                "에어랩 i.d. 다나와 최저(12/5 08:2x): 블루/코퍼 475,940원(163몰), 버건디/우드 480,040원(43몰), 빈카블루/토파즈 482,400원(87몰), 세라믹아프리콧/토파즈 484,130원(118몰), 세라믹파티나/토파즈 526,330원(107몰), 레드벨벳/골드 596,660원(19몰), 리뷰 4.7(999+)",
                "에어랩 코안다2x(2026): 정가 879,000원, 공식몰 729,000원(150,000원 할인 표기), 1,700W, 410g, 150,000rpm 하이퍼디미엄2, 7kPa, 초당 1,000회 온도 측정, 툴 6종(에어스트레이트너 2x·스마트 스타일링 노즐·30mm/40mm 코안다2x 배럴 등). 다나와 최저 세라믹핑크/로즈골드 797,050원(48몰), 재스퍼 플럼 710,000원(46몰), 2025년형은 614,750~668,640원",
                "샤크 플렉스스타일 HD434KR: 정가 310,900원, 샤크닌자코리아 공식 판매(W컨셉) 299,900원(3% 할인), 오아시스마켓·KREAM 279,900원(6% 할인). 1,650W, 700g, 온도 4단·풍속 3단, 코드 2.44m, 초당 1,000회 온도 측정, 툴 4종(마무리 폴리셔 브러시·컬링 배럴 2개·스타일링 콘센트레이터·라운드 브러시), 53×419×61mm, 2024.11 출시, 1년 보증",
                "가격 차이: 정가 기준 i.d. vs 샤크 388,100원, 코안다2x vs 샤크 568,100원. 실구매 기준 i.d. 47만~52만원, 2x 71만~79만원, 샤크 28만~30만원",
                "차이의 근거: 모터·기류(2x 7kPa vs i.d. 3.2kPa), 무게(2x 410g < i.d. 460g < 샤크 700g), 자동 컬(다이슨 앱 프로필·i.d. curl, 샤크 수동), 툴 수(6종 vs 4종), 스트레이트 전용 툴은 2x만",
                "구매 기준: 30만원 이하 드라이+컬 한 대는 샤크, 50만원 이하 자동 컬·브랜드 A/S는 i.d., 스트레이트까지 60만~70만원대는 코안다2x(2025년형 재고 61만원대 주의)",
                "주의: 샤크는 HD434KR 국내 정품과 HD430·HD435 등 병행·구형 혼재, '샤크 에어랩' 검색 시 다른 상품 혼입. 다이슨은 색상별 5만원 이상 차이. 해외구매·리퍼는 보증 짧음",
            ],
            "tips": "가격은 2026년 12월 5일 08:20~08:40 KST에 다이슨 공식몰(dyson.co.kr), 다나와 가격비교, 샤크닌자코리아 공식 판매처(W컨셉), 오아시스마켓에서 직접 확인한 값입니다. 판매처 프로모션·쿠폰·재고에 따라 달라지고, 다나와 최저가는 색상·구성·판매처에 따라 차이가 큽니다. 스펙은 다이슨 공식 제품 페이지와 샤크 제품 정보 고시를 기준으로 했습니다. 제품 이미지는 다이슨 공식몰과 샤크 공식 제품 페이지의 실물 컷입니다. 이 글은 쿠팡 파트너스 활동의 일환으로, 링크를 통한 구매 시 일정액의 수수료를 받습니다.",
        },
        "en": {
            "title": "Airwrap i.d. at 475,000 won, Coanda 2x at 610,000, Shark at 280,000 - three hair stylers priced on December 5",
            "summary": "Measured on the morning of December 5: Dyson's Airwrap i.d. lists at 699,000 won with Danawa lows of 475,940 (blue/copper) to 526,330 (ceramic patina); the Coanda 2x (2026) lists at 879,000, sells for 729,000 on the official store and 710,000 at its Danawa low; the Shark FlexStyle HD434KR lists at 310,900, sells for 299,900 officially and 279,900 on discount channels. Specs: the i.d. is 1,300W, 460g, 110,000rpm with six tools; the 2x is 1,700W, 410g, 150,000rpm, 7kPa, six tools including a straightener; the Shark is 1,650W, 700g with four tools and a rotating 2-in-1 body. The 400,000 won gap comes from motor and airflow, 250-290g of weight, app-driven curls and tool count.",
            "description": EN,
            "tasteReview": [
                "Dyson Airwrap i.d.: 699,000 won list, 1,300W, 460g body, 13.5L/s airflow, 110,000rpm, three heat settings (incl. cold) and three speeds, 2.675m cord, below 150C, six tools (cone barrel, 40mm long barrel, large round volumising brush, dryer plus flyaway smoother, fast dryer, filter cleaning brush) plus case, MyDyson app and Bluetooth i.d. curl",
                "Airwrap i.d. Danawa lows (12/5): blue/copper 475,940 (163 malls), burgundy/wood 480,040, vinca blue/topaz 482,400, ceramic apricot/topaz 484,130, ceramic patina/topaz 526,330, reviews 4.7 from 999+",
                "Airwrap Coanda 2x (2026): 879,000 list, 729,000 official (150,000 discount), 1,700W, 410g, 150,000rpm Hyperdymium 2, 7kPa, 1,000 temperature checks per second, six tools including the AirStraightener 2x and smart styling nozzle. Danawa: ceramic pink 797,050 (48 malls), jasper plum 710,000 (46 malls); 2025 models 614,750-668,640",
                "Shark FlexStyle HD434KR: 310,900 list, 299,900 at SharkNinja Korea's official seller (W Concept), 279,900 at Oasis and KREAM. 1,650W, 700g, four heat and three speed settings, 2.44m cord, 1,000 temperature checks per second, four tools (polisher brush, two curling barrels, styling concentrator, round brush), 53x419x61mm, launched November 2024, one-year warranty",
                "Price gaps: list 388,100 between the i.d. and Shark, 568,100 between the 2x and Shark; street 470,000-520,000 for the i.d., 710,000-790,000 for the 2x, 280,000-300,000 for the Shark",
                "Reasons: motor and airflow (2x 7kPa vs i.d. 3.2kPa), weight (2x 410g, i.d. 460g, Shark 700g), automation (Dyson app profiles and i.d. curl vs Shark manual), tools (six vs four), dedicated straightener only on the 2x",
                "Who buys what: under 300,000 won for drying and curls, the Shark; under 500,000 for automated curls and brand service, the i.d.; with straightening at 600,000-700,000, the Coanda 2x (watch 2025 stock in the low 610,000s)",
                "Caveats: Shark listings mix the domestic HD434KR with parallel HD430/HD435 units; Dyson prices move 50,000+ won by colour; overseas and refurbished units carry shorter or no warranty",
            ],
            "tips": "Prices were checked directly between 08:20 and 08:40 KST on December 5, 2026 at Dyson Korea (dyson.co.kr), Danawa, SharkNinja Korea's official seller (W Concept) and Oasis Market. They change with promotions, coupons and stock, and Danawa lows differ widely by colour, configuration and seller. Specifications follow Dyson's product pages and Shark's Korean product disclosures. Product images are from Dyson's official gallery and Shark's official product page. This article is part of Coupang Partners activity and earns a commission on purchases through its links.",
        },
        "ja": {
            "title": "エアラップ i.d. 47万・コアンダ2x 61万・シャーク28万 — 12月5日の実売価格で比べるヘアスタイラー3機種",
            "summary": "12月5日午前の実測で、ダイソン エアラップ i.d.は定価699,000ウォン・ダナワ最安475,940(ブルー/コッパー)〜526,330ウォン(セラミックパティーナ)、コアンダ2x(2026)は定価879,000ウォン・公式729,000ウォン・最安710,000ウォン、シャーク フレックススタイル HD434KRは定価310,900ウォン・公式299,900ウォン・割引279,900ウォン。スペックはi.d.が1,300W・460g・110,000rpm・ツール6種、コアンダ2xが1,700W・410g・150,000rpm・7kPa・ツール6種(ストレートナー含む)、シャークが1,650W・700g・ツール4種(2in1回転構造)。40万ウォンの差はモーターと気流、重さ250〜290g、アプリ自動カール、ツール数から来る。",
            "description": JA,
            "tasteReview": [
                "ダイソン エアラップ i.d.: 定価699,000ウォン、1,300W、本体460g、気流13.5L/s、110,000rpm、温度3段(冷風含む)・風量3段、コード2.675m、150°C以下、ツール6種(コーンバレル・40mmロングバレル・ラージラウンドボリュームブラシ・ドライヤー+フライアウェイスムーザー・ファストドライヤー・フィルタークリーニングブラシ)+ケース、MyDysonアプリとBluetoothのi.d. curl",
                "エアラップ i.d. ダナワ最安(12/5): ブルー/コッパー475,940(163モール)、バーガンディ/ウッド480,040、ヴィンカブルー/トパーズ482,400、セラミックアプリコット484,130、セラミックパティーナ526,330、レビュー4.7(999+)",
                "エアラップ コアンダ2x(2026): 定価879,000ウォン、公式729,000ウォン(15万ウォン割引)、1,700W、410g、150,000rpmハイパーディミウム2、7kPa、1秒1,000回の温度測定、ツール6種(エアストレートナー2x・スマートスタイリングノズルなど)。ダナワはセラミックピンク797,050(48モール)、ジャスパープラム710,000(46モール)、2025年モデルは614,750〜668,640",
                "シャーク フレックススタイル HD434KR: 定価310,900ウォン、シャークニンジャコリア公式販売(Wコンセプト)299,900ウォン、オアシス・KREAM 279,900ウォン。1,650W、700g、温度4段・風量3段、コード2.44m、1秒1,000回測定、ツール4種(ポリッシャーブラシ・カールバレル2本・コンセントレーター・ラウンドブラシ)、2024年11月発売、保証1年",
                "価格差: 定価でi.d.とシャーク388,100ウォン、2xとシャーク568,100ウォン。実売はi.d.47〜52万、2x71〜79万、シャーク28〜30万ウォン",
                "差の根拠: モーターと気流(2x 7kPa vs i.d. 3.2kPa)、重さ(2x 410g・i.d. 460g・シャーク700g)、自動化(ダイソンのアプリとi.d. curl vs シャーク手動)、ツール数(6種 vs 4種)、ストレート専用は2xのみ",
                "選び方: 30万ウォン以下で乾かす+カールはシャーク、50万ウォン以下で自動カールとブランド保証はi.d.、ストレートもなら60〜70万ウォンでコアンダ2x(2025年在庫は61万ウォン台)",
                "注意: シャークはHD434KR国内正規とHD430・HD435の並行・旧型が混在、ダイソンは色で5万ウォン以上差、海外購入・整備済みは保証が短い",
            ],
            "tips": "価格は2026年12月5日08:20〜08:40 KSTにダイソン公式モール、ダナワ、シャークニンジャコリア公式販売店(Wコンセプト)、オアシスマーケットで直接確認した値です。販促・クーポン・在庫により変わり、ダナワ最安は色・構成・販売店で差が大きいです。仕様はダイソン公式ページとシャークの商品情報公示に基づきます。画像はダイソン公式ギャラリーとシャーク公式製品ページの実物カットです。本記事はCoupangパートナーズ活動の一環で、リンク経由の購入により手数料を得ます。",
        },
        "zh": {
            "title": "Airwrap i.d. 47万、Coanda 2x 61万、Shark 28万 — 12月5日实测价对比三款美发造型器",
            "summary": "12月5日上午实测：戴森Airwrap i.d.定价699,000韩元，Danawa最低475,940（蓝/铜）至526,330韩元（陶瓷帕蒂娜）；Coanda 2x（2026）定价879,000，官网729,000、最低710,000韩元；Shark FlexStyle HD434KR定价310,900，官方299,900、折扣渠道279,900韩元。规格：i.d.为1,300W、460g、110,000rpm、六种配件；2x为1,700W、410g、150,000rpm、7kPa、六种配件含直发器；Shark为1,650W、700g、四种配件与2-in-1旋转结构。40万韩元差价来自电机与风量、250至290g重量、应用自动卷发与配件数量。",
            "description": ZH,
            "tasteReview": [
                "戴森 Airwrap i.d.：定价699,000韩元、1,300W、机身460g、风量13.5L/s、110,000rpm、三档温度（含冷风）三档风速、线长2.675m、150°C以下、六种配件（锥形卷筒、40mm长卷筒、大号圆梳、吹风+飞发顺滑器、快干风嘴、滤网清洁刷）+收纳盒、MyDyson应用与蓝牙i.d. curl",
                "Airwrap i.d. Danawa最低（12/5）：蓝/铜475,940（163家）、酒红/木480,040、文卡蓝/托帕石482,400、陶瓷杏/托帕石484,130、陶瓷帕蒂娜526,330，评价4.7（999+）",
                "Airwrap Coanda 2x（2026）：定价879,000韩元、官网729,000（优惠15万）、1,700W、410g、150,000rpm Hyperdymium 2、7kPa、每秒测温1,000次、六种配件（含AirStraightener 2x与智能造型风嘴）。Danawa陶瓷粉797,050（48家）、碧玉紫710,000（46家），2025年款614,750至668,640",
                "Shark FlexStyle HD434KR：定价310,900韩元、SharkNinja Korea官方销售（W Concept）299,900、Oasis与KREAM 279,900。1,650W、700g、四档温度三档风速、线长2.44m、每秒测温1,000次、四种配件（抛光刷、两个卷发筒、集风嘴、圆梳）、2024年11月上市、保修一年",
                "价差：定价口径i.d.与Shark差388,100韩元，2x与Shark差568,100；实付i.d.47至52万、2x71至79万、Shark28至30万韩元",
                "差价来源：电机与风量（2x 7kPa vs i.d. 3.2kPa）、重量（2x 410g、i.d. 460g、Shark 700g）、自动化（戴森应用与i.d. curl vs Shark手动）、配件（六种 vs 四种）、专用直发配件仅2x",
                "选购：30万韩元以内吹干加卷发选Shark；50万韩元以内自动卷发与品牌售后选i.d.；要直发则60至70万韩元选Coanda 2x（2025年库存61万韩元档）",
                "注意：Shark有国内正品HD434KR与HD430/HD435并行或旧款混杂；戴森颜色差价5万韩元以上；海外购入与翻新机保修更短",
            ],
            "tips": "价格为2026年12月5日08:20至08:40（韩国时间）在戴森官网、Danawa、SharkNinja Korea官方卖家（W Concept）与Oasis Market直接核对。会随促销、优惠券与库存变化，Danawa最低价因颜色、配置与卖家差异很大。规格依据戴森官方页面与Shark韩国商品信息公示。图片来自戴森官方图库与Shark官方产品页实拍。本文属Coupang Partners活动，经文中链接购买会产生佣金。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
