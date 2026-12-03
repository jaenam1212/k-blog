#!/usr/bin/env python3
"""트랙2 — 2026-12-04(금) 유니클로 2026 겨울 감사제 2탄 실측 총정리 (4개국어).

실측 근거 (2026-12-04 08:2x~08:4x KST, uniqlo.com/kr 감사제 페이지·상품 페이지 직접 확인)
 - 감사제 2탄: 2026-12-04(금)~12-10(목). 온라인 스토어는 12/10 오전 2시까지. 6년 만의 2주 행사(1탄 11/27~12/3).
 - 사은품: 10만원 이상 1회 구매 시 포켓터블 더플백(50×20×30cm, 100% 폴리에스터) 선착순.
   온라인은 12/4 오전 2시부터(FAQ은 2탄 시작을 오전 2시 30분으로 안내), 컬러 랜덤(블랙·브라운·네이비·퍼플 /
   온라인 단독 핑크·스카이·베이지), 소진 시 조기 종료, 환불 시 반납, 예약판매만 구매 시 제외.
 - 감사 가격(기간한정 2026/12/04~2026/12/10, 상품 페이지 price flag 확인):
   히트텍캐시미어블렌드터틀넥T(긴팔)엑스트라웜 19,900(4.8/999+) · 크루넥T 19,900(4.8/559) ·
   U넥T 19,900(4.8/123, 일부매장) · 레깅스(10부) 19,900(4.9/56) · 플러피얀후리스풀집재킷 29,900(4.7/866) ·
   심리스다운파카 149,000(가격인하 표기) · 리버서블다운쇼트재킷 129,000(5.0/17) · PUFFTECH재킷 69,900(4.4/35) ·
   메리노립터틀넥스웨터 39,900(4.6/393) · 스웨트하프집풀오버 39,900(4.9/184) · 립헨리넥T 19,900(4.7/417) ·
   와플헨리넥T 19,900(4.8/397) · 웜보아스웨트와이드팬츠 39,900(4.9/40) · 저지배럴레그팬츠 39,900(4.8/999+) ·
   히트텍니트글러브 14,900(4.6/19) · 히트텍비니·립비니 14,900 · 히트텍스카프 19,900 · 수플레얀청키스톨 29,900
 - 정가(공식 보도자료 11/24): 히트텍 캐시미어 블렌드 엑스트라웜 24,900→19,900, 심리스 다운 파카 169,000→149,000,
   메리노 터틀넥 49,900→39,900. 1탄: 퍼프테크 파카 69,900, 후리스 풀집 재킷 29,900, 캐시미어 크루넥 99,900.
 - 이미지: uniqlo.com/kr 공식 상품 이미지 12장(1500×2000 → 900×1200 정규화), 사은품 이미지 1장(공식 페이지 캡처),
   AI 생성 0장.
"""
from brand_bf_common import publish, q

SLUG = "uniqlo-winter-thanksgiving-sale-round-2-2026-12-04-gift-duffel-deals-2026-12-04"
P = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object/public/post-images/"
C = P + "uq-1204-ht-turtle.jpg"
G1 = P + "uq-1204-gift.jpg"
G2 = P + "uq-1204-downparka.jpg"
G3 = P + "uq-1204-fleece.jpg"
G4 = P + "uq-1204-merino.jpg"
G5 = P + "uq-1204-boapants.jpg"
G6 = P + "uq-1204-ht-crew.jpg"
G7 = P + "uq-1204-revdow.jpg"
G8 = P + "uq-1204-pufftech.jpg"
G9 = P + "uq-1204-sweathalf.jpg"
G10 = P + "uq-1204-waffle.jpg"
G11 = P + "uq-1204-ht-leggings.jpg"

KO = """유니클로가 12월 4일 오전 2시에 겨울 감사제 2탄을 열었다. 11월 27일부터 12월 3일까지 1주일간 진행된 1탄에 이어, 12월 10일까지 이어지는 두 번째 주다. 유니클로가 감사제를 2주 일정으로 나눈 것은 6년 만이다.

2탄은 1탄과 품목이 겹치지 않는다. 1탄이 퍼프테크 파카(69,900원)와 후리스 풀집 재킷(29,900원), 100% 캐시미어 크루넥 스웨터(99,900원)를 앞세웠다면, 2탄의 중심은 히트텍 캐시미어 블렌드 엑스트라웜과 심리스 다운 파카다. 여기에 사은품도 여행용 파우치 세트에서 포켓터블 더플백으로 바뀐다.

이 글은 12월 4일 오전 유니클로 공식 온라인 스토어 감사제 페이지와 상품 페이지에서 직접 확인한 가격·평점·조건을 정리한 것이다. 2탄 첫날 아침에 실제로 열려 있는 품목만 담았다.

1. 12월 4일 오전 2시에 열린 것과 열리지 않은 것
먼저 시간부터 정리하자. 온라인 스토어의 2탄 사은품 증정은 12월 4일 오전 2시부터 시작됐다. 감사제 페이지에는 온라인 스토어 행사가 "12월 10일(금) 오전 2시까지"로 적혀 있다.

다만 유니클로 고객센터 FAQ에는 "감사제 2탄은 12월 4일(금) 오전 2시 30분부터 시작"이라고 적혀 있어, 사은품 증정 시작 시각(오전 2시)과 2탄 판매 시작 시각(오전 2시 30분)이 다르게 안내되어 있다. 새벽에 정확히 맞춰 사려는 사람이라면 두 시각을 모두 기억해 두는 편이 안전하다.

품목은 1탄과 전면 교체됐다. 12월 4일 오전에 확인한 2탄 감사 가격 품목은 히트텍 캐시미어 블렌드 4종, 플러피얀 후리스 풀집 재킷, 리버서블 다운 숏 재킷, PUFFTECH 재킷, 메리노 립 터틀넥 스웨터, 스웨트 하프집 풀오버, 와플·립 헨리넥T, 웜보아 스웨트 와이드 팬츠, 저지 배럴 레그 팬츠, 히트텍 니트 글러브와 비니·스카프, 수플레얀 청키 스톨 등이다. 공식 안내는 "2탄 감사 가격 제품은 일부만 사전 공개되고 추가 제품은 12월 4일 당일 공개된다"고 밝히고 있어, 이 목록은 첫날 오전 기준이다.

2. 10만원 사은품, 포켓터블 더플백의 조건
2탄 사은품은 포켓터블 더플백이다. 크기는 가로 50cm, 세로 20cm, 폭 30cm이고 소재는 겉감·안감·끈·파이핑 모두 폴리에스터 100%다. 접어서 보관할 수 있는 형태다.

받는 조건은 명확하다. 감사제 기간 중 한 번의 구매로 10만원 이상을 결제해야 한다. 여러 주문을 합산할 수 없고, 한 건당 더플백 1개다. 온라인 스토어는 12월 4일 오전 2시부터 기간 내 선착순이며, 재고가 소진되면 행사 기간이 남아 있어도 조기 종료된다. 남은 수량은 안내하지 않는다.

색상은 고를 수 없다. 공통 색상은 블랙·브라운·네이비·퍼플 네 가지이고, 온라인 단독 색상으로 핑크·스카이·베이지가 있다. 온라인 주문이라도 단독 색상을 받는다는 보장은 없고, 랜덤 증정이다. 스카이는 1탄 여행용 파우치에도 있던 색상이다.

놓치기 쉬운 조건이 세 가지 더 있다. 첫째, '매장으로 배송' 주문은 온라인 스토어 기준으로 사은품이 증정되고, 'ORDER&PICK' 주문은 주문한 매장 기준으로 증정된다. 둘째, 예약 판매 제품만 구매한 경우에는 사은품 대상에서 제외된다. 셋째, 반품 후 최종 구매 금액이 10만원 아래로 내려가면 사은품을 반납해야 한다. 교환할 때는 반납하지 않아도 된다.

쿠폰을 쓸 때의 기준도 다르다. 온라인은 쿠폰 적용 전 제품 금액이 10만원 이상이면 사은품 대상에 들어간다. 10만원짜리를 9만5,000원에 결제해도 더플백을 받는다는 뜻이다. 반면 매장은 총 결제 금액이 10만원 이상이어야 한다. 세트 할인 제품이 포함된 주문에는 쿠폰을 쓸 수 없다.

3. 히트텍 캐시미어 블렌드, 19,900원
2탄에서 가장 먼저 봐야 할 것은 히트텍 캐시미어 블렌드 엑스트라웜이다. 정가 24,900원에서 5,000원(20%) 내린 19,900원이다. 터틀넥, 크루넥, U넥, 레깅스(10부) 네 가지가 같은 가격이다.

평점은 터틀넥이 4.8점에 리뷰 999개 이상, 크루넥이 4.8점에 559개, U넥이 4.8점에 123개, 레깅스가 4.9점에 56개다. 히트텍 라인에서 캐시미어를 섞은 엑스트라웜은 일반 히트텍보다 두껍고 보온성이 높은 대신 가격대가 높은 제품군이다. 19,900원은 이 라인이 시즌 처음 받는 프로모션 가격이다.

주의할 점은 U넥에 '일부매장제품' 표기가 붙어 있다는 것이다. 온라인에서 모든 사이즈·색상이 재고로 있는 것이 아니라는 뜻이므로, 오프라인 매장 구매를 계획한다면 재고를 따로 확인하는 편이 낫다.

4. 아우터, 149,000원 다운 파카부터 29,900원 후리스까지
2탄 아우터의 중심은 심리스 다운 파카다. 정가 169,000원에서 2만원(11.8%) 내린 149,000원에 나왔다. 다만 상품 페이지에서는 이 제품이 '감사 가격'이 아니라 '가격 인하' 항목으로 분류돼 있다. 공식 보도자료가 2탄 감사 가격으로 소개한 제품이지만, 페이지 표기는 '가격 인하'라는 점은 기억해 둘 만하다.

리버서블 다운 숏 재킷은 129,000원이다. 리뷰 17개에 평점 5.0으로 아직 표본은 적지만 만점이다. PUFFTECH 재킷은 69,900원, 평점 4.4점에 리뷰 35개다. 1탄에서 퍼프테크 파카가 69,900원이었던 것과 같은 가격대지만 제품은 다르다.

가성비 쪽은 플러피얀 후리스 풀집 재킷이다. 29,900원에 평점 4.7점, 리뷰 866개로 2탄 품목 중 리뷰가 가장 많은 축이다. 두툼한 기모 안감의 후리스로, 실내외 온도차가 큰 12월에 가장 무난하게 입는 아우터다.

5. 니트와 상의, 39,900원대가 중심
메리노 립 터틀넥 스웨터는 정가 49,900원에서 1만원 내린 39,900원이다. 평점 4.6점에 리뷰 393개다. '일부매장제품' 표기가 붙어 있다. 메리노 울은 얇고 보온성이 좋아 니트 위에 아우터를 걸치기 좋은 소재다.

스웨트 하프집 풀오버는 39,900원에 평점 4.9점(184개)이다. 립 헨리넥T(긴팔)는 19,900원에 4.7점(417개), 와플 헨리넥T는 19,900원에 4.8점(397개)이다. 두 제품 모두 단품으로 사도 10만원 사은품 조건을 채우는 데 도움이 되는 가격대다.

6. 팬츠와 소품, 14,900원부터
웜보아 스웨트 와이드 팬츠는 39,900원이다. 다리 길이 69~72cm와 74~77cm 두 가지 기장이 있고, 평점 4.9점(40개)이다. 안감에 보아를 넣은 스웨트 팬츠로, 겨울철 실내복과 외출복 경계에서 쓰기 좋다. 저지 배럴 레그 팬츠는 39,900원에 평점 4.8점, 리뷰 999개 이상으로 이번 2탄에서 리뷰가 가장 많은 품목이다.

소품은 10만원을 채우는 마지막 한 품목으로 유용하다. 히트텍 니트 글러브 14,900원(4.6점, 19개), 히트텍 비니와 립비니 14,900원, 히트텍 스카프 19,900원, 수플레얀 청키 스톨 29,900원이다. 장갑과 비니는 '일부매장제품' 표기가 붙은 품목이 있어 온라인 재고를 확인해야 한다.

7. 10만원을 채우는 세 가지 조합
첫째, 다운 파카 단품이다. 심리스 다운 파카 149,000원 하나로 사은품 조건을 넘긴다. 가장 간단하고, 가장 비싼 조합이다.

둘째, 히트텍 중심 조합이다. 터틀넥 19,900원, 크루넥 19,900원, 레깅스 19,900원을 담으면 59,700원. 여기에 메리노 립 터틀넥 39,900원을 더하면 99,600원으로 3,400원이 모자란다. 히트텍 비니나 글러브 14,900원을 더하면 114,500원이 되어 사은품 조건을 넘긴다. 히트텍 4장에 비니까지 받는 구성이다.

셋째, 아우터와 팬츠 조합이다. 플러피얀 후리스 29,900원, 웜보아 스웨트 와이드 팬츠 39,900원, 히트텍 터틀넥 19,900원, 히트텍 스카프 19,900원을 더하면 109,600원이다. 상의·하의·이너·액세서리가 한 세트로 맞아떨어진다.

사은품을 노린다면 순서를 정하는 게 좋다. 재고가 소진되면 조기 종료되기 때문에, 사은품이 걸린 주문은 한 번에 10만원을 넘겨 결제하고, 사은품 없이 살 품목은 따로 주문하는 편이 안전하다. 여러 주문을 합산해 주지 않기 때문이다.

8. 1탄과 무엇이 달라졌나
1탄(11월 27일~12월 3일)의 대표 품목은 퍼프테크 파카 69,900원, 후리스 풀집 재킷 29,900원, 캐시미어 크루넥 스웨터 99,900원이었다. 2탄은 여기에 겹치지 않게 히트텍 캐시미어 블렌드와 심리스 다운 파카를 전면에 세웠다. 후리스 풀집 재킷(29,900원)과 PUFFTECH 재킷(69,900원)은 2탄에도 이름을 올렸다.

정리하면 이렇다. 2만원 안팎의 이너웨어를 여러 장 사서 겨울을 버티는 사람에게는 2탄이 맞다. 반대로 10만원대 아우터 한 장으로 끝내려는 사람은 1탄의 퍼프테크 파카(69,900원)와 2탄의 심리스 다운 파카(149,000원)를 같은 제품으로 착각하지 말아야 한다. 충전재와 용도가 다르고, 가격 차이도 할인 폭 차이가 아니다.

마지막으로, 사은품 색상은 랜덤이고 남은 수량은 알 수 없다. 2탄 첫날 오전에 확인한 가격과 조건이므로, 주말을 넘기면 품목과 사은품 재고가 달라질 수 있다.
"""

EN = """Uniqlo opened the second week of its winter customer-appreciation sale at 2 a.m. on December 4. After a first week running November 27 to December 3, the second runs through December 10. It is the first time in six years Uniqlo has split the event into two weeks.

The second week does not repeat the first. Where week one led with the PUFFTECH parka (69,900 won), the fleece full-zip jacket (29,900 won) and a 100% cashmere crew-neck sweater (99,900 won), week two centers on HEATTECH cashmere-blend extra warm and the seamless down parka. The gift also changes from a two-piece travel pouch set to a packable duffel bag.

This article records prices, ratings and conditions checked directly on Uniqlo Korea's official sale page and product pages on the morning of December 4, covering only items actually live on day one.

1. What opened at 2 a.m., and what did not
Online gift distribution for week two began at 2 a.m. on December 4. The event page lists the online store sale running until 2 a.m. on December 10.

Uniqlo's customer service FAQ, however, states that week two "starts at 2:30 a.m. on Friday, December 4," so the gift start (2 a.m.) and the sale start (2:30 a.m.) are announced differently. Anyone planning a pre-dawn order should keep both times in mind.

The item list was fully replaced. Items confirmed at the 2 a.m. opening include four HEATTECH cashmere-blend pieces, the fluffy-yarn fleece full-zip jacket, the reversible down short jacket, the PUFFTECH jacket, the merino rib turtleneck sweater, the sweatshirt half-zip pullover, waffle and rib henley tees, warm boa sweat wide pants, jersey barrel-leg pants, HEATTECH knit gloves, beanies and scarves, and a soufflé-yarn chunky stole. Uniqlo says only some week-two items are previewed and more are revealed on December 4 itself, so this list reflects the first morning.

2. The 100,000-won gift: conditions for the packable duffel
The week-two gift is a packable duffel bag measuring 50 by 20 by 30 centimeters, made entirely of polyester including the lining, straps and piping. It folds for storage.

The conditions are specific. A single purchase must total at least 100,000 won during the sale period. Multiple orders cannot be combined, and it is one bag per purchase. Online distribution starts at 2 a.m. on December 4 on a first-come basis and ends early if stock runs out, even mid-event. Remaining quantities are not disclosed.

Colors cannot be chosen. The standard colors are black, brown, navy and purple, with online-only pink, sky and beige. An online order does not guarantee an online-only color; colors are random.

Three further conditions are easy to miss. Orders shipped to a store follow the online store's rules, while ORDER&PICK orders follow the pickup store's rules. Orders containing only pre-order items are excluded. If a return drops the final purchase below 100,000 won, the gift must be returned, though exchanges do not require returning it.

Coupon rules differ by channel. Online, the pre-coupon product total must reach 100,000 won, so a 100,000-won basket paid at 95,000 won still qualifies. In stores, the final paid total must reach 100,000 won. Orders containing set-discount items cannot use coupons.

3. HEATTECH cashmere blend at 19,900 won
The first thing to check is HEATTECH cashmere-blend extra warm: 19,900 won, down 5,000 won (20%) from 24,900. The turtleneck, crew neck, U-neck and 10-length leggings all sit at the same price.

Ratings: turtleneck 4.8 from more than 999 reviews, crew neck 4.8 from 559, U-neck 4.8 from 123, leggings 4.9 from 56. The cashmere-blend extra warm line is thicker and warmer than standard HEATTECH and normally costs more; 19,900 won is its first promotional price this season.

Note the U-neck carries a "some stores only" label, meaning not every size and color is stocked online. Check stock separately if you plan to buy in a store.

4. Outerwear: from a 149,000-won down parka to a 29,900-won fleece
The centerpiece is the seamless down parka at 149,000 won, down 20,000 won (11.8%) from 169,000. On the product page it is filed under "price reduction" rather than the sale price label, even though the official release introduced it as a week-two deal, so read the label before assuming.

The reversible down short jacket is 129,000 won, rated 5.0 from 17 reviews — a small but perfect sample. The PUFFTECH jacket is 69,900 won, rated 4.4 from 35 reviews; that matches the PUFFTECH parka's week-one price but is a different product.

The value pick is the fluffy-yarn fleece full-zip jacket at 29,900 won, rated 4.7 from 866 reviews, one of the most-reviewed items in week two. It is the most versatile outer layer for a December with large indoor-outdoor temperature gaps.

5. Knits and tops mostly at 39,900 won
The merino rib turtleneck sweater is 39,900 won, down 10,000 won from 49,900, rated 4.6 from 393 reviews, and labeled "some stores only." Merino wool is thin and warm, which makes it easy to layer under an outer jacket.

The sweatshirt half-zip pullover is 39,900 won, rated 4.9 from 184 reviews. The rib henley long-sleeve is 19,900 won (4.7 from 417) and the waffle henley is 19,900 won (4.8 from 397). Both are useful fillers toward the 100,000-won threshold.

6. Pants and accessories from 14,900 won
The warm boa sweat wide pants are 39,900 won in two inseams (69-72cm and 74-77cm), rated 4.9 from 40 reviews — a fleece-lined sweatpant that works indoors and out. The jersey barrel-leg pants are 39,900 won, rated 4.8 from more than 999 reviews, the most-reviewed item of week two.

Accessories are the easiest way to close the 100,000-won gap: HEATTECH knit gloves 14,900 won (4.6 from 19), HEATTECH beanies 14,900 won, HEATTECH scarf 19,900 won, soufflé-yarn chunky stole 29,900 won. Some gloves and beanies carry the "some stores only" label, so check online stock.

7. Three ways to reach 100,000 won
First, the parka alone: the seamless down parka at 149,000 won clears the threshold in one item.

Second, a HEATTECH basket: turtleneck 19,900 + crew neck 19,900 + leggings 19,900 = 59,700. Add the merino rib turtleneck at 39,900 and you reach 99,600 — 3,400 won short. Add a HEATTECH beanie or gloves at 14,900 and the total is 114,500, clearing the threshold with four HEATTECH pieces plus a hat.

Third, outerwear plus pants: fluffy fleece 29,900 + warm boa wide pants 39,900 + HEATTECH turtleneck 19,900 + HEATTECH scarf 19,900 = 109,600, a complete top-bottom-inner-accessory set.

Plan the order. Because the gift ends when stock runs out, put everything that must qualify into a single purchase above 100,000 won and order non-gift items separately — separate orders are not combined.

8. What changed from week one
Week one (November 27-December 3) featured the PUFFTECH parka at 69,900 won, the fleece full-zip jacket at 29,900 won and the cashmere crew-neck sweater at 99,900 won. Week two avoids overlap by putting HEATTECH cashmere blend and the seamless down parka up front. The fleece full-zip (29,900 won) and PUFFTECH jacket (69,900 won) also appear in week two.

In short: if you buy several 20,000-won inner layers to get through winter, week two suits you. If you want one outer jacket in the 100,000-won range, do not confuse week one's PUFFTECH parka (69,900 won) with week two's seamless down parka (149,000 won). The fill and the use differ, and the price gap is not just a difference in discount.

Finally, gift colors are random and remaining stock is not disclosed. These are the prices and conditions checked on the first morning of week two; items and gift stock can change over the weekend.
"""

JA = """ユニクロは12月4日午前2時に冬の感謝祭の第2弾を開始した。11月27日から12月3日までの第1弾に続き、12月10日までの1週間だ。感謝祭を2週間に分けるのは6年ぶりとなる。

第2弾の品ぞろえは第1弾と重ならない。第1弾がパフテックパーカ(69,900ウォン)、フリースフルジップジャケット(29,900ウォン)、カシミヤ100%クルーネックセーター(99,900ウォン)を前面に出したのに対し、第2弾の中心はヒートテックカシミヤブレンドのエクストラウォームとシームレスダウンパーカだ。ノベルティも旅行用ポーチ2点セットから、たためるダッフルバッグに変わる。

本記事は12月4日朝、ユニクロ韓国公式オンラインストアの感謝祭ページと商品ページで直接確認した価格・評価・条件をまとめたもので、初日に実際に販売されている品目だけを扱う。

1. 午前2時に始まったもの、始まっていないもの
第2弾のオンラインノベルティ配布は12月4日午前2時に始まった。イベントページにはオンラインストアの開催が「12月10日(金)午前2時まで」と記されている。

一方、カスタマーセンターのFAQには「感謝祭2弾は12月4日(金)午前2時30分から開始」とあり、ノベルティ開始(午前2時)と販売開始(午前2時30分)の案内が異なる。未明に狙う人は両方の時刻を覚えておきたい。

品目は第1弾から全面的に入れ替わった。午前2時の時点で確認できたのは、ヒートテックカシミヤブレンド4種、フラッフィーヤーンフリースフルジップジャケット、リバーシブルダウンショートジャケット、パフテックジャケット、メリノリブタートルネックセーター、スウェットハーフジッププルオーバー、ワッフルとリブのヘンリーネックT、ウォームボアスウェットワイドパンツ、ジャージーバレルレッグパンツ、ヒートテックニット手袋、ビーニー、スカーフ、シュプレヤーンチャンキーストールなど。公式は「第2弾の対象商品は一部のみ先行公開され、追加商品は12月4日当日に公開される」としており、このリストは初日の朝時点のものだ。

2. 10万ウォンのノベルティ、ダッフルバッグの条件
第2弾のノベルティは、たためるダッフルバッグ。サイズは横50cm、縦20cm、幅30cmで、表地・裏地・持ち手・パイピングすべてポリエステル100%だ。

条件は明確で、開催期間中に1回の購入で10万ウォン以上を支払う必要がある。複数注文の合算は不可で、1件につき1個。オンラインは12月4日午前2時から期間内先着順で、在庫が尽きれば期間中でも早期終了する。残数は案内されない。

色は選べない。共通色はブラック・ブラウン・ネイビー・パープル、オンライン限定色はピンク・スカイ・ベージュ。オンライン注文でも限定色が届く保証はなく、ランダムだ。

見落としやすい条件が3つある。「店舗への配送」はオンライン基準、「ORDER&PICK」は受取店舗基準でノベルティが付く。予約販売商品のみの購入は対象外。返品後に最終購入額が10万ウォンを下回るとノベルティを返却する必要がある(交換時は不要)。

クーポン利用時の基準も異なる。オンラインはクーポン適用前の商品金額が10万ウォン以上なら対象で、10万ウォンの商品を9万5,000ウォンで払っても対象になる。店舗は支払総額が10万ウォン以上であること。セット割引商品を含む注文はクーポンを使えない。

3. ヒートテックカシミヤブレンド、19,900ウォン
まず見るべきはヒートテックカシミヤブレンドのエクストラウォーム。定価24,900ウォンから5,000ウォン(20%)引きの19,900ウォン。タートルネック、クルーネック、Uネック、レギンス(10分丈)が同価格だ。

評価はタートルネック4.8(999件以上)、クルーネック4.8(559件)、Uネック4.8(123件)、レギンス4.9(56件)。カシミヤ混のエクストラウォームは通常のヒートテックより厚く暖かい上位ラインで、19,900ウォンは今シーズン最初のプロモーション価格になる。

Uネックには「一部店舗商品」の表示がある。すべてのサイズと色がオンライン在庫にあるわけではないので、店舗購入を予定するなら在庫を別途確認したい。

4. アウター、149,000ウォンのダウンパーカから29,900ウォンのフリースまで
中心はシームレスダウンパーカ。定価169,000ウォンから2万ウォン(11.8%)引きの149,000ウォン。ただし商品ページでは「感謝価格」ではなく「値下げ」に分類されている。公式リリースは第2弾の感謝価格として紹介しているため、表示の区分は確認しておきたい。

リバーシブルダウンショートジャケットは129,000ウォン、評価5.0(17件)。サンプルは少ないが満点だ。パフテックジャケットは69,900ウォン、評価4.4(35件)。第1弾のパフテックパーカと同じ価格帯だが別商品である。

コスパはフラッフィーヤーンフリースフルジップジャケット。29,900ウォンで評価4.7(866件)、第2弾でも屈指のレビュー数だ。厚手の起毛裏地で、室内外の温度差が大きい12月に最も無難な一着になる。

5. ニットとトップスは39,900ウォン台が中心
メリノリブタートルネックセーターは定価49,900ウォンから1万ウォン引きの39,900ウォン、評価4.6(393件)、「一部店舗商品」表示あり。メリノウールは薄くて暖かく、アウターの下に重ねやすい。

スウェットハーフジッププルオーバーは39,900ウォン、評価4.9(184件)。リブヘンリーネックT(長袖)は19,900ウォン(4.7/417件)、ワッフルヘンリーネックTは19,900ウォン(4.8/397件)。どちらも10万ウォン条件を満たすための調整役に向く。

6. パンツと小物、14,900ウォンから
ウォームボアスウェットワイドパンツは39,900ウォン。股下69〜72cmと74〜77cmの2丈があり、評価4.9(40件)。裏起毛のスウェットパンツで、室内着と外出着の中間で使いやすい。ジャージーバレルレッグパンツは39,900ウォン、評価4.8(999件以上)で第2弾最多のレビュー数だ。

小物は10万ウォンの最後の1点に便利。ヒートテックニット手袋14,900ウォン(4.6/19件)、ヒートテックビーニーとリブビーニー14,900ウォン、ヒートテックスカーフ19,900ウォン、シュプレヤーンチャンキーストール29,900ウォン。手袋とビーニーには「一部店舗商品」があり、オンライン在庫の確認が要る。

7. 10万ウォンを満たす3つの組み合わせ
1つ目はダウンパーカ単品。149,000ウォンで条件を超える。最も簡単で最も高い組み合わせだ。

2つ目はヒートテック中心。タートルネック19,900+クルーネック19,900+レギンス19,900=59,700。メリノリブタートルネック39,900を足すと99,600で3,400ウォン足りない。ビーニーか手袋14,900を足せば114,500となり条件を満たす。ヒートテック4枚にビーニーが付く構成だ。

3つ目はアウターとパンツ。フラッフィーフリース29,900+ウォームボアワイドパンツ39,900+ヒートテックタートルネック19,900+ヒートテックスカーフ19,900=109,600。上下・インナー・小物が揃う。

ノベルティを狙うなら順番を決めたい。在庫が尽きると早期終了するため、ノベルティ対象の注文は一度に10万ウォンを超えて支払い、それ以外は別注文にするのが安全だ。複数注文は合算されない。

8. 第1弾との違い
第1弾(11月27日〜12月3日)の代表はパフテックパーカ69,900ウォン、フリースフルジップジャケット29,900ウォン、カシミヤクルーネックセーター99,900ウォン。第2弾は重複を避けてヒートテックカシミヤブレンドとシームレスダウンパーカを前面に出した。フリースフルジップ(29,900ウォン)とパフテックジャケット(69,900ウォン)は第2弾にも並ぶ。

まとめると、2万ウォン前後のインナーを何枚も買って冬を越す人には第2弾が合う。10万ウォン台のアウター1着で済ませたい人は、第1弾のパフテックパーカ(69,900ウォン)と第2弾のシームレスダウンパーカ(149,000ウォン)を同じ商品と勘違いしないこと。中綿も用途も違い、価格差は割引率の差ではない。

最後に、ノベルティの色はランダムで残数は分からない。第2弾初日の朝に確認した価格と条件であり、週末を越えると品目と在庫が変わりうる。
"""

ZH = """优衣库于12月4日凌晨2点开启冬季感谢祭第二弹。继11月27日至12月3日的第一弹之后，第二弹持续至12月10日。把感谢祭分成两周，是优衣库六年来首次。

第二弹的商品与第一弹不重叠。第一弹主打PUFFTECH帕克大衣（69,900韩元）、摇粒绒全拉链夹克（29,900韩元）和100%羊绒圆领毛衣（99,900韩元），第二弹则以HEATTECH羊绒混纺Extra Warm和无缝羽绒大衣为核心。赠品也从旅行收纳袋两件套换成可折叠行李袋。

本文记录的是12月4日上午在优衣库韩国官方线上商店感谢祭页面与商品页面直接确认的价格、评分与条件，只涵盖首日实际在售的商品。

1. 凌晨2点开始了什么，没开始什么
第二弹的线上赠品发放从12月4日凌晨2点开始。活动页面写明线上商店持续至“12月10日（周五）凌晨2点”。

但客服FAQ写的是“感谢祭第二弹自12月4日（周五）凌晨2点30分开始”，赠品开始时间（2点）与销售开始时间（2点30分）的说明并不一致。打算凌晨下单的人最好把两个时间都记住。

商品全面更换。凌晨2点确认在售的包括四款HEATTECH羊绒混纺、蓬松纱摇粒绒全拉链夹克、双面穿短款羽绒夹克、PUFFTECH夹克、美利奴罗纹高领毛衣、卫衣半拉链套头衫、华夫格与罗纹亨利衫、保暖抓绒卫衣阔腿裤、针织桶腿裤、HEATTECH针织手套、毛线帽与围巾、舒芙蕾纱粗针披肩等。官方说明“第二弹部分商品先行公开，其余于12月4日当天公开”，因此这份清单是首日上午的状态。

2. 10万韩元赠品：行李袋的条件
第二弹赠品是可折叠行李袋，尺寸50×20×30厘米，面料、里料、提手与包边均为100%聚酯纤维。

条件是：活动期间单笔购买满10万韩元。多笔订单不可合并，每笔订单赠一个。线上自12月4日凌晨2点起按先后顺序发放，库存耗尽即提前结束，剩余数量不予告知。

颜色随机。常规色为黑、棕、藏青、紫，线上限定色为粉、天蓝、米。即便线上下单也不保证拿到限定色。

还有三点容易忽略：选择“配送到店”按线上标准赠送，选择“ORDER&PICK”按取货门店标准赠送；仅购买预售商品不参与；退货后最终金额低于10万韩元需退还赠品，换货则不必。

优惠券的判定标准也不同。线上按用券前的商品金额满10万韩元计算，10万韩元的商品以9.5万韩元结账仍可获赠；门店则按实付总额满10万韩元。含套装折扣商品的订单不能使用优惠券。

3. HEATTECH羊绒混纺 19,900韩元
最该先看的是HEATTECH羊绒混纺Extra Warm：19,900韩元，较原价24,900韩元降5,000韩元（20%）。高领、圆领、U领与10分打底裤同价。

评分：高领4.8（999条以上）、圆领4.8（559条）、U领4.8（123条）、打底裤4.9（56条）。羊绒混纺的Extra Warm比普通HEATTECH更厚更暖，本季首次以19,900韩元促销。

注意U领标注“部分门店商品”，并非所有尺码与颜色线上都有货；计划到店购买的话最好另行确认库存。

4. 外套：从149,000韩元羽绒大衣到29,900韩元摇粒绒
核心是无缝羽绒大衣，169,000韩元降至149,000韩元（降11.8%）。不过商品页把它归在“降价”而非“感谢价”，而官方新闻稿将其列为第二弹感谢价，看到标签时值得留意。

双面穿短款羽绒夹克129,000韩元，评分5.0（17条）。PUFFTECH夹克69,900韩元，评分4.4（35条），与第一弹PUFFTECH帕克同价但并非同一商品。

性价比之选是蓬松纱摇粒绒全拉链夹克，29,900韩元，评分4.7（866条），是第二弹评价数最多的商品之一。厚实抓绒内里，适合室内外温差大的12月。

5. 针织与上衣多在39,900韩元
美利奴罗纹高领毛衣49,900韩元降至39,900韩元，评分4.6（393条），标注“部分门店商品”。美利奴羊毛薄而暖，适合叠穿在外套里。

卫衣半拉链套头衫39,900韩元，评分4.9（184条）。罗纹亨利长袖19,900韩元（4.7，417条），华夫格亨利衫19,900韩元（4.8，397条），都适合用来凑满10万韩元。

6. 裤装与小物，14,900韩元起
保暖抓绒卫衣阔腿裤39,900韩元，有69至72厘米与74至77厘米两种裤长，评分4.9（40条）。针织桶腿裤39,900韩元，评分4.8（999条以上），是第二弹评价最多的单品。

小物最适合补足最后一件：HEATTECH针织手套14,900韩元（4.6，19条）、HEATTECH毛线帽14,900韩元、HEATTECH围巾19,900韩元、舒芙蕾纱粗针披肩29,900韩元。部分手套与毛线帽标注“部分门店商品”，需确认线上库存。

7. 凑满10万韩元的三种组合
第一，单买羽绒大衣：149,000韩元一件即达标，最简单也最贵。

第二，HEATTECH组合：高领19,900＋圆领19,900＋打底裤19,900＝59,700；再加美利奴罗纹高领39,900为99,600，差3,400韩元；加一顶毛线帽或手套14,900，合计114,500韩元达标。相当于四件HEATTECH加一顶帽子。

第三，外套加裤装：蓬松摇粒绒29,900＋抓绒阔腿裤39,900＋HEATTECH高领19,900＋HEATTECH围巾19,900＝109,600韩元，上装、下装、内搭与配饰齐全。

要拿赠品就要安排好顺序。库存耗尽会提前结束，因此需要赠品的订单应一次结账超过10万韩元，其余商品分开下单，因为多笔订单不合并计算。

8. 与第一弹的区别
第一弹（11月27日至12月3日）的代表是PUFFTECH帕克69,900韩元、摇粒绒全拉链夹克29,900韩元、羊绒圆领毛衣99,900韩元。第二弹避免重复，把HEATTECH羊绒混纺与无缝羽绒大衣推到前面。摇粒绒全拉链（29,900韩元）与PUFFTECH夹克（69,900韩元）也出现在第二弹。

一句话：想买几件两万韩元左右的内搭过冬，第二弹更合适；想用一件十万韩元级外套解决，不要弄混第一弹的PUFFTECH帕克（69,900韩元）与第二弹的无缝羽绒大衣（149,000韩元），填充与用途不同，价差也不是折扣幅度的差别。

最后，赠品颜色随机、剩余数量不公开。以上为第二弹首日上午确认的价格与条件，跨过周末后商品与赠品库存可能变化。
"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "k-fashion",
    "postType": "product",
    "store": "UNIQLO KR",
    "priceKrw": 19900,
    "releaseDate": "2026-12-04",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5, G6, G7, G8, G9, G10, G11],
    "affiliateUrl": q("유니클로 히트텍 캐시미어 블렌드"),
    "affiliatePlatform": "Coupang",
    "exampleItems": [
        {"name": "유니클로 히트텍 캐시미어 블렌드 터틀넥T(긴팔) 엑스트라웜", "brand": "UNIQLO", "priceKrw": 19900, "imageUrl": C,
         "affiliateUrl": q("유니클로 히트텍 캐시미어 블렌드 터틀넥"), "note": "정가 24,900원 → 19,900원(20%↓) · 평점 4.8(999+) · 12/4~12/10 기간한정"},
        {"name": "유니클로 심리스 다운 파카", "brand": "UNIQLO", "priceKrw": 149000, "imageUrl": G2,
         "affiliateUrl": q("유니클로 심리스 다운 파카"), "note": "정가 169,000원 → 149,000원(11.8%↓) · 상품 페이지 표기는 '가격 인하'"},
        {"name": "유니클로 플러피얀 후리스 풀집 재킷", "brand": "UNIQLO", "priceKrw": 29900, "imageUrl": G3,
         "affiliateUrl": q("유니클로 플러피얀 후리스 풀집 재킷"), "note": "29,900원 · 평점 4.7(866) · 2탄 리뷰 상위"},
        {"name": "유니클로 웜보아 스웨트 와이드 팬츠", "brand": "UNIQLO", "priceKrw": 39900, "imageUrl": G5,
         "affiliateUrl": q("유니클로 웜보아 스웨트 와이드 팬츠"), "note": "39,900원 · 평점 4.9(40) · 기장 69~72cm / 74~77cm"},
        {"name": "유니클로 메리노 립 터틀넥 스웨터", "brand": "UNIQLO", "priceKrw": 39900, "imageUrl": G4,
         "affiliateUrl": q("유니클로 메리노 립 터틀넥 스웨터"), "note": "정가 49,900원 → 39,900원(20%↓) · 평점 4.6(393) · 일부매장제품"},
    ],
    "i18n": {
        "ko": {
            "title": "유니클로 감사제 2탄, 12월 4일 새벽 2시 열렸다 — 10만원 더플백 조건과 실제 살 만한 5픽",
            "summary": "유니클로 겨울 감사제 2탄이 12월 4일 오전 2시 온라인에서 시작됐다(12월 10일까지, 6년 만의 2주 행사). 10만원 이상 1회 구매 시 포켓터블 더플백(50×20×30cm)이 선착순 증정되고, 색상은 랜덤이다. 히트텍 캐시미어 블렌드 엑스트라웜 4종은 정가 24,900원에서 19,900원(터틀넥 4.8·999개 이상, 크루넥 4.8·559개, 레깅스 4.9·56개), 심리스 다운 파카는 169,000원에서 149,000원, 메리노 립 터틀넥은 49,900원에서 39,900원이다. 플러피얀 후리스 풀집 재킷 29,900원(4.7·866개), 웜보아 스웨트 와이드 팬츠 39,900원(4.9·40개), 히트텍 니트 글러브·비니 14,900원도 2탄 품목이다. 10만원을 채우는 조합 세 가지와 1탄과 달라진 점(퍼프테크 파카 69,900원과 심리스 다운 파카 149,000원은 다른 제품)을 정리했다.",
            "description": KO,
            "tasteReview": [
                "일정: 감사제 1탄 11/27~12/3, 2탄 12/4~12/10(6년 만의 2주 행사). 온라인 스토어 12/10 오전 2시까지. 온라인 사은품은 12/4 오전 2시부터, FAQ은 2탄 시작을 오전 2시 30분으로 안내",
                "사은품: 포켓터블 더플백 50×20×30cm·폴리에스터 100%, 10만원 이상 1회 구매(합산 불가·1건당 1개) 선착순, 소진 시 조기 종료, 색상 랜덤(블랙·브라운·네이비·퍼플 / 온라인 단독 핑크·스카이·베이지), 환불 시 반납·교환 시 반납 불필요, 예약판매만 구매 시 제외",
                "사은품 조건 세부: '매장으로 배송'은 온라인 기준·'ORDER&PICK'은 매장 기준, 온라인은 쿠폰 적용 전 제품금액 10만원 기준(매장은 총 결제금액), 세트 할인 포함 주문은 쿠폰 사용 불가",
                "히트텍 캐시미어 블렌드 엑스트라웜 19,900원(정가 24,900원·20%↓·기간한정 2026/12/04~12/10): 터틀넥 4.8(999+), 크루넥 4.8(559), U넥 4.8(123·일부매장제품), 레깅스(10부) 4.9(56)",
                "아우터: 심리스 다운 파카 149,000원(정가 169,000원·11.8%↓·페이지 표기는 '가격 인하'), 리버서블 다운 숏 재킷 129,000원(5.0/17), PUFFTECH 재킷 69,900원(4.4/35), 플러피얀 후리스 풀집 재킷 29,900원(4.7/866)",
                "니트·상의: 메리노 립 터틀넥 39,900원(정가 49,900원·4.6/393·일부매장제품), 스웨트 하프집 풀오버 39,900원(4.9/184), 립 헨리넥T 19,900원(4.7/417), 와플 헨리넥T 19,900원(4.8/397)",
                "팬츠·소품: 웜보아 스웨트 와이드 팬츠 39,900원(4.9/40·69~72cm·74~77cm), 저지 배럴 레그 팬츠 39,900원(4.8/999+), 히트텍 니트 글러브 14,900원(4.6/19), 히트텍 비니·립비니 14,900원, 히트텍 스카프 19,900원, 수플레얀 청키 스톨 29,900원",
                "10만원 조합: ①심리스 다운 파카 149,000원 단품 ②히트텍 터틀넥+크루넥+레깅스 59,700원 + 메리노 립 터틀넥 39,900원 = 99,600원(3,400원 부족) → 비니/글러브 14,900원 추가 시 114,500원 ③플러피얀 후리스 29,900 + 웜보아 팬츠 39,900 + 히트텍 터틀넥 19,900 + 히트텍 스카프 19,900 = 109,600원",
                "1탄 비교: 퍼프테크 파카 69,900원·후리스 풀집 재킷 29,900원·캐시미어 크루넥 99,900원. 2탄은 히트텍 캐시미어 중심 + 심리스 다운 파카. 퍼프테크 파카(69,900원)와 심리스 다운 파카(149,000원)는 다른 제품",
            ],
            "tips": "가격과 조건은 2026년 12월 4일 08:20~08:50 KST에 유니클로 공식 온라인 스토어(uniqlo.com/kr) 감사제 페이지·상품 페이지에서 직접 확인한 값입니다. 행사 기간·재고·쿠폰 조건에 따라 달라질 수 있고, 사은품은 선착순이라 조기 종료될 수 있습니다. '일부매장제품' 표기가 있는 품목은 온라인 재고가 제한적일 수 있습니다. 정가는 유니클로 공식 보도자료(2026-11-24)와 상품 표기를 기준으로 했습니다. 상품 이미지는 유니클로 공식 온라인 스토어 제품 이미지이며, 사은품 이미지는 공식 행사 페이지 이미지입니다. 이 글은 쿠팡 파트너스 활동의 일환으로, 링크를 통한 구매 시 일정액의 수수료를 받습니다.",
        },
        "en": {
            "title": "Uniqlo's winter sale week two opened at 2 a.m. on December 4 — the 100,000-won duffel gift and five buys that make sense",
            "summary": "Uniqlo's second winter customer-appreciation week began online at 2 a.m. on December 4 and runs to December 10, the first two-week edition in six years. A single purchase of 100,000 won or more earns a packable duffel bag (50x20x30cm) while stock lasts, with random colors. Four HEATTECH cashmere-blend extra warm pieces drop from 24,900 to 19,900 won (turtleneck 4.8 from 999+ reviews, crew neck 4.8 from 559, leggings 4.9 from 56); the seamless down parka falls from 169,000 to 149,000 won and the merino rib turtleneck from 49,900 to 39,900. The fluffy-yarn fleece full-zip is 29,900 won (4.7 from 866), warm boa wide pants 39,900 (4.9 from 40), and HEATTECH knit gloves and beanies 14,900. Three baskets that reach 100,000 won, and the difference from week one, are below.",
            "description": EN,
            "tasteReview": [
                "Schedule: week one November 27-December 3, week two December 4-10 (first two-week event in six years). Online store runs until 2 a.m. December 10. Online gift starts at 2 a.m. December 4; the FAQ lists the week-two start at 2:30 a.m.",
                "Gift: packable duffel 50x20x30cm, 100% polyester, one purchase of 100,000 won or more (no combining, one per order) while stock lasts, colors random (black, brown, navy, purple; online-only pink, sky, beige), return required if a refund drops the total, not required on exchange, pre-order-only orders excluded",
                "Gift details: store-delivery orders follow online rules and ORDER&PICK follows the pickup store; online qualifies on the pre-coupon product total (stores on the paid total); orders with set-discount items cannot use coupons",
                "HEATTECH cashmere-blend extra warm at 19,900 won (from 24,900, 20% off, limited price December 4-10): turtleneck 4.8 (999+), crew neck 4.8 (559), U-neck 4.8 (123, some stores only), 10-length leggings 4.9 (56)",
                "Outerwear: seamless down parka 149,000 won (from 169,000, 11.8% off, filed as a price reduction on the product page), reversible down short jacket 129,000 (5.0 from 17), PUFFTECH jacket 69,900 (4.4 from 35), fluffy-yarn fleece full-zip 29,900 (4.7 from 866)",
                "Knits and tops: merino rib turtleneck 39,900 (from 49,900, 4.6 from 393, some stores only), sweatshirt half-zip pullover 39,900 (4.9 from 184), rib henley long-sleeve 19,900 (4.7 from 417), waffle henley 19,900 (4.8 from 397)",
                "Pants and accessories: warm boa sweat wide pants 39,900 (4.9 from 40, 69-72cm and 74-77cm), jersey barrel-leg pants 39,900 (4.8 from 999+), HEATTECH knit gloves 14,900 (4.6 from 19), HEATTECH beanies 14,900, HEATTECH scarf 19,900, souffle-yarn chunky stole 29,900",
                "Baskets reaching 100,000 won: (1) seamless down parka 149,000 alone; (2) turtleneck + crew neck + leggings 59,700 plus merino rib turtleneck 39,900 = 99,600, short by 3,400, add a beanie or gloves at 14,900 for 114,500; (3) fluffy fleece 29,900 + warm boa pants 39,900 + HEATTECH turtleneck 19,900 + HEATTECH scarf 19,900 = 109,600",
                "Versus week one: PUFFTECH parka 69,900, fleece full-zip 29,900, cashmere crew neck 99,900. Week two centers on HEATTECH cashmere and the seamless down parka. The PUFFTECH parka at 69,900 and the seamless down parka at 149,000 are different products",
            ],
            "tips": "Prices and conditions were checked directly on Uniqlo Korea's official online store (uniqlo.com/kr) sale and product pages between 08:20 and 08:50 KST on December 4, 2026. They can change with stock, coupons and event terms, and the gift is first-come and may end early. Items labeled 'some stores only' may have limited online stock. List prices follow Uniqlo's official release of November 24, 2026 and product labels. Product images are from Uniqlo's official online store; the gift image is from the official event page. This article is part of Coupang Partners activity and earns a commission on purchases through its links.",
        },
        "ja": {
            "title": "ユニクロ感謝祭第2弾、12月4日午前2時に開始 — 10万ウォンのダッフルバッグ条件と本当に買うべき5点",
            "summary": "ユニクロの冬の感謝祭第2弾が12月4日午前2時にオンラインで始まった(12月10日まで、6年ぶりの2週間開催)。10万ウォン以上の1回購入で、たためるダッフルバッグ(50×20×30cm)が先着順で贈られ、色はランダム。ヒートテックカシミヤブレンドのエクストラウォーム4種は定価24,900ウォンから19,900ウォン(タートルネック4.8・999件以上、クルーネック4.8・559件、レギンス4.9・56件)、シームレスダウンパーカは169,000ウォンから149,000ウォン、メリノリブタートルネックは49,900ウォンから39,900ウォン。フラッフィーヤーンフリースフルジップ29,900ウォン(4.7・866件)、ウォームボアワイドパンツ39,900ウォン(4.9・40件)、ヒートテックニット手袋とビーニーは14,900ウォン。10万ウォンを満たす3つの組み合わせと、第1弾との違いを整理した。",
            "description": JA,
            "tasteReview": [
                "日程: 第1弾11/27〜12/3、第2弾12/4〜12/10(6年ぶりの2週間開催)。オンラインストアは12/10午前2時まで。オンラインノベルティは12/4午前2時開始、FAQは第2弾開始を午前2時30分と案内",
                "ノベルティ: たためるダッフルバッグ50×20×30cm・ポリエステル100%、10万ウォン以上の1回購入(合算不可・1件1個)先着順、在庫切れで早期終了、色はランダム(ブラック・ブラウン・ネイビー・パープル/オンライン限定ピンク・スカイ・ベージュ)、返品で条件を下回ると返却・交換時は不要、予約販売のみは対象外",
                "ノベルティ詳細: 「店舗への配送」はオンライン基準、「ORDER&PICK」は受取店舗基準。オンラインはクーポン適用前の商品金額10万ウォン(店舗は支払総額)、セット割引商品を含む注文はクーポン不可",
                "ヒートテックカシミヤブレンド エクストラウォーム19,900ウォン(定価24,900ウォン・20%引き・期間限定2026/12/04〜12/10): タートル4.8(999+)、クルー4.8(559)、Uネック4.8(123・一部店舗)、レギンス10分丈4.9(56)",
                "アウター: シームレスダウンパーカ149,000ウォン(定価169,000ウォン・11.8%引き・ページ表記は「値下げ」)、リバーシブルダウンショートジャケット129,000ウォン(5.0/17)、パフテックジャケット69,900ウォン(4.4/35)、フラッフィーヤーンフリースフルジップ29,900ウォン(4.7/866)",
                "ニット・トップス: メリノリブタートルネック39,900ウォン(定価49,900ウォン・4.6/393・一部店舗)、スウェットハーフジッププルオーバー39,900ウォン(4.9/184)、リブヘンリーネックT 19,900ウォン(4.7/417)、ワッフルヘンリーネックT 19,900ウォン(4.8/397)",
                "パンツ・小物: ウォームボアスウェットワイドパンツ39,900ウォン(4.9/40・69〜72cm・74〜77cm)、ジャージーバレルレッグパンツ39,900ウォン(4.8/999+)、ヒートテックニット手袋14,900ウォン(4.6/19)、ヒートテックビーニー14,900ウォン、ヒートテックスカーフ19,900ウォン、シュプレヤーンチャンキーストール29,900ウォン",
                "10万ウォンの組み合わせ: ①シームレスダウンパーカ149,000ウォン単品 ②タートル+クルー+レギンス59,700ウォン+メリノリブタートル39,900ウォン=99,600ウォン(3,400ウォン不足)→ビーニーか手袋14,900ウォンを追加で114,500ウォン ③フラッフィーフリース29,900+ウォームボアパンツ39,900+ヒートテックタートル19,900+ヒートテックスカーフ19,900=109,600ウォン",
                "第1弾との比較: パフテックパーカ69,900ウォン・フリースフルジップ29,900ウォン・カシミヤクルーネック99,900ウォン。第2弾はヒートテックカシミヤ中心+シームレスダウンパーカ。パフテックパーカ(69,900ウォン)とシームレスダウンパーカ(149,000ウォン)は別商品",
            ],
            "tips": "価格と条件は2026年12月4日08:20〜08:50 KSTにユニクロ公式オンラインストア(uniqlo.com/kr)の感謝祭ページと商品ページで直接確認した値です。在庫・クーポン・開催条件により変わり、ノベルティは先着順のため早期終了することがあります。「一部店舗商品」の表示がある品目はオンライン在庫が限られる場合があります。定価はユニクロ公式リリース(2026年11月24日)と商品表示に基づきます。商品画像はユニクロ公式オンラインストアの製品画像、ノベルティ画像は公式イベントページの画像です。本記事はCoupangパートナーズ活動の一環で、リンク経由の購入により手数料を得ます。",
        },
        "zh": {
            "title": "优衣库感谢祭第二弹12月4日凌晨2点开启 — 10万韩元行李袋条件与真正值得买的5件",
            "summary": "优衣库冬季感谢祭第二弹于12月4日凌晨2点线上开始，持续至12月10日，是六年来首次分两周举行。单笔购买满10万韩元可获赠可折叠行李袋（50×20×30cm），先到先得、颜色随机。HEATTECH羊绒混纺Extra Warm四款由24,900韩元降至19,900韩元（高领4.8分、999条以上评价；圆领4.8、559条；打底裤4.9、56条），无缝羽绒大衣由169,000降至149,000韩元，美利奴罗纹高领由49,900降至39,900韩元。蓬松纱摇粒绒全拉链夹克29,900韩元（4.7、866条）、保暖抓绒阔腿裤39,900韩元（4.9、40条）、HEATTECH针织手套与毛线帽14,900韩元。文中还整理了凑满10万韩元的三种组合，以及与第一弹的区别。",
            "description": ZH,
            "tasteReview": [
                "日程：第一弹11月27日至12月3日，第二弹12月4日至12月10日（六年来首次两周）。线上商店至12月10日凌晨2点。线上赠品自12月4日凌晨2点开始，FAQ将第二弹开始时间写为凌晨2点30分",
                "赠品：可折叠行李袋50×20×30cm、100%聚酯纤维，单笔满10万韩元（不可合并、每笔1个）先到先得，库存耗尽提前结束，颜色随机（黑、棕、藏青、紫；线上限定粉、天蓝、米），退货后不足门槛需退还，换货不必，仅预售商品不参与",
                "赠品细则：'配送到店'按线上标准、'ORDER&PICK'按取货门店标准；线上按用券前商品金额满10万韩元（门店按实付总额）；含套装折扣商品的订单不能使用优惠券",
                "HEATTECH羊绒混纺Extra Warm 19,900韩元（原价24,900、降20%、限时12月4日至10日）：高领4.8（999+）、圆领4.8（559）、U领4.8（123、部分门店）、10分打底裤4.9（56）",
                "外套：无缝羽绒大衣149,000韩元（原价169,000、降11.8%、商品页标注为'降价'）、双面穿短款羽绒129,000（5.0、17条）、PUFFTECH夹克69,900（4.4、35条）、蓬松纱摇粒绒全拉链29,900（4.7、866条）",
                "针织与上衣：美利奴罗纹高领39,900（原价49,900、4.6、393条、部分门店）、卫衣半拉链套头39,900（4.9、184条）、罗纹亨利长袖19,900（4.7、417条）、华夫格亨利衫19,900（4.8、397条）",
                "裤装与小物：保暖抓绒卫衣阔腿裤39,900（4.9、40条、69至72cm与74至77cm）、针织桶腿裤39,900（4.8、999+）、HEATTECH针织手套14,900（4.6、19条）、HEATTECH毛线帽14,900、HEATTECH围巾19,900、舒芙蕾纱粗针披肩29,900",
                "凑满10万韩元：①无缝羽绒大衣149,000单件；②高领+圆领+打底裤59,700加美利奴罗纹高领39,900为99,600，差3,400，加毛线帽或手套14,900得114,500；③蓬松摇粒绒29,900+抓绒阔腿裤39,900+HEATTECH高领19,900+HEATTECH围巾19,900=109,600",
                "与第一弹比较：PUFFTECH帕克69,900、摇粒绒全拉链29,900、羊绒圆领99,900。第二弹以HEATTECH羊绒与无缝羽绒大衣为核心。PUFFTECH帕克（69,900）与无缝羽绒大衣（149,000）是不同商品",
            ],
            "tips": "价格与条件为2026年12月4日08:20至08:50（韩国时间）在优衣库官方线上商店（uniqlo.com/kr）感谢祭页面与商品页面直接确认的数值。可能因库存、优惠券与活动条件变化，赠品先到先得并可能提前结束。标注'部分门店商品'的品项线上库存可能有限。原价依据优衣库官方新闻稿（2026年11月24日）与商品标注。商品图片来自优衣库官方线上商店，赠品图片来自官方活动页面。本文属Coupang Partners活动，经文中链接购买会产生佣金。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
