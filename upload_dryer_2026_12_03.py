#!/usr/bin/env python3
"""트랙2 — 2026-12-03(목) 겨울 20kg 건조기 A vs B 실측 비교 (4개국어).

실측 근거 (2026-12-03 08:3x~09:1x KST, LGE.COM·삼성닷컴 상품 페이지 직접 확인)
 - LG 트롬 오브제컬렉션 건조기 20kg 1등급 RD20KNTR (lge.co.kr/product/dryers/rd20kntr)
   정가 1,840,000 → 22% → 1,420,000원, 최대혜택가 1,227,600원. 평점 4.9(리뷰 40).
   스페이스 블랙, LCD+LED, 다이얼+풀터치, 에너지 1등급, 소비전력 950W, 2026-10 출시.
   6모션 건조, 듀얼 인버터 컴프레서·DD모터 10년 무상보증, 조용조용 코스 56.6dB(인터텍, 표준 대비 -3.3dB),
   인공지능 건조(1~5kg), 스마트 페어링, 통살균. 배송 12/4~2/2 날짜 지정, 오후 3시 이전 결제 시 익일,
   설치비 무료(환경별 상이), 폐가전 무료 수거.
 - 삼성 AI 건조기 21kg DV21DG8200BV (samsung.com/sec/dryers/dryer-dv21dg8200bv-d2c/DV21DG8200BV/)
   기준가 1,599,000 → 혜택가 1,199,000원 → 삼성카드 7%(-83,930) 최대혜택가 1,115,070원.
   12개월 무이자 월 92,922원, 멤버십 1,199P. 평점 4.9(리뷰 142). 블랙캐비어·화이트, 단품.
   12/4부터 순차배송, 오늘보장(설치)·시간 맞춤/저녁 설치.
   AI 맞춤건조(1kg 기준 자사 2022년 모델 대비 에너지 최대 15%·시간 최대 10분 절감), 드럼 최고 60℃ 이하,
   AI 절약 모드 최대 35%, 살균건조·열풍내부살균 99.9%, 직접관리형 열교환기, 4kg 이내 이불,
   디지털 인버터 모터·컴프레서 10년 무상수리. 표기 등급 3등급(2026-10-01 기준 강화, 제조일자에 따라 1등급/3등급 라벨 혼용).
 - 참고: LG 트롬 오브제컬렉션 21kg RD21ESER 1,840,000 → 14% → 1,571,700원(최대혜택가)
 - 이미지: LGE.COM gallery large 5장 + interior 1장, 삼성닷컴 공식 제품컷 6장을 900×1200으로 정규화. AI 생성 0장.
"""
from brand_bf_common import publish, q

SLUG = "dryer-20kg-lg-tromm-object-rd20kntr-vs-samsung-ai-21kg-dv21dg8200bv-december-2026-12-03"
LGF = "/images/products/dr-1203-lg-01.jpg"
LG2 = "/images/products/dr-1203-lg-02.jpg"
LG3 = "/images/products/dr-1203-lg-03.jpg"
LG4 = "/images/products/dr-1203-lg-04.jpg"
LG5 = "/images/products/dr-1203-lg-05.jpg"
LG6 = "/images/products/dr-1203-lg-06.jpg"
SSF = "/images/products/dr-1203-ss-01.jpg"
SS2 = "/images/products/dr-1203-ss-02.jpg"
SS3 = "/images/products/dr-1203-ss-03.jpg"
SS4 = "/images/products/dr-1203-ss-04.jpg"
SS5 = "/images/products/dr-1203-ss-05.jpg"
SS6 = "/images/products/dr-1203-ss-06.jpg"

KO = """겨울 이불과 패딩을 건조기에 넣기 시작하는 12월이면 20kg대 건조기를 찾는 사람이 늘어난다. 문제는 이 구간의 실결제가가 110만~125만 원 사이라는 점이다. 브랜드와 모델에 따라 표시가가 20만 원 넘게 벌어지는데, 정작 성능 차이는 숫자만 보고 판단하기 어렵다.

이 글은 12월 3일 오전 LGE.COM과 삼성닷컴에서 직접 확인한 두 모델을 비교한다. LG 트롬 오브제컬렉션 건조기 20kg 1등급(RD20KNTR)과 삼성 AI 건조기 21kg(DV21DG8200BV)다. 두 제품 모두 '최대 혜택가'가 110만~123만 원에 걸쳐 있어, 실제로 같은 돈을 두고 고민하는 조합이다.

1. LG 트롬 오브제컬렉션 건조기 20kg 1등급 — 1,420,000원, 최대 1,227,600원
LGE.COM 표시 기준으로 이 모델의 정가는 1,840,000원이고, 현재 22% 할인이 붙어 1,420,000원이다. 여기에 결제 수단별 혜택을 더한 최대 혜택가는 1,227,600원이다. 표시가 기준으로 42만 원이 빠진 셈이다.

용량은 20kg, 에너지 소비효율은 1등급이다. 소비전력은 950W로 표기돼 있고 2026년 10월 출시 모델이다. 색상은 스페이스 블랙이며 조작부는 다이얼과 풀터치, 디스플레이는 LCD와 LED를 함께 쓴다.

기능 축은 '옷감을 덜 상하게 돌리는 것'에 맞춰져 있다. 드럼을 앞뒤로 흔들고 펴고 뒤집는 6가지 움직임을 DD모터로 구현해 수축을 완화하고, 인공지능 건조는 세탁물 1~5kg 구간에서 무게·재질·습도를 감지해 시간과 온도를 정한다. 듀얼 인버터 컴프레서와 모터는 10년 무상보증이다. 조용조용 코스의 소음은 56.6dB로, 표준 코스보다 평균 3.3dB 낮다고 LG는 밝힌다(인터텍 시험).

배송은 12월 4일부터 2월 2일 사이에서 날짜를 지정할 수 있고, 오후 3시 이전에 결제하면 다음 날 배송된다. 설치비는 무료지만 환경에 따라 달라질 수 있고, 폐가전은 무료로 수거한다.

2. 삼성 AI 건조기 21kg — 1,199,000원, 최대 1,115,070원
삼성닷컴 기준가 1,599,000원에서 지금 1,199,000원에 판다. 40만 원이 빠진 가격이다. 여기에 삼성카드 7% 결제일 할인(83,930원)을 더하면 최대 혜택가 1,115,070원이 된다. 카드 할인은 50만 원 이상 결제 시 적용되고, 회원당 월 누적 100만 원 한도가 있다.

용량은 21kg으로 LG보다 1kg 크다. 4kg 이내 이불까지 한 번에 돌릴 수 있고, 슈퍼킹 사이즈 이불도 들어간다고 회사는 설명한다. 색상은 블랙캐비어와 화이트 두 가지, 단품 구성이다.

건조 방식의 강조점은 '센서와 절약'이다. 내부 온도와 습도를 주기적으로 재서 온도와 시간을 정하는 AI 맞춤건조는 자사 2022년 모델과 비교해 1kg 기준 에너지를 최대 15%, 시간을 최대 10분 줄였다고 한다. 드럼 내부 최고 온도는 57℃ 수준으로 60℃를 넘지 않게 유지하고, 스마트싱스의 AI 절약 모드를 쓰면 에너지 사용량을 최대 35% 줄일 수 있다. 살균건조와 열풍내부살균은 황색포도상구균·대장균을 99.9% 살균한다고 밝혔다. 디지털 인버터 모터와 컴프레서는 10년 무상수리다.

에너지 등급 표기는 주의해서 봐야 한다. 삼성닷컴은 "2026년 10월 1일부터 건조기 에너지 소비효율 등급 기준이 강화돼 삼성전자 건조기 등급이 3등급으로 변경됐고, 제조일자에 따라 1등급 또는 3등급 라벨이 혼용 배송될 수 있다"고 안내한다. 같은 모델이라도 받는 제품의 라벨이 다를 수 있다는 뜻이므로, 등급을 판단 기준으로 삼는다면 배송된 제품의 라벨을 직접 확인하는 편이 안전하다.

배송은 12월 4일부터 순차적으로 나가고, 오늘보장 설치와 시간 맞춤·저녁 설치를 고를 수 있다.

3. 실결제로 보면 11만 원 차이
숫자를 나란히 놓으면 이렇다. LG는 1,420,000원에서 카드·쿠폰 혜택을 더해 1,227,600원, 삼성은 1,199,000원에서 삼성카드 7%를 더해 1,115,070원이다. 최대 혜택가 기준으로 삼성이 112,530원 싸다. 표시가로만 보면 차이는 221,000원이다.

중요한 건 이 차이가 '무엇을 포기하고 얻는 11만 원'이냐는 점이다. 삼성은 용량이 1kg 많고, LG는 표기 등급이 1등급이며 리뷰가 40건으로 적은 대신 제품이 최신(2026년 10월)이다. 삼성은 리뷰가 142건으로 사용 후기가 더 쌓여 있다.

4. 스펙과 조건, 어디서 갈리나
첫째, 용량이다. 20kg과 21kg은 숫자로는 1kg 차이지만, 겨울 이불과 패딩을 같이 넣는 집에서는 한 번에 돌릴 수 있느냐 없느냐를 가른다. 삼성 쪽이 유리하다.

둘째, 에너지 등급이다. LG RD20KNTR은 1등급 표기, 삼성 DV21DG8200BV는 3등급 표기다. 다만 삼성은 등급 기준 강화와 라벨 혼용을 공지하고 있으므로, 두 제품의 실제 소비전력을 같은 조건에서 비교한 자료는 아직 확인하지 못했다. 전기요금이 민감한 집이라면 등급 표기만 보지 말고 실제 사용 패턴(주 몇 회, 어떤 코스)을 먼저 따져야 한다.

셋째, 보증이다. 두 제품 모두 모터와 컴프레서에 10년 무상수리·무상보증을 붙인다. 이 구간에서는 차이가 없다.

넷째, 배송과 설치다. LG는 12월 4일~2월 2일 사이 날짜를 지정할 수 있고 폐가전 수거가 무료다. 삼성은 12월 4일부터 순차 배송이며 오늘보장·저녁 설치 옵션이 있다. 이사나 인테리어 일정이 정해져 있다면 날짜 지정이 되는 쪽이 편하다.

다섯째, 소음이다. LG는 조용조용 코스 56.6dB를 수치로 제시한다. 삼성은 이 모델의 소음 수치를 상품 페이지에 별도로 표기하지 않는다. 아파트 베란다처럼 소리가 신경 쓰이는 자리라면 실사용 후기를 함께 보는 편이 낫다.

5. 그래서 어느 쪽인가
이불과 패딩을 자주 한 번에 돌리고, 11만 원을 아끼는 쪽이 중요하다면 삼성 AI 건조기 21kg가 맞다. 최대 혜택가 1,115,070원은 이번 비교에서 가장 낮은 실결제가이고, 용량도 1kg 크다. 대신 등급 표기와 라벨 혼용 가능성은 감안해야 한다.

옷감 손상을 줄이는 코스와 조용한 작동, 배송 날짜 지정이 중요하고 표기 등급 1등급을 확인하고 싶다면 LG 트롬 오브제컬렉션 20kg(RD20KNTR)가 낫다. 최대 혜택가 1,227,600원으로 11만 원 더 비싸지만, 6모션·수축 완화 코스와 폐가전 무료 수거, 날짜 지정 배송이 붙는다.

둘 다 부담스럽다면 21kg을 원하면서 34만 원을 더 쓰는 선택지도 있다. LG 트롬 오브제컬렉션 21kg(RD21ESER)은 1,840,000원에서 14% 할인된 1,571,700원이다. 같은 21kg에서 삼성보다 45만 원가량 비싸므로, 용량이 꼭 필요하지 않다면 이번 비교의 두 모델이 실속 있다.

한 줄 정리
12월 3일 LGE.COM·삼성닷컴 실측 기준, LG 트롬 오브제컬렉션 20kg 1등급(RD20KNTR)은 1,420,000원·최대혜택가 1,227,600원, 삼성 AI 건조기 21kg(DV21DG8200BV)은 1,199,000원·삼성카드 7% 적용 시 최대혜택가 1,115,070원이다. 실결제 차이는 112,530원이고, 그 차이로 1kg 용량(삼성)과 1등급 표기·6모션·날짜 지정 배송(LG)이 갈린다. 두 제품 모두 모터·컴프레서 10년 무상수리다."""

EN = """December is when winter duvets and padded coats go into the dryer, and searches for 20kg machines rise with them. The problem is that the real price in this class runs from about 1.10 to 1.25 million won, and the gap between two models can exceed 200,000 won before you can tell what the extra money buys.

This comparison uses two machines checked directly on LGE.COM and Samsung.com on the morning of 3 December: LG's Tromm Objet Collection 20kg grade-1 dryer (RD20KNTR) and Samsung's AI dryer 21kg (DV21DG8200BV). Their maximum-benefit prices both land between 1.11 and 1.23 million won, which makes them a genuine either-or for the same budget.

1. LG Tromm Objet Collection 20kg grade 1 — 1,420,000 won, up to 1,227,600
On LGE.COM the list price is 1,840,000 won with 22% off, bringing it to 1,420,000. With payment-method benefits the maximum benefit price is 1,227,600 won, 420,000 below list.

Capacity is 20kg and the energy label is grade 1. Rated power is 950W and the model launched in October 2026. It comes in space black with a dial and full-touch panel and an LCD-plus-LED display.

The feature set is built around treating clothes gently. Six drum motions — shaking, stretching, laying, fluttering, swaying and turning — are driven by a direct-drive motor to reduce shrinkage, and the AI course senses weight, fabric and moisture between 1kg and 5kg to set time and temperature. The dual inverter compressor and motor carry a 10-year free repair warranty. LG quotes 56.6dB for the quiet course, an average 3.3dB below the standard course, tested by Intertek.

Delivery can be scheduled between 4 December and 2 February, with next-day delivery for orders before 3pm. Installation is free subject to the site, and the old appliance is collected free of charge.

2. Samsung AI dryer 21kg — 1,199,000 won, up to 1,115,070
Samsung lists it at 1,599,000 won and currently sells it for 1,199,000, a 400,000 won cut. Samsung Card's 7% billing discount of 83,930 won brings the maximum benefit price to 1,115,070. The card discount applies to purchases of 500,000 won or more, capped at one million won a month per member.

Capacity is 21kg, one kilogram more than the LG, and Samsung says it takes duvets up to 4kg at once, including super-king sizes. It comes in black caviar or white as a single unit.

The pitch is sensors and savings. AI Custom Dry measures internal temperature and humidity to set time and temperature, and Samsung says it cuts energy use by up to 15% and time by up to 10 minutes per kilogram against its own 2022 model. Drum temperature stays below 60 degrees Celsius, and SmartThings' AI Saving mode can cut energy use by up to 35%. Sterilising and internal hot-air sterilisation are claimed to remove 99.9% of staphylococcus aureus and E. coli. The digital inverter motor and compressor carry 10 years of free repair.

The energy label needs care. Samsung notes that the grading standard was tightened on 1 October 2026 and its dryers are now labelled grade 3, with grade 1 and grade 3 labels mixed in delivery depending on the manufacturing date. The same model can therefore arrive with either label, so check the label on the unit rather than the listing if efficiency decides the purchase.

Delivery starts 4 December, with today-guarantee installation and timed or evening slots available.

3. The real price gap is 112,530 won
Side by side: LG is 1,420,000 before benefits and 1,227,600 at the maximum; Samsung is 1,199,000 and 1,115,070. Samsung is 112,530 won cheaper at the maximum benefit price, and 221,000 cheaper on the displayed price.

What matters is what that 112,530 won buys. Samsung gives one more kilogram; LG gives a grade-1 label, six motions and scheduled delivery, and its model is newer (October 2026) but has only 40 reviews against Samsung's 142.

4. Where the specs divide
Capacity first: 20kg versus 21kg is one kilogram on paper, but in a household drying duvets and padded coats together it decides whether one load is enough. Samsung wins here.

Efficiency second: LG is labelled grade 1, Samsung grade 3, though Samsung's label notice means the sticker can differ by manufacturing date. We could not find a like-for-like measured power comparison of these two models, so a household sensitive to electricity bills should weigh usage patterns — loads per week and which course — before the sticker.

Warranty third: both cover the motor and compressor for 10 years. No difference.

Delivery fourth: LG allows a date between 4 December and 2 February and collects the old machine free of charge. Samsung ships from 4 December with today-guarantee installation and evening slots. If a move or renovation is scheduled, choose the one that lets you pick the date.

Noise fifth: LG publishes 56.6dB for its quiet course; Samsung does not list a noise figure for this model on its page, so read owner reviews if the machine sits on a balcony.

5. Which one
If you dry duvets and padded coats together and would rather keep 112,530 won, Samsung's 21kg is the answer: the lowest real price in this comparison and one more kilogram, with the label caveat accepted.

If gentle courses, quiet operation and a delivery date you choose matter, and you want a grade-1 label, LG's RD20KNTR is the better fit at 1,227,600 — 112,530 won more, with six motions, a shrinkage-reducing course, free collection and scheduled delivery.

If you want 21kg from LG anyway, the RD21ESER is 1,840,000 list and 1,571,700 after 14% off, roughly 450,000 won above the Samsung for the same capacity, which makes the two models here the better value unless capacity is the deciding factor.

One line
Checked on LGE.COM and Samsung.com on 3 December: LG's Tromm Objet Collection 20kg grade-1 RD20KNTR is 1,420,000 won, or 1,227,600 at the maximum benefit price, and Samsung's AI dryer 21kg DV21DG8200BV is 1,199,000, or 1,115,070 with Samsung Card's 7%. The real gap is 112,530 won, and it buys one kilogram of capacity on the Samsung or a grade-1 label, six motions and scheduled delivery on the LG. Both cover the motor and compressor for 10 years."""

JA = """冬の布団やダウンを乾燥機に入れ始める12月は、20kgクラスの乾燥機を探す人が増える。問題はこのクラスの実売価格が110万〜125万ウォンに広がっていることだ。表示価格だけで20万ウォン以上開くのに、性能差は数字だけでは判断しにくい。

この記事は12月3日午前、LGE.COMとサムスンドットコムで直接確認した2モデルを比べる。LGトロム・オブジェコレクション乾燥機20kg 1等級(RD20KNTR)と、サムスンAI乾燥機21kg(DV21DG8200BV)だ。どちらも「最大特典価格」が111万〜123万ウォンに収まり、同じ予算で本気で迷う組み合わせになっている。

1. LGトロム・オブジェコレクション乾燥機20kg 1等級 — 1,420,000ウォン、最大1,227,600ウォン
LGE.COMの表示では定価1,840,000ウォン、現在22%引きで1,420,000ウォン。決済手段ごとの特典を足した最大特典価格は1,227,600ウォンで、定価から42万ウォン下がる。

容量20kg、エネルギー消費効率1等級。消費電力は950W表記、2026年10月発売モデル。色はスペースブラック、操作部はダイヤル+フルタッチ、ディスプレイはLCD+LEDだ。

機能の軸は「衣類を傷めずに回す」ことにある。前後に振り、伸ばし、反転させる6つの動きをDDモーターで実現して縮みを緩和し、AI乾燥は洗濯物1〜5kgの範囲で重さ・素材・湿度を感知して時間と温度を決める。デュアルインバーターコンプレッサーとモーターは10年無償保証。静音コースは56.6dBで、標準コースより平均3.3dB低いとLGは説明する(インターテック試験)。

配送は12月4日から2月2日の間で日付を指定でき、午後3時までの決済で翌日配送。設置費は無料(環境により異なる)で、廃家電は無料回収だ。

2. サムスンAI乾燥機21kg — 1,199,000ウォン、最大1,115,070ウォン
サムスンドットコムの基準価格1,599,000ウォンから現在1,199,000ウォン。40万ウォン下がった価格だ。サムスンカード7%の請求割引(83,930ウォン)を加えると最大特典価格1,115,070ウォンになる。カード割引は50万ウォン以上の決済が対象で、会員あたり月累計100万ウォンが上限だ。

容量は21kgでLGより1kg大きい。4kg以内の布団まで一度に乾かせ、スーパーキングサイズの布団も入るとしている。色はブラックキャビアとホワイトの2色、単品構成だ。

訴求点はセンサーと節約。内部の温度と湿度を周期的に測って温度と時間を決めるAIおまかせ乾燥は、自社の2022年モデル比で1kgあたりエネルギー最大15%、時間最大10分を削減したという。ドラム内の最高温度は57℃前後で60℃を超えないように保ち、SmartThingsのAI節約モードを使うとエネルギー使用量を最大35%減らせる。殺菌乾燥と熱風内部殺菌は黄色ブドウ球菌・大腸菌を99.9%殺菌するとしている。デジタルインバーターモーターとコンプレッサーは10年無償修理だ。

エネルギー等級の表示には注意がいる。サムスンは「2026年10月1日から乾燥機のエネルギー消費効率等級の基準が強化され、サムスン電子の乾燥機は3等級に変更された。製造日によって1等級または3等級のラベルが混在して配送されることがある」と案内する。同じモデルでも届く製品のラベルが違い得るため、等級を判断材料にするなら届いた製品のラベルを確認したほうが安全だ。

配送は12月4日から順次。今日保証の設置、時間指定・夜間設置も選べる。

3. 実際の支払いは112,530ウォン差
並べるとこうだ。LGは1,420,000ウォンから特典を足して1,227,600ウォン、サムスンは1,199,000ウォンからカード7%を足して1,115,070ウォン。最大特典価格ではサムスンが112,530ウォン安い。表示価格だけなら差は221,000ウォンだ。

重要なのは、この112,530ウォンで何を得て何を諦めるかだ。サムスンは容量が1kg多く、LGは1等級表示で、レビューは40件と少ないがモデルが新しい(2026年10月)。サムスンはレビュー142件で使用感の情報が多い。

4. スペックと条件はどこで分かれるか
第一に容量。20kgと21kgは数字では1kg差だが、冬の布団とダウンを一緒に入れる家では一度で回せるかどうかを分ける。サムスンが有利だ。

第二にエネルギー等級。LG RD20KNTRは1等級表示、サムスンDV21DG8200BVは3等級表示。ただしサムスンは基準強化とラベル混在を告知している。両モデルの実消費電力を同一条件で測った資料は確認できていないため、電気代が気になる家は週の回数や使うコースを先に考えるべきだ。

第三に保証。どちらもモーターとコンプレッサーに10年の無償修理・無償保証を付ける。この点は差がない。

第四に配送と設置。LGは12月4日〜2月2日で日付を指定でき、廃家電回収が無料。サムスンは12月4日から順次配送で、今日保証・夜間設置の選択肢がある。引っ越しやリフォームの予定があるなら日付指定できる側が便利だ。

第五に騒音。LGは静音コース56.6dBを数値で示す。サムスンはこのモデルの騒音値をページに明記していない。ベランダなど音が気になる場所なら実使用レビューも合わせて読むほうがよい。

5. 結局どちらか
布団とダウンをまとめて回し、11万ウォンを残したいならサムスンAI乾燥機21kg。最大特典価格1,115,070ウォンは今回の比較で最も安く、容量も1kg大きい。等級表示とラベルの混在は了解しておく必要がある。

衣類への負担を減らすコースと静かな運転、配送日指定が大事で、1等級表示を確認したいならLGトロム・オブジェコレクション20kg(RD20KNTR)。最大特典価格1,227,600ウォンで11万ウォン高いが、6モーションと縮み緩和コース、廃家電無料回収、日付指定配送が付く。

どうしても21kgがよければ、34万ウォン上乗せする選択肢もある。LGトロム・オブジェコレクション21kg(RD21ESER)は1,840,000ウォンから14%引きの1,571,700ウォン。同じ21kgでサムスンより約45万ウォン高いので、容量が必須でなければ今回の2モデルが実用的だ。

一言まとめ
12月3日にLGE.COM・サムスンドットコムで実測したところ、LGトロム・オブジェコレクション20kg 1等級(RD20KNTR)は1,420,000ウォン・最大特典価格1,227,600ウォン、サムスンAI乾燥機21kg(DV21DG8200BV)は1,199,000ウォン・サムスンカード7%適用で最大特典価格1,115,070ウォン。実支払いの差は112,530ウォンで、その差で1kgの容量(サムスン)と1等級表示・6モーション・日付指定配送(LG)が分かれる。どちらもモーターとコンプレッサーは10年無償修理だ。"""

ZH = """12月是冬被和羽绒服开始进烘干机的季节，20kg级烘干机的搜索也随之上升。问题在于这一档的实际成交价在110万至125万韩元之间，两款机型标价可相差20万韩元以上，而性能差异并不能只看数字。

本文比较的是12月3日上午在LGE.COM与三星网站上直接确认的两款机型：LG Tromm Objet Collection 20kg 1等级烘干机（RD20KNTR）和三星AI烘干机21kg（DV21DG8200BV）。两者的“最大优惠价”都落在111万至123万韩元，是同一预算下真正需要二选一的组合。

1. LG Tromm Objet Collection 20kg 1等级 — 1,420,000韩元，最高1,227,600韩元
LGE.COM标价1,840,000韩元，现降价22%至1,420,000韩元。叠加支付方式优惠后的最大优惠价为1,227,600韩元，比标价低42万韩元。

容量20kg，能效1等级，标称功率950W，2026年10月上市。颜色为太空黑，操作部为旋钮加全触控，显示为LCD与LED组合。

功能重点在“少伤衣物地转动”。通过DD电机实现抖动、铺平、翻面等六种滚筒动作以缓解缩水，AI烘干在1至5kg范围内感知重量、材质与湿度来决定时间与温度。双变频压缩机与电机提供10年免费保修。安静程序噪音为56.6dB，LG称比标准程序平均低3.3dB（Intertek测试）。

配送可在12月4日至2月2日之间指定日期，下午3点前付款次日送达。安装免费（视环境而定），旧家电免费回收。

2. 三星AI烘干机21kg — 1,199,000韩元，最高1,115,070韩元
三星标价1,599,000韩元，现售1,199,000韩元，降了40万韩元。叠加三星卡7%账单折扣（83,930韩元）后最大优惠价为1,115,070韩元。卡折扣适用于50万韩元以上付款，每人每月累计上限100万韩元。

容量21kg，比LG多1kg，可一次烘干4kg以内的被子，公司称可容纳超大尺寸被子。颜色为黑曜石与白色两款，单品构成。

卖点是传感器与节能。AI定制烘干周期性测量内部温度与湿度来决定温度和时间，公司称相比自家2022年机型，每公斤最多省电15%、省时10分钟。滚筒最高温度维持在57℃左右、不超过60℃，使用SmartThings的AI节能模式可减少最多35%能耗。杀菌烘干与热风内部杀菌称可杀灭99.9%的金黄色葡萄球菌和大肠杆菌。数字变频电机与压缩机提供10年免费维修。

能效标签需要留意。三星提示：“2026年10月1日起烘干机能效等级标准收紧，三星电子烘干机改为3等级，且可能按生产日期混发1等级或3等级标签。”同一型号到手产品的标签可能不同，若以等级作为判断依据，最好确认到手产品的标签。

配送自12月4日起依次发出，可选今日保障安装、时间指定或晚间安装。

3. 实际支付相差112,530韩元
并排看：LG为1,420,000韩元，叠加优惠后1,227,600韩元；三星为1,199,000韩元，叠加三星卡7%后1,115,070韩元。按最大优惠价，三星便宜112,530韩元；只按标价，差距为221,000韩元。

关键在这112,530韩元换来了什么：三星多1kg容量；LG有1等级标示、六种动作和指定日期配送，且是2026年10月的新品，但评论只有40条，而三星有142条。

4. 规格与条件的差异
第一是容量。20kg与21kg纸面只差1kg，但在同时烘被子和羽绒服的家庭里，决定的是能否一次做完。三星占优。

第二是能效等级。LG标注1等等级，三星标注3等级，不过三星已公告标准收紧与标签混发。我们未能找到两款机型在同一条件下实测功耗的资料，因此对电费敏感的家庭应先看每周使用次数和常用程序，而不是只看标签。

第三是保修。两者对电机和压缩机都提供10年免费维修，没有差别。

第四是配送与安装。LG可在12月4日至2月2日指定日期，旧家电免费回收；三星自12月4日起依次配送，可选今日保障安装和晚间安装。若有搬家或装修日程，能指定日期的一方更方便。

第五是噪音。LG给出安静程序56.6dB的具体数字；三星未在该机型页面单独标注噪音值。若机器放在阳台等对声音敏感的位置，建议一并阅读实际使用评价。

5. 该选哪一款
若经常一次烘被子和羽绒服，并希望省下11万韩元，三星AI烘干机21kg更合适：最大优惠价1,115,070韩元是本次比较中最低的实际支付价，容量也多1kg，只需接受等级标注与标签混发的可能。

若更看重减少衣物损伤的程序、安静运行和指定配送日，并希望1等级标示，LG RD20KNTR更合适：最大优惠价1,227,600韩元，贵112,530韩元，换来六种动作、缓解缩水程序、旧机免费回收与日期指定配送。

若坚持21kg又想选LG，LG Tromm Objet Collection 21kg（RD21ESER）标价1,840,000韩元、降价14%后为1,571,700韩元，同容量比三星贵约45万韩元；容量不是硬需求时，本次两款更划算。

一句话总结
12月3日在LGE.COM与三星网站实测：LG Tromm Objet Collection 20kg 1等级（RD20KNTR）为1,420,000韩元、最大优惠价1,227,600韩元；三星AI烘干机21kg（DV21DG8200BV）为1,199,000韩元，叠加三星卡7%后最大优惠价1,115,070韩元。实际支付相差112,530韩元，这一差价换来三星的1kg容量，或LG的1等级标示、六种动作与指定日期配送。两者电机与压缩机均为10年免费维修。"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "product",
    "store": "K-Trend Living",
    "priceKrw": 1115070,
    "releaseDate": "2026-12-03",
    "rating": 5,
    "imageUrl": LGF,
    "images": [LGF, LG2, LG3, LG4, LG5, LG6, SSF, SS2, SS3, SS4, SS5, SS6],
    "affiliateUrl": q("삼성 AI 건조기 21kg DV21DG8200BV"),
    "affiliatePlatform": "Coupang",
    "exampleItems": [
        {"name": "LG 트롬 오브제컬렉션 건조기 20kg 1등급 (RD20KNTR)", "brand": "LG전자", "priceKrw": 1227600, "imageUrl": LGF,
         "affiliateUrl": q("LG 트롬 오브제컬렉션 건조기 20kg RD20KNTR"), "note": "정가 1,840,000원 → 22% → 1,420,000원 · 최대혜택가 1,227,600원 · 20kg 1등급 · 리뷰 4.9(40)"},
        {"name": "삼성 AI 건조기 21kg (DV21DG8200BV)", "brand": "삼성전자", "priceKrw": 1115070, "imageUrl": SSF,
         "affiliateUrl": q("삼성 AI 건조기 21kg DV21DG8200BV"), "note": "기준가 1,599,000원 → 혜택가 1,199,000원 · 삼성카드 7% 최대혜택가 1,115,070원 · 21kg · 리뷰 4.9(142)"},
        {"name": "LG 트롬 오브제컬렉션 건조기 21kg 1등급 (RD21ESER)", "brand": "LG전자", "priceKrw": 1571700, "imageUrl": LG3,
         "affiliateUrl": q("LG 트롬 오브제컬렉션 건조기 21kg RD21ESER"), "note": "정가 1,840,000원 → 14% → 1,571,700원(최대혜택가) · 21kg 1등급"},
    ],
    "i18n": {
        "ko": {
            "title": "20kg 건조기 실결제 11만원 차이 — LG 트롬 RD20KNTR 1,227,600원 vs 삼성 AI 21kg 1,115,070원",
            "summary": "12월 3일 LGE.COM·삼성닷컴 실측 기준. LG 트롬 오브제컬렉션 건조기 20kg 1등급(RD20KNTR)은 정가 1,840,000원에서 22% 할인된 1,420,000원, 최대 혜택가는 1,227,600원이다. 삼성 AI 건조기 21kg(DV21DG8200BV)은 기준가 1,599,000원에서 혜택가 1,199,000원, 삼성카드 7%를 적용한 최대 혜택가는 1,115,070원이다. 실결제 차이는 112,530원. 삼성은 21kg 용량과 142건 리뷰, LG는 1등급 표기와 6모션·조용조용 56.6dB·12/4~2/2 날짜 지정 배송을 내세운다. 두 제품 모두 모터·컴프레서 10년 무상수리다.",
            "description": KO,
            "tasteReview": [
                "LG RD20KNTR: 정가 1,840,000 → 22% → 1,420,000원 → 최대혜택가 1,227,600원. 20kg, 에너지 1등급, 소비전력 950W, 2026-10 출시, 스페이스 블랙, LCD+LED, 다이얼+풀터치, 평점 4.9(40)",
                "LG 기능: 6모션 건조(털기·펴주기·널기·휘날리기·살랑이기·뒤집기), 듀얼 인버터 컴프레서·DD모터 10년 무상보증, 인공지능 건조 1~5kg, 조용조용 코스 56.6dB(인터텍, 표준 대비 -3.3dB), 스마트 페어링, 통살균",
                "LG 배송·설치: 12/4~2/2 날짜 지정, 오후 3시 이전 결제 시 익일 배송, 설치비 무료(환경별 상이), 폐가전 무료 수거",
                "삼성 DV21DG8200BV: 기준가 1,599,000 → 혜택가 1,199,000원 → 삼성카드 7%(-83,930) → 최대혜택가 1,115,070원. 12개월 무이자 월 92,922원, 적립 1,199P, 평점 4.9(142), 블랙캐비어·화이트",
                "삼성 기능: AI 맞춤건조(1kg 기준 자사 2022년 모델 대비 에너지 최대 15%·시간 최대 10분 절감), 드럼 최고 57℃(60℃ 이하), AI 절약 모드 최대 35%, 살균건조·열풍내부살균 99.9%, 직접관리형 열교환기, 4kg 이내 이불, 디지털 인버터 모터·컴프레서 10년 무상수리",
                "삼성 등급·배송: 표기 3등급(2026-10-01 기준 강화, 제조일자에 따라 1등급/3등급 라벨 혼용 공지). 12/4부터 순차배송, 오늘보장(설치)·시간 맞춤/저녁 설치",
                "참고: LG 트롬 오브제컬렉션 21kg RD21ESER 1,840,000 → 14% → 1,571,700원(최대혜택가). 같은 21kg에서 삼성보다 약 45만원 높음",
                "계산: LG 1,420,000 - 혜택 192,400 = 1,227,600원 / 삼성 1,199,000 - 83,930 = 1,115,070원. 최대 혜택가 차이 112,530원, 표시가 차이 221,000원",
            ],
            "tips": "가격과 혜택은 2026년 12월 3일 08:30~09:10 KST에 LGE.COM·삼성닷컴 상품 페이지에서 직접 확인한 값이며, 행사 종료·재고·쿠폰·카드 조건에 따라 달라질 수 있습니다. '최대 혜택가'는 카드 결제일 할인과 쿠폰을 모두 적용했을 때의 표시가로 실제 청구액은 결제 수단에 따라 다릅니다. 삼성의 카드 7% 할인은 50만 원 이상 결제·회원당 월 100만 원 한도 조건이 있습니다. 에너지 등급은 상품명·라벨 표기 기준이며 삼성은 2026년 10월 기준 강화로 1등급·3등급 라벨이 혼용될 수 있다고 공지합니다. 두 제품의 동일 조건 소비전력 비교 자료는 확인하지 못했습니다. 제품 이미지는 LGE.COM·삼성닷컴 공식 제품 이미지입니다. 이 글은 쿠팡 파트너스 활동의 일환으로, 링크를 통한 구매 시 일정액의 수수료를 받습니다.",
        },
        "en": {
            "title": "A 112,530 Won Gap on 20kg Dryers — LG Tromm RD20KNTR at 1,227,600 vs Samsung AI 21kg at 1,115,070",
            "summary": "Measured on LGE.COM and Samsung.com on 3 December. LG's Tromm Objet Collection 20kg grade-1 dryer (RD20KNTR) lists at 1,840,000 won, is 22% off at 1,420,000 and reaches a maximum benefit price of 1,227,600. Samsung's AI dryer 21kg (DV21DG8200BV) lists at 1,599,000, sells at 1,199,000 and falls to 1,115,070 with Samsung Card's 7%. The real gap is 112,530 won: Samsung offers 21kg and 142 reviews, LG a grade-1 label, six drum motions, a 56.6dB quiet course and delivery dates from 4 December to 2 February. Both cover the motor and compressor for 10 years.",
            "description": EN,
            "tasteReview": [
                "LG RD20KNTR: 1,840,000 list, 22% off to 1,420,000, maximum benefit price 1,227,600. 20kg, energy grade 1, 950W, launched October 2026, space black, LCD plus LED, dial and full touch, rated 4.9 from 40 reviews",
                "LG features: six drum motions (shake, stretch, lay, flutter, sway, turn), dual inverter compressor and direct-drive motor with 10-year warranty, AI drying from 1kg to 5kg, quiet course at 56.6dB (Intertek, 3.3dB below standard), smart pairing, drum sterilisation",
                "LG delivery: dates from 4 December to 2 February, next-day delivery before 3pm, free installation subject to site, free collection of the old appliance",
                "Samsung DV21DG8200BV: 1,599,000 list, 1,199,000 sale price, 1,115,070 maximum benefit after Samsung Card's 7% (-83,930). 12 months interest-free at 92,922 won a month, 1,199 points, rated 4.9 from 142 reviews, black caviar or white",
                "Samsung features: AI Custom Dry (up to 15% less energy and 10 minutes less time per kilogram against its 2022 model), drum maximum 57 degrees Celsius, AI Saving mode up to 35%, sterilising and internal hot-air sterilisation 99.9%, accessible heat exchanger, duvets up to 4kg, 10 years free repair on the digital inverter motor and compressor",
                "Samsung label and delivery: grade 3 as listed, with a notice that the standard tightened on 1 October 2026 and grade 1 or 3 labels may be mixed by manufacturing date. Ships from 4 December, today-guarantee installation, timed and evening slots",
                "For reference: LG Tromm Objet Collection 21kg RD21ESER, 1,840,000 list, 14% off to 1,571,700, about 450,000 won above the Samsung at the same capacity",
                "Arithmetic: LG 1,420,000 less 192,400 of benefits = 1,227,600; Samsung 1,199,000 less 83,930 = 1,115,070. Gap at maximum benefit price 112,530 won; gap on displayed price 221,000 won",
            ],
            "tips": "Prices and benefits were read directly from LGE.COM and Samsung.com product pages between 08:30 and 09:10 KST on 3 December 2026 and can change with the event, stock, coupons and card conditions. 'Maximum benefit price' is the displayed figure with card billing discounts and coupons applied; the actual charge depends on the payment method. Samsung's 7% card discount requires a purchase of at least 500,000 won and is capped at one million won a month per member. Energy grades are as printed in product names and labels, and Samsung notes grade 1 and 3 labels may be mixed after the October 2026 tightening. We could not find a like-for-like measured power comparison of the two models. Product images are official LGE.COM and Samsung.com photography. This article is part of the Coupang Partners programme and may earn a commission on purchases through the links.",
        },
        "ja": {
            "title": "20kg乾燥機の実支払いに11万ウォン差 — LGトロムRD20KNTR 1,227,600ウォン vs サムスンAI 21kg 1,115,070ウォン",
            "summary": "12月3日にLGE.COMとサムスンドットコムで実測。LGトロム・オブジェコレクション乾燥機20kg 1等級(RD20KNTR)は定価1,840,000ウォンが22%引きの1,420,000ウォン、最大特典価格は1,227,600ウォン。サムスンAI乾燥機21kg(DV21DG8200BV)は基準価格1,599,000ウォンが1,199,000ウォン、サムスンカード7%で最大特典価格1,115,070ウォン。実支払いの差は112,530ウォン。サムスンは21kgとレビュー142件、LGは1等級表示と6モーション・静音56.6dB・12/4〜2/2の日付指定配送を訴える。どちらもモーターとコンプレッサーは10年無償修理だ。",
            "description": JA,
            "tasteReview": [
                "LG RD20KNTR: 定価1,840,000→22%→1,420,000ウォン→最大特典価格1,227,600ウォン。20kg、エネルギー1等級、消費電力950W、2026年10月発売、スペースブラック、LCD+LED、ダイヤル+フルタッチ、評価4.9(40件)",
                "LG機能: 6モーション乾燥(振る・伸ばす・寝かす・はためく・そよぐ・裏返す)、デュアルインバーターコンプレッサー・DDモーター10年無償保証、AI乾燥1〜5kg、静音コース56.6dB(インターテック、標準比-3.3dB)、スマートペアリング、槽殺菌",
                "LG配送: 12/4〜2/2の日付指定、午後3時までの決済で翌日配送、設置費無料(環境により異なる)、廃家電無料回収",
                "サムスンDV21DG8200BV: 基準価格1,599,000→1,199,000ウォン→サムスンカード7%(-83,930)→最大特典価格1,115,070ウォン。12か月無利子で月92,922ウォン、1,199ポイント、評価4.9(142件)、ブラックキャビア・ホワイト",
                "サムスン機能: AIおまかせ乾燥(1kg基準で自社2022年モデル比エネルギー最大15%・時間最大10分削減)、ドラム最高57℃、AI節約モード最大35%、殺菌乾燥・熱風内部殺菌99.9%、直接管理型熱交換器、4kg以内の布団、デジタルインバーターモーター・コンプレッサー10年無償修理",
                "サムスンの等級・配送: 表示3等級(2026-10-01の基準強化で製造日により1等級/3等級ラベルが混在すると告知)。12/4から順次配送、今日保証の設置・時間指定/夜間設置",
                "参考: LGトロム・オブジェコレクション21kg RD21ESER 1,840,000→14%→1,571,700ウォン(最大特典価格)。同じ21kgでサムスンより約45万ウォン高い",
                "計算: LG 1,420,000-特典192,400=1,227,600ウォン / サムスン 1,199,000-83,930=1,115,070ウォン。最大特典価格の差112,530ウォン、表示価格の差221,000ウォン",
            ],
            "tips": "価格と特典は2026年12月3日08:30〜09:10 KSTにLGE.COM・サムスンドットコムの商品ページで直接確認した値で、行事終了・在庫・クーポン・カード条件により変わります。「最大特典価格」はカード請求割引とクーポンをすべて適用した表示価格で、実際の請求額は決済手段により異なります。サムスンのカード7%割引は50万ウォン以上の決済・会員あたり月100万ウォンが上限という条件があります。エネルギー等級は商品名・ラベルの表示基準で、サムスンは2026年10月の基準強化により1等級・3等級ラベルが混在し得ると告知しています。両モデルの同一条件での消費電力比較資料は確認できていません。製品画像はLGE.COM・サムスンドットコムの公式画像です。本記事はクーパン・パートナーズ活動の一環で、リンク経由の購入時に手数料を得ることがあります。",
        },
        "zh": {
            "title": "20kg烘干机实付相差11万韩元 — LG Tromm RD20KNTR 1,227,600韩元 vs 三星AI 21kg 1,115,070韩元",
            "summary": "12月3日在LGE.COM与三星网站实测。LG Tromm Objet Collection 20kg 1等级烘干机（RD20KNTR）标价1,840,000韩元，降价22%至1,420,000韩元，最大优惠价1,227,600韩元。三星AI烘干机21kg（DV21DG8200BV）标价1,599,000韩元，现售1,199,000韩元，叠加三星卡7%后最大优惠价1,115,070韩元。实际支付相差112,530韩元：三星多1kg容量与142条评价，LG给出1等级标示、六种滚筒动作、56.6dB静音程序与12月4日至2月2日指定日期配送。两者电机与压缩机均为10年免费维修。",
            "description": ZH,
            "tasteReview": [
                "LG RD20KNTR：标价1,840,000→降22%→1,420,000韩元→最大优惠价1,227,600韩元。20kg、能效1等级、标称功率950W、2026年10月上市、太空黑、LCD+LED、旋钮+全触控、评分4.9（40条）",
                "LG功能：六种滚筒动作（抖散·铺平·平放·飘扬·轻摇·翻面）、双变频压缩机与DD电机10年免费保修、AI烘干1至5kg、安静程序56.6dB（Intertek，比标准低3.3dB）、智能配对、筒杀菌",
                "LG配送：12月4日至2月2日指定日期，下午3点前付款次日送达，安装免费（视环境）、旧家电免费回收",
                "三星DV21DG8200BV：标价1,599,000→1,199,000韩元→三星卡7%（-83,930）→最大优惠价1,115,070韩元。12个月免息月付92,922韩元、1,199积分、评分4.9（142条）、黑曜石与白色",
                "三星功能：AI定制烘干（每公斤较自家2022年机型最多省电15%、省时10分钟）、滚筒最高57℃、AI节能模式最多35%、杀菌烘干与热风内部杀菌99.9%、可直接清理的热交换器、4kg以内被子、数字变频电机与压缩机10年免费维修",
                "三星标签与配送：标注3等级（2026年10月1日标准收紧，按生产日期可能混发1等级或3等级标签）。12月4日起依次配送，可选今日保障安装、时间指定或晚间安装",
                "参考：LG Tromm Objet Collection 21kg RD21ESER，标价1,840,000、降14%至1,571,700韩元（最大优惠价），同容量比三星贵约45万韩元",
                "计算：LG 1,420,000-优惠192,400=1,227,600韩元 / 三星 1,199,000-83,930=1,115,070韩元。最大优惠价相差112,530韩元，标价相差221,000韩元",
            ],
            "tips": "价格与优惠为2026年12月3日08:30至09:10 KST在LGE.COM与三星网站商品页面直接确认的值，可能因活动结束、库存、优惠券与银行卡条件而变化。“最大优惠价”为叠加银行卡账单折扣与优惠券后的显示价，实际扣款因支付方式而异。三星卡7%折扣需单笔50万韩元以上，每人每月上限100万韩元。能效等级以商品名与标签标示为准，三星公告2026年10月标准收紧后1等级与3等级标签可能混发。我们未能找到两款机型在同一条件下的实测功耗比较资料。产品图片为LGE.COM与三星网站官方图片。本文属于Coupang Partners活动的一环，通过链接购买可能获得一定佣金。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
