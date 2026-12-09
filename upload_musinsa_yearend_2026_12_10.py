#!/usr/bin/env python3
"""트랙2 — 2026-12-10(목) 무신사 2026 연말 결산 빅세일 1차 브랜드위크 마감 D-1 (4개국어).

실측 근거 (2026-12-10 08:2x~08:5x KST, 무신사 상품 페이지·브랜드 공식몰 직접 확인)
 - 행사: 2026 연말 결산 빅세일 12/7 11:00 ~ 12/17 11:00. 1차 브랜드위크 12/7 11:00~12/11 11:00
   (무신사 스탠다드·디미트리블랙·미세키서울), 2차 12/11~12/14, 3차 12/14~12/17.
   선착순 30% 쿠폰 12/11 22:00 오픈(1,000원 이상, 최대 3만원, 발급 후 1일 내 사용).
 - 디미트리블랙 [10주년기획] © 모두의 Comfortemp® 미드웨이트 패딩_5 COLOR (무신사 단독)
   133,400 → 69,900원(48%), 후기 4.9/3,213, 내일 도착보장. 공식몰 133,400 → 90,710원(32%).
   스펙: comfortemp Loose-fill+Fiberball 400g 이상(3사이즈 약 450g), 10D 500T 마이크로 립스탑 나일론,
   400T 고밀도 안감, 다운백리스, 방풍·C6 발수·방오·정전기 방지, 리버스 지퍼, 플리스 포켓, 세미 오버핏.
 - 무신사 스탠다드 마운틴 패딩 파카 [블랙] MMEJJ7D11-BK: 199,900 → 139,890원(30%, 아울렛),
   후기 4.9/67, 누적 400개+, 2026년 5월 2주차 롱패딩/헤비 아우터 2위, 품절 임박, 내일 도착보장.
   실측(총장/어깨/가슴): S 78/51/63, M 80/53/65.5, L 82/55/68, XL 84/57/70.5, 2XL 86/59/73.
 - 무신사 스탠다드 [시티 레저] 브라이트 후디드 다운 숏 패딩 재킷 (MMEDJ9D08-DT 데저트 브라운)
   229,900원 기준 색상별: 데저트 브라운 160,890원(30%, 타임특가), 블랙 172,390원(25%), 머드 그레이 218,390원(5%).
   후기 4.6/16(데저트), 4.9/86(블랙), 4.9/61(머드). 실측(총장/가슴/전체소매): M 68/63/88.3, L 70/65.5/90.5,
   XL 72/68/92.7, 2XL 74/70.5/94.9.
 - 마인드브릿지 [ON]두굿_[COUTURE] 울 혼방 하프 발마칸 코트 4color (M1CA71A4):
   199,000 → 89,900원(55%, 타임특가 D-7, 최저가 도전), 후기 4.9/632, 누적 7.3천+, 12/12(토) 도착 예정.
   실측(총장/가슴/전체소매): 095 74.5/63.5/84.5, 100 76/66/87, 105 77.5/68.5/89.5, 110 78.5/72/91.5.
   105가 가장 많이 선택(60%, 25명).
 - 참고: 무신사 스탠다드 데일리 퍼퍼 숏 패딩 [블랙] 69,900원은 품절. 마인드브릿지 울 혼방 발마칸
   오버핏 롱 코트 239,000 → 128,270원(46%).
 - 결제: 무신사페이×무신사 삼성카드 18만원 이상 1.6만원 할인(마운틴), 20만원 이상 8천원 할인,
   카카오페이×페이머니 20만원 이상 1.5만원 할인, 첫 구매 20% 쿠폰. 회원 전 품목 무료배송.
 - 이미지: 디미트리블랙 공식몰(dimitriblack.com) 제품·모델컷 4장 + 무신사 스탠다드 공식 상품컷 2장
   + 마인드브릿지 공식 상품컷 1장. AI 생성 0장.
"""
from brand_bf_common import publish, q

SLUG = "musinsa-year-end-sale-2026-brand-week-deadline-down-puffer-69900-vs-balmacaan-coat-89900"
P = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object/public/post-images/"
C = P + "mf-1210-cover.jpg"
G1 = P + "mf-1210-dl-side.jpg"
G2 = P + "mf-1210-dl-close.jpg"
G3 = P + "mf-1210-dl-sage.jpg"
G4 = P + "mf-1210-mb-coat.jpg"
G5 = P + "mf-1210-ms-mountain.jpg"
G6 = P + "mf-1210-ms-bright.jpg"

KO = """12월 들어 겨울 아우터를 사려고 무신사 앱을 열었다면, 지금이 이번 시즌 마지막으로 값을 비교할 수 있는 구간이다. 2026 연말 결산 빅세일이 12월 7일 오전 11시에 시작해 17일 오전 11시에 끝나는데, 첫 번째 브랜드위크가 내일(12월 11일) 오전 11시에 닫힌다. 무신사 스탠다드와 디미트리블랙이 그 안에 들어 있다.

오늘 아침 실제 결제 화면에 뜬 금액으로 네 벌을 나란히 놓았다. 6만 9,900원짜리 경량 패딩부터 8만 9,900원짜리 울 혼방 코트까지, 같은 행사 안에서 가격대가 세 배 차이 난다.

1. 오늘 실제로 내는 돈
- 디미트리블랙 [10주년기획] 모두의 컴포트템프 미드웨이트 패딩: 정가 133,400원, 무신사 단독 48% 할인해 69,900원. 후기 4.9점에 3,213건, 오늘 밤 10시까지 결제하면 내일 도착 보장이다. 같은 제품을 브랜드 공식몰에서 사면 90,710원(32% 할인)이다. 2만 810원 차이다.
- 무신사 스탠다드 마운틴 패딩 파카[블랙]: 정가 199,900원, 30% 할인해 139,890원. 아울렛 태그가 붙은 재고 상품이고, 후기 4.9점에 67건, 누적 판매 400개 이상이다. 페이지에 '품절 임박'이 떠 있다.
- 무신사 스탠다드 [시티 레저] 브라이트 후디드 다운 숏 패딩[데저트 브라운]: 정가 229,900원, 30% 할인해 160,890원. 하루짜리 타임특가로, 오늘 오전 11시 무렵 종료된다.
- 마인드브릿지 [온]두굿 [쿠튀르] 울 혼방 하프 발마칸 코트: 정가 199,000원, 55% 할인해 89,900원. 후기 4.9점에 632건, 누적 판매 7,300개가 넘는다. 결제 후 3일 안에 발송되고 12월 12일 토요일 도착 예정이다.

같은 20만 원대 정가라도 실제로 내는 돈은 8만 9,900원에서 16만 890원까지 벌어진다. 할인율이 5%에서 55%까지 흩어져 있기 때문이다.

2. 같은 패딩인데 색깔만 바꾸면 5%와 30%
브라이트 후디드 다운 숏 패딩은 색상마다 가격이 다르다. 같은 상품, 같은 정가 229,900원인데 데저트 브라운은 160,890원(30%), 블랙은 172,390원(25%), 머드 그레이는 218,390원(5%)이다. 가장 비싼 색과 가장 싼 색의 차이는 5만 7,500원이다. 무신사는 재고가 남은 색상에 더 큰 할인을 붙이는 방식으로 가격을 조정한다. 사이즈별 재고까지 함께 움직이기 때문에, 색을 하나로 정해놓고 들어가면 이 차이를 놓치기 쉽다.

행사 구조도 알아둘 만하다. 전체 행사는 10일짜리지만 브랜드위크는 사흘에서 나흘 단위로 세 번 바뀐다. 1차는 12월 7일 11시부터 11일 11시까지 무신사 스탠다드·디미트리블랙·미세키서울, 2차는 11일 11시부터 14일 11시까지 도프제이슨·락피쉬웨더웨어·로라로라, 3차는 14일 11시부터 17일 11시까지 뉴발란스·디스커버리 익스페디션·디스이즈네버댓이다. 1차 브랜드 쿠폰은 11일 오전 11시에 끝나고, 같은 날 밤 10시에는 선착순 30% 쿠폰이 열린다. 1,000원 이상 결제에 최대 3만 원까지 깎이고, 발급 후 하루 안에 써야 한다.

3. 7만 원대 경량 패딩, 안을 들여다보면
디미트리블랙 미드웨이트 패딩의 핵심은 충전재다. 독일 프라이덴버그의 컴포트템프 로즈필과 파이버볼을 400g 이상 넣었다고 밝혔다. 3사이즈 기준으로는 약 450g이다. 겉감은 10데니어 500T 마이크로 립스탑 나일론, 안감은 400T 고밀도 나일론 태피터다. 가볍고 비치는 듯한 겉감에 충전재를 넣어 볼륨을 만드는 구조로, 다운백리스라고 부르는 방식이다. 방풍과 C6 발수, 방오, 정전기 방지 가공이 들어갔고, 리버스 지퍼와 플리스 안감 포켓, 후드와 밑단 스트링이 붙는다.

숫자로 보면 7만 원대에서 이 정도 사양은 흔하지 않다. 다만 한 가지는 분명히 해야 한다. 이 제품은 다운이 아니라 폴리에스터 충전재다. 구스다운의 보온 대 중량비와는 다르다. 영하 10도 이하 한파보다는 초겨울과 늦가을, 또는 두꺼운 니트 위에 걸치는 아우터로 맞는 옷이다.

4. 14만 원대 파카, 16만 원대 다운 숏 패딩
무신사 스탠다드 마운틴 패딩 파카는 199,900원짜리를 아울렛으로 30% 깎아 139,890원에 내놓았다. 폴리 충전재를 쓴 헤비 아우터로, 후기에서 "살짝 무겁지만 따뜻하다", "사이즈가 크게 나온다"는 평가가 반복된다. 실측은 S 총장 78cm, 2XL 86cm로 넉넉하다. 어깨 51~59cm, 가슴 단면 63~73cm다. 오픈마켓 최저가와 비교해도 큰 차이가 없지만, 아울렛 재고라 사이즈가 먼저 빠진다. 페이지에 품절 임박이 떠 있는 이유다.

브라이트 후디드 다운 숏 패딩은 반대로 다운 계열이다. 정가가 229,900원으로 더 비싸고, 숏 기장이라 총장이 M 68cm, 2XL 74cm로 짧다. 가슴 단면은 63~70.5cm, 전체 소매 길이는 88.3~94.9cm다. 후기에서는 "헤비 다운으로 알고 샀는데 그렇게 빵빵하지는 않다", "색이 사진보다 밝다"는 말이 나온다. 대신 어깨가 래글런으로 빠져 있어 안에 두꺼운 옷을 입어도 팔이 덜 조인다.

5. 8만 9,900원 코트의 정체
마인드브릿지 하프 발마칸 코트는 이번 행사에서 가장 할인율이 큰 축에 든다. 199,000원에서 55% 깎여 89,900원이다. 울 혼방 소재에 하프 기장이고, 4가지 색상이다. 후기 632건이 4.9점이고, "안주머니가 양쪽에 있고 마감이 깔끔하다", "래글런 소매라 어깨가 붕 뜨지 않는다"는 평가가 눈에 띈다. 반대로 "생각보다 무겁다", "검정은 먼지가 잘 붙는다"는 단점도 함께 나온다.

사이즈는 95·100·105·110으로 나오고, 구매자의 60%가 105를 골랐다. 실측 총장은 95가 74.5cm, 110이 78.5cm다. 무신사 스탠다드 코트(보통 100~110 기준 총장 95~100cm)보다 짧은 하프 기장이라, 정장 위에 입기보다 니트와 데님 위에 걸치는 쪽에 맞는다.

6. 같은 브랜드 안에서 더 싼 선택지도 있다
- 마인드브릿지 [온]울 혼방 발마칸 오버핏 롱 코트: 239,000원에서 46% 할인해 128,270원. 총장이 긴 대신 4만 원가량 더 비싸다.
- 무신사 스탠다드 데일리 퍼퍼 숏 패딩[블랙]: 69,900원. 디미트리블랙 패딩과 같은 가격이지만 오늘 아침 기준 품절이다. 재입고 알림을 걸어두고 기다리는 쪽이 낫다.
- 무신사 스탠다드 울 블렌드 오버사이즈 머프 발마칸 코트[블랙]: 31% 할인한 109,990원. 코트를 10만 원 안쪽으로 원하면 마인드브릿지, 조금 더 두꺼운 조직을 원하면 이쪽이다.

7. 결제 전에 확인할 네 가지
- 배송: 디미트리블랙·무신사 스탠다드는 오늘 밤 10시까지 결제하면 내일(금) 도착 보장이다. 마인드브릿지는 결제 후 3일 안에 발송되고 12월 12일 도착 예정이다. 12월 25일 전에 선물하려면 마인드브릿지는 여유가 있지만, 사이즈 교환까지 생각하면 이번 주 안에 결제하는 편이 안전하다.
- 카드: 무신사페이에 등록한 무신사 삼성카드로 18만 원 이상 결제하면 1만 6,000원, 20만 원 이상이면 8,000원이 즉시 할인된다. 카카오페이 페이머니는 20만 원 이상에 1만 5,000원이다. 첫 구매라면 20% 쿠폰이 따로 있다. 상품 할인과 카드 할인은 결제 화면에서 함께 적용되는지 확인해야 한다.
- 쿠폰: 1차 브랜드 쿠폰은 11일 오전 11시에 사라진다. 선착순 30% 쿠폰은 11일 밤 10시에 열리고, 발급 후 하루 안에 써야 한다. 미리 사려던 상품을 장바구니에 담아두는 편이 낫다.
- 반품: 무신사 회원은 전 품목 무료배송이지만, 아울렛 상품은 교환·반품 조건이 다를 수 있다. 상품 고시 정보에서 확인한다.

8. 정리
오늘 아침 기준으로 가장 효율이 좋은 한 벌은 디미트리블랙 미드웨이트 패딩 69,900원이다. 정가 대비 48%이고, 공식몰보다 2만 원 이상 싸다. 다운이 아닌 폴리 충전재라는 점만 감안하면 초겨울 아우터로 가격 대비 만족도가 높다. 출퇴근용으로 단정한 코트가 필요하면 마인드브릿지 하프 발마칸 코트 89,900원이 답이다. 한파용으로 두꺼운 파카가 필요하면 무신사 스탠다드 마운틴 패딩 파카 139,890원을, 색을 포인트로 쓰고 싶으면 브라이트 후디드의 데저트 브라운 160,890원을 고르면 된다.

주의할 것은 세 가지다. 색상별로 할인율이 두 자릿수씩 차이 난다는 점, 1차 브랜드위크가 내일 오전 11시에 끝난다는 점, 그리고 싸게 보이는 상품일수록 사이즈 재고가 먼저 빠진다는 점이다."""

EN = """If you opened the Musinsa app this month to buy a winter coat, this is the last window in the season to compare real prices. The 2026 year-end settlement sale (Yeonmal Gyeolsan Big Sale) runs from 11 a.m. on December 7 to 11 a.m. on December 17, and the first brand week closes tomorrow, December 11, at 11 a.m. Musinsa Standard and Dimitri Black are inside it.

Here are four jackets at the prices actually shown on the checkout screen this morning, from a 69,900-won lightweight down to an 89,900-won wool-blend coat - a threefold spread inside one event.

1. What you pay today
- Dimitri Black 10th Anniversary Everyone's Comfortemp Midweight Padding: list 133,400 won, down 48% to 69,900 won as a Musinsa exclusive. It carries 4.9 stars from 3,213 reviews and guarantees next-day delivery for orders paid before 10 p.m. tonight. The brand's own store sells the same jacket at 90,710 won (32% off) - a 20,810-won difference.
- Musinsa Standard Mountain Padding Parka in black: list 199,900 won, down 30% to 139,890 won. It is flagged as outlet stock, rated 4.9 from 67 reviews with more than 400 cumulative sales, and the page shows "almost sold out."
- Musinsa Standard City Leisure Bright Hooded Down Short Padding in desert brown: list 229,900 won, down 30% to 160,890 won on a one-day time deal that ends around 11 a.m. today.
- Mindbridge [ON] Doogood [COUTURE] Wool Blend Half Balmacaan Coat: list 199,000 won, down 55% to 89,900 won. It has 4.9 stars from 632 reviews and more than 7,300 cumulative sales, ships within three days of payment and is due to arrive Saturday, December 12.

The same 199,000-229,900-won list band settles between 89,900 and 160,890 won at checkout, because discounts run from 5% to 55%.

2. The same padding, 5% or 30% depending on colour
The Bright Hooded Down Short Padding is priced per colour. Same product, same 229,900-won list: desert brown is 160,890 won (30% off), black 172,390 won (25%), mud grey 218,390 won (5%). The gap between the cheapest and priciest colour is 57,500 won. Musinsa adjusts prices by discounting colours with leftover stock, and stock moves by size as well, so entering with one colour in mind hides the difference.

The event structure matters too. The sale runs ten days, but brand weeks rotate three times. Week one (December 7, 11 a.m. to December 11, 11 a.m.) covers Musinsa Standard, Dimitri Black and Miseki Seoul; week two (December 11 to December 14) covers Doffjason, Rockfish Weatherwear and Rolarola; week three (December 14 to December 17) covers New Balance, Discovery Expedition and Thisisneverthat. First-week brand coupons expire at 11 a.m. on December 11, and a first-come 30% coupon opens at 10 p.m. the same day - up to 30,000 won off orders over 1,000 won, usable for one day after issue.

3. Inside the 70,000-won lightweight padding
The Dimitri Black jacket's core is its filling: more than 400g of Freudenberg's comfortemp loose-fill and Fiberball, about 450g across three sizes. The shell is 10-denier 500T micro ripstop nylon and the lining is 400T high-density nylon taffeta. It is built without down bags, so the translucent shell holds the fill and creates volume. It adds windproofing, C6 water repellency, anti-soiling and anti-static treatment, plus reverse zips, fleece-lined pockets and hood and hem drawstrings.

At 70,000 won those specs are uncommon. One caveat is clear: this is polyester fill, not down. It does not match goose down's warmth per weight. It suits early winter and late autumn, or layering over a thick knit, more than a sub-minus-10 cold snap.

4. The 140,000-won parka and the 160,000-won down
The Musinsa Standard Mountain Padding Parka is outlet stock cut 30% from 199,900 to 139,890 won. Reviews repeat that it is "a little heavy but warm" and "runs large." Measured length is 78cm at S and 86cm at 2XL, with shoulders of 51-59cm and a chest of 63-73cm. It is competitive with open-market lows, but outlet stock sells out by size first, which is why the page says almost sold out.

The Bright Hooded Down is the down option. Its list price is higher at 229,900 won and it is short: 68cm at M and 74cm at 2XL, chest 63-70.5cm, sleeve length 88.3-94.9cm. Reviews note it is "not as puffy as expected for heavy down" and that "the colour is brighter than the photo." Raglan shoulders make it easier to layer thick items underneath.

5. What the 89,900-won coat is
The Mindbridge half balmacaan is one of the deepest discounts in the event: 55% off 199,000 won to 89,900 won, in a wool blend and four colours. Its 632 reviews at 4.9 mention interior pockets on both sides, clean finishing and raglan sleeves that keep the shoulder from floating. They also mention weight and that black attracts dust.

Sizes run 95 to 110, and 60% of buyers chose 105. Measured length is 74.5cm at 95 and 78.5cm at 110. It is a half coat, shorter than a standard Musinsa Standard coat (about 95-100cm at 100-110), so it sits better over a knit and denim than over a suit.

6. Cheaper and pricier options in the same brands
- Mindbridge [ON] Wool Blend Balmacaan Overfit Long Coat: 239,000 won down 46% to 128,270 won; longer, about 40,000 won more.
- Musinsa Standard Daily Puffer Short Padding in black: 69,900 won, the same price as the Dimitri Black jacket but sold out this morning. Set a restock alert.
- Musinsa Standard Wool Blend Oversized Muff Balmacaan Coat in black: 31% off at 109,990 won, a thicker alternative if you want a coat under 110,000 won.

7. Four checks before paying
- Delivery: Dimitri Black and Musinsa Standard guarantee next-day delivery for orders paid before 10 p.m. tonight. Mindbridge ships within three days and arrives December 12. For a Christmas gift, Mindbridge has room, but ordering this week is safer if you may need a size exchange.
- Cards: a Musinsa Samsung Card in Musinsa Pay takes 16,000 won off orders over 180,000 won and 8,000 won over 200,000 won; Kakao Pay money takes 15,000 won off over 200,000 won. First-time buyers have a separate 20% coupon. Confirm at checkout that product and card discounts stack.
- Coupons: first-week brand coupons disappear at 11 a.m. on December 11. The first-come 30% coupon opens at 10 p.m. that day and must be used within a day, so keep the item in your cart.
- Returns: shipping is free for members, but outlet items can carry different exchange and return terms; check the product notice.

8. Bottom line
At this morning's prices, the best value is the Dimitri Black midweight padding at 69,900 won: 48% off list and more than 20,000 won below the brand's own store, with the caveat that it is polyester fill. For a neat commute coat, the Mindbridge half balmacaan at 89,900 won is the answer. For a heavy parka, the Musinsa Standard Mountain parka at 139,890 won; for a colour accent, the Bright Hooded in desert brown at 160,890 won.

Three things to keep in mind: discounts vary by double digits across colours, the first brand week ends tomorrow at 11 a.m., and the cheapest-looking items lose their sizes first."""

JA = """今月、冬のアウターを買おうとムシンサのアプリを開いたなら、今が今シーズン最後に実価格を比べられる期間だ。2026年末決算ビッグセールは12月7日午前11時から17日午前11時まで。最初のブランドウィークが明日12月11日午前11時に閉じる。ムシンサスタンダードとディミトリブラックがその中に入っている。

今朝の決済画面に出た金額で4着を並べた。69,900ウォンの軽量パディングから89,900ウォンのウール混コートまで、同じイベントの中で3倍の開きがある。

1. 今日実際に払う金額
- ディミトリブラック[10周年企画]みんなのコンフォートテンプ ミッドウェイトパディング：定価133,400ウォン、ムシンサ単独48%引きで69,900ウォン。レビュー4.9(3,213件)、今夜10時までの決済で翌日到着保証。ブランド公式ストアでは90,710ウォン(32%引き)で、20,810ウォンの差がある。
- ムシンサスタンダード マウンテンパディングパーカ[ブラック]：定価199,900ウォン、30%引きで139,890ウォン。アウトレット在庫で、レビュー4.9(67件)、累計販売400枚以上。ページには「完売間近」と出ている。
- ムシンサスタンダード[シティレジャー]ブライトフーデッドダウンのショートパディング[デザートブラウン]：定価229,900ウォン、30%引きで160,890ウォン。本日午前11時頃に終わる1日限りのタイムセール。
- マインドブリッジ[ON]ドゥグッド[COUTURE]ウール混ハーフバルマカーンコート：定価199,000ウォン、55%引きで89,900ウォン。レビュー4.9(632件)、累計7,300枚以上。決済後3日以内に発送、12月12日土曜到着予定。

同じ20万ウォン前後の定価でも、決済額は89,900ウォンから160,890ウォンまで開く。割引率が5%から55%まで散らばっているためだ。

2. 同じパディングでも色で5%と30%
ブライトフーデッドダウンは色ごとに価格が違う。同じ商品、同じ定価229,900ウォンで、デザートブラウン160,890ウォン(30%引き)、ブラック172,390ウォン(25%引き)、マッドグレー218,390ウォン(5%引き)。最も高い色と安い色の差は57,500ウォン。ムシンサは在庫が残る色に大きな割引を付け、サイズ別の在庫も動くため、色を決め打ちで入るとこの差を見落とす。

イベントの構造も知っておきたい。全体は10日間だが、ブランドウィークは3回に分かれる。1次は12月7日11時〜11日11時でムシンサスタンダード・ディミトリブラック・ミセキソウル、2次は11日11時〜14日11時でドフジェイソン・ロックフィッシュウェザーウェア・ローラローラ、3次は14日11時〜17日11時でニューバランス・ディスカバリーエクスペディション・ディスイズネバーザット。1次のブランドクーポンは11日午前11時に終わり、同日午後10時には先着30%クーポンが開く(1,000ウォン以上、最大3万ウォン、発行後1日以内に使用)。

3. 7万ウォン台の軽量パディングの中身
ディミトリブラックの核心は中綿だ。ドイツのフロイデンベルク社のコンフォートテンプ ルーズフィルとファイバーボールを400g以上、3サイズ基準で約450g充填した。表地は10デニール500Tマイクロリップストップナイロン、裏地は400T高密度ナイロンタフタ。ダウンバッグレスの構造で、透けるような表地がボリュームを作る。防風・C6撥水・防汚・帯電防止加工、リバースジップ、フリースポケット、フードと裾のストリングを備える。

7万ウォン台でこの仕様は多くない。ただし一つ明確にしておく。ダウンではなくポリエステル中綿だ。グースダウンの保温対重量比とは異なる。氷点下10度以下の寒波より、初冬や晩秋、厚手ニットの上に羽織る用途に向く。

4. 14万ウォンのパーカ、16万ウォンのダウン
マウンテンパディングパーカは199,900ウォンをアウトレットで30%引きの139,890ウォンにした。ポリ中綿のヘビーアウターで、レビューには「少し重いが暖かい」「サイズが大きめ」が繰り返される。実寸はS総丈78cm、2XL86cm、肩幅51〜59cm、身幅63〜73cm。オープン市場の最安と比べても大差ないが、アウトレット在庫のためサイズから売れる。完売間近の表示はそのためだ。

ブライトフーデッドダウンはダウン系で、定価が229,900ウォンと高い。ショート丈で総丈はM68cm、2XL74cm、身幅63〜70.5cm、袖丈88.3〜94.9cm。レビューには「ヘビーダウンと思って買ったがそこまで膨らまない」「色が写真より明るい」という声がある。ラグランスリーブなので厚手を重ねても腕がつれにくい。

5. 89,900ウォンのコートの正体
マインドブリッジのハーフバルマカーンは今回で最も割引率が大きい部類だ。199,000ウォンから55%引きの89,900ウォン、ウール混で4色。レビュー632件が4.9で、内ポケットが両側にあること、縫製がきれいなこと、ラグラン袖で肩が浮かないことを挙げる。一方で重さと、黒はホコリが付きやすいという指摘もある。

サイズは95〜110で、購入者の60%が105を選んだ。実寸総丈は95が74.5cm、110が78.5cm。標準的なムシンサスタンダードのコート(100〜110で95〜100cm)より短いハーフ丈なので、スーツの上というよりニットとデニムの上に合う。

6. 同じブランド内の選択肢
- マインドブリッジ[ON]ウール混バルマカーンオーバーフィットロングコート：239,000ウォン→46%引き128,270ウォン。長い分、約4万ウォン高い。
- ムシンサスタンダード デイリーパファーショートパディング[ブラック]：69,900ウォン。ディミトリブラックと同じ価格だが今朝時点で完売。再入荷通知を設定するのがよい。
- ムシンサスタンダード ウールブレンドオーバーサイズマフバルマカーンコート[ブラック]：31%引き109,990ウォン。11万ウォン以下でコートが欲しいならこちら。

7. 決済前の4確認
- 配送：ディミトリブラックとムシンサスタンダードは今夜10時までの決済で翌日到着保証。マインドブリッジは3日以内発送で12月12日到着予定。クリスマス前に贈るなら余裕はあるが、サイズ交換を考えると今週中の決済が安全だ。
- カード：ムシンサペイのムシンサ三星カードで18万ウォン以上1万6,000ウォン、20万ウォン以上8,000ウォン引き。カカオペイ マネーは20万ウォン以上1万5,000ウォン。初回購入は20%クーポンが別にある。商品割引とカード割引が重複するかは決済画面で確認する。
- クーポン：1次のブランドクーポンは11日午前11時に消える。先着30%クーポンは11日午後10時に開き、1日以内に使う必要がある。買う商品をカートに入れておく。
- 返品：会員は全品送料無料だが、アウトレット商品は交換・返品条件が異なる場合がある。

8. まとめ
今朝の価格で最も効率がよいのはディミトリブラック ミッドウェイトパディング69,900ウォン。定価比48%引きで公式ストアより2万ウォン以上安い。ポリ中綿である点を除けば初冬アウターとして満足度が高い。通勤用の端正なコートならマインドブリッジ ハーフバルマカーン89,900ウォン。寒波用の厚手パーカならマウンテンパディングパーカ139,890ウォン、色をアクセントにするならブライトフーデッドのデザートブラウン160,890ウォンだ。

注意点は3つ。色によって割引率が二桁違うこと、1次ブランドウィークが明日午前11時に終わること、安く見える商品ほどサイズ在庫から消えることだ。"""

ZH = """本月打开Musinsa想买冬装外套的话，现在是一个季节里最后一次比较真实价格的窗口。2026年末结算大促从12月7日上午11点持续到17日上午11点，而第一轮品牌周将在明天（12月11日）上午11点结束。Musinsa Standard和Dimitri Black都在其中。

以下四件外套的价格是今天上午结算页面实际显示的数字，从69,900韩元的轻量羽绒到89,900韩元的羊毛混纺大衣，同一场活动里相差三倍。

1. 今天实际支付的价格
- Dimitri Black十周年企划"大家的Comfortemp"中量羽绒：原价133,400韩元，Musinsa独家48%折扣后69,900韩元，4.9分、3,213条评价，今晚10点前付款保证次日送达。品牌官方商城同款为90,710韩元（32%折扣），相差20,810韩元。
- Musinsa Standard Mountain Padding Parka黑色：原价199,900韩元，30%折扣后139,890韩元。带有奥特莱斯标签，4.9分、67条评价，累计销量400件以上，页面显示"即将售罄"。
- Musinsa Standard [City Leisure] Bright Hooded Down短款羽绒"沙漠棕"：原价229,900韩元，30%折扣后160,890韩元，是一日限时特价，今天上午11点左右结束。
- Mindbridge [ON] Doogood [COUTURE]羊毛混纺半长巴尔玛肯大衣：原价199,000韩元，55%折扣后89,900韩元。4.9分、632条评价，累计销量7,300件以上，付款后3日内发货，预计12月12日周六送达。

同样20万韩元左右的原价，实付从89,900到160,890韩元，因为折扣率从5%到55%不等。

2. 同一件羽绒，颜色不同5%与30%
Bright Hooded Down按颜色定价。同一商品、同一原价229,900韩元：沙漠棕160,890韩元（30%）、黑色172,390韩元（25%）、泥灰218,390韩元（5%）。最贵与最便宜的颜色相差57,500韩元。Musinsa用更大折扣清理剩余库存的颜色，尺码库存也会变化，所以只盯着一个颜色进去就容易错过差价。

活动结构也值得了解。整场10天，但品牌周分三轮：第一轮12月7日11点至11日11点（Musinsa Standard、Dimitri Black、Miseki Seoul），第二轮11日至14日，第三轮14日至17日。第一轮品牌券在11日上午11点到期，当天晚上10点开放先到先得的30%券，满1,000韩元最多减3万韩元，领取后一天内使用。

3. 7万韩元轻量羽绒的内在
Dimitri Black的核心是填充物：德国Freudenberg的comfortemp loose-fill与Fiberball共400克以上，三个尺码平均约450克。面料为10D 500T微皱防撕尼龙，里料为400T高密度尼龙塔夫绸，采用无羽绒袋结构，让半透明面料形成蓬松感。另有防风、C6拒水、防污、防静电处理，反拉链、抓绒口袋、帽子和下摆抽绳。

7万韩元价位有这样的规格并不常见。但必须说明：这是聚酯填充，不是羽绒，保暖重量比与鹅绒不同。它适合初冬、晚秋，或套在厚针织外面，而不是零下10度以下的寒潮。

4. 14万韩元的派克与16万韩元的羽绒
Mountain Padding Parka以奥特莱斯库存从199,900韩元降30%至139,890韩元。评价反复提到"稍重但保暖""尺码偏大"。实测衣长S为78厘米、2XL为86厘米，肩宽51-59厘米，胸围63-73厘米。与开放平台最低价相比差别不大，但奥特莱斯库存会先断码，页面提示即将售罄正是这个原因。

Bright Hooded Down是羽绒款，原价更高（229,900韩元），短款设计，M衣长68厘米、2XL为74厘米，胸围63-70.5厘米，袖长88.3-94.9厘米。评价提到"以为是重磅羽绒但没那么蓬""颜色比照片亮"。插肩袖设计让内搭厚衣时手臂不易紧绷。

5. 89,900韩元大衣是什么
Mindbridge半长巴尔玛肯是本场折扣最深的之一：199,000韩元降55%至89,900韩元，羊毛混纺、四种颜色。632条评价4.9分，提到两侧内袋、缝制干净、插肩袖让肩线自然；反面意见是偏重、黑色容易粘灰。

尺码95到110，60%的买家选择105。实测衣长95为74.5厘米、110为78.5厘米。半长版型比Musinsa Standard常规大衣（100-110约95-100厘米）短，更适合搭针织与牛仔，而不是套在西装外。

6. 同一品牌内的其他选择
- Mindbridge [ON]羊毛混纺巴尔玛肯oversize长款大衣：239,000韩元降46%至128,270韩元，更长也更贵约4万韩元。
- Musinsa Standard Daily Puffer短款羽绒黑色：69,900韩元，与Dimitri Black同价，但今早已售罄，建议设置补货提醒。
- Musinsa Standard羊毛混纺oversize围巾领巴尔玛肯大衣黑色：31%折扣后109,990韩元，想在11万韩元内买大衣可以看这件。

7. 付款前四项确认
- 配送：Dimitri Black与Musinsa Standard今晚10点前付款保证次日送达；Mindbridge三日内发货、12月12日到达。圣诞送礼时间尚可，但若考虑换码，本周内付款更稳妥。
- 银行卡：Musinsa Pay绑定三星卡满18万韩元减1.6万、满20万减8千；Kakao Pay余额满20万减1.5万。首次购买另有20%券。商品折扣与卡折扣是否叠加要在结算页面确认。
- 优惠券：第一轮品牌券11日上午11点消失；先到先得30%券当晚10点开放，须在一天内使用，提前把商品放进购物车。
- 退换：会员全场免运费，但奥特莱斯商品的换退货条件可能不同，需查看商品告知信息。

8. 结论
以今晨价格看，性价比最高的是Dimitri Black中量羽绒69,900韩元：原价48%折扣，比官方商城便宜2万韩元以上，只需接受它是聚酯填充。通勤要一件端正大衣，选Mindbridge半长巴尔玛肯89,900韩元。寒潮要厚派克，选Musinsa Standard Mountain 139,890韩元；想用颜色做点缀，选Bright Hooded沙漠棕160,890韩元。

三点提醒：颜色之间的折扣率相差两位数；第一轮品牌周明天上午11点结束；越便宜的商品越先断码。"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "fashion",
    "postType": "product",
    "store": "K-Trend Style",
    "priceKrw": 69900,
    "releaseDate": "2026-12-10",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5, G6],
    "affiliateUrl": q("겨울 패딩"),
    "affiliatePlatform": "Coupang",
    "exampleItems": [
        {"name": "디미트리블랙 [10주년기획] 모두의 Comfortemp 미드웨이트 패딩 5 COLOR", "brand": "DIMITRI BLACK", "priceKrw": 69900,
         "imageUrl": C, "category": "겨울 패딩",
         "affiliateUrl": q("디미트리블랙 컴포트템프 미드웨이트 패딩"),
         "note": "133,400 → 69,900원(48%) · 후기 4.9/3,213 · 공식몰 90,710원 · 내일 도착보장"},
        {"name": "무신사 스탠다드 마운틴 패딩 파카 [블랙]", "brand": "MUSINSA STANDARD", "priceKrw": 139890,
         "imageUrl": G5, "category": "헤비 아우터",
         "affiliateUrl": q("무신사 스탠다드 마운틴 패딩 파카"),
         "note": "199,900 → 139,890원(30%, 아울렛) · 후기 4.9/67 · 품절 임박 · 내일 도착보장"},
        {"name": "무신사 스탠다드 [시티 레저] 브라이트 후디드 다운 숏 패딩 [데저트 브라운]", "brand": "MUSINSA STANDARD", "priceKrw": 160890,
         "imageUrl": G6, "category": "숏 패딩",
         "affiliateUrl": q("무신사 스탠다드 브라이트 후디드 다운 숏 패딩"),
         "note": "229,900 → 160,890원(30%, 타임특가) · 같은 상품 머드 그레이 218,390원(5%)"},
        {"name": "마인드브릿지 [ON]두굿 [COUTURE] 울 혼방 하프 발마칸 코트 4color", "brand": "MINDBRIDGE", "priceKrw": 89900,
         "imageUrl": G4, "category": "울 코트",
         "affiliateUrl": q("마인드브릿지 울 혼방 하프 발마칸 코트"),
         "note": "199,000 → 89,900원(55%) · 후기 4.9/632 · 12/12 도착 예정 · 105 사이즈 인기"},
    ],
    "i18n": {
        "ko": {
            "title": "같은 패딩이 색깔 따라 5% vs 30% — 무신사 연말 세일, 내일 오전 11시에 1차가 끝난다",
            "summary": "무신사 2026 연말 결산 빅세일(12/7~12/17)의 1차 브랜드위크가 12월 11일 오전 11시에 끝난다. 12월 10일 오전 확인한 실제 결제가로는 디미트리블랙 미드웨이트 패딩이 133,400원에서 48% 할인한 69,900원(공식몰은 90,710원), 무신사 스탠다드 마운틴 패딩 파카가 199,900원에서 30% 할인한 139,890원, 브라이트 후디드 다운 숏 패딩이 색상별로 데저트 브라운 160,890원(30%)·블랙 172,390원(25%)·머드 그레이 218,390원(5%), 마인드브릿지 하프 발마칸 코트가 199,000원에서 55% 할인한 89,900원이다. 같은 상품도 색상에 따라 할인율이 5%에서 30%까지 갈리고, 1차 브랜드 쿠폰은 11일 오전 11시, 선착순 30% 쿠폰은 11일 밤 10시에 열린다.",
            "description": KO,
            "tasteReview": [
                "행사: 2026 연말 결산 빅세일 12/7 11:00~12/17 11:00 · 1차 브랜드위크 12/7~12/11 11:00(무신사 스탠다드·디미트리블랙·미세키서울) · 2차 12/11~12/14 · 3차 12/14~12/17 · 선착순 30% 쿠폰 12/11 22:00(최대 3만원, 발급 후 1일)",
                "디미트리블랙 미드웨이트 패딩: 133,400 → 69,900원(48%, 무신사 단독) · 후기 4.9/3,213 · 공식몰 90,710원(32%) · 충전재 컴포트템프 400g 이상(3사이즈 약 450g) · 10D 500T 립스탑 나일론·400T 안감 · 다운백리스 · 방풍·C6 발수·방오·정전기 방지 · 내일 도착보장",
                "무신사 스탠다드 마운틴 패딩 파카: 199,900 → 139,890원(30%, 아울렛) · 후기 4.9/67 · 누적 400개+ · 2026년 5월 2주차 롱패딩 2위 · 품절 임박 · 실측 총장 78~86cm·어깨 51~59cm·가슴 63~73cm",
                "브라이트 후디드 다운 숏 패딩: 정가 229,900원 → 데저트 브라운 160,890원(30%, 타임특가 D-1)·블랙 172,390원(25%)·머드 그레이 218,390원(5%) · 최고가-최저가 차 57,500원 · 실측 총장 68~74cm·가슴 63~70.5cm·소매 88.3~94.9cm",
                "마인드브릿지 하프 발마칸 코트: 199,000 → 89,900원(55%, 타임특가 D-7) · 후기 4.9/632 · 누적 7.3천+ · 2026년 7월 2주차 겨울 싱글 코트 3위 · 12/12 도착 예정 · 실측 95 74.5cm~110 78.5cm · 105 60% 선택",
                "대안: 마인드브릿지 롱 코트 239,000 → 128,270원(46%) · 무신사 스탠다드 데일리 퍼퍼 숏 패딩 69,900원(품절) · 무신사 스탠다드 머프 발마칸 코트 109,990원(31%)",
                "결제: 무신사페이×삼성카드 18만↑1.6만·20만↑8천 · 카카오페이 20만↑1.5만 · 첫 구매 20% 쿠폰 · 회원 전 품목 무료배송 · 디미트리블랙·무신사 스탠다드 밤 10시까지 결제 시 내일 도착보장",
                "이미지: 디미트리블랙 공식몰(dimitriblack.com) 제품·모델컷 4장, 무신사 스탠다드 공식 상품컷 2장, 마인드브릿지 공식 상품컷 1장. AI 생성 0장",
            ],
            "tips": "가격과 재고는 2026년 12월 10일 오전 8시 20~50분에 무신사 상품 페이지와 디미트리블랙 공식몰에서 직접 확인한 값입니다. 무신사 단독·아울렛·타임특가 여부에 따라 같은 상품도 색상·사이즈별 가격이 다르고, 재고가 빠지면 가격이 바뀌거나 품절될 수 있습니다. 후기 수와 평점은 확인 시점 기준입니다. 카드 즉시할인과 쿠폰은 대상 상품과 최소 결제액 조건이 있으니 결제 화면에서 실제 적용 금액을 확인하세요. 이 글은 정보 제공 목적이며 쿠팡 파트너스 링크로 일정액의 수수료를 받을 수 있습니다.",
        },
        "en": {
            "title": "The same padding is 5% or 30% off depending on colour — Musinsa's year-end sale ends its first week tomorrow at 11 a.m.",
            "summary": "The first brand week of Musinsa's 2026 year-end settlement sale (December 7-17) closes on December 11 at 11 a.m. At prices confirmed on the morning of December 10: the Dimitri Black midweight padding is 48% off 133,400 won at 69,900 won (the brand's own store charges 90,710 won), the Musinsa Standard Mountain Padding Parka is 30% off 199,900 won at 139,890 won, the Bright Hooded Down Short Padding is 160,890 won (30%) in desert brown, 172,390 won (25%) in black and 218,390 won (5%) in mud grey, and the Mindbridge half balmacaan coat is 55% off 199,000 won at 89,900 won. The same product varies from 5% to 30% off by colour; first-week brand coupons expire at 11 a.m. on December 11 and a first-come 30% coupon opens at 10 p.m. that day.",
            "description": EN,
            "tasteReview": [
                "Event: 2026 year-end settlement sale December 7, 11 a.m. to December 17, 11 a.m.; first brand week December 7 to December 11, 11 a.m. (Musinsa Standard, Dimitri Black, Miseki Seoul); second December 11-14; third December 14-17; first-come 30% coupon at 10 p.m. on Dec 11 (up to 30,000 won, use within a day)",
                "Dimitri Black midweight padding: 133,400 to 69,900 won (48%, Musinsa exclusive); 4.9 stars, 3,213 reviews; brand store 90,710 won (32%); comfortemp fill over 400g (about 450g across three sizes); 10D 500T ripstop nylon shell, 400T lining, no down bags; windproof, C6 water repellent, anti-soil, anti-static; next-day delivery",
                "Musinsa Standard Mountain Padding Parka: 199,900 to 139,890 won (30%, outlet); 4.9 from 67 reviews; 400+ sold; second in the May 2026 week-two long padding ranking; almost sold out; measured length 78-86cm, shoulder 51-59cm, chest 63-73cm",
                "Bright Hooded Down Short Padding: list 229,900 won; desert brown 160,890 won (30%, one-day deal), black 172,390 won (25%), mud grey 218,390 won (5%); 57,500-won gap between colours; length 68-74cm, chest 63-70.5cm, sleeve 88.3-94.9cm",
                "Mindbridge half balmacaan coat: 199,000 to 89,900 won (55%, time deal); 4.9 from 632 reviews; 7,300+ sold; third in the July 2026 week-two winter single coat ranking; arrives December 12; length 74.5cm at 95 to 78.5cm at 110; 105 chosen by 60%",
                "Alternatives: Mindbridge long balmacaan 239,000 to 128,270 won (46%); Musinsa Standard Daily Puffer short padding 69,900 won (sold out); Musinsa Standard muff balmacaan 109,990 won (31%)",
                "Payment: Musinsa Pay with Samsung Card takes 16,000 won off over 180,000 and 8,000 won over 200,000; Kakao Pay money 15,000 won over 200,000; first-purchase 20% coupon; free shipping for members; Dimitri Black and Musinsa Standard guarantee next-day delivery before 10 p.m.",
                "Images: four official product and model shots from dimitriblack.com, two official Musinsa Standard product shots and one official Mindbridge product shot. Zero AI-generated images",
            ],
            "tips": "Prices and stock were checked directly on Musinsa product pages and the Dimitri Black official store between 8:20 and 8:50 a.m. on December 10, 2026. Prices differ by colour and size depending on whether an item is a Musinsa exclusive, outlet stock or a time deal, and can change or sell out. Review counts and ratings are as of that time. Card discounts and coupons have eligible-item and minimum-spend conditions, so confirm the final amount at checkout. This is information, and the Coupang Partners links earn a small commission.",
        },
        "ja": {
            "title": "同じパディングが色で5%と30% — ムシンサ年末セール、1次は明日午前11時まで",
            "summary": "ムシンサ2026年末決算ビッグセール(12/7~12/17)の1次ブランドウィークが12月11日午前11時に終わる。12月10日朝に確認した実価格は、ディミトリブラック ミッドウェイトパディングが133,400ウォンから48%引きの69,900ウォン(公式ストア90,710ウォン)、ムシンサスタンダード マウンテンパディングパーカが199,900ウォンから30%引きの139,890ウォン、ブライトフーデッドダウンはデザートブラウン160,890ウォン(30%)・ブラック172,390ウォン(25%)・マッドグレー218,390ウォン(5%)、マインドブリッジ ハーフバルマカーンコートが199,000ウォンから55%引きの89,900ウォン。同じ商品でも色で5~30%と差があり、1次のブランドクーポンは11日午前11時、先着30%クーポンは11日午後10時に開く。",
            "description": JA,
            "tasteReview": [
                "イベント: 2026年末決算ビッグセール12/7 11:00~12/17 11:00、1次ブランドウィーク12/7~12/11 11:00(ムシンサスタンダード・ディミトリブラック・ミセキソウル)、2次12/11~14、3次12/14~17、先着30%クーポン12/11 22:00(最大3万ウォン、1日以内に使用)",
                "ディミトリブラック ミッドウェイトパディング: 133,400→69,900ウォン(48%、ムシンサ単独)、レビュー4.9(3,213件)、公式ストア90,710ウォン(32%)、コンフォートテンプ400g以上(3サイズ約450g)、10D 500Tリップストップ、400T裏地、ダウンバッグレス、防風・C6撥水・防汚・帯電防止、翌日到着保証",
                "ムシンサスタンダード マウンテンパディングパーカ: 199,900→139,890ウォン(30%、アウトレット)、レビュー4.9(67件)、累計400枚以上、2026年5月2週目ロングパディング2位、完売間近、実寸総丈78~86cm・肩幅51~59cm・身幅63~73cm",
                "ブライトフーデッドダウン: 定価229,900ウォン→デザートブラウン160,890ウォン(30%、タイムセール)、ブラック172,390ウォン(25%)、マッドグレー218,390ウォン(5%)、色差57,500ウォン、総丈68~74cm・身幅63~70.5cm・袖丈88.3~94.9cm",
                "マインドブリッジ ハーフバルマカーンコート: 199,000→89,900ウォン(55%、タイムセール)、レビュー4.9(632件)、累計7,300枚以上、2026年7月2週目ウィンターシングルコート3位、12/12到着予定、実寸95が74.5cm~110が78.5cm、105が60%",
                "代替: マインドブリッジ ロングコート239,000→128,270ウォン(46%)、ムシンサスタンダード デイリーパファーショートパディング69,900ウォン(完売)、マフバルマカーンコート109,990ウォン(31%)",
                "決済: ムシンサペイ×三星カード18万以上1.6万・20万以上8千ウォン引き、カカオペイ20万以上1.5万ウォン引き、初回20%クーポン、会員は全品送料無料、ディミトリブラック・ムシンサスタンダードは夜10時まで翌日到着保証",
                "画像: dimitriblack.com公式4枚、ムシンサスタンダード公式2枚、マインドブリッジ公式1枚。AI生成0枚",
            ],
            "tips": "価格と在庫は2026年12月10日午前8時20~50分にムシンサ商品ページとディミトリブラック公式ストアで直接確認した値です。ムシンサ単独・アウトレット・タイムセールの別により色・サイズごとの価格が異なり、在庫がなくなれば価格変更や完売があります。レビュー数と評価は確認時点です。カード割引とクーポンは対象商品と最低決済額の条件があるため、決済画面で実際の適用額を確認してください。情報提供が目的で、Coupangパートナーズのリンクから少額の手数料を得ます。",
        },
        "zh": {
            "title": "同一件羽绒颜色不同5%与30% — Musinsa年末大促，第一轮明日上午11点结束",
            "summary": "Musinsa 2026年末结算大促（12/7-12/17）的第一轮品牌周将于12月11日上午11点结束。12月10日上午确认的实际价格为：DimitriBlack中量羽绒原价133,400韩元、48%折扣后69,900韩元（官方商城90,710韩元）；Musinsa Standard Mountain羽绒派克原价199,900韩元、30%折扣后139,890韩元；Bright Hooded Down按颜色分别为沙漠棕160,890韩元（30%）、黑色172,390韩元（25%）、泥灰218,390韩元（5%）；Mindbridge半长巴尔玛肯大衣原价199,000韩元、55%折扣后89,900韩元。同一商品颜色间折扣从5%到30%不等；第一轮品牌券11日上午11点到期，先到先得的30%券当晚10点开放。",
            "description": ZH,
            "tasteReview": [
                "活动：2026年末结算大促12/7 11:00至12/17 11:00；第一轮品牌周12/7至12/11 11:00（Musinsa Standard、Dimitri Black、Miseki Seoul）；第二轮12/11-14；第三轮12/14-17；先到先得30%券12/11 22:00开放（最多3万韩元，领取后一天内使用）",
                "Dimitri Black中量羽绒：133,400降至69,900韩元（48%，Musinsa独家）；4.9分、3,213条评价；官方商城90,710韩元（32%）；comfortemp填充400克以上（三码约450克）；10D 500T防撕尼龙、400T里料、无羽绒袋结构；防风、C6拒水、防污、防静电；保证次日送达",
                "Musinsa Standard Mountain羽绒派克：199,900降至139,890韩元（30%，奥特莱斯）；4.9分、67条评价；累计400件以上；2026年5月第二周长款羽绒第2名；即将售罄；实测衣长78-86厘米、肩宽51-59厘米、胸围63-73厘米",
                "Bright Hooded Down：原价229,900韩元；沙漠棕160,890韩元（30%，限时）、黑色172,390韩元（25%）、泥灰218,390韩元（5%）；色差57,500韩元；衣长68-74厘米、胸围63-70.5厘米、袖长88.3-94.9厘米",
                "Mindbridge半长巴尔玛肯大衣：199,000降至89,900韩元（55%，限时）；4.9分、632条评价；累计7,300件以上；2026年7月第二周冬季单排扣大衣第3名；预计12/12送达；衣长95码74.5厘米至110码78.5厘米；60%选择105码",
                "替代：Mindbridge长款大衣239,000降至128,270韩元（46%）；Musinsa Standard Daily Puffer短款羽绒69,900韩元（售罄）；围巾领巴尔玛肯大衣109,990韩元（31%）",
                "支付：Musinsa Pay三星卡满18万减1.6万、满20万减8千韩元；Kakao Pay满20万减1.5万；首次购买20%券；会员全场免运费；Dimitri Black与Musinsa Standard晚10点前付款保证次日送达",
                "图片：dimitriblack.com官方4张、Musinsa Standard官方2张、Mindbridge官方1张。零AI生成",
            ],
            "tips": "价格与库存为2026年12月10日上午8:20至8:50在Musinsa商品页与Dimitri Black官方商城直接确认。因Musinsa独家、奥特莱斯、限时特价不同，同款在颜色和尺码上的价格可能不同，库存售出后价格会变动或售罄。评价数与评分以确认时点为准。银行卡立减与优惠券有适用商品和最低消费条件，请在结算页面确认实际金额。本文仅供信息参考，Coupang Partners链接可获得少量佣金。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
