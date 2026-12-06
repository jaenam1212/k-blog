#!/usr/bin/env python3
"""트랙2 — 2026-12-07(월) 알리익스프레스 연말 감사대전(12/7~12/13) 실측: 코드 구간 계산 + 고단가 픽.

실측 근거 (2026-12-07 08:1x~09:4x KST, ko.aliexpress.com 직접 조회 / AliExpress 공식 안내 12/3)
 - 행사: 예열 12/5 00:00~12/6 23:59, 본판매 12/7 00:00~12/13 23:59 (KST). 목록 상단 '종료시간 12월 13일 23:59' 확인.
   최대 60% 할인(공식 안내).
 - 공식 코드(AliExpress 안내, 12/3): GONG04 $4/34 · GONG10 $10/84 · GONG16 $16/149 · GONG41 $41/374
   커뮤니티 KLPB04/KLPB10/KLPB16/KLPB41 동일 금액, 서드파티 HGKI04·JHFD10·OPTW16·UYTF41 동일 금액.
 - 현황판(12/7 03:04): TUKR03 $3/21 · JHRE08 $8/58 · XXYH13 $13/98 · ZOLK19 $19/149 · LXNT26 $26/222 · YKWA45 $45/375
   원화 코드 3개·달러 코드 4개 사용 가능, '50만원 이상 5.5만원' 코드 12/7 00:02 소진.
 - 결제 할인: 카카오페이 60,000원↑ -3,000 / 160,000원↑ -13,000 (코드와 중복 가능, 선착순)
 - 원·달러 1,316.66 (12/7 08:2x KST)
 - 실측 상품 (판매자·가격·배송):
   1) 앤커 프라임 파워뱅크 26250mAh 300W A110A — ₩215,755 (원가 ₩298,890, -83,135), 97 판매, 5.0/6,
      ANKER KR Flagship 스토어(99.4%·967 팔로워), KC YU10803-25001, 조회 시 '배송 불가' 표시
   2) 안커 3-in-1 MagSafe 충전기 스탠드 큐브 — ₩262,800, ANKER Flagship Store(99.2%·320.2K), 무료배송 12/11~16,
      R-R-AIl-Y1811, 단 2개 남음
   3) 안커 165W 25000mAh A1695 — ₩98,951 (원가 ₩155,783), 7 판매, 리뷰 0, Traveler Digital Office Store(98.0%),
      무료배송 12/17~23. 같은 모델 공식 스토어 리스팅 ₩103,238(546 판매·4.9·90리뷰)
 - 이미지: 코드표·계산 카드 2장(로컬 PIL) + 알리익스프레스 리스팅 실물 이미지 3장. AI 생성 0장.
"""
from brand_bf_common import publish, q

SLUG = "aliexpress-year-end-thanksgiving-sale-2026-12-07-coupon-math-150usd-de-minimis-anker-picks"
P = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object/public/post-images/"
C = P + "al-1207-codes.jpg"
G1 = P + "al-1207-math.jpg"
G2 = P + "al-1207-a110a.jpg"
G3 = P + "al-1207-cube.jpg"
G4 = P + "al-1207-a1695.jpg"

KO = """12월 7일 0시, 알리익스프레스 연말 감사대전 본판매가 열렸다. 12월 5~6일 이틀 예열을 거쳐 12월 13일 23시 59분까지 일주일이다. 행사 페이지 상단에는 지금도 '종료시간 12월 13일 23:59'가 떠 있다. 최대 60% 할인이라는 문구도 함께 걸려 있다.

그런데 이 세일에서 실제로 계산해 볼 것은 할인율이 아니다. 쿠폰 네 장의 구조와, 그 쿠폰을 쓰려고 금액을 올릴 때 생기는 세관 문제다. 결론부터 적으면 이렇다. 이번 세일의 최적 장바구니는 149달러 바로 아래, 원화로 약 19만 6,000원이다.

1. 코드는 네 종류, 값은 거의 같다
알리익스프레스가 공식 안내로 배포한 코드는 네 구간이다. 34달러 이상 구매에 4달러(GONG04), 84달러 이상에 10달러(GONG10), 149달러 이상에 16달러(GONG16), 374달러 이상에 41달러(GONG41)다. 커뮤니티 코드 KLPB04·KLPB10·KLPB16·KLPB41은 금액이 같고, HGKI04·JHFD10·OPTW16·UYTF41도 같은 값을 준다. 한쪽이 소진되면 다른 쪽을 쓰라는 안내다.

계산해 보면 재미있는 점이 나온다. 최소 구매액에 코드를 붙였을 때의 할인율은 34달러 구간 11.8%, 84달러 구간 11.9%, 149달러 구간 10.7%, 374달러 구간 11.0%다. 구간이 올라갈수록 좋아지는 구조가 아니다. 가장 낮은 구간이 가장 높고, 149달러 구간이 가장 낮다.

2. 원화 코드와 카카오페이
현황판에서 확인되는 코드 중에는 구간별로 더 유리한 것도 있다. 21달러에 3달러(TUKR03, 14.3%), 58달러에 8달러(JHRE08, 13.8%), 98달러에 13달러(XXYH13, 13.3%), 149달러에 19달러(ZOLK19, 12.8%), 222달러에 26달러(LXNT26, 11.7%), 375달러에 45달러(YKWA45, 12.0%)다. 다만 이 코드들은 공식 배포분이 아니라 재고·소진이 수시로 바뀐다. 12월 7일 03시 4분 기준으로 원화 코드 3개와 달러 코드 4개가 결제창에서 사용 가능했고, '50만원 이상 5만5천원'짜리 큰 코드는 0시 2분에 소진된 상태였다.

여기에 결제 할인이 하나 더 있다. 카카오페이로 결제하면 6만원 이상에서 3,000원, 16만원 이상에서 13,000원이 즉시 빠진다. 이 할인은 코드와 중복이 된다. 6만원 결제에 5%가 붙는 셈이다.

순서가 중요하다. 코드를 먼저 입력하고, 결제 화면에서 카카오페이를 고른다. 반대로 하면 코드 입력란을 찾지 못해 그냥 결제하는 경우가 많다.

3. 구간별로 계산하면
원·달러 환율 1,316.66원(12월 7일 오전)으로 계산했다.

- 6만원($45.6): GONG04 4달러(5,267원) + 카카오 3,000원 = 8,267원, 13.8%
- 12만원($91.1): GONG10 10달러(13,167원) + 카카오 3,000원 = 16,167원, 13.5%
- 19만6천원($149): ZOLK19 19달러(25,017원) + 카카오 13,000원 = 38,017원, 19.4%
- 30만원($227.9): LXNT26 26달러(34,233원) + 카카오 13,000원 = 47,233원, 15.7%
- 50만원($379.8): GONG41 41달러(53,983원) + 카카오 13,000원 = 66,983원, 13.4%

19만 6,000원 구간이 유일하게 20%에 가까운 이유는 두 가지가 동시에 걸리기 때문이다. 카카오페이 13,000원(8.1%)이 16만원 이상에서만 나오고, 149달러 구간에 19달러짜리 코드가 있기 때문이다. 같은 149달러에서 공식 16달러 코드만 쓰면 17.4%로 내려간다.

30만원 구간도 나쁘지 않다. 다만 222달러 구간의 26달러 코드를 써야 15.7%가 유지된다. 149달러용 16달러 코드를 그대로 쓰면 11.4%로 떨어진다. 구간을 올릴 때는 코드도 같이 갈아야 한다.

4. 이 세일의 진짜 변수는 150달러 선이다
관세법의 목록통관 면세 한도는 물품 가액 미화 150달러다. 중국에서 오는 알리 물품이 여기에 해당한다. 이 선을 넘으면 관세와 부가세가 붙고, 과세 기준은 초과분이 아니라 물품 가액 전체다.

그래서 30만원(227달러)과 50만원(380달러) 장바구니는 쿠폰 계산이 의미가 없어진다. 50만원에서 6만 7,000원을 아껴도, 380달러짜리 물품에 관세 8~13%와 부가세 10%가 붙으면 5만원 안팎이 다시 나간다. 어떤 품목은 더 나간다.

이 선을 넘길 계획이라면 순서가 다르다. 쿠폰을 키우는 대신 주문을 149달러 이하로 쪼갠다. 쿠폰은 주문 1건에 1개, 계정당 1회라서 쪼개면 큰 코드는 못 쓴다. 대신 세관에서 돌려받는 금액이 더 크다.

5. 그래서 이번 주에 뭘 담을까
같은 세일 안에서도 판매자가 다르면 가격과 배송이 다른 사례가 많다. 12월 7일 오전에 직접 확인한 세 건을 적는다.

첫째, 앤커 프라임 파워뱅크 26250mAh 300W(A110A)는 21만 5,755원이다. 원가 표시 29만 8,890원에서 8만 3,135원 내린 가격이고, 판매자는 ANKER KR Flagship 스토어(긍정 평가 99.4%, 팔로워 967명)다. KC 인증 번호는 YU10803-25001이고 판매량은 97건, 평점 5.0이다. 다만 조회 시점에 이 상품은 '현재 배송지로 배송이 불가능합니다'로 표시됐다. 결제 화면에서 배송지를 넣기 전에는 살 수 있는지 알 수 없다는 뜻이다.

둘째, 안커 3-in-1 MagSafe 충전기 스탠드 큐브는 26만 2,800원이다. ANKER Flagship Store(긍정 99.2%, 팔로워 32만 명)가 팔고, 무료 배송에 12월 11~16일 도착 예정이다. 방송통신기자재 적합성 평가 번호는 R-R-AIl-Y1811이다. 재고는 2개 남았다고 표시됐다.

셋째, 안커 165W 25000mAh 보조배터리(A1695)는 9만 8,951원이다. 원가 15만 5,783원에서 5만 6,832원 내렸다. 그런데 판매자는 Traveler Digital Office Store(긍정 98.0%)이고 판매량 7건, 리뷰 0건, 배송은 12월 17~23일이다. 같은 모델을 ANKER 공식 스토어 리스팅에서는 10만 3,238원에 팔고 있는데, 그쪽은 판매량 546건에 평점 4.9(리뷰 90건)다. 4,287원 차이다. 알리에서 몇천 원 차이는 판매자와 도착일 차이인 경우가 많다.

6. 결제 전에 확인할 것
- 코드는 계정당 1회, 주문 1건당 1개다. 여러 개를 한 주문에 겹칠 수 없다.
- 코드가 소진되면 같은 금액의 다른 코드로 바꾼다(공식 GONG ↔ 커뮤니티 KLPB).
- 카카오페이 할인은 코드와 중복된다. 코드 입력이 먼저다.
- 선착순 예산이라 큰 금액 코드부터 빨리 소진된다. 12월 7일 0시 직후에도 50만원짜리 코드가 2분 만에 닫혔다.
- 150달러를 넘기면 쿠폰 이익보다 세금이 커질 수 있다. 넘길 계획이면 주문을 나눈다.
- 마지막 확인은 결제 화면이다. 목록에 보이는 60% 할인은 상품별 정가 대비이고, 실제 결제 금액은 코드·배송비·환율이 모두 적용된 뒤에 나온다.

한 줄로 정리하면 이렇다. 이번 세일은 쿠폰을 많이 모으는 싸움이 아니라, 149달러 아래에서 카카오페이 13,000원과 19달러 코드를 겹치는 싸움이다. 그 위로 올라가면 쿠폰이 커지는 만큼 세관에서 다시 나간다.
"""

EN = """AliExpress's year-end thanks sale opened at midnight on December 7, running through 23:59 on December 13 after a two-day warm-up on December 5 and 6. The sale page still shows the closing time as 23:59 on December 13, alongside the promise of up to 60% off.

What is worth calculating in this sale is not the discount rate. It is how the four coupons are built, and what happens at customs when you raise your cart to reach them. The short answer: the best cart this week sits just under $149, about 196,000 won.

1. Four codes, almost identical value
AliExpress distributed official codes across four tiers: $4 off $34 (GONG04), $10 off $84 (GONG10), $16 off $149 (GONG16) and $41 off $374 (GONG41). Community codes KLPB04, KLPB10, KLPB16 and KLPB41 carry the same amounts, and HGKI04, JHFD10, OPTW16 and UYTF41 do as well. When one set is exhausted, use the other.

The arithmetic is interesting. Applied at the minimum purchase, the discount is 11.8% at $34, 11.9% at $84, 10.7% at $149 and 11.0% at $374. Higher tiers are not better value: the lowest tier is the best and the $149 tier is the worst.

2. Won codes and KakaoPay
Deal trackers list better codes for some tiers: $3 off $21 (TUKR03, 14.3%), $8 off $58 (JHRE08, 13.8%), $13 off $98 (XXYH13, 13.3%), $19 off $149 (ZOLK19, 12.8%), $26 off $222 (LXNT26, 11.7%) and $45 off $375 (YKWA45, 12.0%). These are not the officially distributed set, and availability changes hour by hour. At 03:04 on December 7, three won-denominated and four dollar-denominated codes worked at checkout, while the large "55,000 won off 500,000 won" code had sold out at 00:02.

There is one more layer: paying with KakaoPay takes 3,000 won off orders of 60,000 won or more, and 13,000 won off orders of 160,000 won or more. That stacks with a coupon code, which is 5% on a 60,000 won order.

Order matters. Enter the code first, then choose KakaoPay at checkout. Do it the other way and many shoppers end up paying without ever finding the code field.

3. The math by cart size
Using 1,316.66 won per dollar on the morning of December 7:

- 60,000 won ($45.6): GONG04 $4 (5,267 won) plus 3,000 won KakaoPay = 8,267 won, 13.8%
- 120,000 won ($91.1): GONG10 $10 (13,167 won) plus 3,000 won = 16,167 won, 13.5%
- 196,000 won ($149): ZOLK19 $19 (25,017 won) plus 13,000 won = 38,017 won, 19.4%
- 300,000 won ($227.9): LXNT26 $26 (34,233 won) plus 13,000 won = 47,233 won, 15.7%
- 500,000 won ($379.8): GONG41 $41 (53,983 won) plus 13,000 won = 66,983 won, 13.4%

Only the $149 cart approaches 20%, because two things line up: the 13,000 won KakaoPay discount only appears above 160,000 won, and the $149 tier has a $19 code. With the official $16 code at the same cart, the rate falls to 17.4%.

Thirty thousand won more is still workable, but only if you switch codes: at $222 you need the $26 code to keep 15.7%. Keep the $16 code from the $149 tier and the rate drops to 11.4%. When you raise the tier, you have to raise the code with it.

4. The real variable is the $150 line
Korea's simplified clearance (목록통관) exempts goods valued at up to $150; this applies to parcels from China. Above that line, duty and VAT apply, and they are assessed on the whole value of the goods, not just the excess.

That is why a 300,000 or 500,000 won cart stops being a coupon problem. Saving 67,000 won on a $380 order means little if duty of 8-13% plus 10% VAT adds roughly 50,000 won back, and more for some categories.

If you intend to cross the line, the order changes: split the purchase into shipments under $149 instead of chasing a bigger coupon. Codes are one per order and one per account, so splitting costs you the larger code, but customs gives back more than the coupon was worth.

5. What to actually put in the cart
Within one sale, sellers differ and so do prices and delivery dates. Three items checked on the morning of December 7:

First, the Anker Prime 26,250mAh 300W power bank (A110A) at 215,755 won, shown against a list price of 298,890 won. The seller is the ANKER KR Flagship Store (99.4% positive, 967 followers), with Korean KC certification YU10803-25001, 97 units sold and a 5.0 rating. At the time of checking, however, the listing said it could not be shipped to the current address, so whether it is buyable only becomes clear once an address is entered at checkout.

Second, the Anker 3-in-1 MagSafe charging stand cube at 262,800 won, sold by the ANKER Flagship Store (99.2% positive, 320,200 followers), free shipping with delivery estimated December 11-16, Korean radio conformity number R-R-AIl-Y1811, and only two units left.

Third, the Anker 165W 25,000mAh power bank (A1695) at 98,951 won against a 155,783 won list price. But the seller is Traveler Digital Office Store (98.0% positive) with 7 units sold, no reviews and delivery on December 17-23. The same model in Anker's official store listing costs 103,238 won with 546 sold and a 4.9 rating from 90 reviews. The gap is 4,287 won, and on AliExpress a gap that size is usually about the seller and the arrival date, not the product.

6. Before you pay
- One code per account, one per order. They do not stack.
- If a code is exhausted, swap to the same-value alternative (official GONG against community KLPB).
- KakaoPay stacks with the code; enter the code first.
- The budget is first-come, first-served and the largest codes go first: the 500,000 won code closed two minutes after midnight.
- Above $150, tax can outweigh the coupon. Split the order instead.
- The last word is the checkout screen. The "up to 60% off" on the listing compares with each item's list price; the amount you pay appears only after code, shipping and exchange rate are applied.

In one line: this sale is not about collecting coupons; it is about stacking the 13,000 won KakaoPay discount with a $19 code below $149. Above that, the coupon grows and customs takes it back.
"""

JA = """12月7日0時、アリエクスプレスの年末感謝セール本販売が始まった。12月5〜6日の予熱を経て、12月13日23時59分までの一週間だ。セールページの上部には今も「終了時間 12月13日23:59」と、最大60%オフの表示がある。

このセールで計算すべきは割引率ではない。4種類のクーポンの組み立てと、クーポンのために金額を上げたときに起きる税関の問題だ。結論から書けば、最適なカートは149ドルのすぐ下、ウォンで約19万6,000ウォンである。

1. コードは4種類、価値はほぼ同じ
アリエクスプレスが公式に配布したコードは4段階だ。34ドル以上で4ドル（GONG04）、84ドル以上で10ドル（GONG10）、149ドル以上で16ドル（GONG16）、374ドル以上で41ドル（GONG41）。コミュニティコードのKLPB04・KLPB10・KLPB16・KLPB41も同額、HGKI04・JHFD10・OPTW16・UYTF41も同じ金額を出す。片方が売り切れたらもう片方を使う案内だ。

計算すると面白い。最低購入額にコードを当てた割引率は34ドルで11.8%、84ドルで11.9%、149ドルで10.7%、374ドルで11.0%。段階を上げるほど得になる構造ではない。一番低い段階が最も高く、149ドルが最も低い。

2. ウォン決済コードとカカオペイ
情報サイトで確認できるコードには、段階ごとにより有利なものもある。21ドルで3ドル（TUKR03、14.3%）、58ドルで8ドル（JHRE08、13.8%）、98ドルで13ドル（XXYH13、13.3%）、149ドルで19ドル（ZOLK19、12.8%）、222ドルで26ドル（LXNT26、11.7%）、375ドルで45ドル（YKWA45、12.0%）だ。ただし公式配布ではなく、在庫・売り切れは刻々と変わる。12月7日3時4分時点ではウォン建て3個とドル建て4個が決済画面で使え、「50万ウォン以上で5万5千ウォン」の大きなコードは0時2分に売り切れていた。

さらに決済割引がある。カカオペイで6万ウォン以上なら3,000ウォン、16万ウォン以上なら13,000ウォンが即時割引され、コードと重複できる。6万ウォン決済で5%に相当する。

順序が大事だ。コードを先に入力し、決済画面でカカオペイを選ぶ。逆にするとコード欄を見つけられず、そのまま払ってしまう人が多い。

3. 金額別の計算
1ドル1,316.66ウォン（12月7日朝）で計算した。

- 6万ウォン（45.6ドル）：GONG04の4ドル（5,267ウォン）＋カカオ3,000ウォン＝8,267ウォン、13.8%
- 12万ウォン（91.1ドル）：GONG10の10ドル（13,167ウォン）＋3,000ウォン＝16,167ウォン、13.5%
- 19万6千ウォン（149ドル）：ZOLK19の19ドル（25,017ウォン）＋13,000ウォン＝38,017ウォン、19.4%
- 30万ウォン（227.9ドル）：LXNT26の26ドル（34,233ウォン）＋13,000ウォン＝47,233ウォン、15.7%
- 50万ウォン（379.8ドル）：GONG41の41ドル（53,983ウォン）＋13,000ウォン＝66,983ウォン、13.4%

19万6千ウォンだけが20%に近いのは、二つが同時に効くからだ。カカオペイの13,000ウォン（8.1%）は16万ウォン以上でしか出ず、149ドルの段階には19ドルのコードがある。同じ149ドルでも公式の16ドルコードだけなら17.4%に下がる。

30万ウォンも悪くないが、222ドル段階の26ドルコードに替えて初めて15.7%を保つ。149ドル用の16ドルコードのままだと11.4%に落ちる。段階を上げるときはコードも替える必要がある。

4. 本当の変数は150ドルの線
韓国の簡易通関（목록통관）の免税限度は物品価額150ドルで、中国からの荷物がこれに当たる。超えると関税と付加価値税がかかり、課税は超過分ではなく物品価額全体に対して行われる。

だから30万ウォン（227ドル）や50万ウォン（380ドル）のカートはクーポンの問題ではなくなる。50万ウォンで6万7千ウォンを節約しても、380ドルの品に8〜13%の関税と10%の付加価値税が乗れば5万ウォン前後が戻っていく。

線を越える予定なら順序が逆だ。クーポンを大きくするのではなく、149ドル以下に注文を分ける。コードは1注文1個・1アカウント1回なので分けると大きなコードは使えないが、税関で戻る額の方が大きい。

5. 実際に何を入れるか
同じセールでも販売者が違えば価格も配送も違う。12月7日朝に確認した3件を書く。

第一に、アンカー・プライム・パワーバンク26,250mAh 300W（A110A）は21万5,755ウォン。定価表示29万8,890ウォンから8万3,135ウォン下がった価格で、販売者はANKER KR Flagshipストア（肯定的評価99.4%、フォロワー967）。KC認証YU10803-25001、販売97件、評価5.0。ただし確認時点で「現在の配送先には配送できません」と表示された。住所を入れるまで買えるか分からない、ということだ。

第二に、アンカー3-in-1 MagSafe充電スタンドキューブは26万2,800ウォン。ANKER Flagship Store（肯定99.2%、フォロワー32万）が販売し、無料配送で12月11〜16日着予定。韓国電波適合性番号R-R-AIl-Y1811、在庫は残り2個の表示。

第三に、アンカー165W 25,000mAh（A1695）は9万8,951ウォン。定価15万5,783ウォンから5万6,832ウォン下げ。だが販売者はTraveler Digital Office Store（肯定98.0%）で販売7件、レビュー0件、配送は12月17〜23日。同じモデルをANKER公式ストアのリスティングでは10万3,238ウォンで売っており、そちらは販売546件、評価4.9（レビュー90件）。差は4,287ウォン。アリエクで数千ウォンの差は、多くは商品ではなく販売者と到着日の差だ。

6. 支払い前に確認すること
- コードは1アカウント1回、1注文1個。重ねられない。
- 売り切れたら同額の別コードへ（公式GONGとコミュニティKLPB）。
- カカオペイ割引はコードと重複する。コード入力が先。
- 先着予算で大きなコードから消える。12月7日0時直後、50万ウォンのコードは2分で閉じた。
- 150ドルを超えると税がクーポンを上回り得る。越えるなら注文を分ける。
- 最後の確認は決済画面だ。一覧の「最大60%オフ」は各商品の定価との比較で、実際の支払額はコード・送料・為替がすべて適用された後に出る。

一行でまとめると、このセールはクーポンを集める戦いではなく、149ドル未満でカカオペイ13,000ウォンと19ドルコードを重ねる戦いだ。それ以上に上げれば、クーポンが増えた分を税関が取り戻す。
"""

ZH = """12月7日零点，速卖通“年末感恩大促”正式开卖。经过12月5—6日两天预热，活动持续到12月13日23点59分。活动页顶部至今显示“结束时间 12月13日 23:59”，并标注最高60%折扣。

但这场促销真正需要计算的自始至终不是折扣率，而是四张优惠券的结构，以及为了用券而抬高金额时遇到的关税问题。结论先说：本周最优购物车应停在149美元之下，约19.6万韩元。

1. 四种代码，价值几乎一样
速卖通官方发放的代码分四档：满34美元减4美元（GONG04）、满84减10（GONG10）、满149减16（GONG16）、满374减41（GONG41）。社区代码KLPB04、KLPB10、KLPB16、KLPB41金额相同，HGKI04、JHFD10、OPTW16、UYTF41也一样。一方用尽就换另一方。

算一下很有意思。按最低消费额计算，折扣率分别是11.8%、11.9%、10.7%、11.0%。档位越高并不越划算：最低档最高，149美元档最低。

2. 韩元代码与KakaoPay
比价站上还有一些更划算的代码：满21减3（TUKR03，14.3%）、满58减8（JHRE08，13.8%）、满98减13（XXYH13，13.3%）、满149减19（ZOLK19，12.8%）、满222减26（LXNT26，11.7%）、满375减45（YKWA45，12.0%）。这些并非官方发放，余量与售罄情况随时变化。12月7日3点04分，结账页可用3个韩元代码和4个美元代码，而“满50万韩元减5.5万”的大额代码在0点02分已售罄。

还有一层：用KakaoPay支付，满6万韩元立减3,000韩元，满16万韩元立减13,000韩元，且可与代码叠加。6万韩元订单相当于再打5%。

顺序很重要：先输入代码，再到结账页选KakaoPay。反过来做，很多人找不到代码栏就直接付了。

3. 按金额算
按1美元兑1,316.66韩元（12月7日上午）计算：

- 6万韩元（45.6美元）：GONG04减4美元（5,267韩元）＋KakaoPay 3,000＝8,267韩元，13.8%
- 12万韩元（91.1美元）：GONG10减10美元（13,167）＋3,000＝16,167韩元，13.5%
- 19.6万韩元（149美元）：ZOLK19减19美元（25,017）＋13,000＝38,017韩元，19.4%
- 30万韩元（227.9美元）：LXNT26减26美元（34,233）＋13,000＝47,233韩元，15.7%
- 50万韩元（379.8美元）：GONG41减41美元（53,983）＋13,000＝66,983韩元，13.4%

只有149美元档接近20%，因为两件事同时成立：KakaoPay的13,000韩元只在16万韩元以上出现，而149美元档正好有19美元代码。同样是149美元，只用官方16美元代码则降到17.4%。

30万韩元也不算差，但必须换代码：227美元要用222美元档的26美元代码才能保持15.7%。继续用149美元档的16美元代码就掉到11.4%。抬高档位时，代码也要一起换。

4. 真正的变量是150美元线
韩国简易通关（목록통관）的免税限额为物品价值150美元，来自中国的包裹适用此标准。超过后要缴关税和增值税，而且按物品全额计税，不是只对超出部分。

所以30万（227美元）和50万韩元（380美元）的购物车，优惠券计算已失去意义。50万韩元省下6.7万，若380美元的商品被加征8—13%关税与10%增值税，约5万韩元又还回去了，有些品类更多。

如果准备越线，顺序要改：不要放大优惠券，而是把订单拆到149美元以下。代码是一单一个、一账号一次，拆单就用不了大额代码，但海关退回的钱更多。

5. 到底该往车里放什么
同一场促销里，卖家不同，价格和到货时间就不同。以下是12月7日上午核对的三件。

第一，Anker Prime 26,250mAh 300W充电宝（A110A）21.5755万韩元，标示原价29.889万，降8.3135万。卖家为ANKER KR Flagship店（好评99.4%，关注967），KC认证YU10803-25001，销量97件，评分5.0。但查询时该商品显示“无法配送至当前地址”——在结账页填入地址之前，无法确定能否下单。

第二，Anker 3-in-1 MagSafe充电支架立方体26.28万韩元，卖家为ANKER Flagship Store（好评99.2%，关注32万），免运费，预计12月11—16日送达，韩国电波适合性编号R-R-AIl-Y1811，库存显示仅剩2件。

第三，Anker 165W 25,000mAh充电宝（A1695）9.8951万韩元，标示原价15.5783万，降5.6832万。但卖家是Traveler Digital Office Store（好评98.0%），销量7件，无评价，12月17—23日送达。同一型号在ANKER官方店标价10.3238万，销量546件，评分4.9（90条评价）。差4,287韩元。在速卖通上，几千韩元的差距往往不是商品的差距，而是卖家与到货日的差距。

6. 付款前要确认的
- 代码每账号一次、每单一个，不能叠加。
- 售罄就换同额代码（官方GONG↔社区KLPB）。
- KakaoPay折扣可与代码叠加，先输代码。
- 先到先得，大额代码最先消失：12月7日零点后两分钟，50万韩元的代码就关闭了。
- 超过150美元，税可能大于券。要超就拆单。
- 最后以结账页为准。列表上的“最高60%”是与各商品原价相比，实付金额要等代码、运费和汇率全部算完才出现。

一句话：这场促销不是集券之战，而是在149美元以下把KakaoPay的13,000韩元与19美元代码叠起来。再往上加，券变大了，海关又拿回去了。
"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "product",
    "store": "K-Trend Picks",
    "priceKrw": 215755,
    "releaseDate": "2026-12-07",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4],
    "affiliateUrl": q("안커 프라임 파워뱅크 26250mAh 300W A110A"),
    "affiliatePlatform": "Coupang",
    "exampleItems": [
        {"name": "앤커 프라임 파워뱅크 26250mAh 300W (A110A)", "brand": "Anker", "priceKrw": 215755, "imageUrl": G2,
         "affiliateUrl": q("안커 프라임 파워뱅크 26250mAh 300W A110A"),
         "note": "표시가 215,755원(원가 298,890원) · ANKER KR Flagship 99.4% · KC YU10803-25001 · 97 판매 5.0 · 조회 시 '배송 불가' 표시"},
        {"name": "안커 3-in-1 MagSafe 충전기 스탠드 큐브", "brand": "Anker", "priceKrw": 262800, "imageUrl": G3,
         "affiliateUrl": q("안커 3-in-1 MagSafe 충전기 스탠드 큐브"),
         "note": "262,800원 · ANKER Flagship Store 99.2% · 무료배송 12/11~16 · R-R-AIl-Y1811 · 잔여 2개"},
        {"name": "안커 165W 25000mAh 보조배터리 (A1695)", "brand": "Anker", "priceKrw": 98951, "imageUrl": G4,
         "affiliateUrl": q("안커 165W 25000mAh 보조배터리 A1695"),
         "note": "98,951원(원가 155,783원) · 셀러 판매 7건·리뷰 0 · 공식 스토어 리스팅은 103,238원(546 판매·4.9)"},
    ],
    "i18n": {
        "ko": {
            "title": "알리 연말 감사대전 12/7 0시 오픈 — 쿠폰 구간 계산과 149달러 선, 실측 픽 3개",
            "summary": "알리익스프레스 연말 감사대전이 12월 7일 0시 본판매를 시작해 12월 13일 23시 59분까지 이어진다. 공식 코드는 GONG04($4/34)·GONG10($10/84)·GONG16($16/149)·GONG41($41/374)이고 커뮤니티 KLPB·서드파티 HGKI 계열이 같은 금액을 준다. 최소 구매액 기준 할인율은 11.8%·11.9%·10.7%·11.0%로 구간이 높다고 유리하지 않다. 카카오페이는 6만원 이상 3,000원, 16만원 이상 13,000원이 코드와 중복된다. 원·달러 1,316.66원 기준으로 149달러(약 19만6천원) 장바구니에 19달러 코드와 카카오페이 13,000원을 겹치면 실할인 19.4%로 가장 높고, 그 위 구간은 목록통관 면세 한도 150달러를 넘어 관부가세가 물품 가액 전체에 붙는다. 실측 픽은 앤커 프라임 파워뱅크 26250mAh 300W 215,755원, 안커 3-in-1 MagSafe 큐브 262,800원, 안커 A1695 98,951원이며 각각 판매자·배송일·인증 상태를 함께 적었다.",
            "description": KO,
            "tasteReview": [
                "행사: 예열 12/5 00:00~12/6 23:59, 본판매 12/7 00:00~12/13 23:59(KST), 최대 60% 할인. 목록 상단 '종료시간 12월 13일 23:59' 확인",
                "공식 코드: GONG04 $4/34 · GONG10 $10/84 · GONG16 $16/149 · GONG41 $41/374. 커뮤니티 KLPB04/10/16/41, 서드파티 HGKI04·JHFD10·OPTW16·UYTF41 동일 금액. 계정당 1회·주문당 1개",
                "현황판 코드(12/7 03:04): TUKR03 $3/21(14.3%) · JHRE08 $8/58(13.8%) · XXYH13 $13/98(13.3%) · ZOLK19 $19/149(12.8%) · LXNT26 $26/222(11.7%) · YKWA45 $45/375(12.0%). 원화 코드 3개·달러 코드 4개 사용 가능, '50만원↑ 5.5만원' 코드 12/7 00:02 소진",
                "결제: 카카오페이 60,000원↑ -3,000원(5.0%) · 160,000원↑ -13,000원(8.1%), 코드와 중복 가능·선착순",
                "구간 계산(원·달러 1,316.66): 6만원 13.8% · 12만원 13.5% · 19만6천원($149) 19.4% · 30만원 15.7%(LXNT26 사용 시) · 50만원 13.4%",
                "관부가세: 목록통관 면세 한도 미화 150달러(중국발). 초과 시 관세·부가세가 물품 가액 전체에 과세. 30만원(227달러)·50만원(380달러) 장바구니는 쿠폰 이익이 상쇄될 수 있음",
                "실측 픽1 앤커 프라임 파워뱅크 26250mAh 300W A110A: 215,755원(원가 298,890원, -83,135원), ANKER KR Flagship 스토어(99.4%·967 팔로워), KC YU10803-25001, 97 판매·평점 5.0(6리뷰), 조회 시 '배송 불가' 표시",
                "실측 픽2 안커 3-in-1 MagSafe 충전기 스탠드 큐브: 262,800원, ANKER Flagship Store(99.2%·320.2K 팔로워), 무료배송 12/11~16, R-R-AIl-Y1811, 잔여 2개",
                "실측 픽3 안커 165W 25000mAh A1695: 98,951원(원가 155,783원, -56,832원), Traveler Digital Office Store(98.0%), 7 판매·리뷰 0, 무료배송 12/17~23. 같은 모델 공식 스토어 리스팅 103,238원(546 판매·4.9·90리뷰) — 4,287원 차이",
            ],
            "tips": "가격과 배송 정보는 2026년 12월 7일 오전에 ko.aliexpress.com에서 직접 확인한 값이며, 판매자 재고·쿠폰 소진·환율에 따라 수시로 바뀝니다. 할인코드는 계정당 1회·주문 1건당 1개만 적용되고, 현황판에 올라온 코드는 공식 배포분이 아니어서 예고 없이 종료될 수 있습니다. 달러 코드의 원화 환산은 1,316.66원 기준 근사치입니다. 관부가세는 목록통관 면세 한도 미화 150달러를 넘을 때 물품 가액 전체에 부과되며, 품목별 세율은 관세청 기준을 확인하세요. 쿠팡 파트너스 링크로 일정액의 수수료를 받을 수 있습니다.",
        },
        "en": {
            "title": "AliExpress year-end sale opens December 7 — the coupon math, the $150 line, and three measured picks",
            "summary": "AliExpress's year-end thanks sale runs from midnight on December 7 to 23:59 on December 13. Official codes are GONG04 ($4 off $34), GONG10 ($10 off $84), GONG16 ($16 off $149) and GONG41 ($41 off $374), with community KLPB and third-party HGKI codes carrying the same values. At the minimum purchase they return 11.8%, 11.9%, 10.7% and 11.0%, so higher tiers are worse. KakaoPay adds 3,000 won off orders above 60,000 won and 13,000 won above 160,000 won, stacking with a code. At 1,316.66 won per dollar, a $149 cart (about 196,000 won) with a $19 code and the 13,000 won KakaoPay discount reaches 19.4%, the best rate; going higher crosses Korea's $150 simplified-clearance threshold, where duty and VAT apply to the full value. Measured picks: Anker Prime 26,250mAh 300W at 215,755 won, Anker 3-in-1 MagSafe cube at 262,800 won, Anker A1695 at 98,951 won, each with seller, delivery and certification notes.",
            "description": EN,
            "tasteReview": [
                "Sale: warm-up 12/5 00:00 to 12/6 23:59, main sale 12/7 00:00 to 12/13 23:59 KST, up to 60% off; listing header shows closing time 23:59 on December 13",
                "Official codes: GONG04 $4/34, GONG10 $10/84, GONG16 $16/149, GONG41 $41/374; community KLPB04/10/16/41 and third-party HGKI04, JHFD10, OPTW16, UYTF41 carry the same amounts. One per account, one per order",
                "Tracker codes (12/7 03:04): TUKR03 $3/21 (14.3%), JHRE08 $8/58 (13.8%), XXYH13 $13/98 (13.3%), ZOLK19 $19/149 (12.8%), LXNT26 $26/222 (11.7%), YKWA45 $45/375 (12.0%). Three won and four dollar codes working; the 55,000-won-off-500,000 code sold out at 00:02",
                "Payment: KakaoPay 3,000 won off 60,000 won or more (5.0%), 13,000 won off 160,000 or more (8.1%), stacks with codes, first come first served",
                "Cart math at 1,316.66 won/dollar: 60,000 won 13.8%, 120,000 won 13.5%, 196,000 won ($149) 19.4%, 300,000 won 15.7% (with LXNT26), 500,000 won 13.4%",
                "Customs: Korea's simplified clearance exemption is $150 for goods from China; above it duty and VAT apply to the whole value. Carts of 300,000 won ($227) and 500,000 won ($380) can lose the coupon gain",
                "Pick 1 Anker Prime 26,250mAh 300W A110A: 215,755 won against a 298,890 won list, ANKER KR Flagship Store (99.4% positive, 967 followers), KC YU10803-25001, 97 sold, 5.0 rating (6 reviews); listing showed it could not ship to the current address",
                "Pick 2 Anker 3-in-1 MagSafe charging stand cube: 262,800 won, ANKER Flagship Store (99.2%, 320.2K followers), free shipping arriving 12/11-16, R-R-AIl-Y1811, two units left",
                "Pick 3 Anker 165W 25,000mAh A1695: 98,951 won against a 155,783 won list, Traveler Digital Office Store (98.0%), 7 sold, no reviews, free shipping 12/17-23. The same model in Anker's official listing is 103,238 won with 546 sold and 4.9 stars from 90 reviews, a 4,287 won gap",
            ],
            "tips": "Prices and delivery information were read directly on ko.aliexpress.com on the morning of December 7, 2026, and change with seller stock, coupon exhaustion and exchange rates. Codes apply once per account and once per order; tracker codes are not official distributions and may end without notice. Won conversions of dollar codes use 1,316.66. Korea's simplified clearance exemption is $150, above which duty and VAT apply to the full value; check current tariff rates by category. The Coupang Partners links earn a small commission.",
        },
        "ja": {
            "title": "アリエク年末セール12月7日0時開幕 — クーポン段階の計算と150ドルの線、実測ピック3点",
            "summary": "アリエクスプレスの年末感謝セールが12月7日0時から12月13日23時59分まで開催中。公式コードはGONG04（34ドルで4ドル）、GONG10（84で10）、GONG16（149で16）、GONG41（374で41）で、コミュニティKLPBと第三者HGKI系も同額。最低購入額での割引率は11.8%、11.9%、10.7%、11.0%と、段階が上がるほど不利だ。カカオペイは6万ウォン以上で3,000ウォン、16万ウォン以上で13,000ウォンをコードと重複で引く。1ドル1,316.66ウォンなら149ドル（約19万6千ウォン）のカートに19ドルコードと13,000ウォンを重ねて19.4%が最良で、それ以上は韓国の簡易通関免税限度150ドルを超え、関税と付加価値税が全額に課される。実測はアンカー・プライム26,250mAh 300Wが21万5,755ウォン、アンカー3-in-1 MagSafeキューブが26万2,800ウォン、アンカーA1695が9万8,951ウォン。販売者・配送日・認証も併記した。",
            "description": JA,
            "tasteReview": [
                "開催: 予熱12/5 00:00〜12/6 23:59、本販売12/7 00:00〜12/13 23:59（KST）、最大60%オフ。一覧上部に「終了時間 12月13日23:59」",
                "公式コード: GONG04 4ドル/34、GONG10 10/84、GONG16 16/149、GONG41 41/374。コミュニティKLPB04/10/16/41、第三者HGKI04・JHFD10・OPTW16・UYTF41も同額。1アカウント1回・1注文1個",
                "情報サイトのコード（12/7 03:04）: TUKR03 3/21（14.3%）、JHRE08 8/58（13.8%）、XXYH13 13/98（13.3%）、ZOLK19 19/149（12.8%）、LXNT26 26/222（11.7%）、YKWA45 45/375（12.0%）。ウォン3個・ドル4個が使用可能、50万ウォン以上5.5万ウォンのコードは0時2分に売り切れ",
                "決済: カカオペイ6万ウォン以上3,000ウォン（5.0%）、16万ウォン以上13,000ウォン（8.1%）。コードと重複可・先着",
                "金額別（1ドル1,316.66ウォン）: 6万ウォン13.8%、12万ウォン13.5%、19万6千ウォン（149ドル）19.4%、30万ウォン15.7%（LXNT26使用時）、50万ウォン13.4%",
                "税関: 簡易通関の免税限度は物品価額150ドル（中国発）。超過時は関税・付加価値税が全額に課税。30万ウォン（227ドル）・50万ウォン（380ドル）はクーポン利益が相殺され得る",
                "実測1 アンカー・プライム・パワーバンク26,250mAh 300W A110A: 21万5,755ウォン（定価29万8,890ウォン、-8万3,135）、ANKER KR Flagshipストア（99.4%・967フォロワー）、KC YU10803-25001、97販売・評価5.0（6件）、確認時「配送不可」表示",
                "実測2 アンカー3-in-1 MagSafe充電スタンドキューブ: 26万2,800ウォン、ANKER Flagship Store（99.2%・32万フォロワー）、無料配送12/11〜16、R-R-AIl-Y1811、残り2個",
                "実測3 アンカー165W 25,000mAh A1695: 9万8,951ウォン（定価15万5,783ウォン、-5万6,832）、Traveler Digital Office Store（98.0%）、7販売・レビュー0、無料配送12/17〜23。同モデルの公式ストアは10万3,238ウォン（546販売・4.9・90レビュー）で差は4,287ウォン",
            ],
            "tips": "価格と配送は2026年12月7日朝にko.aliexpress.comで直接確認した値で、在庫・クーポン消化・為替により変わります。コードは1アカウント1回・1注文1個のみ。情報サイトのコードは公式配布ではなく予告なく終了することがあります。ドルコードのウォン換算は1,316.66ウォンに基づく近似値です。簡易通関の免税限度150ドルを超えると関税と付加価値税が全額に課され、品目別税率は税関の基準を確認してください。Coupangパートナーズのリンクから少額の手数料を得ます。",
        },
        "zh": {
            "title": "速卖通年末大促12月7日零点开卖 — 优惠券档位测算、150美元线与三件实测推荐",
            "summary": "速卖通年末感恩大促从12月7日零点持续到12月13日23点59分。官方代码为GONG04（满34减4）、GONG10（满84减10）、GONG16（满149减16）、GONG41（满374减41），社区KLPB与第三方HGKI系列金额相同。按最低消费计算，折扣率分别为11.8%、11.9%、10.7%、11.0%，档位越高越不划算。KakaoPay满6万韩元减3,000、满16万韩元减13,000，可与代码叠加。按1美元兑1,316.66韩元，149美元（约19.6万韩元）购物车叠加19美元代码与13,000韩元可达19.4%，为最优；再往上会越过韩国简易通关150美元免税线，关税与增值税按物品全额计征。实测推荐：Anker Prime 26,250mAh 300W为21.5755万韩元、Anker 3-in-1 MagSafe立方体26.28万韩元、Anker A1695为9.8951万韩元，并附卖家、到货与认证信息。",
            "description": ZH,
            "tasteReview": [
                "活动：预热12/5 00:00—12/6 23:59，正式12/7 00:00—12/13 23:59（韩国时间），最高60%折扣；列表顶部显示结束时间12月13日23:59",
                "官方代码：GONG04 $4/34、GONG10 $10/84、GONG16 $16/149、GONG41 $41/374；社区KLPB04/10/16/41与第三方HGKI04、JHFD10、OPTW16、UYTF41金额相同。每账号一次、每单一个",
                "比价站代码（12/7 03:04）：TUKR03 $3/21（14.3%）、JHRE08 $8/58（13.8%）、XXYH13 $13/98（13.3%）、ZOLK19 $19/149（12.8%）、LXNT26 $26/222（11.7%）、YKWA45 $45/375（12.0%）。可用3个韩元、4个美元代码；满50万减5.5万代码已在0点02分售罄",
                "支付：KakaoPay满6万韩元减3,000（5.0%）、满16万韩元减13,000（8.1%），可与代码叠加，先到先得",
                "金额测算（1美元=1,316.66韩元）：6万韩元13.8%、12万韩元13.5%、19.6万韩元（149美元）19.4%、30万韩元15.7%（用LXNT26）、50万韩元13.4%",
                "关税：简易通关免税限额为物品价值150美元（中国发货）。超出后关税与增值税按全额计征。30万韩元（227美元）与50万韩元（380美元）购物车的券收益可能被抵消",
                "实测1 Anker Prime 26,250mAh 300W A110A：21.5755万韩元（标价29.889万，降8.3135万），ANKER KR Flagship店（好评99.4%、967关注），KC YU10803-25001，销量97、评分5.0（6条）；查询时显示“无法配送至当前地址”",
                "实测2 Anker 3-in-1 MagSafe充电支架立方体：26.28万韩元，ANKER Flagship Store（99.2%、32万关注），免运费12/11—16送达，R-R-AIl-Y1811，仅剩2件",
                "实测3 Anker 165W 25,000mAh A1695：9.8951万韩元（标价15.5783万，降5.6832万），Traveler Digital Office Store（98.0%），销量7、无评价，免运费12/17—23。同型号官方店标价10.3238万（销量546、4.9分、90条评价），相差4,287韩元",
            ],
            "tips": "价格与配送信息为2026年12月7日上午在ko.aliexpress.com直接核对，随卖家库存、优惠券售罄与汇率变动。代码每账号一次、每单一个；比价站代码并非官方发放，可能随时结束。美元代码的韩元换算基于1,316.66。韩国简易通关免税限额150美元，超出后关税与增值税按全额计征，具体税率请以海关为准。Coupang Partners链接可获得少量佣金。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
