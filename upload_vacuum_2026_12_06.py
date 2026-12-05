#!/usr/bin/env python3
"""트랙2 — 2026-12-06(일) 연말 무선청소기 A vs B: 다이슨 V16 피스톤 애니멀 서브마린 vs 삼성 비스포크 AI 제트 400W VS90F40CNK.

실측 근거 (2026-12-06 08:2x~08:4x KST)
 - 다이슨 공식몰(dyson.co.kr) V16 피스톤 애니멀 서브마린(DS60/640974-01): 1,490,000원, 재고 있음,
   315AW, 하이퍼디미엄 900W 모터 125,000RPM, 최대 70분(마루 일반 70·부스트 14 / 카펫 일반 40·부스트 11),
   먼지통 1.35L(압축 시)·0.54L, 충전 4.5시간, 5단계 HEPA 0.1µm 99.99%, 서브마린 2.0 물청소 헤드
   (오수 360ml·물탱크 300ml), 올 플로어 콘 센스 헤드·플러피 옵틱 헤드, LCD·먼지센서 15,000회/초.
   공식 스펙 표기 중량 4.1kg(물청소 구성) / 제품 크기 항목 3.5kg, 보증 2년.
   진공 전용(V16 피스톤 애니멀) 1,290,000원은 품절. V12 디텍트 슬림 890,000원, 디지털 슬림 서브마린 699,000원, V8 싸이클론 349,000원(정가 549,000).
 - 삼성닷컴(samsung.com/sec) 비스포크 AI 제트 400W 펫브러시 패키지 VS90F40CNK: 기준가 1,799,000원,
   아울렛 특가 1,699,000원, 삼성카드 7% 결제일할인 -118,930원 → 최대 혜택가 1,580,070원.
   12/8부터 순차배송, 평점 4.8(179건). 400W 흡입(IEC 62885-4 제트모드, SLG), 최대 100분(대용량 배터리·최소 모드),
   AI 모드 2.0, 헤파 필터레이션 99.999%(0.3µm), 고온 세척 브러시(약 55℃·150ml), 에어 블로워 28m/s,
   청정스테이션(UVC 살균), 먼지통 0.5L 물세척, 무게 2.5kg(다나와·에누리 표기), 디지털 인버터 모터 10년 보증·제품 보증 1년.
 - 삼성 비스포크 AI 제트 400W 침구브러시 패키지 VS90F40CRG: 에누리 최저 1,441,250원(2026-12-06 갱신), 쿠팡 1,482,950원(12/5).
 - 이미지: 다이슨 공식몰 갤러리 4장 + 삼성닷컴 제품 갤러리 5장에서 내려받은 실물 컷 9장. AI 생성 0장.
"""
from brand_bf_common import publish, q

SLUG = "dyson-v16-piston-animal-submarine-vs-samsung-bespoke-ai-jet-400w-vs90f40cnk-price-2026-12-06"
P = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object/public/post-images/"
C = P + "vs-1206-dyson-1.jpg"
G1 = P + "vs-1206-samsung-1.jpg"
G2 = P + "vs-1206-dyson-2.jpg"
G3 = P + "vs-1206-dyson-3.jpg"
G4 = P + "vs-1206-samsung-2.jpg"
G5 = P + "vs-1206-samsung-5.jpg"
G6 = P + "vs-1206-samsung-3.jpg"
G7 = P + "vs-1206-samsung-4.jpg"

KO = """연말에 무선청소기를 사는 사람이 가장 많이 하는 질문은 "150만원짜리가 60만원짜리보다 두 배 낫냐"다. 12월 6일 오전 기준으로 공식몰 판매가를 다시 확인했다. 결론부터 적으면, 지금 두 대표 모델의 실결제가 차이는 9만원이다. 다이슨 V16 피스톤 애니멀 서브마린이 149만원, 삼성 비스포크 AI 제트 400W 펫브러시 패키지가 삼성카드 할인 기준 158만 70원이다.

1. 오늘 실측가
- 다이슨 V16 피스톤 애니멀 서브마린(DS60): 공식몰 1,490,000원, 재고 있음. 카드사 최대 12개월 무이자. 같은 V16의 진공 전용 모델은 1,290,000원인데 품절이다.
- 삼성 비스포크 AI 제트 400W 펫브러시 패키지(VS90F40CNK): 기준가 1,799,000원, 아울렛 특가 1,699,000원, 삼성카드 7% 결제일할인(50만원 이상)을 적용하면 1,580,070원이다. 12월 8일부터 순차 배송된다.
- 삼성 비스포크 AI 제트 400W 침구브러시 패키지(VS90F40CRG): 가격비교 최저 1,441,250원, 쿠팡 1,482,950원. 펫브러시 대신 침구브러시가 들어간 구성이다.

카드 할인을 빼고 보면 차이는 20만 9,000원, 넣으면 9만 70원이다. 여기서 갈리는 것은 가격이 아니라 "무엇을 자동으로 해주는가"다.

2. 스펙을 같은 줄에 놓으면
다이슨 V16 서브마린은 315AW(에어와트) 흡입력에 900W 하이퍼디미엄 모터(최대 125,000RPM)를 쓴다. 사용 시간은 마루 일반 모드 70분·부스트 14분, 카펫 일반 40분·부스트 11분이다. 먼지통은 압축 방식으로 1.35L까지 담고, 충전은 4.5시간. 5단계 밀봉 헤파 필터가 0.1마이크론 입자를 99.99% 잡는다. 물청소 헤드(서브마린 2.0)는 오수 360ml·물탱크 300ml, 맥스 모드로 찌든 때를 닦는다. 헤드는 두 개다. 머리카락이 감기지 않는 원뿔형 브러시의 올 플로어 콘 센스 헤드와, 마루 전용 플러피 옵틱 헤드. 무게는 공식 스펙에 3.5kg과 4.1kg이 함께 적혀 있는데, 물청소 헤드를 붙인 구성이 무거운 쪽으로 보인다.

삼성 비스포크 AI 제트 400W는 400W 흡입력이다. 국제표준 IEC 62885-4의 제트 모드, 독일 SLG 시험 기준이다. 사용 시간은 대용량 배터리(3,970mAh)로 최소 모드에서 최대 100분. 먼지통은 0.5L이고 통째로 물세척이 된다. 무게는 2.5kg. AI 모드 2.0은 마루·카펫·매트에 더해 구석과 벽면까지 인식해 흡입력을 바꾼다. 헤파 필터레이션은 0.99999(99.999%) 수준을 표기한다. 브러시는 액티브 슬림 브러시(0.56kg, 기존 대비 21% 가벼움), 고온 세척 브러시(약 55℃ 온수 분사, 물통 150ml), 펫브러시 플러스가 들어간다. 청정스테이션은 먼지를 자동으로 비우고 UV로 살균한다. 제품 보증은 1년, 디지털 인버터 모터는 10년이다.

숫자만 놓고 보면 이렇게 갈린다. 무게는 삼성(2.5kg)이 가볍고, 먼지통은 다이슨(1.35L 압축)이 크다. 배터리 사용 시간은 삼성(최대 100분)이 길고, 충전은 다이슨(4.5시간)이 빠르다. 물청소는 둘 다 되지만 방식이 다르다. 다이슨은 롤러로 닦고 오수를 따로 모은다. 삼성은 고온수를 오염물에 직접 뿌린다.

3. 흡입력 숫자를 그대로 비교하면 안 되는 이유
315AW와 400W는 단위가 다르다. AW(에어와트)는 공기 유량과 진공도의 곱으로 계산한 실제 일률이고, W는 같은 방식으로 계산한 값이지만 측정 조건이 다르면 숫자가 달라진다. 삼성의 400W는 먼지통을 비우고 완전히 충전한 대용량 배터리로 제트 모드(최대 1분)에서 잰 값이다. 다이슨의 315AW도 자사 기준 측정치다.

그래서 이 숫자로 "삼성이 더 강하다"고 말하기는 어렵다. 두 회사 모두 국제 공인 시험기관의 측정을 근거로 내세우지만, 조건이 같다는 보장이 없다. 실제 체감은 먼지 종류, 바닥 재질, 브러시 밀착 방식에서 갈린다. 이 글에서는 숫자를 참고값으로만 적는다.

4. 30~40평 집에서 실제로 갈리는 것
첫째, 무게중심이다. 삼성은 본체가 2.5kg으로 가볍고 길이 조절이 된다. 다이슨은 물청소 헤드를 붙이면 4kg대가 된다. 계단이나 높은 곳, 커튼을 자주 청소한다면 이 차이가 크다.

둘째, 먼지통 관리다. 삼성은 청정스테이션에 올려두면 먼지를 자동으로 비운다. 먼지봉투를 쓰기 때문에 비울 때 먼지가 날리지 않는다. 다이슨은 압축 먼지통이라 최대 30일 분량을 담지만, 결국 사람이 비워야 한다. 대신 부품이 적고 구조가 단순하다.

셋째, 물걸레 방식이다. 다이슨 서브마린은 마룻바닥의 액체와 얼룩을 롤러로 닦아 오수통에 모은다. 삼성 고온 세척 브러시는 약 55℃로 데운 물을 오염물에 직접 뿌린다. 기름기나 마른 얼룩에는 삼성 방식이, 많은 양의 물을 한 번에 닦는 데는 다이슨 방식이 맞다.

넷째, 배터리와 A/S다. 다이슨은 교체형 배터리이고 무선 청소기 보증이 2년이다. 삼성은 대용량 배터리로 최대 100분을 쓰고, 모터 10년 보증을 내건다. 대신 본체 보증은 1년이다.

5. 어떤 집에 어느 쪽인가
- 반려동물이 있고 카펫이 많다: 삼성 펫브러시 패키지가 편하다. 털이 브러시에 감기지 않게 설계됐고, AI 모드가 카펫에서 흡입력을 자동으로 올린다.
- 마루가 대부분이고 물청소를 자주 한다: 다이슨 서브마린이 낫다. 오수를 따로 모으고 롤러가 마르지 않는다.
- 좁은 집, 계단, 잦은 위층 청소: 삼성의 2.5kg이 유리하다.
- 먼지 비우는 일이 싫다: 삼성 청정스테이션. 반대로 부품이 적고 오래 쓰는 쪽을 원하면 다이슨.
- 예산이 먼저다: 삼성 VS90F40CRG(침구브러시 패키지)가 144만원대로 가장 낮다. 다이슨 V12 디텍트 슬림은 89만원, 디지털 슬림 서브마린은 69만 9,000원이다.

6. 사기 전에 확인할 것
가격은 카드 조건과 재고에 따라 하루 단위로 바뀐다. 삼성의 1,580,070원은 삼성카드 7% 할인과 아울렛 특가가 함께 적용된 값이고, 다른 카드로 결제하면 1,699,000원이다. 다이슨은 공식몰 가격이 그대로지만 진공 전용 모델은 품절이다. 삼성은 12월 8일부터 순차 배송이라 연말 선물로 쓸 때는 도착일을 확인해야 한다.

한 줄로 정리하면 이렇다. 두 제품은 같은 가격대지만 같은 물건이 아니다. 자동 비움과 가벼운 무게를 사려면 삼성, 물청소와 단순한 구조·빠른 충전을 사려면 다이슨이다. 9만원 차이를 어디에 쓸지가 선택의 전부다.
"""

EN = """The question people ask most when buying a cordless vacuum at year-end is whether a 1.5 million won machine is twice as good as a 600,000 won one. We re-checked official store prices on the morning of December 6. The short answer: the real gap between these two flagship models is about 90,000 won. Dyson's V16 Piston Animal Submarine is 1,490,000 won, and Samsung's Bespoke AI Jet 400W pet brush package comes to 1,580,070 won with the Samsung Card discount.

1. Prices checked today
- Dyson V16 Piston Animal Submarine (DS60): 1,490,000 won on dyson.co.kr, in stock, up to 12 months interest-free. The vacuum-only V16 is 1,290,000 won but sold out.
- Samsung Bespoke AI Jet 400W pet brush package (VS90F40CNK): list 1,799,000 won, outlet price 1,699,000 won, and 1,580,070 won with the 7% Samsung Card statement discount on purchases over 500,000 won. Ships from December 8.
- Samsung Bespoke AI Jet 400W bedding brush package (VS90F40CRG): lowest comparison price 1,441,250 won, 1,482,950 won on Coupang.

Without the card discount the gap is 209,000 won; with it, 90,070 won. What the choice really decides is not the price but how much the machine does for you.

2. Specs on one line
The Dyson V16 Submarine delivers 315 air watts from a 900W Hyperdymium motor spinning up to 125,000rpm. Run time is 70 minutes on hard floors in normal mode (14 in boost) and 40 minutes on carpet (11 in boost). The compressed bin holds up to 1.35L, charging takes 4.5 hours, and a sealed five-stage HEPA system captures 99.99% of particles down to 0.1 microns. The Submarine 2.0 wet head carries 360ml of dirty water and a 300ml tank and has a max mode for dried stains. There are two heads: an All Floor Cones sense head with conical brush bars that resist hair tangling, and a Fluffy Optic head for hard floors. The official spec sheet lists both 3.5kg and 4.1kg, the heavier figure apparently with the wet head attached.

The Samsung Bespoke AI Jet 400W quotes 400W of suction, measured to IEC 62885-4 in jet mode by Germany's SLG. Run time is up to 100 minutes on the large 3,970mAh battery at minimum power. The 0.5L bin is fully washable, and the body weighs 2.5kg. AI Mode 2.0 senses hard floor, carpet and mat, plus corners and walls, and adjusts suction. HEPA filtration is rated at 99.999%. The package includes an Active Slim brush (0.56kg, 21% lighter than the previous brush), a high-temperature wash brush that sprays water heated to about 55°C from a 150ml tank, and a Pet Brush Plus. The All-in-One Clean Station empties the bin automatically and sterilizes with UV. Product warranty is one year; the digital inverter motor carries ten.

By the numbers: Samsung is lighter, Dyson's bin is bigger, Samsung runs longer, Dyson charges faster. Both clean wet messes but differently - Dyson scrubs with a roller and collects dirty water, Samsung sprays hot water onto the stain.

3. Why you cannot compare 315AW with 400W directly
The units differ. Air watts are airflow multiplied by vacuum pressure, a measure of actual power; watts here are calculated the same way but under different test conditions. Samsung's 400W is measured in jet mode, which lasts up to one minute, with an empty bin and a fully charged large battery. Dyson's 315AW is its own measured figure. Both cite accredited labs, but nothing guarantees identical conditions. Real-world feel depends on the debris, the floor and how the brush seals. Treat the numbers as reference points only.

4. What actually separates them in a 100-130 sqm home
Weight distribution: Samsung's body is 2.5kg with a telescopic pipe; Dyson goes above 4kg with the wet head. For stairs, ceilings and curtains, that matters.
Bin handling: Samsung empties itself on the station and uses a dust bag, so nothing flies up. Dyson's compressed bin holds up to 30 days of dirt but a person still empties it; in exchange it has fewer parts and a simpler structure.
Wet cleaning: Dyson collects dirty water in a separate tank; Samsung sprays hot water at about 55°C directly onto the stain. Samsung suits grease and dried marks, Dyson suits wiping up larger amounts of liquid.
Battery and service: Dyson uses replaceable batteries and gives cordless vacuums a two-year warranty. Samsung runs up to 100 minutes and warrants the motor for ten years, with a one-year product warranty.

5. Which home should buy which
- Pets and carpets: Samsung's pet package, with anti-tangle design and AI suction for carpet.
- Mostly hard floors and frequent wet cleaning: Dyson Submarine, with separated dirty water and a roller that does not stay wet.
- Small flats, stairs, frequent upstairs cleaning: Samsung at 2.5kg.
- Hate emptying bins: Samsung's clean station. Prefer fewer parts and long service life: Dyson.
- Budget first: Samsung VS90F40CRG at about 1.44 million won, Dyson V12 Detect Slim at 890,000 won, or the Digital Slim Submarine at 699,000 won.

6. Before you buy
Prices move daily with card promotions and stock. Samsung's 1,580,070 won combines the outlet price and the 7% Samsung Card discount; with another card it is 1,699,000 won. Dyson's official price is stable but the vacuum-only V16 is sold out. Samsung ships from December 8, so check the arrival date if it is a year-end gift.

In one line: these sit in the same price band but are not the same machine. Buy Samsung for self-emptying and light weight; buy Dyson for wet cleaning, a simpler structure and faster charging. The 90,000 won is the whole of the decision.
"""

JA = """年末にコードレス掃除機を買う人が最も多く聞くのは「150万ウォンの製品は60万ウォンの2倍優れているのか」という問いだ。12月6日朝時点で公式ストアの販売価格を再確認した。結論から書くと、この2機種の実質差は約9万ウォン。ダイソンV16ピストン・アニマル・サブマリンが149万ウォン、サムスンのビスポークAIジェット400W ペットブラシパッケージがサムスンカード割引適用で158万70ウォンだ。

1. 本日の実測価格
- ダイソンV16ピストン・アニマル・サブマリン(DS60): 公式ストア149万ウォン、在庫あり、最大12か月無利子。V16の吸引専用モデルは129万ウォンだが売り切れ。
- サムスン ビスポークAIジェット400W ペットブラシパッケージ(VS90F40CNK): 定価179万9,000ウォン、アウトレット特価169万9,000ウォン、サムスンカード7%割引(50万ウォン以上)で158万70ウォン。12月8日から順次配送。
- サムスン ビスポークAIジェット400W 寝具ブラシパッケージ(VS90F40CRG): 最安144万1,250ウォン、クーパン148万2,950ウォン。

カード割引を除けば差は20万9,000ウォン、含めれば9万70ウォン。選ぶのは価格ではなく「どこまで自動でやってくれるか」だ。

2. スペックを並べると
ダイソンV16サブマリンは315AW(エアワット)、900Wハイパーディミウムモーター(最大125,000rpm)。稼働時間はフローリング標準70分・ブースト14分、カーペット標準40分・ブースト11分。ゴミ箱は圧縮式で1.35L、充電4.5時間。5段階密閉HEPAフィルターが0.1µmの粒子を99.99%捕捉する。サブマリン2.0水拭きヘッドは汚水360ml・水タンク300ml、マックスモードでこびりついた汚れを落とす。ヘッドは2つ。髪が絡まない円錐ブラシのオールフロアコーンセンスヘッドと、フローリング用フラッフィーオプティックヘッド。重量は公式スペックに3.5kgと4.1kgが併記され、水拭きヘッド付きが重い方とみられる。

サムスン ビスポークAIジェット400Wは400W。IEC 62885-4のジェットモード、ドイツSLG試験基準だ。稼働時間は大容量バッテリー(3,970mAh)で最小モード最大100分。ゴミ箱0.5Lは丸ごと水洗いできる。本体2.5kg。AIモード2.0はフローリング・カーペット・マットに加え、隅や壁面も認識して吸引力を変える。HEPAフィルトレーションは99.999%表記。付属ブラシはアクティブスリムブラシ(0.56kg、従来比21%軽量)、高温洗浄ブラシ(約55℃の温水噴射、タンク150ml)、ペットブラシプラス。清浄ステーションはゴミを自動で捨て、UVで除菌する。製品保証1年、デジタルインバーターモーターは10年。

数字では、サムスンが軽く、ダイソンのゴミ箱が大きく、サムスンの稼働時間が長く、ダイソンの充電が速い。水拭きは両方できるが方式が違う。ダイソンはローラーで拭いて汚水を別に集め、サムスンは高温水を汚れに直接噴射する。

3. 315AWと400Wをそのまま比べられない理由
単位が違う。AW(エアワット)は風量と真空度の積で求める実出力で、Wも同じ計算だが測定条件が違えば数字は変わる。サムスンの400Wはゴミ箱を空にし、満充電の大容量バッテリーでジェットモード(最大1分)で測った値。ダイソンの315AWも自社基準の測定値だ。両社とも公的試験機関の測定を根拠にするが、条件が同一である保証はない。体感はゴミの種類、床材、ブラシの密着で決まる。ここでは数字を参考値として扱う。

4. 30〜40坪の家で実際に分かれる点
重心: サムスンは本体2.5kgで長さ調整も可能。ダイソンは水拭きヘッドを付けると4kg台。階段や高い場所、カーテンの掃除が多いなら差は大きい。
ゴミ箱: サムスンはステーションに置けば自動で捨て、紙パック式でゴミが舞わない。ダイソンは圧縮式で最大30日分入るが、最後は人が捨てる。部品が少なく構造が単純という利点がある。
水拭き: ダイソンはローラーで拭いて汚水を別タンクに集める。サムスンは約55℃の温水を汚れに直接噴射する。油汚れや乾いた汚れはサムスン、大量の水を一度に拭くのはダイソン。
バッテリーと保証: ダイソンは交換式でコードレス掃除機の保証2年。サムスンは大容量で最大100分、モーター10年保証、本体保証は1年。

5. どんな家にどちらか
- ペットがいてカーペットが多い: サムスンのペットパッケージ。絡まない設計とAIモード。
- フローリング中心で水拭きが多い: ダイソンのサブマリン。汚水を分けて集める。
- 狭い家、階段、上階の掃除が多い: サムスンの2.5kg。
- ゴミ捨てが面倒: サムスンの清浄ステーション。部品を減らして長く使いたいならダイソン。
- 予算優先: サムスンVS90F40CRGが144万ウォン台、ダイソンV12ディテクトスリム89万ウォン、デジタルスリムサブマリン69万9,000ウォン。

6. 買う前に確認すること
価格はカード条件と在庫で日単位に動く。サムスンの158万70ウォンはアウトレット特価とサムスンカード7%の合算で、他のカードなら169万9,000ウォン。ダイソンは公式価格が据え置きだが吸引専用V16は売り切れ。サムスンは12月8日から順次配送なので、年末の贈り物なら到着日を確認したい。

一行でまとめると、同じ価格帯だが同じ製品ではない。自動ゴミ捨てと軽さを買うならサムスン、水拭きと単純な構造・速い充電を買うならダイソン。9万ウォンの差をどこに使うかが選択のすべてだ。
"""

ZH = """年末买无线吸尘器的人最常问的是：150万韩元的机器真的比60万韩元的好一倍吗。12月6日上午我们重新核对了官方商城售价。先说结论：这两款旗舰的实际差价约9万韩元。戴森V16 Piston Animal Submarine为149万韩元，三星Bespoke AI Jet 400W宠物刷套装在三星卡折扣后为158万70韩元。

1. 今日实测价
- 戴森V16 Piston Animal Submarine（DS60）：官方商城149万韩元，有货，最多12个月免息。纯吸尘版V16为129万韩元，但已售罄。
- 三星Bespoke AI Jet 400W宠物刷套装（VS90F40CNK）：标价179.9万韩元，奥特莱斯特价169.9万韩元，三星卡7%账单折扣（50万韩元以上）后158万70韩元，12月8日起依次发货。
- 三星Bespoke AI Jet 400W寝具刷套装（VS90F40CRG）：比价最低144万1250韩元，Coupang 148万2950韩元。

不算卡折扣差20.9万韩元，算上差9万70韩元。真正决定选择的不是价格，而是机器替你做了多少事。

2. 参数放在同一行
戴森V16 Submarine为315AW，900W Hyperdymium电机最高125,000rpm。续航为硬地板标准70分钟（强力14分钟）、地毯标准40分钟（强力11分钟）。压缩尘盒1.35L，充电4.5小时，五重密封HEPA可拦截0.1微米颗粒的99.99%。Submarine 2.0湿拖头污水360ml、水箱300ml，有强效模式对付顽固污渍。两个刷头：防缠绕锥形刷毛的All Floor Cones感应刷头，以及硬地板专用的Fluffy Optic刷头。官方参数同时标注3.5kg与4.1kg，较重者应为加装湿拖头的配置。

三星Bespoke AI Jet 400W标称400W吸力，按IEC 62885-4强力模式、德国SLG测试。大容量电池（3,970mAh）最低档最长100分钟。0.5L尘盒可整体水洗，机身2.5kg。AI模式2.0可识别硬地板、地毯、地垫以及角落和墙面并调整吸力。HEPA过滤标称99.999%。套装含Active Slim刷头（0.56kg，比上代轻21%）、约55℃热水喷射的高温清洁刷头（水箱150ml）和宠物刷Plus。清洁基站可自动倒尘并以UV杀菌。整机保修1年，数码变频电机保修10年。

数字上：三星更轻，戴森尘盒更大，三星续航更长，戴森充电更快。两者都能湿拖，但方式不同——戴森用滚轮擦拭并单独收集污水，三星向污渍直接喷射热水。

3. 315AW与400W不能直接比较
单位不同。AW（气瓦）是风量与真空度的乘积，是实际做功；W虽按同样方式计算，但测试条件不同数值就不同。三星的400W是在尘盒清空、大容量电池满电、强力模式（最长1分钟）下测得。戴森的315AW也是自家标准。两家都引用认证实验室，但无法保证条件一致。实际体验取决于垃圾种类、地面材质和刷头贴合。本文只把数字当参考。

4. 在100平方米左右的家里真正分出高下的地方
重量：三星机身2.5kg且可调长度；戴森加湿拖头超过4kg。常扫楼梯、高处和窗帘时差别明显。
尘盒：三星放上基站自动倒尘，用尘袋不扬尘。戴森压缩尘盒可装最多30天的量，但仍需人来倒，换来的是零件更少、结构更简单。
湿拖：戴森把污水单独收集；三星把约55℃热水直接喷到污渍上。油污和干渍适合三星，一次擦掉大量水适合戴森。
电池与售后：戴森电池可更换，无线吸尘器保修2年。三星大容量最长100分钟，电机保修10年，整机1年。

5. 什么家庭选哪款
- 有宠物、地毯多：三星宠物套装，防缠绕设计加AI吸力。
- 以硬地板为主、常湿拖：戴森Submarine，污水分离。
- 小户型、楼梯、常扫楼上：三星2.5kg。
- 讨厌倒尘：三星清洁基站。想要零件少、用得久：戴森。
- 预算优先：三星VS90F40CRG约144万韩元，戴森V12 Detect Slim 89万韩元，Digital Slim Submarine 69.9万韩元。

6. 购买前确认
价格随卡条件和库存每天变化。三星158万70韩元是奥特莱斯特价加三星卡7%的结果，换别的卡为169.9万韩元。戴森官方价稳定，但纯吸尘版V16已售罄。三星12月8日起依次发货，作为年末礼物要确认到货日。

一句话：同一价位，但不是同一种机器。要自动倒尘和轻便选三星；要湿拖、结构简单和快充选戴森。9万韩元花在哪里，就是这个选择的全部。
"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "product",
    "store": "K-Trend Living",
    "priceKrw": 1490000,
    "releaseDate": "2026-12-06",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5, G6, G7],
    "affiliateUrl": q("다이슨 V16 피스톤 애니멀 서브마린"),
    "affiliatePlatform": "Coupang",
    "exampleItems": [
        {"name": "다이슨 V16 피스톤 애니멀 서브마린 (DS60)", "brand": "Dyson", "priceKrw": 1490000, "imageUrl": C,
         "affiliateUrl": q("다이슨 V16 피스톤 애니멀 서브마린"), "note": "공식몰 1,490,000원 · 재고 있음 · 315AW · 70분 · 1.35L 압축 먼지통 · 보증 2년"},
        {"name": "삼성 비스포크 AI 제트 400W 펫브러시 패키지 (VS90F40CNK)", "brand": "Samsung", "priceKrw": 1580070, "imageUrl": G1,
         "affiliateUrl": q("삼성 비스포크 AI 제트 400W VS90F40CNK"), "note": "기준가 1,799,000원 · 아울렛 1,699,000원 · 삼성카드 7% 적용 1,580,070원 · 400W · 100분 · 2.5kg"},
        {"name": "삼성 비스포크 AI 제트 400W 침구브러시 패키지 (VS90F40CRG)", "brand": "Samsung", "priceKrw": 1441250, "imageUrl": G4,
         "affiliateUrl": q("삼성 비스포크 AI 제트 400W VS90F40CRG"), "note": "가격비교 최저 1,441,250원(12/6) · 쿠팡 1,482,950원 · 펫브러시 대신 침구브러시"},
        {"name": "다이슨 V12 디텍트 슬림 (옐로우/니켈)", "brand": "Dyson", "priceKrw": 890000, "imageUrl": G2,
         "affiliateUrl": q("다이슨 V12 디텍트 슬림"), "note": "공식몰 890,000원 · 상대적으로 가벼운 모델 · 정가 기준 100만원 이하"},
    ],
    "i18n": {
        "ko": {
            "title": "다이슨 V16 서브마린 149만 vs 삼성 AI 제트 400W 158만 — 12월 6일 실측가로 본 연말 무선청소기",
            "summary": "12월 6일 오전 공식몰 가격 기준으로 다이슨 V16 피스톤 애니멀 서브마린은 1,490,000원(재고 있음), 삼성 비스포크 AI 제트 400W 펫브러시 패키지(VS90F40CNK)는 기준가 1,799,000원·아울렛 1,699,000원·삼성카드 7% 적용 1,580,070원이다. 카드 할인을 넣으면 차이는 90,070원, 빼면 209,000원. 다이슨은 315AW·최대 70분·1.35L 압축 먼지통·4.5시간 충전·서브마린 2.0 물청소·보증 2년, 삼성은 400W·최대 100분·2.5kg·0.5L 물세척 먼지통·AI 모드 2.0·고온 세척 브러시·청정스테이션 자동 비움·모터 10년 보증이다. 315AW와 400W는 측정 조건이 달라 직접 비교할 수 없다는 점, 무게·먼지통 관리·물청소 방식·A/S에서 갈리는 점을 정리했다.",
            "description": KO,
            "tasteReview": [
                "다이슨 V16 피스톤 애니멀 서브마린(DS60): 공식몰 1,490,000원 재고 있음, 12개월 무이자. 진공 전용 V16 1,290,000원은 품절",
                "다이슨 스펙: 315AW, 하이퍼디미엄 900W 모터 125,000RPM, 마루 70분/부스트 14분·카펫 40분/부스트 11분, 먼지통 1.35L(압축)·0.54L, 충전 4.5시간, 5단계 HEPA 0.1µm 99.99%, 서브마린 2.0(오수 360ml·물 300ml), 올 플로어 콘 센스·플러피 옵틱 헤드, LCD·먼지센서 15,000회/초, 공식 표기 3.5kg/4.1kg, 보증 2년",
                "삼성 비스포크 AI 제트 400W VS90F40CNK: 기준가 1,799,000원, 아울렛 특가 1,699,000원, 삼성카드 7%(-118,930원) 적용 1,580,070원, 12/8부터 순차배송, 평점 4.8(179건)",
                "삼성 스펙: 400W(IEC 62885-4 제트모드·SLG), 최대 100분(대용량 3,970mAh·최소 모드), 무게 2.5kg, 먼지통 0.5L 물세척, HEPA 99.999%, AI 모드 2.0(마루·카펫·매트·구석·벽면), 고온 세척 브러시(약 55℃·150ml), 에어 블로워 28m/s, 청정스테이션 UV, 액티브 슬림 브러시 0.56kg(-21%), 제품 보증 1년·모터 10년",
                "대안: 삼성 VS90F40CRG(침구브러시) 가격비교 최저 1,441,250원·쿠팡 1,482,950원, 다이슨 V12 디텍트 슬림 890,000원, 디지털 슬림 서브마린 699,000원, V8 싸이클론 349,000원(정가 549,000원)",
                "주의: 315AW(에어와트)와 400W는 단위·측정 조건이 달라 직접 비교 불가 — 글에서 참고값으로만 표기",
            ],
            "tips": "가격은 2026년 12월 6일 오전 다이슨 공식몰과 삼성닷컴에서 직접 확인한 값이며, 카드 조건·재고·행사에 따라 달라집니다. 삼성 1,580,070원은 삼성카드 7% 결제일할인(50만원 이상)과 아울렛 특가가 함께 적용된 금액이고, 다른 카드로 결제하면 1,699,000원입니다. 흡입력 수치는 각 사가 공인 시험기관에서 측정한 자사 기준으로, 단위와 조건이 달라 단순 비교할 수 없습니다. 이 글은 정보 제공을 목적으로 하며 구매를 권유하지 않습니다.",
        },
        "en": {
            "title": "Dyson V16 Submarine at 1.49m won vs Samsung AI Jet 400W at 1.58m: the year-end cordless vacuum, priced on December 6",
            "summary": "Checking official stores on the morning of December 6, Dyson's V16 Piston Animal Submarine costs 1,490,000 won in stock, while Samsung's Bespoke AI Jet 400W pet brush package (VS90F40CNK) lists at 1,799,000 won, sells at an outlet price of 1,699,000 won and comes to 1,580,070 won with the 7% Samsung Card discount. That is a 90,070 won gap with the card and 209,000 won without it. Dyson offers 315 air watts, up to 70 minutes, a 1.35L compressed bin, 4.5-hour charging, the Submarine 2.0 wet head and a two-year warranty. Samsung offers 400W, up to 100 minutes, a 2.5kg body, a washable 0.5L bin, AI Mode 2.0, a high-temperature wash brush, a self-emptying clean station and a ten-year motor warranty. The piece explains why 315AW and 400W are not directly comparable and where weight, bin handling, wet cleaning and service decide the choice.",
            "description": EN,
            "tasteReview": [
                "Dyson V16 Piston Animal Submarine (DS60): 1,490,000 won in stock on dyson.co.kr, up to 12 months interest-free. Vacuum-only V16 at 1,290,000 won is sold out",
                "Dyson specs: 315AW, 900W Hyperdymium motor at up to 125,000rpm, 70 min hard floor / 14 boost, 40 min carpet / 11 boost, 1.35L compressed bin (0.54L), 4.5-hour charge, 5-stage sealed HEPA 99.99% at 0.1 micron, Submarine 2.0 (360ml dirty water, 300ml tank), All Floor Cones and Fluffy Optic heads, LCD and dust sensor at 15,000 per second, 3.5kg/4.1kg in the official sheet, two-year warranty",
                "Samsung Bespoke AI Jet 400W VS90F40CNK: list 1,799,000 won, outlet 1,699,000 won, 1,580,070 won with the 7% Samsung Card discount (-118,930 won), ships from December 8, rated 4.8 from 179 reviews",
                "Samsung specs: 400W (IEC 62885-4 jet mode, SLG), up to 100 min on the 3,970mAh large battery at minimum power, 2.5kg, 0.5L washable bin, HEPA 99.999%, AI Mode 2.0 (floor, carpet, mat, corners, walls), high-temperature wash brush (about 55C, 150ml), air blower at 28m/s, UV clean station, Active Slim brush 0.56kg (21% lighter), one-year product and ten-year motor warranty",
                "Alternatives: Samsung VS90F40CRG (bedding brush) from 1,441,250 won, 1,482,950 won on Coupang; Dyson V12 Detect Slim 890,000 won; Digital Slim Submarine 699,000 won; V8 Cyclone 349,000 won (list 549,000)",
                "Caution: 315 air watts and 400W use different units and test conditions and cannot be compared directly; quoted as reference only",
            ],
            "tips": "Prices were checked directly on dyson.co.kr and samsung.com/sec on the morning of December 6, 2026, and change with card promotions, stock and events. The Samsung figure of 1,580,070 won combines the outlet price with the 7% Samsung Card statement discount on purchases over 500,000 won; with another card it is 1,699,000 won. Suction figures are each company's own measurements at accredited labs and are not directly comparable. This article is for information and is not a recommendation to buy.",
        },
        "ja": {
            "title": "ダイソンV16サブマリン149万 vs サムスンAIジェット400W 158万 — 12月6日の実測価格で見る年末のコードレス掃除機",
            "summary": "12月6日朝に公式ストアで確認した価格は、ダイソンV16ピストン・アニマル・サブマリンが149万ウォン(在庫あり)、サムスン ビスポークAIジェット400W ペットブラシパッケージ(VS90F40CNK)が定価179万9,000ウォン・アウトレット169万9,000ウォン・サムスンカード7%適用で158万70ウォン。カード割引込みの差は9万70ウォン、なしでは20万9,000ウォン。ダイソンは315AW・最大70分・1.35L圧縮ゴミ箱・充電4.5時間・サブマリン2.0水拭き・保証2年、サムスンは400W・最大100分・2.5kg・0.5L水洗いゴミ箱・AIモード2.0・高温洗浄ブラシ・清浄ステーション自動ゴミ捨て・モーター10年保証。315AWと400Wは測定条件が違い直接比較できない点、重量・ゴミ箱管理・水拭き方式・保証で分かれる点を整理した。",
            "description": JA,
            "tasteReview": [
                "ダイソンV16ピストン・アニマル・サブマリン(DS60): 公式ストア149万ウォン在庫あり、最大12か月無利子。吸引専用V16 129万ウォンは売り切れ",
                "ダイソン仕様: 315AW、900Wハイパーディミウムモーター最大125,000rpm、フローリング70分/ブースト14分・カーペット40分/ブースト11分、ゴミ箱1.35L(圧縮)・0.54L、充電4.5時間、5段階HEPA 0.1µm 99.99%、サブマリン2.0(汚水360ml・水300ml)、オールフロアコーンセンス・フラッフィーオプティックヘッド、LCD・塵センサー毎秒15,000回、公式表記3.5kg/4.1kg、保証2年",
                "サムスン ビスポークAIジェット400W VS90F40CNK: 定価179万9,000ウォン、アウトレット169万9,000ウォン、サムスンカード7%(-118,930ウォン)適用158万70ウォン、12/8から順次配送、評価4.8(179件)",
                "サムスン仕様: 400W(IEC 62885-4ジェットモード・SLG)、大容量3,970mAhで最小モード最大100分、2.5kg、ゴミ箱0.5L水洗い、HEPA 99.999%、AIモード2.0(フローリング・カーペット・マット・隅・壁面)、高温洗浄ブラシ(約55℃・150ml)、エアブロワー28m/s、清浄ステーションUV、アクティブスリムブラシ0.56kg(-21%)、製品保証1年・モーター10年",
                "代替: サムスンVS90F40CRG(寝具ブラシ)最安144万1,250ウォン・クーパン148万2,950ウォン、ダイソンV12ディテクトスリム89万ウォン、デジタルスリムサブマリン69万9,000ウォン、V8サイクロン34万9,000ウォン(定価54万9,000ウォン)",
                "注意: 315AW(エアワット)と400Wは単位・測定条件が異なり直接比較できない — 参考値として記載",
            ],
            "tips": "価格は2026年12月6日朝にダイソン公式ストアとサムスンドットコムで直接確認した値で、カード条件・在庫・キャンペーンにより変わります。サムスンの158万70ウォンはアウトレット特価とサムスンカード7%割引(50万ウォン以上)の合算で、他のカードでは169万9,000ウォンです。吸引力の数値は各社が公的試験機関で測った自社基準で、単位と条件が異なるため単純比較はできません。本記事は情報提供が目的で、購入を勧めるものではありません。",
        },
        "zh": {
            "title": "戴森V16 Submarine 149万 vs 三星AI Jet 400W 158万 — 以12月6日实测价看年末无线吸尘器",
            "summary": "12月6日上午在官方商城核对：戴森V16 Piston Animal Submarine为149万韩元（有货），三星Bespoke AI Jet 400W宠物刷套装（VS90F40CNK）标价179.9万韩元、奥特莱斯特价169.9万韩元、三星卡7%后158万70韩元。算上卡折扣差9万70韩元，不算差20.9万韩元。戴森为315AW、最长70分钟、1.35L压缩尘盒、4.5小时充电、Submarine 2.0湿拖、保修2年；三星为400W、最长100分钟、2.5kg、0.5L可水洗尘盒、AI模式2.0、高温清洁刷、清洁基站自动倒尘、电机保修10年。文章说明了315AW与400W因测试条件不同不能直接比较，以及重量、尘盒管理、湿拖方式和售后上的取舍。",
            "description": ZH,
            "tasteReview": [
                "戴森V16 Piston Animal Submarine（DS60）：官方商城149万韩元有货，最多12个月免息。纯吸尘版V16 129万韩元已售罄",
                "戴森参数：315AW、900W Hyperdymium电机最高125,000rpm、硬地板70分钟/强力14分钟、地毯40分钟/强力11分钟、尘盒1.35L（压缩）/0.54L、充电4.5小时、五重HEPA 0.1微米99.99%、Submarine 2.0（污水360ml、水箱300ml）、All Floor Cones与Fluffy Optic刷头、LCD与每秒15,000次灰尘传感、官方参数3.5kg/4.1kg、保修2年",
                "三星Bespoke AI Jet 400W VS90F40CNK：标价179.9万韩元、奥特莱斯169.9万韩元、三星卡7%（-118,930韩元）后158万70韩元、12/8起依次发货、评分4.8（179条）",
                "三星参数：400W（IEC 62885-4强力模式·SLG）、大容量3,970mAh最低档最长100分钟、2.5kg、0.5L可水洗尘盒、HEPA 99.999%、AI模式2.0（地板、地毯、地垫、角落、墙面）、高温清洁刷（约55℃、150ml）、气吹28m/s、清洁基站UV、Active Slim刷头0.56kg（轻21%）、整机保修1年·电机10年",
                "替代：三星VS90F40CRG（寝具刷）最低144万1250韩元、Coupang 148万2950韩元；戴森V12 Detect Slim 89万韩元；Digital Slim Submarine 69.9万韩元；V8 Cyclone 34.9万韩元（标价54.9万韩元）",
                "注意：315AW（气瓦）与400W单位与测试条件不同，不能直接比较——仅作参考",
            ],
            "tips": "价格于2026年12月6日上午在戴森官方商城与三星商城直接核对，会因卡条件、库存和活动变化。三星158万70韩元为奥特莱斯特价叠加三星卡7%账单折扣（50万韩元以上）后的金额，换其他银行卡为169.9万韩元。吸力数值为各公司在认证实验室的自有标准，单位与条件不同，不能简单比较。本文仅供信息参考，不构成购买建议。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
