#!/usr/bin/env python3
"""트랙2 — 2026-12-02(수) 100㎡ 공기청정기 A vs B: LG 퓨리케어 AI 360 플러스 vs 삼성 Infinite AI S필터.

실측 근거 (2026-12-02 08:2x~08:3x KST, LGE.COM·삼성닷컴 상품 페이지 직접 확인)
 - LG 퓨리케어 AI 360˚ 공기청정기 플러스 AS305DWWL (100㎡, 2등급, 크리미스노우)
   할인 전 1,464,000 → 45% → 799,000원. [앱전용] 12월 프로모션 쿠폰팩 5만원 적용 시 749,000원.
   결제일 7% 할인(최대) -52,400원 → 최대혜택가 696,600원. 리뷰 5.0(1,990), 케어 리뷰 2,049, Q&A 157,
   최근 7일 462대 판매. 배송 내일 12/3~2/1 지정(오후 3시 이전 결제 시 내일), 전문기사 설치·폐가전 무료.
   스펙 376×1,073×376mm, V2 필터(0.01µm 99.999%), 클린부스터 7.5m·24% 빠른 청정, AI 맞춤운전 에너지 44.9% 절감,
   PM1.0 센서, 정품필터 인식·잔여량, CA·BAF·KAF 인증, ThinQ/UP가전. 구독 6년 월 30,400원.
   소모품: V2 필터 78,000원, 펫 V 필터 98,300원, 극세필터 6개입 28,800원. 다품목·결합할인 표시.
 - 삼성 Infinite AI 공기청정기 100㎡ S 필터 AP90H10163EDD (에센셜 베이지)
   기준가 1,599,000 → 혜택가 1,199,000원 → 삼성카드 7%(-83,930) → 최대 혜택가 1,115,070원.
   삼성카드 12개월 무이자(100만 이상) 월 92,922원, 적립 1,199P. 12/3부터 순차배송, 오늘보장(설치) 옵션.
   평점 4.8(154): 최고 92%(142)·만족 3%(6)·나쁨 3%(6). 키워드 성능 123·편의 118·디자인 104·설치 58.
   1등급, S필터(0.01µm 99.999%, 펫탈취 99%, 숯 탈취 강화), UV-C LED 99.9%, 4way+팝업 부스터 11m(10% 빠른 청정),
   맞춤청정AI+(AI+ 인증), AI 절약 최대 45%, 취침 18dB, 이동바퀴, 앰비언트 라이팅, SmartThings, 모터 10년 보증.
   구독 월 27,390원. 같은 라인 80㎡ 1,059,000(카드 984,870), 100㎡ 리유저블 1,599,000(카드 1,487,070).
 - 삼성 송년기획전 2026.12.01~12.31: 2품목 10만·3품목 15만 포인트, 공기청정기 포함. 삼성카드 특별 캐시백
   최대 50만원, 결제일 7%, 베스트 리뷰어 챌린지 다이소 상품권 3만원.
 - 이미지: LGE.COM·삼성닷컴 공식 제품컷 10장(3:4 900×1200 정규화), AI 생성 0장.
"""
from brand_bf_common import publish, q

SLUG = "air-purifier-100sqm-lg-puricare-360-plus-vs-samsung-infinite-ai-december-2026-12-02"
LGF = "/images/products/ap-1202-lg-front.jpg"
LGI = "/images/products/ap-1202-lg-interior.jpg"
LGB = "/images/products/ap-1202-lg-booster.jpg"
LGD = "/images/products/ap-1202-lg-dual.jpg"
LGT = "/images/products/ap-1202-lg-detail.jpg"
SSF = "/images/products/ap-1202-ss-front.jpg"
SSB = "/images/products/ap-1202-ss-booster.jpg"
SSS = "/images/products/ap-1202-ss-side.jpg"
SSL = "/images/products/ap-1202-ss-lighting.jpg"
SSW = "/images/products/ap-1202-ss-wheels.jpg"

KO = """겨울이 시작되면 공기청정기 값이 가장 많이 움직인다. 12월 첫날, 두 회사의 100㎡ 모델 가격을 직접 열어 봤다. LG 퓨리케어 AI 360˚ 플러스(AS305DWWL)는 799,000원, 삼성 Infinite AI S 필터(AP90H10163EDD)는 1,199,000원이다. 같은 청정면적, 같은 100만원대인데 40만원이 벌어진다.

이 차이가 어디서 나오는지, 그리고 이번 달에 사면 실제로 얼마를 내는지를 LGE.COM과 삼성닷컴 화면의 숫자로 정리했다.

1. 오늘 화면의 두 숫자
LG 퓨리케어 AI 360˚ 플러스 100㎡(AS305DWWL, 크리미스노우)의 할인 전 판매가는 1,464,000원이다. 45%가 빠져 799,000원이고, 여기에 앱 전용 12월 프로모션 쿠폰팩 5만원을 쓰면 749,000원이 된다. 결제일에 7% 할인이 붙는 카드로 결제하면 최대 혜택가는 696,600원까지 내려간다.
삼성 Infinite AI 100㎡ S 필터(AP90H10163EDD, 에센셜 베이지)의 기준가는 1,599,000원이다. 혜택가가 1,199,000원이고, 삼성카드 7% 결제일 할인 83,930원을 적용하면 최대 혜택가 1,115,070원이다. 100만원 이상 결제라 12개월 무이자 할부도 붙는다. 월 92,922원이다.
정리하면 오늘 실제로 나가는 돈은 LG 749,000원, 삼성 1,199,000원이다. 카드 혜택까지 계산한 최대 혜택가는 696,600원과 1,115,070원으로 벌어진다. 45만원 가까운 차이다.

2. 12월에 사는 이유
두 회사 모두 12월 한 달 행사를 걸고 있다. 삼성은 12월 1일부터 31일까지 송년기획전을 연다. 공기청정기가 행사 품목에 들어 있고, 2품목 이상 동시 구매하면 10만 포인트, 3품목이면 15만 포인트가 삼성전자 멤버십으로 적립된다. 청소기나 TV를 같이 사는 집이라면 실질 할인 폭이 커진다. 삼성카드로 결제하면 금액대별 특별 캐시백 최대 50만원도 붙는다.
LG는 연말 세일과 앱 쿠폰을 같이 쓴다. 12월 프로모션 쿠폰팩은 앱에서 받아야 적용되고, 여기에 결제일 할인 7%가 얹힌다. 현대카드 M으로 결제하면 특별 캐시백 최대 30만원에 30만 M포인트 사용 혜택이 별도로 표시된다. 다품목 할인(2품목 이상 구매·구독), 가구와 가전을 함께 사는 결합할인도 걸려 있다.
둘 다 '최대 혜택가'다. 카드 할인은 결제 화면이 아니라 다음 청구서에서 깎이고, 쿠폰은 앱에서 미리 받아야 한다.

3. 청정 방식 — 360도 2단과 4면
LG는 상단과 하단 두 개의 원통으로 공기를 빨아들인다. 공기 상태에 따라 상단만, 상·하단 함께, 클린부스터까지 3단계로 운전이 바뀐다. 클린부스터를 켜면 최대 7.5m까지 바람이 간다. 제조사 설명으로는 클린부스터가 없는 제품보다 약 24% 빠르게 청정된다. AI 맞춤 운전을 쓰면 소비전력이 최대 44.9% 줄어든다.
삼성은 네 면에서 빨아들이고 네 면으로 내보낸다. 상단 팝업 부스터가 올라오면 최대 11m 바람을 보내고, 제조사 기준으로 부스터를 켜면 10% 더 빠르게 청정된다. 여기에 실내외 공기질을 학습해 미리 켜 두는 '맞춤 청정 AI+'가 붙는다. 10분마다 센서로 공기질을 예측하고, 나빠질 것 같으면 제품이 꺼져 있어도 먼저 켠다.
거실 구조가 선택을 가른다. 소파와 식탁 사이처럼 좁고 긴 공간, 벽에 붙여 놓는 자리라면 4면 토출이 유리하다. 방 하나를 통째로 돌리는 경우라면 360도 2단과 위쪽 클린부스터로 천장 쪽 공기를 순환시키는 쪽이 맞는다.

4. 필터와 유지비
LG는 V2 필터를 쓴다. 극세 필터, 탈취청정 V2 필터, 집진 필터 구성이고 0.01µm 극초미세먼지를 99.999% 제거한다고 표시된다. 정품 필터 인식 센서가 있어 잔여량을 퍼센트로 보여준다. 가격은 V2 필터 78,000원, 펫 V 필터 98,300원, 극세 필터 6개입 28,800원이다(12월 2일 LGE.COM 소모품 화면).
삼성은 S 필터 하나로 끝낸다. 극세 필터, 항균 처리된 집진 필터, 숯 탈취 강화 필터를 한 덩어리로 묶었고, 0.01µm 99.999% 제거에 반려동물 냄새 탈취 99%를 표시한다. 필터를 지나간 바람길은 UV-C LED로 한 번 더 살균한다. 다만 교체형이어서 주기적으로 새 필터를 사야 한다. 이번에 삼성 필터 가격은 확인하지 못했다.
같은 라인에 필터를 물로 씻어 쓰는 리유저블 모델(100㎡, AP90H10198EDD)이 1,599,000원, 카드 7% 적용 시 1,487,070원에 있다. 3~4년 쓰면서 필터값을 아끼고 싶다면 이쪽이 낫다. 대신 초기 비용이 40만원 더 든다.

5. 전기와 소음
표시된 에너지소비효율은 LG 2등급, 삼성 1등급이다. 하루 종일 켜 두는 제품이라 등급 차이가 전기요금에 쌓인다. 다만 실제 소비전력은 두 회사 모두 확인하지 못했다. LG는 AI 맞춤 운전으로 최대 44.9%, 삼성은 AI 절약모드로 최대 45%를 줄인다고 각각 표시한다. 숫자가 비슷한 만큼 등급 자체를 보는 편이 낫다.
소음은 삼성이 취침 모드 18dB을 수치로 내걸었다. LG는 리뷰 요약에서 '취침 중에도 거슬리지 않을 만큼 조용하다, 수면 모드에서는 거의 소리가 없다'는 평가가 반복된다. 둘 다 침실에 놓아도 무리는 없어 보이지만, 수치로 비교하려면 삼성 쪽이 근거가 분명하다.

6. 후기와 판매량
LG AS305DWWL은 평점 5.0에 리뷰 1,990건, 케어 서비스 리뷰 2,049건, Q&A 157건이다. 최근 7일간 462대가 팔렸다. 리뷰 요약은 디자인, 소음, 청정 효과 세 가지로 모인다. 거실 인테리어와 어울린다, 냄새 반응이 빠르다, 필터 갈기가 편하다는 내용이 많다.
삼성 AP90H10163EDD는 평점 4.8에 리뷰 154건이다. 최고 92%(142건), 만족 3%, 나쁨 3%(6건)다. 키워드는 성능 123명, 사용 편의 118명, 디자인 104명, 설치기사 친절 58명 순이다. 무풍 청정이라 바람이 직접 닿지 않고, 취침 모드가 조용하다는 후기가 눈에 띈다.
리뷰 수만 보면 LG가 13배 많다. 판매량이 그만큼 많다는 뜻이고, 그만큼 문제점도 더 많이 노출됐다는 뜻이다.

7. 배송과 설치
LG는 오늘 오후 3시 이전에 결제하면 내일(12월 3일) 배송이 가능하고, 2월 1일까지 원하는 날짜를 지정할 수 있다. 전문기사가 설치하고 기존 제품은 무료로 수거한다. 설치비도 무료다.
삼성은 12월 3일부터 순차 배송이다. '오늘보장(설치)'을 선택하면 당일 설치도 가능하고, 시간 맞춤·저녁 설치도 선택할 수 있다. 이쪽도 전문기사 설치와 무료 배송이다.
연말에는 설치 물량이 몰린다. 이사나 입주 일정이 정해져 있다면 배송일 지정이 되는 쪽을 먼저 확인해야 한다. LG는 날짜 지정 폭이 길고, 삼성은 빠른 설치 옵션이 강하다.

8. 결제 전에 계산해 보기
LG 기준. 799,000원에서 앱 쿠폰 5만원을 빼면 749,000원이다. 여기에 결제일 7% 할인(52,400원)까지 받으면 696,600원이다. 쿠폰은 앱에서 미리 받아야 하고, 카드사 예산이 소진되면 조기 종료될 수 있다.
삼성 기준. 1,199,000원에서 삼성카드 7% 83,930원을 빼면 1,115,070원이다. 여기에 송년기획전 2품목 혜택 10만 포인트를 더하면 체감가는 101만원대까지 내려간다. 다만 포인트는 현금이 아니고, 같은 날 같은 멤버십 ID로 2품목을 사야 한다.
40만원 차이는 크다. 그 40만원이 사는 것은 1등급 효율, 무풍 청정, 11m 팝업 부스터, 이동바퀴, 앰비언트 라이팅이다.

9. 누가 무엇을 사야 하나
가격이 먼저라면 LG다. 100㎡급을 70만원대에 사는 선택지는 흔하지 않다. 리뷰 2,000건 가까이 쌓인 모델이고, 배송일을 오래 지정할 수 있어 이사 일정과 맞추기도 쉽다. 대신 에너지 2등급이고, 필터를 따로 사야 한다.
조용함과 효율, 설치 편의를 원하면 삼성이다. 1등급, 취침 18dB, 이동바퀴, 4면 토출은 거실 한가운데 놓고 하루 종일 켜 두는 집에 맞는다. 송년기획전으로 다른 가전을 같이 사는 집이라면 포인트 혜택까지 붙는다.
침실과 거실 두 대가 필요하다면 조합도 답이다. 삼성 80㎡(AP90F08163EDD)가 1,059,000원, 카드 7% 적용 시 984,870원이다. LG 100㎡와 삼성 80㎡를 같이 사면 거실과 침실을 나눠 쓰면서 총액을 180만원 안쪽으로 맞출 수 있다.

쿠팡에서 같은 모델을 한 번 더 검색해 보는 것도 방법이다. 공식몰 카드 혜택은 조건이 붙지만, 쿠팡 로켓배송 재고가 있으면 배송이 더 빠를 수 있다. 아래 링크는 쿠팡 파트너스 검색 링크이며, 구매 시 일정액의 수수료를 받는다.

한 줄 정리
12월 2일 화면 기준, LG 퓨리케어 AI 360˚ 플러스 100㎡는 799,000원(앱 쿠폰 749,000원, 최대 혜택가 696,600원), 삼성 Infinite AI 100㎡ S 필터는 1,199,000원(삼성카드 7% 최대 혜택가 1,115,070원)이다. 40만원 차이고, 그 차이는 1등급 효율·무풍·11m 부스터·이동바퀴 값이다. 가격과 배송일 지정은 LG, 효율과 조용함, 설치 편의는 삼성이다."""

EN = """Air purifier prices move most when winter starts. On the first day of December, here are the two 100-square-metre models from Korea's two largest appliance makers, read from their own stores. LG's PuriCare AI 360 Plus (AS305DWWL) is 799,000 won. Samsung's Infinite AI with the S filter (AP90H10163EDD) is 1,199,000 won. Same cleaning area, both in the million-won range, and a 400,000 won gap.

Here is where the gap comes from, and what each actually costs this month.

1. The two numbers on the page
The LG PuriCare AI 360 Plus 100 square metres (AS305DWWL, creamy snow) lists at 1,464,000 won, 45% off to 799,000. An app-only December coupon pack takes 50,000 won more, bringing it to 749,000. With a card that gives 7% off on the billing date, the maximum benefit price is 696,600 won.
The Samsung Infinite AI 100 square metres with S filter (AP90H10163EDD, essential beige) has a list price of 1,599,000 won and a benefit price of 1,199,000. Samsung Card's 7% billing discount of 83,930 won brings the maximum benefit price to 1,115,070. Because the purchase is above one million won, 12-month interest-free instalments apply at 92,922 won a month.
So today's cash outlay is 749,000 won for LG and 1,199,000 for Samsung. Including card benefits, the maximum benefit prices are 696,600 and 1,115,070: a gap of nearly 450,000 won.

2. Why December
Both companies run month-long events. Samsung's year-end sale runs 1 to 31 December with the air purifier among the eligible products; buying two eligible items earns 100,000 membership points, three earns 150,000. For a household also buying a vacuum or a TV, that is a real discount. Samsung Card adds a special cashback of up to 500,000 won by amount.
LG stacks a year-end sale with an app coupon. The December coupon pack has to be downloaded in the app, and the 7% billing discount sits on top. With Hyundai Card M, a special cashback of up to 300,000 won plus 300,000 M points is shown separately. Multi-item discounts (two or more purchases or subscriptions) and furniture-appliance bundle discounts are also live.
Both are "maximum benefit" prices. Card discounts are subtracted on the next statement, not at checkout, and coupons must be downloaded first.

3. Two cylinders or four sides
LG pulls air through a top and a bottom cylinder. Operation shifts between the top only, both, and the clean booster depending on air quality. With the booster on, air reaches up to 7.5 metres, and the company says cleaning is about 24% faster than models without it. AI-driven operation cuts power use by up to 44.9%.
Samsung draws in and pushes out on four sides. The pop-up booster on top sends air up to 11 metres and makes cleaning 10% faster by the company's measurement. On top of that sits "Customized Purification AI+", which learns indoor and outdoor air quality, checks conditions every ten minutes and switches the unit on before air quality worsens, even when it is off.
Room shape decides this. A narrow, long living room between a sofa and a dining table, or a unit pushed against a wall, suits four-side discharge. A single room turned over as a whole suits the 360-degree two-cylinder design that circulates air up near the ceiling.

4. Filters and running costs
LG uses the V2 filter: a pre-filter, a deodorising V2 filter and a dust collection filter, rated at 99.999% removal of 0.01 micrometre particles. A genuine-filter sensor shows remaining life as a percentage. Consumables on 2 December: V2 filter 78,000 won, pet V filter 98,300 won, a six-pack of pre-filters 28,800 won.
Samsung uses one S filter: pre-filter, antibacterial dust collection and an enhanced charcoal deodorising layer, rated 99.999% at 0.01 micrometres and 99% pet odour removal, with UV-C LED sterilisation of the air path. It is a replaceable unit, so new filters are a recurring cost; I could not confirm Samsung's filter price this time.
The same line offers a washable-filter model (100 square metres, AP90H10198EDD) at 1,599,000 won, or 1,487,070 with the 7% card discount. If you plan to keep the unit three to four years and want to avoid filter purchases, that one is cheaper over time, at a higher upfront price.

5. Power and noise
The listed energy ratings are grade 2 for LG and grade 1 for Samsung. For a unit that runs all day, the grade accumulates in the electricity bill. Actual power draw was not confirmed for either. LG claims up to 44.9% savings with AI operation, Samsung up to 45% with AI saving mode; the claims are close, so the rating is the better guide.
Samsung publishes 18 dB in sleep mode. LG's review summary repeats that it is quiet enough at night and effectively silent in sleep mode. Both should be fine in a bedroom, but Samsung gives a number.

6. Reviews and sales
The LG model holds 5.0 from 1,990 reviews, with 2,049 care-service reviews and 157 questions. It sold 462 units in the last seven days. The review summary clusters around design, noise and cleaning effect: it suits the living room, reacts quickly to odours, filters are easy to change.
The Samsung model holds 4.8 from 154 reviews: 92% top marks, 3% satisfied, 3% (six reviews) poor. Keywords are performance (123), ease of use (118), design (104) and courteous installation (58). Reviews single out wind-free cleaning and a quiet sleep mode.
LG has thirteen times the reviews, which means both far more sales and far more problems exposed.

7. Delivery and installation
LG delivers tomorrow, 3 December, if paid before 3 pm today, and lets you pick any date through 1 February. Installation is by a technician, free, with free removal of the old unit.
Samsung ships from 3 December in order. "Today guarantee" installation is available, as are timed and evening slots, also with a technician and free delivery.
Year-end installation slots fill up. If a move-in date is fixed, check which side lets you choose a delivery date. LG offers the wider window; Samsung offers the faster installation option.

8. Do the math before paying
LG: 799,000 minus a 50,000 app coupon is 749,000; with the 7% billing discount of 52,400, it is 696,600. The coupon must be downloaded, and card budgets can run out before the event ends.
Samsung: 1,199,000 minus 83,930 is 1,115,070; add 100,000 points from buying two eligible items in the year-end sale and the effective price goes into the low millions of won range. Points are not cash, and both items must be bought on the same day under the same membership ID.
The 400,000 won buys grade-1 efficiency, wind-free cleaning, an 11-metre pop-up booster, wheels and ambient lighting.

9. Who should buy which
If price comes first, LG. Finding a 100-square-metre unit in the 700,000 won range is rare, the model has nearly 2,000 reviews, and the long delivery-date window suits a move. The trade-offs are grade-2 efficiency and buying filters separately.
If quiet, efficiency and installation convenience come first, Samsung. Grade 1, 18 dB at night, wheels and four-side discharge suit a unit in the middle of a living room running all day. A household buying other appliances in the year-end sale also collects the points.
For a bedroom and a living room, a mix works: Samsung's 80-square-metre model (AP90F08163EDD) is 1,059,000 won, or 984,870 with the card discount. Pairing LG's 100-square-metre unit with that one keeps the total under 1.8 million won for two rooms.

It is also worth searching the same model on Coupang once more. Official-store card benefits come with conditions, but Rocket Delivery stock can arrive faster. The links below are Coupang Partners search links, and purchases through them earn a small commission.

One line
As of 2 December, LG's PuriCare AI 360 Plus 100 square metres is 799,000 won (749,000 with the app coupon, 696,600 maximum benefit) and Samsung's Infinite AI 100 square metres with S filter is 1,199,000 won (1,115,070 with the 7% card discount). The 400,000 won gap buys grade-1 efficiency, wind-free cleaning, an 11-metre booster and wheels. Price and delivery-date choice go to LG; efficiency, quiet and installation convenience go to Samsung."""

JA = """冬が始まると空気清浄機の価格が最も動く。12月最初の日、韓国の2大メーカーの100㎡モデルの価格を各社の公式ストアで直接確認した。LGのピュリケアAI 360プラス(AS305DWWL)は799,000ウォン、サムスンのInfinite AI Sフィルター(AP90H10163EDD)は1,199,000ウォン。同じ清浄面積、同じ100万ウォン台で、40万ウォンの差がある。

この差がどこから来るのか、そして今月買うといくら払うのかを、LGE.COMとサムスンドットコムの画面の数字で整理した。

1. 画面の2つの数字
LGピュリケアAI 360プラス100㎡(AS305DWWL、クリーミースノー)の定価は1,464,000ウォン。45%引きで799,000ウォン、アプリ専用の12月プロモーションクーポン5万ウォンを使えば749,000ウォン。請求日に7%割引のカードで払えば最大特典価格は696,600ウォンまで下がる。
サムスンInfinite AI 100㎡ Sフィルター(AP90H10163EDD、エッセンシャルベージュ)の基準価格は1,599,000ウォン、特典価格は1,199,000ウォン。サムスンカード7%の83,930ウォンを引くと最大特典価格は1,115,070ウォン。100万ウォン以上なので12か月無利子分割(月92,922ウォン)も付く。
つまり今日の実支出はLG 749,000ウォン、サムスン1,199,000ウォン。カード特典まで含めた最大特典価格は696,600ウォンと1,115,070ウォンで、45万ウォン近い差になる。

2. 12月に買う理由
両社とも12月いっぱいのイベントを掲げている。サムスンは12月1日から31日まで年末企画展を開催し、空気清浄機も対象。2品目以上同時購入で10万ポイント、3品目で15万ポイントが付く。掃除機やテレビも買う家庭なら実質割引は大きい。サムスンカードなら金額帯別の特別キャッシュバック最大50万ウォンも加わる。
LGは年末セールとアプリクーポンを重ねる。12月のクーポンパックはアプリで受け取る必要があり、請求日7%割引が上に乗る。ヒュンダイカードMなら特別キャッシュバック最大30万ウォンと30万Mポイントが別枠で表示される。複数品目割引(2品目以上の購入・サブスク)、家具と家電の結合割引もある。
どちらも「最大特典価格」だ。カード割引はレジではなく翌月の請求で引かれ、クーポンは事前取得が必要になる。

3. 清浄方式 — 360度2段と4面
LGは上下2つの円筒から空気を吸い込む。空気質に応じて上段のみ、上下同時、クリーンブースターの3段階で運転が変わる。ブースターを作動させると最大7.5mまで風が届き、同社によればブースターなしより約24%速く清浄する。AIカスタム運転で消費電力は最大44.9%減る。
サムスンは4面から吸い込み4面へ出す。上部のポップアップブースターが上がると最大11mまで風を送り、同社基準で10%速く清浄する。さらに室内外の空気質を学習し、10分ごとに予測して、電源が切れていても空気が悪くなる前に先に点ける「カスタム清浄AI+」が付く。
部屋の形で選び方が変わる。ソファと食卓の間のような細長い空間や壁付けの位置なら4面吹き出しが有利。1部屋を丸ごと回すなら、360度2段と上部ブースターで天井側まで循環させる方式が合う。

4. フィルターと維持費
LGはV2フィルターを使う。プレフィルター、脱臭V2フィルター、集塵フィルターの構成で、0.01µmの超微細粒子を99.999%除去すると表示される。純正フィルター認識センサーが残量を%で示す。12月2日時点の消耗品価格はV2フィルター78,000ウォン、ペットVフィルター98,300ウォン、プレフィルター6枚28,800ウォン。
サムスンはSフィルター1つで完結する。プレフィルター、抗菌集塵、強化された炭脱臭を一体化し、0.01µmで99.999%、ペット臭99%を表示。フィルター通過後の風路はUV-C LEDで殺菌する。ただし交換式なので新しいフィルター代が続く。今回サムスンのフィルター価格は確認できなかった。
同じラインには水洗いできるリユーザブルモデル(100㎡、AP90H10198EDD)が1,599,000ウォン、カード7%適用で1,487,070ウォンである。3〜4年使ってフィルター代を抑えたいならこちらが得だが、初期費用は40万ウォン高い。

5. 電気と騒音
表示されるエネルギー消費効率はLGが2等級、サムスンが1等級。一日中つける製品なので等級差は電気代に積み上がる。実際の消費電力は両社とも確認できなかった。LGはAIカスタム運転で最大44.9%、サムスンはAI節約モードで最大45%削減とそれぞれ表示する。数字が近いだけに等級そのものを見たほうがいい。
騒音はサムスンが就寝モード18dBを数値で示す。LGはレビュー要約で「寝ている間も気にならない、睡眠モードではほぼ音がしない」という評価が繰り返される。どちらも寝室で問題はなさそうだが、数値で比べるならサムスンが明確だ。

6. レビューと販売量
LG AS305DWWLは評価5.0、レビュー1,990件、ケアサービスレビュー2,049件、Q&A 157件。直近7日で462台売れた。レビュー要約はデザイン、騒音、清浄効果に集まる。リビングのインテリアに合う、匂いへの反応が速い、フィルター交換が楽という声が多い。
サムスンAP90H10163EDDは評価4.8、レビュー154件。最高92%(142件)、満足3%、悪い3%(6件)。キーワードは性能123人、使いやすさ118人、デザイン104人、設置担当の親切さ58人。風が直接当たらない無風清浄と、就寝モードの静かさが目立つ。
レビュー数だけ見ればLGが13倍。販売量が多いという意味であり、問題点もそれだけ多く露出しているという意味だ。

7. 配送と設置
LGは今日午後3時までの決済で翌日(12月3日)配送が可能で、2月1日まで希望日を指定できる。専門技術者が設置し、既存製品は無料回収。設置費も無料。
サムスンは12月3日から順次配送。「今日保証(設置)」を選べば当日設置も可能で、時間指定・夜間設置も選べる。こちらも専門技術者の設置と無料配送。
年末は設置枠が詰まる。引っ越しや入居の予定が決まっているなら、配送日を指定できる側を先に確認したい。LGは指定期間が長く、サムスンは早い設置オプションが強い。

8. 支払い前の計算
LG: 799,000ウォンからアプリクーポン5万ウォンを引いて749,000ウォン。ここに請求日7%割引52,400ウォンを引くと696,600ウォン。クーポンは事前取得が必要で、カード会社の予算が尽きれば早期終了もある。
サムスン: 1,199,000ウォンから83,930ウォンを引いて1,115,070ウォン。年末企画展の2品目特典10万ポイントを足せば実質は101万ウォン台まで下がる。ただしポイントは現金ではなく、同じ日に同じ会員IDで2品目を買う必要がある。
40万ウォンの差は大きい。その40万ウォンで買うのは1等級効率、無風清浄、11mポップアップブースター、移動用ホイール、アンビエントライティングだ。

9. どちらを買うべきか
価格優先ならLG。100㎡クラスを70万ウォン台で買える選択肢は多くない。レビューが2,000件近くあり、配送日を長く指定できるので引っ越しにも合わせやすい。代わりに2等級で、フィルターは別購入だ。
静かさと効率、設置の楽さを取るならサムスン。1等級、就寝18dB、ホイール、4面吹き出しは、リビング中央に置いて一日中つける家に合う。年末企画展で他の家電も買う家庭ならポイントも乗る。
寝室とリビングの2台なら組み合わせもある。サムスン80㎡(AP90F08163EDD)が1,059,000ウォン、カード7%適用で984,870ウォン。LG 100㎡と組み合わせれば2部屋を180万ウォン以内に収められる。

同じモデルをクーパンでもう一度検索してみるのも手だ。公式ストアのカード特典は条件付きだが、ロケット配送の在庫があれば届くのが早いことがある。以下のリンクはクーパンパートナーズの検索リンクで、購入時には少額の手数料が発生する。

一言まとめ
12月2日時点で、LGピュリケアAI 360プラス100㎡は799,000ウォン(アプリクーポン749,000ウォン、最大特典価格696,600ウォン)、サムスンInfinite AI 100㎡ Sフィルターは1,199,000ウォン(カード7%で最大特典価格1,115,070ウォン)。差は40万ウォンで、その差は1等級効率・無風・11mブースター・ホイールの値段だ。価格と配送日指定はLG、効率と静かさ、設置の楽さはサムスン。"""

ZH = """冬天一到，空气净化器的价格就动得最厉害。12月第一天，我把韩国两大厂商100平方米机型的官方商城价格直接打开看了：LG PuriCare AI 360 Plus（AS305DWWL）799,000韩元，三星Infinite AI S滤网（AP90H10163EDD）1,199,000韩元。同样的净化面积、同样百万韩元档，差了40万韩元。

这40万差在哪，这个月买到底要付多少，我按LGE.COM和三星商城的页面数字整理。

1. 页面上的两个数字
LG PuriCare AI 360 Plus 100平方米（AS305DWWL，奶油雪白）原价1,464,000韩元，打45%后799,000韩元，再用App专属12月优惠券5万韩元，变成749,000韩元。用账单日7%折扣的卡支付，最大优惠价可到696,600韩元。
三星Infinite AI 100平方米 S滤网（AP90H10163EDD，essential beige）基准价1,599,000韩元，优惠价1,199,000韩元，三星卡7%折扣83,930韩元后，最大优惠价1,115,070韩元。因超过100万韩元，还支持12个月免息分期，每月92,922韩元。
也就是说今天的实付是LG 749,000韩元、三星1,199,000韩元；算上卡权益，最大优惠价分别是696,600和1,115,070，差近45万韩元。

2. 为什么是12月
两家都挂着一整月的活动。三星12月1日至31日办年终企划展，空净在活动品类内，同时买两件送10万积分、三件15万积分（三星电子会员）。家里还要买吸尘器或电视的，实际折扣更大。用三星卡还有按金额的最高50万韩元特别返现。
LG把年末促销和App优惠券叠在一起。12月优惠券包必须在App领取，再叠加账单日7%折扣。用现代卡M另有最高30万韩元特别返现和30万M积分。多品折扣（买两件以上或订阅）和家具家电联合折扣也在进行。
两者都是"最大优惠价"。卡折扣在下一期账单里扣，不在结账页面；优惠券要先领。

3. 净化方式：360度双层与四面
LG用上下两个圆筒吸风，按空气质量在上段单独、上下同时、开启Clean Booster三档之间切换。开Booster后风最远7.5米，厂商称比没有Booster的机型快约24%。AI定制运转可省电最多44.9%。
三星四面吸入、四面送出。顶部弹出式Booster升起后送风最远11米，厂商口径快10%。再加上"定制净化AI+"：学习室内外空气质量，每10分钟预测一次，机器关着也会提前开机。
房间形状决定选择。沙发与餐桌之间的狭长空间、靠墙摆放的位置适合四面出风；整间房循环，则适合360度双层加上部Booster把天花板附近的空气也带起来。

4. 滤网与使用成本
LG用V2滤网：预滤网、除臭V2滤网、集尘滤网，标称0.01微米颗粒去除99.999%。正品滤网识别传感器会用百分比显示剩余寿命。12月2日耗材价：V2滤网78,000韩元、宠物V滤网98,300韩元、预滤网6片28,800韩元。
三星用一张S滤网：预滤网、抗菌集尘、强化炭除臭合一，标称0.01微米99.999%、宠物异味99%，滤网之后的风道再用UV-C LED杀菌。但它是更换式，新滤网是持续开支。三星滤网的价格这次没能确认。
同系列还有可水洗滤网机型（100平方米，AP90H10198EDD），1,599,000韩元，卡7%后1,487,070韩元。打算用三四年、想省滤网钱，这台更划算，但首付贵40万。

5. 电费与噪音
标示能效等级LG为2级、三星为1级。整天开着的机器，等级差会累积到电费里。两家的实际耗电都没能确认。LG称AI定制运转最多省44.9%，三星称AI节省模式最多省45%，数字接近，还是看等级更实在。
噪音方面三星给了数字：睡眠模式18dB。LG的评论摘要反复出现"睡觉时也不吵、睡眠模式几乎没声音"。两台放卧室都不成问题，但要比数字，三星更明确。

6. 评价与销量
LG AS305DWWL评分5.0、评论1,990条、服务评论2,049条、问答157条，最近7天卖出462台。评论摘要集中在设计、噪音、净化效果：和客厅装修搭、对异味反应快、换滤网方便。
三星AP90H10163EDD评分4.8、评论154条：最高分92%（142条）、满意3%、差评3%（6条）。关键词是性能123人、易用118人、设计104人、安装师傅亲切58人。无风净化和睡眠模式安静被反复提到。
只看评论数，LG是三星的13倍：卖得多，暴露的问题也多。

7. 配送与安装
LG今天下午3点前付款可明天（12月3日）送达，并能指定到2月1日之前的日期。专业技师安装，旧机免费回收，安装费也免。
三星从12月3日起依次配送，可选"今日保障（安装）"当天装，也有时间指定和夜间安装。同样是技师安装、免费配送。
年末安装排期会挤。搬家或入住日期已定，要先确认哪边能指定送达日：LG可选日期范围更长，三星的快速安装选项更强。

8. 付款前算一遍
LG：799,000减App券5万是749,000，再减账单日7%折扣52,400，是696,600。券要提前领，卡公司预算用完可能提前结束。
三星：1,199,000减83,930是1,115,070；再加上年终企划展两件10万积分，实际可到101万韩元档。但积分不是现金，且须同日同一会员ID买两件。
40万韩元不少。这40万买的是1级能效、无风净化、11米弹出Booster、移动轮和环境灯。

9. 谁该买哪台
价格优先选LG。100平方米档卖到70万韩元的机会不多，近2,000条评论，送达日期可选范围长，好配合搬家。代价是2级能效，滤网另买。
要安静、效率和安装省心，选三星。1级能效、睡眠18dB、移动轮、四面送风，适合放在客厅中央整天开。年终企划展再买别的家电，还能叠加积分。
卧室加客厅要两台，也可以混搭：三星80平方米（AP90F08163EDD）1,059,000韩元，卡7%后984,870韩元。和LG 100平方米搭配，两个房间总价可控制在180万韩元以内。

也可以再去酷澎搜一次同款。官方商城的卡权益有条件，但火箭配送有货时可能更快。下面的链接是酷澎合作伙伴搜索链接，购买时会产生少量佣金。

一句话总结
以12月2日页面为准，LG PuriCare AI 360 Plus 100平方米799,000韩元（App券后749,000，最大优惠价696,600），三星Infinite AI 100平方米 S滤网1,199,000韩元（卡7%后最大优惠价1,115,070）。差40万韩元，差在1级能效、无风、11米Booster和移动轮。价格与配送日期选LG，效率、安静与安装便利选三星。"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "product",
    "store": "K-Trend Living",
    "priceKrw": 799000,
    "releaseDate": "2026-12-02",
    "rating": 5,
    "imageUrl": LGF,
    "images": [LGF, LGI, LGB, LGD, LGT, SSF, SSB, SSS, SSL, SSW],
    "affiliateUrl": q("LG 퓨리케어 AI 360 공기청정기 플러스 100㎡"),
    "affiliatePlatform": "Coupang",
    "exampleItems": [
        {"name": "LG 퓨리케어 AI 360˚ 공기청정기 플러스 100㎡ (AS305DWWL)", "brand": "LG전자", "priceKrw": 799000, "imageUrl": LGF,
         "affiliateUrl": q("LG 퓨리케어 AI 360 공기청정기 플러스 100㎡"), "note": "1,464,000원 → 45% → 799,000원 · 앱쿠폰 749,000원 · 최대혜택가 696,600원 · 리뷰 5.0(1,990)"},
        {"name": "삼성 Infinite AI 공기청정기 100㎡ S 필터 (AP90H10163EDD)", "brand": "삼성전자", "priceKrw": 1199000, "imageUrl": SSF,
         "affiliateUrl": q("삼성 Infinite AI 공기청정기 100㎡ S필터"), "note": "1,599,000원 → 혜택가 1,199,000원 · 삼성카드 7% 최대혜택가 1,115,070원 · 1등급 · 리뷰 4.8(154)"},
        {"name": "삼성 Infinite AI 공기청정기 80㎡ S필터 (AP90F08163EDD)", "brand": "삼성전자", "priceKrw": 1059000, "imageUrl": SSF,
         "affiliateUrl": q("삼성 Infinite AI 공기청정기 80㎡ S필터"), "note": "1,059,000원 · 카드 7% 984,870원 · 침실용 조합으로 적합"},
    ],
    "i18n": {
        "ko": {
            "title": "100㎡ 공기청정기 40만원 차이 — LG 퓨리케어 799,000원 vs 삼성 인피니트 AI 1,199,000원",
            "summary": "12월 2일 LGE.COM·삼성닷컴 실측 기준. LG 퓨리케어 AI 360 플러스 100㎡(AS305DWWL)는 1,464,000원에서 45% 빠진 799,000원, 앱 쿠폰 5만원을 쓰면 749,000원, 카드 7%까지 적용한 최대 혜택가는 696,600원이다. 삼성 Infinite AI 100㎡ S 필터(AP90H10163EDD)는 1,599,000원에서 혜택가 1,199,000원, 삼성카드 7% 적용 시 1,115,070원이다. 40만원 차이는 1등급 효율(삼성)과 2등급(LG), 무풍·11m 팝업 부스터·이동바퀴(삼성), 2,000건 리뷰와 배송일 지정(LG)에서 나온다. 삼성은 송년기획전 2품목 10만 포인트, LG는 앱 쿠폰과 결제일 7% 할인이 붙는다.",
            "description": KO,
            "tasteReview": [
                "LG 퓨리케어 AI 360 플러스 AS305DWWL(100㎡, 2등급, 크리미스노우): 할인 전 1,464,000 → 45% → 799,000원. [앱전용] 12월 프로모션 쿠폰팩 5만원 적용 749,000원. 결제일 7% -52,400 → 최대혜택가 696,600원",
                "LG 실사용 지표: 리뷰 5.0(1,990), 케어 리뷰 2,049, Q&A 157, 최근 7일 462대 판매. 스펙 376×1,073×376mm, V2 필터 0.01µm 99.999%, 클린부스터 7.5m·24% 빠른 청정, AI 맞춤운전 에너지 44.9% 절감, PM1.0 센서, 정품필터 인식",
                "LG 배송·소모품: 오늘 오후 3시 이전 결제 시 내일(12/3) 배송, 2/1까지 날짜 지정, 전문기사 설치·폐가전 무료. V2 필터 78,000원·펫 V 필터 98,300원·극세필터 6개입 28,800원, 구독 6년 월 30,400원",
                "삼성 Infinite AI AP90H10163EDD(100㎡, S 필터, 1등급, 에센셜 베이지): 기준가 1,599,000 → 혜택가 1,199,000원 → 삼성카드 7%(-83,930) → 최대 혜택가 1,115,070원. 12개월 무이자 월 92,922원, 적립 1,199P",
                "삼성 실사용 지표: 평점 4.8(154), 최고 92%(142)·만족 3%(6)·나쁨 3%(6). 키워드 성능 123·편의 118·디자인 104·설치 58. 취침 18dB, AI 절약 최대 45%, 4way+팝업 부스터 11m(10% 빠른 청정), UV-C LED 99.9%, 이동바퀴, 맞춤청정AI+",
                "삼성 배송·행사: 12/3부터 순차배송, 오늘보장(설치)·시간 맞춤/저녁 설치 선택. 송년기획전 2026.12.01~12.31 2품목 10만·3품목 15만 포인트(공기청정기 포함), 삼성카드 특별 캐시백 최대 50만원, 다이소 상품권 3만원 리뷰 챌린지",
                "같은 라인 대안: 삼성 100㎡ 리유저블 AP90H10198EDD 1,599,000원(카드 7% 1,487,070원), 삼성 80㎡ S 필터 AP90F08163EDD 1,059,000원(카드 7% 984,870원)",
                "계산: LG 799,000 - 50,000 - 52,400 = 696,600원 / 삼성 1,199,000 - 83,930 = 1,115,070원. 실결제 기준 차이 400,000원, 최대 혜택가 기준 차이 418,470원",
            ],
            "tips": "가격과 혜택은 2026년 12월 2일 08:20~08:40 KST에 LGE.COM·삼성닷컴 상품 페이지에서 직접 확인한 값이며, 행사 종료·재고·쿠폰·카드 조건에 따라 달라질 수 있습니다. '최대 혜택가'는 카드 결제일 할인과 앱 쿠폰을 모두 적용했을 때의 표시가로, 실제 청구액은 결제 수단에 따라 다릅니다. 에너지소비효율 등급은 상품명 표기 기준입니다. 제품 이미지는 LGE.COM·삼성닷컴 공식 제품 이미지입니다. 이 글은 쿠팡 파트너스 활동의 일환으로, 링크를 통한 구매 시 일정액의 수수료를 받습니다.",
        },
        "en": {
            "title": "A 400,000 Won Gap Between Two 100㎡ Air Purifiers — LG PuriCare 799,000 vs Samsung Infinite AI 1,199,000",
            "summary": "Measured on LGE.COM and Samsung.com on 2 December. LG's PuriCare AI 360 Plus 100㎡ (AS305DWWL) falls 45% from 1,464,000 to 799,000 won, or 749,000 with a 50,000 won app coupon and 696,600 at the maximum benefit price with a 7% card discount. Samsung's Infinite AI 100㎡ with S filter (AP90H10163EDD) is 1,199,000 won against a 1,599,000 list, or 1,115,070 with Samsung Card's 7%. The 400,000 won buys grade-1 efficiency, wind-free cleaning, an 11-metre pop-up booster and wheels on the Samsung; the LG counters with nearly 2,000 reviews, a longer delivery-date window and a lower price. Samsung runs a year-end sale with 100,000 points for two items; LG stacks an app coupon and a 7% billing discount.",
            "description": EN,
            "tasteReview": [
                "LG PuriCare AI 360 Plus AS305DWWL (100㎡, grade 2, creamy snow): 1,464,000 list, 45% off to 799,000 won; 749,000 with the app-only 50,000 won December coupon; 696,600 maximum benefit after a 7% billing discount of 52,400",
                "LG usage signals: 5.0 from 1,990 reviews, 2,049 care reviews, 157 questions, 462 units sold in seven days. 376×1,073×376mm, V2 filter rated 99.999% at 0.01 micrometres, clean booster to 7.5m and 24% faster cleaning, AI operation cutting energy 44.9%, PM1.0 sensor, genuine-filter recognition",
                "LG delivery and consumables: order before 3 pm today for delivery tomorrow, 3 December, dates selectable to 1 February, technician installation and free removal of the old unit. V2 filter 78,000 won, pet V filter 98,300 won, six pre-filters 28,800 won; six-year subscription 30,400 won a month",
                "Samsung Infinite AI AP90H10163EDD (100㎡, S filter, grade 1, essential beige): 1,599,000 list, 1,199,000 benefit price, 1,115,070 maximum benefit after Samsung Card's 7% (-83,930); 12 months interest-free at 92,922 won, 1,199 points",
                "Samsung usage signals: 4.8 from 154 reviews, 92% top marks, 3% satisfied, 3% (six reviews) poor. Keywords: performance 123, ease of use 118, design 104, installation 58. 18 dB sleep mode, AI saving up to 45%, four-side plus 11m pop-up booster (10% faster), UV-C LED 99.9%, wheels, Customized Purification AI+",
                "Samsung delivery and events: ships from 3 December, today-guarantee installation, timed and evening slots. Year-end sale 1 to 31 December, 100,000 points for two items and 150,000 for three including the air purifier, Samsung Card cashback up to 500,000 won, 30,000 won Daiso voucher review challenge",
                "Alternatives in the same line: Samsung 100㎡ washable filter AP90H10198EDD at 1,599,000 won (1,487,070 with card), Samsung 80㎡ S filter AP90F08163EDD at 1,059,000 (984,870 with card)",
                "Arithmetic: LG 799,000 - 50,000 - 52,400 = 696,600; Samsung 1,199,000 - 83,930 = 1,115,070. Gap at cash price 400,000 won; gap at maximum benefit price 418,470 won",
            ],
            "tips": "Prices and benefits were read directly from LGE.COM and Samsung.com product pages between 08:20 and 08:40 KST on 2 December 2026 and can change with the event, stock, coupons and card conditions. 'Maximum benefit price' is the displayed figure with both a card billing discount and an app coupon applied; the actual charge depends on the payment method. Energy ratings are as printed in the product names. Product images are official LGE.COM and Samsung.com photography. This article is part of the Coupang Partners programme and may earn a commission on purchases through the links.",
        },
        "ja": {
            "title": "100㎡空気清浄機に40万ウォンの差 — LGピュリケア799,000ウォン vs サムスンInfinite AI 1,199,000ウォン",
            "summary": "12月2日にLGE.COMとサムスンドットコムで実測。LGピュリケアAI 360プラス100㎡(AS305DWWL)は1,464,000ウォンから45%引きの799,000ウォン、アプリクーポン5万ウォンで749,000ウォン、カード7%まで適用した最大特典価格は696,600ウォン。サムスンInfinite AI 100㎡ Sフィルター(AP90H10163EDD)は1,599,000ウォンが特典価格1,199,000ウォン、サムスンカード7%で1,115,070ウォン。40万ウォンの差は、1等級効率・無風・11mポップアップブースター・ホイール(サムスン)と、2,000件近いレビュー・配送日指定・価格(LG)の差だ。サムスンは年末企画展で2品目10万ポイント、LGはアプリクーポンと請求日7%割引を重ねる。",
            "description": JA,
            "tasteReview": [
                "LGピュリケアAI 360プラス AS305DWWL(100㎡、2等級、クリーミースノー): 定価1,464,000→45%→799,000ウォン。アプリ専用12月クーポン5万ウォンで749,000ウォン。請求日7%割引52,400で最大特典価格696,600ウォン",
                "LG実測指標: 評価5.0(1,990件)、ケアレビュー2,049件、Q&A157件、直近7日で462台販売。376×1,073×376mm、V2フィルター0.01µm 99.999%、クリーンブースター7.5m・24%速い清浄、AIカスタム運転で44.9%省エネ、PM1.0センサー、純正フィルター認識",
                "LG配送・消耗品: 今日午後3時までの決済で翌日(12/3)配送、2/1まで日付指定、専門技術者設置・廃家電無料回収。V2フィルター78,000ウォン、ペットVフィルター98,300ウォン、プレフィルター6枚28,800ウォン、6年サブスク月30,400ウォン",
                "サムスンInfinite AI AP90H10163EDD(100㎡、Sフィルター、1等級、エッセンシャルベージュ): 基準価格1,599,000→特典価格1,199,000ウォン→サムスンカード7%(-83,930)→最大特典価格1,115,070ウォン。12か月無利子で月92,922ウォン、1,199P",
                "サムスン実測指標: 評価4.8(154件)、最高92%(142件)・満足3%(6件)・悪い3%(6件)。キーワード性能123・使いやすさ118・デザイン104・設置58。就寝18dB、AI節約最大45%、4way+ポップアップブースター11m(10%速い)、UV-C LED 99.9%、ホイール、カスタム清浄AI+",
                "サムスン配送・イベント: 12/3から順次配送、今日保証(設置)・時間指定/夜間設置を選択可。年末企画展2026.12.01〜12.31、2品目10万・3品目15万ポイント(空気清浄機含む)、サムスンカード特別キャッシュバック最大50万ウォン、ダイソー3万ウォン券のレビューチャレンジ",
                "同ラインの代替: サムスン100㎡リユーザブルAP90H10198EDD 1,599,000ウォン(カード7%で1,487,070ウォン)、サムスン80㎡ SフィルターAP90F08163EDD 1,059,000ウォン(カード7%で984,870ウォン)",
                "計算: LG 799,000-50,000-52,400=696,600ウォン / サムスン1,199,000-83,930=1,115,070ウォン。実支出の差40万ウォン、最大特典価格の差418,470ウォン",
            ],
            "tips": "価格と特典は2026年12月2日08:20〜08:40 KSTにLGE.COM・サムスンドットコムの商品ページで直接確認した値で、イベント終了・在庫・クーポン・カード条件により変動します。「最大特典価格」はカード請求日割引とアプリクーポンを両方適用した表示価格で、実際の請求額は決済手段により異なります。エネルギー消費効率の等級は商品名の表記に基づきます。製品画像はLGE.COM・サムスンドットコムの公式画像です。本記事はクーパンパートナーズ活動の一環で、リンク経由の購入時に少額の手数料を受け取ります。",
        },
        "zh": {
            "title": "两台100㎡空气净化器差40万韩元 — LG PuriCare 799,000 vs 三星Infinite AI 1,199,000",
            "summary": "12月2日在LGE.COM与三星商城实测。LG PuriCare AI 360 Plus 100㎡（AS305DWWL）从1,464,000韩元打45%到799,000韩元，用5万韩元App券后749,000韩元，再叠加卡7%的最大优惠价为696,600韩元。三星Infinite AI 100㎡ S滤网（AP90H10163EDD）基准价1,599,000韩元、优惠价1,199,000韩元，三星卡7%后1,115,070韩元。40万韩元的差，对应三星的1级能效、无风、11米弹出Booster和移动轮，对应LG的近2,000条评论、可指定送达日和更低价格。三星年终企划展两件送10万积分，LG叠加App券与账单日7%折扣。",
            "description": ZH,
            "tasteReview": [
                "LG PuriCare AI 360 Plus AS305DWWL（100㎡、2级能效、奶油雪白）：原价1,464,000→45%→799,000韩元；App专属12月优惠券5万韩元后749,000韩元；账单日7%折扣52,400后最大优惠价696,600韩元",
                "LG实测指标：评分5.0（1,990条）、服务评论2,049条、问答157条，近7天售出462台。376×1,073×376mm，V2滤网0.01微米99.999%，Clean Booster 7.5米、快24%，AI定制运转省电44.9%，PM1.0传感器，正品滤网识别",
                "LG配送与耗材：今天下午3点前付款次日（12/3）送达，可指定至2/1，技师安装、旧机免费回收。V2滤网78,000韩元、宠物V滤网98,300韩元、预滤网6片28,800韩元；6年订阅月30,400韩元",
                "三星Infinite AI AP90H10163EDD（100㎡、S滤网、1级能效、essential beige）：基准价1,599,000→优惠价1,199,000韩元→三星卡7%（-83,930）→最大优惠价1,115,070韩元。12个月免息月付92,922韩元，积1,199P",
                "三星实测指标：评分4.8（154条），最高分92%（142条）、满意3%（6条）、差评3%（6条）。关键词：性能123、易用118、设计104、安装58。睡眠18dB、AI节省最高45%、四面+11米弹出Booster（快10%）、UV-C LED 99.9%、移动轮、定制净化AI+",
                "三星配送与活动：12月3日起依次配送，可选今日保障（安装）、时间指定/夜间安装。年终企划展2026.12.01–12.31，两件10万、三件15万积分（含空净），三星卡特别返现最高50万韩元，大创3万韩元券评论挑战",
                "同系列替代：三星100㎡可水洗滤网AP90H10198EDD 1,599,000韩元（卡7%后1,487,070韩元）、三星80㎡ S滤网AP90F08163EDD 1,059,000韩元（卡7%后984,870韩元）",
                "计算：LG 799,000-50,000-52,400=696,600韩元；三星1,199,000-83,930=1,115,070韩元。实付差40万韩元，最大优惠价差418,470韩元",
            ],
            "tips": "价格与权益为2026年12月2日08:20–08:40（韩国时间）在LGE.COM与三星商城商品页面直接确认的数值，随活动结束、库存、优惠券与卡片条件变化可能不同。'最大优惠价'为同时应用卡账单日折扣与App券后的显示价，实际扣款取决于支付方式。能效等级按商品名标注。产品图片为LGE.COM与三星商城官方图片。本文属酷澎合作伙伴活动，通过链接购买会产生少量佣金。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
