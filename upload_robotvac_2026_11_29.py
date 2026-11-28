#!/usr/bin/env python3
"""트랙2 — 2026-11-29(일) 로봇청소기 A vs B 실측 (삼성 비스포크 AI 스팀 울트라 vs LG 코드제로 로보킹 올인원).

실측 근거 (2026-11-29 08:20~08:40 KST, 공식몰·쿠팡 화면에서 직접 읽음)
 - 삼성닷컴 VR90F01AAG98C: 기준가 1,908,900 → 혜택가 1,907,000 → 쿠폰 -100,000(1,807,000)
   → 삼성카드 7% -126,490 = 최대혜택가 1,680,510원. 구독 월 44,000원(제휴카드 시 월 28,000원~).
   리뷰 4.7(1,956). 흡입 최대 10W(기존 5W 대비 2배, KTL·KS B 7303:2025), 문턱 최대 45mm,
   물걸레 200rpm, 100℃ 스팀·65℃ 세척·55℃ 건조, UV 자동 먼지 비움, 2.0L 봉투 2~3개월,
   AI 38군 121종 인식, dToF LiDAR 최대 8m, 최대 4개 맵. 스팀 청정스테이션.
 - LGE.COM B95AWBH: 할인 전 1,990,000 → 30% 1,390,000 → 쿠폰(앱전용 블프 쿠폰팩 10만) 1,290,000
   → 결제일 7% -90,300 = 최대혜택가 1,199,700원. 리뷰 4.9(1,995). 진공도 10,000Pa,
   물걸레 180rpm·9mm 리프팅, 문턱 약 2cm, 본체 355×106×355mm·4.13kg·0.27L·80W,
   타워 950W·봉투 2.5L·급수 3.0L·배수 2.5L, 먼지통 비우기 15초.
 - 쿠팡(11/29): LG B95AWBH 1,990,000 → 40% 1,178,120원(4.5·173). LG B94AHB 967,130원.
   LG B95AWBTH(자동 급배수) 1,440,250원. 삼성 VR90F01AAG 공식 2,790,000 → 30% 1,934,900원(5.0·5),
   다른 판매자 1,697,000~1,740,000원. 삼성 VR90F01SAG(자동 급배수) 2,040,000 → 1,769,000원.
 - 기간: 삼성위크 2026.11.01~11.30(상품 배너), LGE.COM 앱전용 블프 쿠폰 11/30 소멸,
   쿠팡 가전·디지털 블프 11/16~11/29(뉴스룸·보도).
 - 이미지: 공식몰 제품컷 7장(3:4 900×1200 정규화), AI 생성 0장.
"""
from brand_bf_common import publish, q

SLUG = "robot-vacuum-samsung-bespoke-ai-steam-ultra-vs-lg-roboking-2026-11-30"

SB = "/images/products/rv-1129-sb-front.jpg"
LGS = "/images/products/rv-1129-lg-station.jpg"
SB2 = "/images/products/rv-1129-sb-side.jpg"
LG2 = "/images/products/rv-1129-lg-tank.jpg"
SB3 = "/images/products/rv-1129-sb-top.jpg"
LG3 = "/images/products/rv-1129-lg-dim.jpg"
SB4 = "/images/products/rv-1129-sb-mop.jpg"

KO = """로봇청소기는 이제 100만원이 기준선이다. 물걸레를 스스로 빨고 먼지를 비우는 '올인원' 모델이 국내 양강 구도를 만들었고, 삼성과 LG가 각각 다른 방식으로 답을 내놨다. 삼성은 100℃ 스팀으로 걸레를 살균하고, LG는 전용 관리제를 넣어 오수 냄새를 잡는다.

문제는 가격이다. 이름이 비슷한 두 모델의 공식몰 최대 혜택가가 48만원 넘게 벌어진다. 11월 29일(일) 오전, 삼성닷컴과 LGE.COM, 쿠팡 화면에서 직접 읽은 숫자로 정리했다.

1. 마감은 30일 밤, 쿠팡은 오늘
삼성닷컴의 '삼성위크'는 11월 1일 시작해 11월 30일(월)에 끝난다. 상품 페이지 배너에도 11월 1일부터 30일까지로 적혀 있다. LGE.COM의 블랙프라이데이 행사도 11월 30일까지이고, 앱 전용 쿠폰팩은 11월 30일에 소멸한다. 쿠팡의 가전·디지털 블랙프라이데이는 11월 29일(일)에 끝난다.
정리하면 이렇다. 공식몰 카드·쿠폰 혜택은 30일 자정까지, 쿠팡 특가는 오늘 밤까지다. 두 곳을 함께 비교하려면 오늘이 마지막 날이다.

2. 같은 로봇청소기인데 50만원 차이
삼성 비스포크 AI 스팀 울트라(모델명 VR90F01AAG98C, 새틴 그레이지, 먼지봉투·다회용포 포함 구성)의 기준가는 1,908,900원이다. 삼성닷컴에서는 쿠폰 10만원을 적용해 1,807,000원, 삼성카드 7% 결제일 할인 126,490원을 더하면 최대 혜택가 1,680,510원이 된다.
LG 코드제로 AI 오브제컬렉션 로보킹 올인원(프리스탠딩, B95AWBH)의 할인 전 판매가는 1,990,000원이다. LGE.COM에서는 30% 할인한 1,390,000원에 앱 전용 쿠폰 10만원을 적용해 1,290,000원, 결제일 7% 할인 90,300원까지 반영하면 최대 혜택가 1,199,700원이다.
쿠팡은 계산이 조금 다르다. LG B95AWBH는 1,990,000원에서 40% 내린 1,178,120원에 올라 있다. 삼성 VR90F01AAG은 공식 판매가 2,790,000원에서 30% 내린 1,934,900원이고, 다른 판매자는 1,697,000~1,740,000원대다.
결론은 이렇다. LG는 쿠팡이 21,580원 싸고, 삼성은 삼성닷컴이 쿠팡보다 25만원 이상 싸다. 최종 비교에서는 삼성닷컴 최대 혜택가 1,680,510원과 LG 쿠팡가 1,178,120원이 남는데, 차이는 502,390원이다. 같은 시기에 산 같은 급의 로봇청소기가 50만원 차이 나는 셈이다.
주의할 점이 있다. 두 가격 모두 '최대 혜택가'다. 카드 결제일 할인은 결제 화면이 아니라 다음 카드 청구서에서 깎인다. 쿠폰도 앱에서 미리 받아야 적용되고, 카드사 예산이 소진되면 행사 기간 중이라도 조기 종료될 수 있다.

3. 스펙은 단위부터 다르다
삼성은 흡입력을 W(와트)로, LG는 Pa(파스칼)로 표기한다. 단위가 다르니 숫자만으로 우열을 가릴 수 없다. 삼성은 자사 기존 모델(5W) 대비 두 배인 '최대 10W', LG는 '최대 진공도 10,000Pa'다. 측정 방식과 조건이 달라서 어느 쪽이 실제로 더 강한지는 매장에서 직접 확인하는 편이 낫다.
문턱은 차이가 분명하다. 삼성은 이지패스 휠로 단일 문턱 최대 45mm를 넘는다. LG는 약 2cm다. 집에 4cm 이상 턱이 있다면 이 항목 하나로 선택이 갈린다.
물걸레는 삼성이 분당 최대 200회, LG가 약 180회 회전한다. 카펫에서는 LG가 걸레판을 9mm 들어올려 젖은 걸레가 닿지 않게 하고, 삼성은 카펫 파일 길이 5mm를 기준으로 리프팅하거나 스테이션에 걸레를 두고 오는 방식을 쓴다.
주행 센서도 결이 다르다. 삼성은 dToF LiDAR로 반경 최대 8m를 360도 스캔하고 RGB 카메라로 38개군 121종의 사물을 인식한다. 투명한 액체까지 감지해 피한다. LG는 라이다와 RGB 카메라, 3D 센서에 카펫 감지용 초음파 센서를 더했다.
본체 크기는 LG가 공개한 값이 더 촘촘하다. 355×106×355mm, 4.13kg, 먼지통 0.27L, 소비전력 80W다. 높이 106mm는 소파 밑처럼 낮은 곳을 신경 쓰는 집에서 중요한 숫자다.

4. 걸레 관리는 스팀이냐 관리제냐
삼성의 무기는 스팀이다. 스팀 청정스테이션에서 65℃ 고온수로 걸레를 세척하고, 100℃ 스팀으로 표면 세균 99.999%를 살균한 뒤 55℃ 열풍으로 말린다. 제조사는 국제인증기관 Intertek 검증 결과라고 밝혔다. UV LED로 먼지봉투 표면의 세균 증식도 억제한다.
LG는 전용 관리제를 물걸레 세척 과정에 투입해 오수통 냄새를 줄이는 방식이다. 여기에 자동 먼지 비움, 자동 걸레 세척·건조가 붙는다. 관리제는 소모품이라 계속 사야 한다. LGE.COM 기준 500ml 1병 28,400원, 2개입 44,900원이다.
먼지봉투는 LG가 2.5L, 삼성이 2.0L다. 삼성은 3개월에 한 번 교체를 권장하고, 여름철에는 봉투가 덜 차도 한 달에 한 번 갈 것을 안내한다. LG 먼지봉투는 3개입 23,900원이다.

5. 설치 — 프리스탠딩과 자동 급배수는 다른 모델이다
둘 다 '프리스탠딩'은 물통을 직접 채우고 버려야 한다. 자동 급배수는 별도 모델이거나 키트가 필요하다. 삼성 자동 급배수 모델(VR90F01SAG)은 쿠팡에서 2,040,000원에서 13% 내린 1,769,000원, LG 자동 급배수(B95AWBTH)는 1,440,250원이다.
자동 급배수는 싱크대 하부나 배관 근처에 설치해야 하고, 현장 답사에 따라 불가할 수도 있다. 설치비도 환경에 따라 달라진다. 전세나 원룸처럼 배관을 손대기 어렵다면 프리스탠딩이 현실적이다.
배송 일정도 확인해야 한다. 두 회사 모두 11월 30일부터 설치일을 지정할 수 있고, 연말에는 설치 물량이 몰린다. 이사 날짜가 정해져 있다면 주문 전에 설치 가능일부터 확인하는 편이 안전하다.

6. 구독하면 월 얼마인가
구매가 부담스러우면 구독이 있다. 삼성은 월 44,000원(제휴카드 혜택 적용 시 월 28,000원부터), LG 로보킹 올인원 프리스탠딩은 월 46,100원에 최대 혜택가 월 26,100원이다.
구독은 소모품 교체와 방문 케어가 포함된다. LG는 12개월 주기로 스팀 케어·부품 클리닝·소모품 7종 교체를 제공하고, 36개월 차에 배터리를 한 번 교체한다. 3년 이상 쓰고 소모품을 직접 사는 게 번거롭다면 구독 쪽 총비용이 더 낮아질 수 있다.
반대로 5년 이상 길게 쓰고 관리에 신경 쓰지 않는다면 일시불 구매가 낫다. 구독은 계약 기간이 끝나면 제품이 남지 않는다.

7. 사기 전에 확인할 다섯 가지
첫째, 모델명 끝자리를 봐야 한다. 같은 '비스포크 AI 스팀 울트라'라도 VR90F01AAG(일반), VR90F01SAG(자동 급배수), VR90F01SAGS(자동 급배수·리폼 포함)가 가격과 구성이 다르다. LG도 B95AWBH(프리스탠딩)와 B95AWBTH(자동 급배수), B94AHB(하위 구성)가 따로 있다.
둘째, 판매자와 A/S 주체를 확인해야 한다. 쿠팡에는 삼성·LG 공식 판매와 일반 판매자가 섞여 있고, 설치·A/S 주체가 다르다.
셋째, '최대 혜택가'의 조건을 봐야 한다. 특정 카드, 앱 쿠폰, 회원 등급이 모두 맞아야 나오는 숫자다.
넷째, 소모품 가격을 1년치로 계산해야 한다. 관리제와 먼지봉투는 계속 나간다.
다섯째, 집 구조를 먼저 봐야 한다. 문턱 높이, 카펫 유무, 스테이션 놓을 자리와 전원, 자동 급배수 배관 가능 여부가 실제 만족도를 결정한다.

8. 정리
오늘 기준으로 삼성 비스포크 AI 스팀 울트라는 삼성닷컴 최대 혜택가 1,680,510원, LG 로보킹 올인원 프리스탠딩은 쿠팡 1,178,120원이다. 50만원 차이다.
스팀 살균과 높은 문턱(45mm), 사물 인식 기능이 필요하면 삼성, 가격과 낮은 본체 높이(106mm), 관리제 방식의 냄새 관리가 맞으면 LG다. 둘 다 11월 30일 마감이고, 쿠팡 특가는 오늘 밤 끝난다.
로봇청소기는 한 번 사면 3~5년 쓰는 물건이다. 50만원 차이를 스펙 차이로 볼지, 관리 방식의 차이로 볼지가 결정의 갈림길이다.

한 줄 정리
삼성 비스포크 AI 스팀 울트라 1,680,510원(삼성닷컴 최대 혜택가) vs LG 코드제로 로보킹 올인원 1,178,120원(쿠팡). 차이는 502,390원. 삼성은 100℃ 스팀과 45mm 문턱, LG는 낮은 본체와 관리제 방식이다. 두 행사 모두 11월 30일 마감, 쿠팡 특가는 11월 29일 밤까지다."""

EN = """A robot vacuum now starts around one million won in Korea. The all-in-one models that wash their own mop pads and empty their own dust have split the market between Samsung and LG, and the two companies answered differently. Samsung sterilises the mop with 100°C steam; LG injects a dedicated cleaning agent to control odour in the waste water.

The problem is the price. Two similarly named models differ by more than 480,000 won at their official stores. These are the numbers read directly from Samsung.com, LGE.COM and Coupang on the morning of Sunday 29 November.

1. Deadlines: Monday night at the official stores, tonight at Coupang
Samsung Week runs from 1 November to 30 November, and the product page banner says the same. LGE.COM's Black Friday event also ends on 30 November, with the app-only coupon pack expiring that day. Coupang's appliance Black Friday ends on Sunday 29 November.
In short, card and coupon benefits at the official stores last until midnight on the 30th, and Coupang's special prices end tonight. To compare both, today is the last day.

2. Same category, a 500,000 won gap
Samsung's Bespoke AI Steam Ultra (VR90F01AAG98C, Satin Greige, with dust bags and reusable pads) lists at 1,908,900 won. Samsung.com applies a 100,000 won coupon to reach 1,807,000 won, and a 7% Samsung Card statement discount of 126,490 won brings the maximum benefit price to 1,680,510 won.
LG's CordZero AI Objet Collection Roboking All-in-One (free-standing, B95AWBH) lists at 1,990,000 won. LGE.COM takes 30% off to 1,390,000 won, applies a 100,000 won app-only coupon to 1,290,000 won, and a 7% statement discount of 90,300 won brings it to 1,199,700 won.
Coupang works differently. The LG B95AWBH sits at 1,178,120 won, 40% off 1,990,000 won. The Samsung VR90F01AAG is 1,934,900 won on the official listing, 30% off 2,790,000 won, with other sellers at 1,697,000 to 1,740,000 won.
So LG is 21,580 won cheaper on Coupang, while Samsung is more than 250,000 won cheaper at its own store than on Coupang. The final comparison is Samsung.com at 1,680,510 won against Coupang's 1,178,120 won for LG: 502,390 won apart.
Both are "maximum benefit" prices. Card statement discounts appear on the next bill, not at checkout. Coupons must be downloaded in the app, and card budgets can run out before the event ends.

3. The specs do not even share units
Samsung quotes suction in watts, LG in pascals. Samsung's maximum is 10W, twice its previous 5W model; LG's maximum vacuum is 10,000Pa. With different test conditions, the numbers alone do not settle which is stronger.
Door sills are clearer. Samsung clears sills up to 45mm with its easy-pass wheels; LG handles about 2cm. If your home has a 4cm step, this one item decides it.
Mop rotation is up to 200 rpm for Samsung and about 180 rpm for LG. On carpet, LG lifts the mop pad 9mm, while Samsung lifts it or leaves the pad at the station depending on pile height against a 5mm threshold.
Sensors differ in kind. Samsung uses dToF LiDAR scanning 8m in 360 degrees and an RGB camera recognising 121 object types in 38 groups, including transparent liquids. LG pairs lidar with an RGB camera, a 3D sensor and an ultrasonic carpet sensor.
LG publishes fuller body figures: 355 x 106 x 355mm, 4.13kg, a 0.27L dust bin and 80W of power. The 106mm height matters in homes with low sofas.

4. Mop care: steam or cleaning agent
Samsung's answer is steam: a 65°C hot-water wash, a 100°C steam sterilisation the company says removes 99.999% of surface bacteria as verified by Intertek, and 55°C hot-air drying. UV LEDs also suppress bacteria on the dust bag surface.
LG injects a dedicated cleaning agent during the mop wash to cut odour in the waste tank, alongside automatic dust emptying, mop washing and drying. The agent is a consumable: 28,400 won for 500ml, or 44,900 won for two at LGE.COM.
Dust bags are 2.5L for LG and 2.0L for Samsung. Samsung recommends a change every three months, or monthly in summer, and sells three LG bags for 23,900 won.

5. Installation: free-standing and auto-plumb are different products
In both cases the free-standing version means filling and emptying water tanks by hand. Automatic water supply needs another model or a kit. Samsung's auto-plumb VR90F01SAG is 1,769,000 won on Coupang, 13% off 2,040,000 won; LG's B95AWBTH is 1,440,250 won.
Auto-plumb installation needs space under a sink or near plumbing and may be impossible after a site check, with costs varying by environment. For a rental or a small studio, free-standing is the realistic option.
Check delivery too: both companies take installation dates from 30 November, and year-end installation slots fill up. If you are moving, confirm the date before ordering.

6. Subscription maths
Samsung's subscription is 44,000 won a month, or from 28,000 won with partner card benefits. LG's Roboking All-in-One free-standing is 46,100 won a month, with a maximum benefit price of 26,100 won.
Subscriptions include consumables and visits. LG provides steam care, parts cleaning and seven consumable replacements every 12 months, and one battery replacement in year three. If you keep a robot for three years and dislike buying parts, the subscription can cost less in total.
If you plan to keep it five years or more and do not want visits, buying outright is better. Nothing remains at the end of a subscription.

7. Five things to check before buying
First, the model suffix. Even within Bespoke AI Steam Ultra, VR90F01AAG (standard), VR90F01SAG (auto-plumb) and VR90F01SAGS (auto-plumb with cabinet refit) differ in price and contents. LG has B95AWBH (free-standing), B95AWBTH (auto-plumb) and B94AHB (lower trim).
Second, who sells and who services it. Coupang mixes official and third-party sellers with different installation and warranty handling.
Third, the conditions behind the maximum benefit price: a specific card, app coupon and membership tier.
Fourth, annual consumable costs. Cleaning agent and dust bags keep coming.
Fifth, your home. Sill height, carpet, where the station goes and whether plumbing is possible decide real satisfaction.

8. Bottom line
As of today, Samsung's Bespoke AI Steam Ultra is 1,680,510 won at Samsung.com and LG's Roboking All-in-One free-standing is 1,178,120 won on Coupang. The gap is about 500,000 won.
Choose Samsung for steam sterilisation, a 45mm sill capability and object recognition; choose LG for price, a 106mm body and agent-based odour control. Both events end on 30 November, and Coupang's prices end tonight.
A robot vacuum is a three-to-five-year purchase. Whether the 500,000 won gap is worth paying for the specification or the care method is the actual decision.

One line
Samsung Bespoke AI Steam Ultra at 1,680,510 won (Samsung.com maximum benefit price) against LG CordZero Roboking All-in-One at 1,178,120 won (Coupang), a gap of 502,390 won. Samsung brings 100°C steam and 45mm sills; LG brings a lower body and a cleaning-agent mop system. Both events end on 30 November, with Coupang prices ending tonight."""

JA = """韓国でロボット掃除機の相場は100万ウォン前後になった。モップを自分で洗い、ゴミを自分で捨てるオールインワン型が市場を二分し、サムスンとLGがそれぞれ違う答えを出した。サムスンは100℃のスチームでモップを殺菌し、LGは専用の管理剤で排水の臭いを抑える。

問題は価格だ。名前の似た二機種の公式モール最大特典価は48万ウォン以上開く。11月29日（日）午前、サムスンドットコムとLGE.COM、쿠팡の画面で直接読んだ数字で整理した。

1. 締切は30日夜、쿠팡は今日
サムスンウィークは11月1日から30日まで。商品ページのバナーにも同じ期間が書かれている。LGE.COMのブラックフライデーも11月30日までで、アプリ専用クーポンパックは30日に失効する。쿠팡の家電ブラックフライデーは11月29日（日）まで。
つまり公式モールのカード・クーポン特典は30日深夜まで、쿠팡の特価は今夜まで。両方を比べるなら今日が最後の日だ。

2. 同じロボット掃除機で50万ウォンの差
サムスン ビスポークAIスチームウルトラ（VR90F01AAG98C、サテングレージュ、ゴミ袋・再利用パッド付き）の基準価格は1,908,900ウォン。サムスンドットコムで10万ウォンクーポンを適用して1,807,000ウォン、サムスンカード7%の請求割引126,490ウォンを加えると最大特典価1,680,510ウォンになる。
LGコードゼロAIオブジェコレクション ロボキング オールインワン（フリースタンディング、B95AWBH）の定価は1,990,000ウォン。LGE.COMで30%引きの1,390,000ウォン、アプリ専用クーポン10万ウォンで1,290,000ウォン、請求割引7%（90,300ウォン）で最大特典価1,199,700ウォン。
쿠팡は計算が違う。LG B95AWBHは1,990,000ウォンから40%引きの1,178,120ウォン。サムスンVR90F01AAGは公式販売2,790,000ウォンから30%引きの1,934,900ウォンで、他の販売者は1,697,000〜1,740,000ウォン台。
結論としてLGは쿠팡が21,580ウォン安く、サムスンはサムスンドットコムが쿠팡より25万ウォン以上安い。最終比較はサムスンドットコム1,680,510ウォンと쿠팡のLG 1,178,120ウォンで、差は502,390ウォンだ。
両方とも「最大特典価」である点に注意。カードの請求割引は決済画面ではなく翌月の請求で引かれ、クーポンはアプリで事前取得が必要で、カード予算が尽きれば早期終了もある。

3. スペックは単位から違う
サムスンは吸引力をW、LGはPaで表記する。サムスンは従来5Wの2倍の最大10W、LGは最大真空度10,000Pa。測定条件が違うため数字だけで優劣は決められない。
敷居は差が明確だ。サムスンは最大45mm、LGは約2cm。4cm以上の段差がある家ならこの一点で決まる。
モップ回転はサムスン最大200回/分、LG約180回/分。カーペットではLGがパッドを9mm持ち上げ、サムスンはパイル長5mmを基準に持ち上げるかステーションに置いてくる。
センサーも性格が違う。サムスンはdToF LiDARで半径8mを360度スキャンし、RGBカメラで38群121種を認識、透明な液体も避ける。LGはLiDARとRGBカメラ、3Dセンサーにカーペット用超音波センサーを加える。
LGは本体寸法を細かく公開している。355×106×355mm、4.13kg、ゴミ箱0.27L、消費電力80W。高さ106mmは低いソファの下を気にする家で効く。

4. モップ管理はスチームか管理剤か
サムスンは65℃の温水洗浄、100℃スチーム殺菌（Intertek検証で99.999%）、55℃の温風乾燥。UV LEDでゴミ袋表面の菌増殖も抑える。
LGはモップ洗浄時に専用管理剤を投入して排水タンクの臭いを抑える。自動ゴミ捨て、モップ洗浄・乾燥も付く。管理剤は消耗品で、500ml 28,400ウォン、2本44,900ウォン。
ゴミ袋はLG 2.5L、サムスン2.0L。サムスンは3か月ごとの交換を推奨し、夏は1か月ごとを案内する。LGの袋は3枚23,900ウォン。

5. 設置 — フリースタンディングと自動給排水は別製品
どちらもフリースタンディングは水を手で入れて捨てる。自動給排水は別モデルかキットが必要だ。サムスンVR90F01SAGは쿠팡で2,040,000ウォンから13%引きの1,769,000ウォン、LG B95AWBTHは1,440,250ウォン。
自動給排水はシンク下や配管付近への設置が必要で、下見の結果不可の場合もある。集合住宅やワンルームならフリースタンディングが現実的だ。
配送も確認したい。両社とも11月30日から設置日を指定でき、年末は混み合う。引っ越し予定があるなら注文前に確認を。

6. サブスクなら月いくらか
サムスンは月44,000ウォン（提携カード適用で月28,000ウォンから）、LGロボキング オールインワン フリースタンディングは月46,100ウォン、最大特典価で月26,100ウォン。
サブスクには消耗品交換と訪問ケアが含まれる。LGは12か月ごとにスチームケア、部品クリーニング、消耗品7種交換、36か月目にバッテリー交換を提供する。3年以上使い、部品購入が面倒ならサブスクの総額が安くなる場合がある。
5年以上使い、管理に手をかけないなら一括購入が有利だ。サブスクは契約終了後に製品は残らない。

7. 買う前に確認する五つ
第一に型番の末尾。ビスポークAIスチームウルトラでもVR90F01AAG（一般）、VR90F01SAG（自動給排水）、VR90F01SAGS（リフォーム込み）で価格と構成が違う。LGもB95AWBH、B95AWBTH、B94AHBが別だ。
第二に販売者とA/S主体。쿠팡には公式と一般販売者が混在し、設置と保証の窓口が異なる。
第三に「最大特典価」の条件。特定カード、アプリクーポン、会員等級が揃って初めて出る数字だ。
第四に消耗品の年間費用。管理剤とゴミ袋は継続的にかかる。
第五に家の構造。敷居の高さ、カーペット、設置場所と電源、自動給排水の可否が満足度を決める。

8. まとめ
今日時点でサムスン ビスポークAIスチームウルトラはサムスンドットコム1,680,510ウォン、LGロボキング オールインワン フリースタンディングは쿠팡1,178,120ウォン。約50万ウォンの差だ。
スチーム殺菌と45mmの敷居、物体認識ならサムスン、価格と106mmの低い本体、管理剤方式ならLG。どちらも11月30日締切で、쿠팡の特価は今夜まで。
ロボット掃除機は3〜5年使う買い物だ。50万ウォンの差をスペックと見るか管理方式と見るかが分かれ目になる。

一言まとめ
サムスン ビスポークAIスチームウルトラ1,680,510ウォン（サムスンドットコム最大特典価）対LGコードゼロ ロボキング オールインワン1,178,120ウォン（쿠팡）。差は502,390ウォン。サムスンは100℃スチームと45mm敷居、LGは低い本体と管理剤方式。両方11月30日締切、쿠팡特価は今夜まで。"""

ZH = """在韩国，机器人吸尘器现在以100万韩元为基准线。能自己洗拖布、自己倒尘的“一体式”机型形成了三星与LG的两强格局，两家公司给出了不同的答案。三星用100℃蒸汽给拖布杀菌，LG则投入专用清洁剂来抑制污水异味。

问题是价格。名字相近的两款机型，官方商城最大优惠价相差超过48万韩元。以下数字来自11月29日（周日）上午在三星官网、LGE.COM和쿠팡页面上直接读取的结果。

1. 官方商城30日晚截止，쿠팡是今天
三星周从11月1日到11月30日，商品页横幅也标注同一期间。LGE.COM的黑色星期五同样到11月30日，应用专用优惠券包当天失效。쿠팡家电黑色星期五到11月29日（周日）结束。
也就是说，官方商城的卡与券优惠到30日午夜，쿠팡特价到今晚。要比较两边，今天是最后一天。

2. 同类产品相差50万韩元
三星Bespoke AI蒸汽至尊（VR90F01AAG98C，缎面灰米色，含尘袋与可复用拖布）标准价1,908,900韩元。三星官网使用10万韩元优惠券至1,807,000韩元，再加三星卡7%账单折扣126,490韩元，最大优惠价1,680,510韩元。
LG CordZero AI Objet系列Roboking一体式（独立式，B95AWBH）原价1,990,000韩元。LGE.COM打七折至1,390,000韩元，应用专用券10万韩元至1,290,000韩元，再减7%账单折扣90,300韩元，最大优惠价1,199,700韩元。
쿠팡的算法不同。LG B95AWBH为1,990,000韩元降40%至1,178,120韩元。三星VR90F01AAG官方标价2,790,000韩元降30%至1,934,900韩元，其他卖家在1,697,000至1,740,000韩元。
结论是：LG在쿠팡便宜21,580韩元，三星则在自家官网比쿠팡便宜25万韩元以上。最终比较是三星官网1,680,510韩元对쿠팡的LG 1,178,120韩元，相差502,390韩元。
两者都是“最大优惠价”。信用卡账单折扣不在结算页扣减，而在下期账单；优惠券需在应用提前领取，卡预算用尽也可能提前结束。

3. 规格连单位都不同
三星以W表示吸力，LG以Pa表示。三星为前代5W的两倍、最大10W，LG为最大真空度10,000Pa。测试条件不同，数字本身无法判断强弱。
门槛差异明确：三星可越最高45mm，LG约2cm。家里有4cm以上台阶，这一项就能决定。
拖布转速三星最高200转/分，LG约180转/分。地毯上LG把拖布抬高9mm，三星按地毯毛长5mm为界抬高或把拖布留在基站。
传感器思路不同。三星用dToF LiDAR扫描半径8米360度，RGB相机识别38类121种物体，连透明液体也避开。LG用激光雷达、RGB相机、3D传感器加地毯超声波传感器。
LG公布的本体数据更细：355×106×355mm、4.13kg、尘盒0.27L、功率80W。106mm的高度对沙发下的清洁很关键。

4. 拖布管理：蒸汽还是清洁剂
三星是65℃热水洗、100℃蒸汽杀菌（Intertek验证99.999%）、55℃热风烘干，并用UV LED抑制尘袋表面细菌。
LG在洗拖布时投入专用清洁剂，减少污水箱异味，同时具备自动倒尘、拖布清洗与烘干。清洁剂是消耗品：500ml 28,400韩元，两支44,900韩元。
尘袋容量LG 2.5L、三星2.0L。三星建议每三个月更换，夏季每月一次。LG尘袋三只23,900韩元。

5. 安装：独立式与自动上下水是不同产品
两家的独立式都需要手动加水和倒水。自动上下水需另一款机型或套件。三星VR90F01SAG在쿠팡为2,040,000韩元降13%至1,769,000韩元，LG B95AWBTH为1,440,250韩元。
自动上下水需安装在水槽下或管道附近，现场勘查后也可能无法安装，费用因环境而异。租房或单间更适合独立式。
配送也要确认：两家都可从11月30日起指定安装日，年末档期紧张。

6. 订阅每月多少钱
三星每月44,000韩元（合作卡优惠下每月28,000韩元起），LG Roboking一体式独立式每月46,100韩元，最大优惠价每月26,100韩元。
订阅包含耗材更换与上门护理。LG每12个月提供蒸汽护理、部件清洁和7种耗材更换，第36个月更换一次电池。使用三年以上、不想自己买耗材，订阅总成本可能更低。
若打算用五年以上且不在意上门服务，一次付清更划算。订阅到期后不保留产品。

7. 购买前确认五件事
第一，型号尾缀。同为Bespoke AI蒸汽至尊，VR90F01AAG（普通）、VR90F01SAG（自动上下水）、VR90F01SAGS（含橱柜改造）价格与配置不同；LG也有B95AWBH、B95AWBTH、B94AHB。
第二，卖家与售后主体。쿠팡上官方与第三方卖家混杂，安装与保修窗口不同。
第三，“最大优惠价”的条件：指定卡、应用券、会员等级缺一不可。
第四，耗材年成本。清洁剂与尘袋会持续支出。
第五，房屋结构。门槛高度、地毯、基站位置与电源、能否接上下水，决定实际满意度。

8. 结论
以今天为准，三星Bespoke AI蒸汽至尊在三星官网为1,680,510韩元，LG Roboking一体式独立式在쿠팡为1,178,120韩元，相差约50万韩元。
需要蒸汽杀菌、45mm门槛与物体识别选三星；看重价格、106mm低机身与管理剂方式选LG。两者都在11月30日截止，쿠팡特价今晚结束。
机器人吸尘器是要用三到五年的东西。这50万韩元该算作规格差还是管理方式差，就是选择的岔口。

一句话总结
三星Bespoke AI蒸汽至尊1,680,510韩元（三星官网最大优惠价）对LG CordZero Roboking一体式1,178,120韩元（쿠팡），相差502,390韩元。三星有100℃蒸汽与45mm门槛，LG有更低机身与管理剂方案。两边均在11月30日截止，쿠팡特价今晚结束。"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "store": "삼성닷컴 · LGE.COM · 쿠팡",
    "priceKrw": 1178120,
    "releaseDate": "2026-11-29",
    "rating": 4.8,
    "imageUrl": SB,
    "images": [SB, LGS, SB2, LG2, SB3, LG3, SB4],
    "affiliateUrl": q("로봇청소기 올인원"),
    "affiliatePlatform": "Coupang",
    "exampleItems": [
        {"name": "삼성 비스포크 AI 스팀 울트라 VR90F01AAG98C (새틴 그레이지)", "brand": "Samsung", "priceKrw": 1680510, "imageUrl": SB,
         "url": q("삼성 비스포크 AI 스팀 울트라"), "category": "삼성닷컴 최대 혜택가 1,680,510원 · 11/30 마감"},
        {"name": "LG 코드제로 AI 오브제컬렉션 로보킹 올인원 프리스탠딩 B95AWBH", "brand": "LG", "priceKrw": 1178120, "imageUrl": LGS,
         "url": q("LG 로보킹 AI 올인원 B95AWBH"), "category": "쿠팡 1,178,120원 · LG닷컴 최대혜택가 1,199,700원"},
        {"name": "LG 코드제로 로보킹 올인원 자동 급배수 B95AWBTH", "brand": "LG", "priceKrw": 1440250, "imageUrl": LG2,
         "url": q("LG 로보킹 자동 급배수 B95AWBTH"), "category": "쿠팡 1,440,250원 · 배관 설치 필요"},
        {"name": "삼성 비스포크 AI 스팀 울트라 자동 급배수 VR90F01SAG", "brand": "Samsung", "priceKrw": 1769000, "imageUrl": SB2,
         "url": q("삼성 비스포크 AI 스팀 울트라 자동 급배수"), "category": "쿠팡 1,769,000원 · 2,040,000원에서 13%"},
        {"name": "LG 코드제로 로보킹 올인원 프리스탠딩 B94AHB", "brand": "LG", "priceKrw": 967130, "imageUrl": LG3,
         "url": q("LG 로보킹 B94AHB"), "category": "쿠팡 967,130원 · 100만원 이하 선택지"},
        {"name": "삼성 비스포크 AI 스팀 울트라 VR90F01AAH (새틴 차콜)", "brand": "Samsung", "priceKrw": 1609000, "imageUrl": SB3,
         "url": q("삼성 비스포크 AI 스팀 울트라 새틴 차콜"), "category": "쿠팡 1,609,000원 · 1,829,000원에서 12%"},
    ],
    "i18n": {
        "ko": {
            "title": "로봇청소기 A vs B — 삼성 비스포크 AI 스팀 울트라 168만 vs LG 로보킹 올인원 118만, 50만원 차이",
            "summary": "11월 29일 오전 삼성닷컴·LGE.COM·쿠팡에서 직접 읽은 값이다. 삼성 비스포크 AI 스팀 울트라(VR90F01AAG98C)는 삼성닷컴 최대 혜택가 1,680,510원, 쿠팡 공식 1,934,900원. LG 코드제로 로보킹 올인원 프리스탠딩(B95AWBH)은 쿠팡 1,178,120원, LG닷컴 최대혜택가 1,199,700원이다. 최종 차이 502,390원. 삼성은 100℃ 스팀과 45mm 문턱, LG는 106mm 낮은 본체와 관리제 방식이다. 두 행사 모두 11월 30일 마감, 쿠팡 특가는 11월 29일 밤까지다.",
            "description": KO,
            "tasteReview": [
                "삼성 VR90F01AAG98C: 기준가 1,908,900 → 쿠폰 -100,000 → 1,807,000 → 삼성카드 7% -126,490 = 1,680,510원. 구독 월 44,000원(카드 적용 시 28,000원~). 리뷰 4.7(1,956)",
                "LG B95AWBH: 1,990,000 → 30% 1,390,000 → 앱쿠폰 -100,000 → 1,290,000 → 결제일 7% -90,300 = 1,199,700원. 쿠팡 40% 1,178,120원. 리뷰 4.9(1,995)",
                "스펙: 삼성 최대 10W(전 5W 대비 2배)·문턱 45mm·물걸레 200rpm·dToF 8m·121종 인식 / LG 10,000Pa·문턱 약 2cm·180rpm·본체 355×106×355mm·4.13kg·0.27L",
                "관리: 삼성 65℃ 세척·100℃ 스팀(99.999%)·55℃ 건조·UV 먼지비움·2.0L 봉투 / LG 관리제 투입·2.5L 봉투·자동 세척·건조",
                "자동 급배수 별도: 삼성 VR90F01SAG 1,769,000원 / LG B95AWBTH 1,440,250원 (쿠팡 11/29)",
            ],
            "tips": "가격은 2026년 11월 29일 08:20~08:40 KST에 삼성닷컴·LGE.COM·쿠팡 상품 화면에서 직접 확인한 값입니다. 표시가는 카드·쿠폰을 반영한 최대 혜택가이며 실제 청구액은 결제 수단과 쿠폰 적용 여부에 따라 달라집니다. 제품 이미지는 삼성닷컴·LGE.COM 공식 제품컷입니다. 이 글은 쿠팡 파트너스 활동의 일환으로 일정액의 수수료를 받을 수 있습니다.",
        },
        "en": {
            "title": "Robot Vacuum A vs B: Samsung Bespoke AI Steam Ultra at 1.68M Won vs LG Roboking All-in-One at 1.18M — a 500,000 Won Gap",
            "summary": "Read directly from Samsung.com, LGE.COM and Coupang on the morning of 29 November. Samsung's Bespoke AI Steam Ultra (VR90F01AAG98C) is 1,680,510 won at Samsung.com and 1,934,900 won on Coupang. LG's CordZero Roboking All-in-One free-standing (B95AWBH) is 1,178,120 won on Coupang and 1,199,700 won at LGE.COM. The final gap is 502,390 won. Samsung brings 100°C steam and 45mm sills; LG brings a 106mm body and cleaning-agent mop care. Both events end on 30 November and Coupang prices end tonight.",
            "description": EN,
            "tasteReview": [
                "Samsung VR90F01AAG98C: 1,908,900 list, minus 100,000 coupon to 1,807,000, minus 7% Samsung Card 126,490 to 1,680,510 won. Subscription 44,000 won a month (from 28,000 with card). Rating 4.7 (1,956)",
                "LG B95AWBH: 1,990,000, 30% off to 1,390,000, app coupon to 1,290,000, 7% statement discount 90,300 to 1,199,700 won. Coupang 40% off at 1,178,120 won. Rating 4.9 (1,995)",
                "Specs: Samsung max 10W (double the previous 5W), 45mm sills, 200rpm mop, dToF 8m, 121 object types versus LG 10,000Pa, about 2cm sills, 180rpm, 355x106x355mm body, 4.13kg, 0.27L bin",
                "Mop care: Samsung 65°C wash, 100°C steam (99.999%), 55°C dry, UV dust emptying, 2.0L bags versus LG cleaning agent, 2.5L bags, automatic wash and dry",
                "Auto-plumb models: Samsung VR90F01SAG 1,769,000 won, LG B95AWBTH 1,440,250 won on Coupang (29 November)",
            ],
            "tips": "Prices were read from the Samsung.com, LGE.COM and Coupang product pages between 08:20 and 08:40 KST on 29 November 2026. Displayed prices are maximum benefit prices that include card and coupon benefits; your bill depends on your card and coupon eligibility. Product images are official Samsung.com and LGE.COM photography. This article is part of the Coupang Partners programme and may earn a commission.",
        },
        "ja": {
            "title": "ロボット掃除機A vs B — サムスン ビスポークAIスチームウルトラ168万ウォン vs LG ロボキング オールインワン118万ウォン、50万ウォンの差",
            "summary": "11月29日午前にサムスンドットコム・LGE.COM・쿠팡で直接読んだ価格。サムスン ビスポークAIスチームウルトラ（VR90F01AAG98C）はサムスンドットコム最大特典価1,680,510ウォン、쿠팡公式1,934,900ウォン。LGコードゼロ ロボキング オールインワン フリースタンディング（B95AWBH）は쿠팡1,178,120ウォン、LGE.COM最大特典価1,199,700ウォン。最終差は502,390ウォン。サムスンは100℃スチームと45mm敷居、LGは106mmの低い本体と管理剤方式。両方11月30日締切、쿠팡特価は今夜まで。",
            "description": JA,
            "tasteReview": [
                "サムスンVR90F01AAG98C: 基準1,908,900 → クーポン-100,000 → 1,807,000 → サムスンカード7% -126,490 = 1,680,510ウォン。サブスク月44,000ウォン（カード適用時28,000ウォン〜）。評価4.7（1,956）",
                "LG B95AWBH: 1,990,000 → 30% 1,390,000 → アプリクーポン-100,000 → 1,290,000 → 請求7% -90,300 = 1,199,700ウォン。쿠팡40% 1,178,120ウォン。評価4.9（1,995）",
                "仕様: サムスン最大10W（従来5Wの2倍）・敷居45mm・モップ200rpm・dToF 8m・121種認識 / LG 10,000Pa・敷居約2cm・180rpm・本体355×106×355mm・4.13kg・0.27L",
                "管理: サムスン65℃洗浄・100℃スチーム・55℃乾燥・UVゴミ捨て・2.0L袋 / LG管理剤・2.5L袋・自動洗浄・乾燥",
                "自動給排水は別モデル: サムスンVR90F01SAG 1,769,000ウォン / LG B95AWBTH 1,440,250ウォン（쿠팡11/29）",
            ],
            "tips": "価格は2026年11月29日08:20〜08:40 KSTにサムスンドットコム・LGE.COM・쿠팡の商品画面で確認した値です。表示価格はカードとクーポンを反映した最大特典価で、実際の請求額は支払い方法とクーポン適用で変わります。製品画像はサムスンドットコム・LGE.COMの公式カットです。本記事は쿠팡パートナーズの活動の一環として手数料を受け取ることがあります。",
        },
        "zh": {
            "title": "机器人吸尘器A vs B——三星Bespoke AI蒸汽至尊168万韩元 vs LG Roboking一体式118万韩元，相差50万",
            "summary": "11月29日上午在三星官网、LGE.COM与쿠팡直接读取的价格。三星Bespoke AI蒸汽至尊（VR90F01AAG98C）三星官网最大优惠价1,680,510韩元，쿠팡官方1,934,900韩元。LG CordZero Roboking一体式独立式（B95AWBH）쿠팡1,178,120韩元，LGE.COM最大优惠价1,199,700韩元。最终相差502,390韩元。三星有100℃蒸汽与45mm门槛，LG有106mm低机身与清洁剂方案。两边均11月30日截止，쿠팡特价今晚结束。",
            "description": ZH,
            "tasteReview": [
                "三星VR90F01AAG98C：标准价1,908,900，减10万优惠券至1,807,000，再减三星卡7%（126,490）至1,680,510韩元。订阅每月44,000韩元（卡优惠下28,000起）。评分4.7（1,956）",
                "LG B95AWBH：1,990,000打七折至1,390,000，应用券减10万至1,290,000，账单7%折扣90,300至1,199,700韩元。쿠팡打六折1,178,120韩元。评分4.9（1,995）",
                "规格：三星最大10W（前代5W两倍）、门槛45mm、拖布200转、dToF 8米、121种识别；LG 10,000Pa、门槛约2cm、180转、本体355×106×355mm、4.13kg、0.27L",
                "管理：三星65℃清洗、100℃蒸汽、55℃烘干、UV倒尘、2.0L尘袋；LG清洁剂、2.5L尘袋、自动清洗与烘干",
                "自动上下水为单独机型：三星VR90F01SAG 1,769,000韩元，LG B95AWBTH 1,440,250韩元（쿠팡11/29）",
            ],
            "tips": "价格为2026年11月29日08:20—08:40 KST在三星官网、LGE.COM与쿠팡商品页面确认的数值。标示价为含卡与券的最大优惠价，实际账单取决于支付方式与券的适用情况。产品图片来自三星官网与LGE.COM官方图。本文为쿠팡合作伙伴活动的一部分，可能获得一定佣金。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
