#!/usr/bin/env python3
"""트랙2 — 2026-12-01(화) 무신사 무진장 26 겨울 블프 마감 D-1, 30만원대 다운 A vs B 실측.

실측 근거 (2026-12-01 09:00~09:20 KST, 무신사 상품 페이지 직접 확인)
 - 행사: 무신사 무진장 26 겨울 블랙프라이데이, 상품 페이지 카운트다운 "종료까지 D-1 15:3x" = 12/2 24:00 종료.
   (무신사 공식 안내·보도 기준 11/22 19:00 시작, 12/2 종료)
 - A 노스페이스 NJ1DS75A 남성 1996 레트로 눕시 다운 자켓 BLACK (상품 7553729)
   419,000원, 할인율 표시 없음(스페셜 태그), 후기 4.7(9) · 좋아요 443 · 문의 55 · 누적판매 100개 이상 · 조회 2만 회 이상,
   무배당발 "내일 0시까지 결제 시 12.05(토) 도착보장"·CJ대한통운, 공식 수입 정품 인증, 1인당 7일간 1개 구매 제한,
   충전재 리사이클 다운(솜털 80%·깃털 20%), 목깃 내장형 후드, 레귤러핏,
   실측 095(M): 가슴단면 115.6 / 앞기장 57.8 / 뒷기장 64.8 / 어깨 52.7 / 소매 91.4
 - B 디스커버리 익스페디션 남성 베르텍스 구스다운 숏패딩 BLACK DMDJ87066-BKS (상품 7408229)
   439,000원 → 10% → 쿠폰적용가 395,100원, 2026 FW, 배송 "12.03(목) 도착 예정·도착 확률 99%"·결제 3일 이내 발송·로젠택배,
   후기 0 · 좋아요 52 · 문의 3, 조회 2.3천 회 이상(최근 1개월)
 - C 디스커버리 익스페디션 남성 사파리 다운 숏패딩 BLACK DMDJ59056-BKS (상품 5573244)
   349,000원 → 51% → 쿠폰적용가 171,010원, 후기 5.0(15) · 좋아요 485 · 누적판매 200개 이상,
   무배당발 "내일 0시까지 결제 시 12.05(토) 도착보장"·CJ대한통운, 무료반품 태그
 - 결제 혜택(상품 페이지 표시): 토스페이×삼성카드 무배당발 10만원 이상 8,000원, 카카오페이×페이머니 20만원 이상 1만5,000원,
   30만원 이상 1만원, 토스페이×계좌 25만원 이상 1만5,000원, 무신사페이×하나카드 무배당발 20만원 이상 1만6,000원
 - 이미지: 무신사 공식 상품컷 9장(3:4 900×1200 정규화), AI 생성 0장.
"""
from brand_bf_common import publish, q

SLUG = "musinsa-mujinjang-winter-black-friday-d1-down-jacket-nuptse-vs-discovery-vertes-2026-12-01"
NF = "/images/products/af-1201-nf-front.jpg"
NF2 = "/images/products/af-1201-nf-detail1.jpg"
NF3 = "/images/products/af-1201-nf-detail2.jpg"
DV = "/images/products/af-1201-dv-front.jpg"
DV2 = "/images/products/af-1201-dv-detail1.jpg"
DV3 = "/images/products/af-1201-dv-detail2.jpg"
SF = "/images/products/af-1201-sf-front.jpg"
SF2 = "/images/products/af-1201-sf-detail1.jpg"
SF3 = "/images/products/af-1201-sf-detail2.jpg"

KO = """무신사 무진장 26 겨울 블랙프라이데이가 내일(12월 2일) 자정에 끝난다. 오늘(12월 1일) 상품 페이지에 걸린 카운트다운은 '종료까지 D-1'이다. 마지막 이틀이 남은 지금, 30만원대 다운 자켓 두 벌과 10만원대 한 벌의 실제 결제가를 무신사 화면에서 직접 읽었다.

오늘 확인한 숫자는 이렇다. 노스페이스 1996 레트로 눕시는 419,000원으로 할인 없이 팔린다. 디스커버리 익스페디션 베르텍스 구스다운 숏패딩은 439,000원에서 10% 빠진 395,100원, 사파리 다운 숏패딩은 349,000원에서 51% 빠진 171,010원이다.

1. 오늘과 내일, 마감이 정하는 세 가지
첫째, 할인율은 오늘 기준이다. 무진장 기간에는 브랜드별로 할인 폭이 바뀌었고, 끝난 뒤에는 표시가가 다시 올라간다.
둘째, 배송이다. 노스페이스 눕시와 디스커버리 사파리는 '내일 0시까지 결제 시 12월 5일(토) 도착보장'이 붙어 있다. 오늘 자정까지 결제해야 이 배송 약속이 유지된다. 베르텍스는 12월 3일(목) 도착 예정, 도착 확률 99%로 표시된다.
셋째, 결제 혜택이다. 무배당발 상품은 토스페이와 삼성카드 조합에서 10만원 이상 8,000원, 카카오페이와 페이머니 조합에서 20만원 이상 1만5,000원 할인이 뜬다. 상품마다 적용 조건이 조금씩 다르니 결제창에서 한 번 더 확인해야 한다.

2. A — 노스페이스 1996 레트로 눕시, 419,000원
품번 NJ1DS75A, 2026 FW, 블랙. 무진장 기간인데도 표시 가격은 정가 그대로 419,000원이다. 대신 '스페셜' 표시와 무배당발(주 7일 당일 발송)이 붙는다.
재질과 구조는 이렇다. 충전재는 리사이클 다운이고 솜털 80%·깃털 20% 구성이다. 목깃 안에 넣어 두는 내장형 후드가 있어 후드를 세우거나 접어 넣을 수 있다. 핏은 레귤러핏이다.
사이즈 실측(95=M)은 가슴단면 115.6cm, 앞기장 57.8cm, 뒷기장 64.8cm, 어깨 52.7cm, 소매 91.4cm다. 안에 니트나 플리스를 껴입을 여유가 있는 폭이다.
무신사 기준 후기는 4.7점(9건), 좋아요 443, 상품 문의 55건, 최근 한 달 누적 판매 100개 이상, 조회 2만 회 이상이다. 후기에서 자주 나오는 말은 '가볍고 따뜻하다', '사이즈는 정사이즈, 키 171cm·65kg이 M에서 L로 교환' 같은 실착 정보가 많다. 배송은 CJ대한통운이다. 7일 안에 1인 1개까지만 살 수 있다.

3. B — 디스커버리 베르텍스 구스다운 숏패딩, 395,100원
품번 DMDJ87066-BKS, 2026 FW, 블랙. 정가 439,000원에서 10% 빠져 395,100원이고, 표시는 '쿠폰적용가'다.
눕시보다 23,900원 싸다. 대신 이름에 '구스다운'이 붙는다. 눕시가 리사이클 다운(솜털 80·깃털 20)인 것과 충전재 등급이 다르다.
배송이 빠르다. 결제 3일 이내 발송, 12월 3일(목) 도착 예정으로 도착 확률 99%가 표시된다. 로젠택배다. 서울에서 급하게 한 벌 필요할 때 눕시보다 이틀 빠르다.
약점은 후기다. 이 색상은 등록된 후기가 아직 없다. 좋아요 52, 문의 3건, 최근 한 달 조회 2.3천 회 수준으로 눕시(조회 2만 회 이상)보다 훨씬 덜 팔렸다. 실착 사진과 사이즈 후기를 참고하려면 다른 색상이나 매장 실착이 필요하다.

4. C — 25만원 차이를 만드는 한 벌, 사파리 다운 171,010원
같은 브랜드의 사파리 다운 숏패딩(품번 DMDJ59056-BKS)은 349,000원에서 51% 빠져 171,010원이다. 눕시와의 차이는 24만7,990원이다.
후기는 5.0점(15건), 좋아요 485, 최근 한 달 누적 판매 200개 이상이다. 세 제품 중 후기 수와 판매량이 가장 많다. 무료반품 표시가 붙어 있고, 내일 0시까지 결제하면 12월 5일 도착보장이다. 실사용 후기의 공통점은 '가볍다', '주머니가 많다', '정사이즈'다.
브랜드 헤리티지나 특정 모델의 상징성을 포기하고 보온과 가격을 우선하면 이쪽이다.

5. 정리 — 누가 무엇을 사야 하나
정가가 유지되는 눕시를 사는 이유는 결국 '그 모델'이다. 1996 레트로 눕시는 30년 가까이 같은 실루엣으로 팔린 모델이고, 중고 거래도 활발하다. 할인율 0%를 감수하는 대신 브랜드 인증, 실착 후기, 당일 발송, 확실한 배송 약속이 따라온다.
베르텍스는 '구스다운 + 빠른 배송'에 돈을 쓰는 선택이다. 439,000원짜리를 395,100원에 사고 이틀 먼저 받는다. 다만 이 색상은 후기가 없다는 점을 감안해야 한다.
사파리는 '보온만 필요할 때'의 답이다. 171,010원이면 눕시 두 벌 값의 80% 수준이다.

결제 전 계산 예시 두 가지. 눕시 419,000원을 카카오페이·페이머니로 결제하면 20만원 이상 조건으로 1만5,000원이 빠져 404,000원이 된다. 베르텍스 395,100원에 같은 조건을 적용하면 380,100원이다. 무신사페이·하나카드 조합은 무배당발 상품에서 20만원 이상 1만6,000원이 붙는다. 중복 적용 여부와 한도는 결제창에서 확인해야 한다.

쿠팡에서 같은 모델을 먼저 검색해 보는 것도 방법이다. 무신사 무진장 가격이 항상 최저가는 아니고, 쿠팡 로켓배송 재고가 남아 있으면 배송이 더 빠를 수 있다. 아래 링크는 쿠팡 파트너스 검색 링크이며, 구매 시 일정액의 수수료를 받는다.

한 줄 정리
무진장은 12월 2일 자정에 끝난다. 오늘 화면 기준 노스페이스 1996 눕시는 419,000원(할인 없음), 디스커버리 베르텍스 구스다운은 395,100원(10%), 사파리 다운은 171,010원(51%)이다. 모델을 원하면 눕시, 구스다운과 빠른 배송을 원하면 베르텍스, 보온만 원하면 사파리다."""

EN = """Musinsa's Mujinjang 26 winter Black Friday ends at midnight on 2 December. The countdown on the product pages today, 1 December, reads D-1. With two days left, here are the actual checkout prices for two 400,000 won down jackets and one value option, read from the Musinsa product pages.

The numbers as of this morning: The North Face 1996 Retro Nuptse sells at 419,000 won with no discount. Discovery Expedition's Vertes goose-down short puffer is 439,000 won down 10% to 395,100. The Safari down short puffer is 349,000 won down 51% to 171,010.

1. What the deadline decides
First, the discount is today's. Prices moved by brand through the event and reset when it ends.
Second, delivery. The Nuptse and the Safari puffer carry a guaranteed 5 December arrival if paid before midnight tonight. The Vertes is quoted for 3 December with a 99% arrival probability, shipped within three days.
Third, payment benefits. On eligible next-day items, Toss Pay with a Samsung card takes 8,000 won off above 100,000 won, and Kakao Pay with Pay Money takes 15,000 won off above 200,000 won. Conditions differ by product, so check the checkout screen.

2. A: The North Face 1996 Retro Nuptse, 419,000 won
Style NJ1DS75A, 2026 fall-winter, black. During the event the list price stays at 419,000 won with a Special tag and next-day shipping.
The fill is recycled down, 80% down clusters and 20% feathers. The hood stows inside the collar. The fit is regular.
Measured in size 95 (M): chest 115.6cm, front length 57.8cm, back length 64.8cm, shoulder 52.7cm, sleeve 91.4cm, which leaves room for a knit underneath.
On Musinsa the product rates 4.7 from 9 reviews, with 443 likes, 55 questions, more than 100 units sold in the past month and over 20,000 views. Reviews mention light weight and warmth, and one buyer at 171cm and 65kg exchanged M for L. Shipping is CJ Logistics, and purchases are limited to one per person for seven days.

3. B: Discovery Vertes goose-down short puffer, 395,100 won
Style DMDJ87066-BKS, 2026 fall-winter, black. The 439,000 won list price drops 10% to 395,100, shown as a coupon price.
That is 23,900 won less than the Nuptse, and the name says goose down, a different fill grade from the Nuptse's recycled 80/20 blend.
Delivery is faster: ships within three business days, arrives 3 December with a 99% probability, through Logen.
The weakness is reviews. This colour has none yet, with 52 likes and three questions, and about 2,300 views in the past month against more than 20,000 for the Nuptse. For fit photos and size advice you need another colour or a store visit.

4. C: The Safari down puffer at 171,010 won
The same brand's Safari down short puffer, style DMDJ59056-BKS, falls 51% from 349,000 won to 171,010, a 247,990 won gap to the Nuptse.
It carries a 5.0 rating from 15 reviews, 485 likes and more than 200 units sold in the past month, the strongest review base of the three. It is marked free returns and guaranteed for 5 December if paid before midnight. Reviews repeat light weight, many pockets and true-to-size fit.

5. Who should buy which
The Nuptse is for people who want that model. It has been sold in the same silhouette for nearly three decades and holds resale value. You accept a 0% discount for brand authentication, real reviews, same-day dispatch and a firm delivery promise.
The Vertes buys goose down and speed: 439,000 won for 395,100 and two days earlier, though with no reviews on this colour.
The Safari answers the simplest question: if warmth is all you need, 171,010 won is about 80% of the Nuptse's price for a second jacket.

Two checkout examples. The Nuptse at 419,000 won with Kakao Pay and Pay Money drops 15,000 to 404,000. The Vertes at 395,100 drops to 380,100 on the same terms. Musinsa Pay with a Hana card takes 16,000 off above 200,000 on next-day items. Stacking rules and limits are on the checkout screen.

It is also worth searching the same model on Coupang first. The event price is not always the lowest, and Rocket Delivery stock can arrive sooner. The links below are Coupang Partners search links, and purchases earn us a small commission.

One line
Mujinjang ends at midnight on 2 December. As of today the 1996 Nuptse is 419,000 won with no discount, the Discovery Vertes goose-down is 395,100 (10% off) and the Safari down is 171,010 (51% off). Buy the Nuptse for the model, the Vertes for goose down and speed, the Safari for warmth alone."""

JA = """無神社(ムシンサ)の「無尽蔵26 冬ブラックフライデー」は12月2日24時に終わる。12月1日現在、商品ページのカウントダウンは「終了までD-1」。残り2日で、40万ウォン台のダウン2着と10万ウォン台の1着について、実際の決済価格をムシンサの画面から直接読み取った。

今朝の数字はこうだ。ノースフェイス1996レトロヌプシは419,000ウォンで割引なし。ディスカバリー・エクスペディションのヴェルテス・グースダウンショートパデッドは439,000ウォンから10%引きの395,100ウォン。サファリ・ダウンショートパデッドは349,000ウォンから51%引きの171,010ウォン。

1. 締切が決める三つ
第一に割引率は今日のものだ。期間中にブランドごとに変動し、終了後は表示価格が戻る。
第二に配送。ヌプシドとサファリには「今夜0時までの決済で12月5日(土)到着保証」が付く。ヴェルテスは12月3日到着予定、到着確率99%、3営業日以内の発送表示だ。
第三に決済特典。翌日発送対象商品では、トスペイ×サムスンカードが10万ウォン以上で8,000ウォン、カカオペイ×ペイマネーが20万ウォン以上で1万5,000ウォンの割引が表示される。適用条件は商品ごとに違うので決済画面で確認が必要だ。

2. A ノースフェイス1996レトロヌプシ 419,000ウォン
品番NJ1DS75A、2026年秋冬、ブラック。イベント中でも表示価格は定価のままで、スペシャル表示と翌日発送が付く。
中身はリサイクルダウンで、ダウン80%・フェザー20%の構成。フードは襟に収納できる。フィットはレギュラー。
サイズ95(M)の実寸は、胸幅115.6cm、前丈57.8cm、後丈64.8cm、肩幅52.7cm、袖丈91.4cm。ニットを重ねる余裕がある。
ムシンサではレビュー4.7(9件)、いいね443、問い合わせ55件、直近1か月の販売100着以上、閲覧2万回以上。レビューでは軽さと暖かさ、171cm・65kgの購入者がMからLへ交換した話が多い。配送はCJ大韓通運。7日間で1人1着までの制限がある。

3. B ディスカバリー・ヴェルテス・グースダウン 395,100ウォン
品番DMDJ87066-BKS、2026年秋冬、ブラック。定価439,000ウォンから10%引きの395,100ウォンで、表示はクーポン適用価格だ。
ヌプシより23,900ウォン安い。代わりに名前の通りグースダウンで、リサイクルダウン(80/20)のヌプシとは充填材の等級が違う。
配送は速い。3営業日以内の発送、12月3日到着予定で到着確率99%、ロゼン宅配便。
弱点はレビューだ。この色はまだレビューがない。いいね52、問い合わせ3件、直近1か月の閲覧は約2,300回で、ヌプシ(2万回以上)よりはるかに少ない。着用写真とサイズ感は別色か店頭で確認したい。

4. C サファリ・ダウン 171,010ウォン
同じブランドのサファリ・ダウンショートパデッド(品番DMDJ59056-BKS)は349,000ウォンから51%引きの171,010ウォン。ヌプシとの差は247,990ウォンだ。
レビュー5.0(15件)、いいね485、直近1か月の販売200着以上で、3着の中で最もレビューと販売が多い。無料返品の表示があり、今夜0時までの決済で12月5日到着保証。レビューの共通点は軽さ、ポケットの多さ、ジャストサイズだ。

5. どれを買うか
ヌプシは「そのモデル」が欲しい人のためのものだ。ほぼ30年同じシルエットで売られ、中古も流通する。0%割引を受け入れる代わりに、ブランド認証、着用レビュー、当日発送、確実な配送が付く。
ヴェルテスはグースダウンと速さに払う選択。439,000ウォンを395,100ウォンで買い、2日早く受け取る。この色にレビューがない点は考慮したい。
サファリは暖かさだけ必要な場合の答えだ。171,010ウォンはヌプシの約8割で2着目が買える価格になる。

決済例を二つ。ヌプシ419,000ウォンをカカオペイ×ペイマネーで払うと20万ウォン以上条件で1万5,000ウォン引きの404,000ウォン。ヴェルテス395,100ウォンに同じ条件なら380,100ウォン。ムシンサペイ×ハナカードは翌日発送対象で20万ウォン以上1万6,000ウォン引き。重複可否と上限は決済画面で確認してほしい。

同じモデルをクーパンで先に検索するのも手だ。イベント価格が常に最安とは限らず、ロケット配送の在庫があれば到着が早いこともある。下のリンクはクーパンパートナーズの検索リンクで、購入時に手数料が入る。

一言まとめ
無尽蔵は12月2日24時に終わる。今日の画面ではノースフェイス1996ヌプシ419,000ウォン(割引なし)、ディスカバリー・ヴェルテス395,100ウォン(10%引き)、サファリ171,010ウォン(51%引き)。モデルが欲しければヌプシ、グースダウンと速さならヴェルテス、暖かさだけならサファリ。"""

ZH = """Musinsa「无尽藏26冬季黑色星期五」将于12月2日24时结束。12月1日商品页面的倒计时显示「距结束D-1」。剩下两天，我在Musinsa页面直接读取了两件40万韩元级羽绒服和一件十万韩元级产品的实际结算价。

今早的数字：北面1996 Retro Nuptse为419,000韩元无折扣；Discovery Expedition Vertes鹅绒短款羽绒服439,000韩元降10%至395,100韩元；Safari羽绒短款349,000韩元降51%至171,010韩元。

1. 截止日决定的三件事
第一，折扣是当天的。活动期间各品牌折扣幅度有变化，结束后标价回升。
第二，配送。Nuptse与Safari标注「今晚0时前结算保障12月5日（周六）送达」。Vertes显示12月3日到达、到达概率99%、三日内发货。
第三，支付优惠。次日达商品上，Toss Pay配三星卡满10万韩元减8,000韩元，Kakao Pay配Pay Money满20万韩元减1.5万韩元。条件因商品而异，需在结算页确认。

2. A 北面1996 Retro Nuptse 419,000韩元
款号NJ1DS75A，2026秋冬，黑色。活动期间标价仍为原价，附「Special」标记与次日发货。
填充为再生羽绒，绒子80%、羽毛20%。帽子可收纳于领内，版型为常规。
95(M)实测：胸宽115.6cm、前长57.8cm、后长64.8cm、肩宽52.7cm、袖长91.4cm，可内搭针织。
Musinsa评分4.7（9条）、点赞443、咨询55条、近一月销量100件以上、浏览量2万次以上。评价集中在轻便保暖，以及171cm·65kg买家由M换L的尺码信息。配送为CJ大韩通运，7天内每人限购1件。

3. B Discovery Vertes鹅绒 395,100韩元
款号DMDJ87066-BKS，2026秋冬，黑色。原价439,000韩元降10%至395,100韩元，标注为优惠券价。
比Nuptse便宜23,900韩元，名字写明鹅绒，与Nuptse的再生羽绒（80/20）在填充等级上不同。
配送更快：三日内发货，12月3日到达、概率99%，Logen快递。
弱点是评价。该颜色尚无评价，点赞52、咨询3条、近一月浏览约2,300次，远少于Nuptse的2万次以上。想看着用图和尺码建议，需换颜色或到店试穿。

4. C Safari羽绒 171,010韩元
同品牌Safari羽绒短款（款号DMDJ59056-BKS）由349,000韩元降51%至171,010韩元，与Nuptse相差247,990韩元。
评分5.0（15条）、点赞485、近一月销量200件以上，是三款中评价与销量最多的。标注免费退货，今晚0时前结算保障12月5日送达。评价共同点是轻、口袋多、尺码标准。

5. 该买哪件
想要「那件衣服」就选Nuptse。近三十年同一轮廓在售，二手也活跃。接受0%折扣，换来品牌认证、真实评价、当日发货与明确的送达承诺。
Vertes是把钱花在鹅绒和速度上：439,000韩元以395,100韩元买到，且早两天到货，但该颜色没有评价。
Safari只回答一个问题：只需要保暖。171,010韩元约为Nuptse的八成，可以再买一件。

两个结算示例。Nuptse 419,000韩元用Kakao Pay配Pay Money，满20万减1.5万，实付404,000韩元。Vertes 395,100韩元同条件下为380,100韩元。Musinsa Pay配Hana卡在次日达商品满20万减1.6万。能否叠加与上限以结算页为准。

也可以先在Coupang搜索同款。活动价未必最低，Rocket配送有货时可能更快送到。下方链接为Coupang Partners搜索链接，购买时我们会获得少量佣金。

一句话总结
无尽藏12月2日24时结束。按今日页面：北面1996 Nuptse 419,000韩元（无折扣）、Discovery Vertes鹅绒395,100韩元（10%）、Safari羽绒171,010韩元（51%）。要型号选Nuptse，要鹅绒与速度选Vertes，只要保暖选Safari。"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "fashion",
    "postType": "product",
    "store": "Musinsa",
    "priceKrw": 419000,
    "releaseDate": "2026-12-01",
    "rating": 5,
    "imageUrl": NF,
    "images": [NF, NF2, NF3, DV, DV2, DV3, SF, SF2, SF3],
    "affiliateUrl": q("노스페이스 1996 레트로 눕시"),
    "affiliatePlatform": "Coupang",
    "exampleItems": [
        {"name": "노스페이스 NJ1DS75A 남성 1996 레트로 눕시 다운 자켓 BLACK", "brand": "The North Face", "priceKrw": 419000, "imageUrl": NF,
         "affiliateUrl": q("노스페이스 1996 레트로 눕시"), "note": "무신사 무진장 419,000원(할인 없음) · 후기 4.7(9) · 12/5 도착보장"},
        {"name": "디스커버리 익스페디션 남성 베르텍스 구스다운 숏패딩 BLACK (DMDJ87066)", "brand": "Discovery Expedition", "priceKrw": 395100, "imageUrl": DV,
         "affiliateUrl": q("디스커버리 베르텍스 구스다운 숏패딩"), "note": "439,000원 → 10% → 395,100원 · 12/3 도착 예정 · 후기 없음"},
        {"name": "디스커버리 익스페디션 남성 사파리 다운 숏패딩 BLACK (DMDJ59056)", "brand": "Discovery Expedition", "priceKrw": 171010, "imageUrl": SF,
         "affiliateUrl": q("디스커버리 사파리 다운 숏패딩"), "note": "349,000원 → 51% → 171,010원 · 후기 5.0(15) · 12/5 도착보장"},
    ],
    "i18n": {
        "ko": {
            "title": "무신사 무진장 D-1, 40만원대 다운 두 벌 실측 — 눕시 419,000원 vs 베르텍스 395,100원",
            "summary": "무신사 무진장 26 겨울 블랙프라이데이가 12월 2일 자정 끝난다. 12월 1일 상품 페이지 실측 기준 노스페이스 1996 레트로 눕시 NJ1DS75A는 419,000원(할인 없음, 후기 4.7·9건, 12/5 도착보장), 디스커버리 베르텍스 구스다운 숏패딩 DMDJ87066은 439,000원에서 10% 빠진 395,100원(12/3 도착·후기 없음), 디스커버리 사파리 다운 숏패딩은 349,000원에서 51% 빠진 171,010원(후기 5.0·15건)이다. 눕시는 리사이클 다운 솜털 80·깃털 20에 내장 후드, 베르텍스는 구스다운에 빠른 배송이 강점이다. 카카오페이·페이머니 20만원 이상 1만5,000원 등 결제 혜택까지 계산해 비교했다.",
            "description": KO,
            "tasteReview": [
                "행사: 무신사 무진장 26 겨울 블프, 12/2 24:00 종료(12/1 상품 페이지 카운트다운 D-1). 무배당발 상품은 '내일 0시까지 결제 시 12.05(토) 도착보장'",
                "A 노스페이스 NJ1DS75A 1996 레트로 눕시: 419,000원 할인 없음. 후기 4.7(9) · 좋아요 443 · 문의 55 · 누적판매 100개 이상 · 조회 2만+. 리사이클 다운(솜털 80·깃털 20), 목깃 내장 후드, 레귤러핏. 95(M) 가슴 115.6·앞기장 57.8·뒷기장 64.8. CJ대한통운, 1인 1개 제한",
                "B 디스커버리 베르텍스 구스다운 DMDJ87066: 439,000원 → 10% → 395,100원(쿠폰적용가). 2026 FW. 12/3 도착 예정·도착확률 99%·결제 3일 이내 발송·로젠택배. 후기 0 · 좋아요 52 · 문의 3",
                "C 디스커버리 사파리 다운 DMDJ59056: 349,000원 → 51% → 171,010원. 후기 5.0(15) · 좋아요 485 · 누적판매 200개 이상 · 무료반품 · 12/5 도착보장",
                "결제 혜택: 토스페이×삼성카드 무배당발 10만↑ 8,000원, 카카오페이×페이머니 20만↑ 1만5,000원·30만↑ 1만원, 토스페이×계좌 25만↑ 1만5,000원, 무신사페이×하나카드 무배당발 20만↑ 1만6,000원",
                "계산 예시: 눕시 419,000 - 15,000 = 404,000원 / 베르텍스 395,100 - 15,000 = 380,100원 (중복·한도는 결제창 확인)",
            ],
            "tips": "가격과 혜택은 2026년 12월 1일 09:00~09:20 KST에 무신사 상품 페이지에서 직접 확인한 값이며, 행사 종료·재고·쿠폰 조건에 따라 달라질 수 있습니다. 배송 도착 예정일은 결제 시점과 배송지에 따라 바뀝니다. 상품 이미지는 무신사 공식 상품 이미지입니다. 본 글은 쿠팡 파트너스 활동의 일환으로, 링크를 통한 구매 시 일정액의 수수료를 받습니다.",
        },
        "en": {
            "title": "Musinsa Mujinjang D-1: Two 400,000 Won Down Jackets Measured — Nuptse 419,000 vs Vertes 395,100",
            "summary": "Musinsa's Mujinjang 26 winter Black Friday ends at midnight on 2 December. As measured on the product pages on 1 December, The North Face 1996 Retro Nuptse NJ1DS75A is 419,000 won with no discount (4.7 from 9 reviews, 5 December delivery guarantee), Discovery Vertes goose-down DMDJ87066 falls 10% from 439,000 to 395,100 (arrives 3 December, no reviews yet) and the Discovery Safari down puffer falls 51% from 349,000 to 171,010 (5.0 from 15 reviews). The Nuptse uses recycled down at 80/20 with a stowable hood; the Vertes offers goose down and faster delivery. Payment benefits such as 15,000 won off above 200,000 with Kakao Pay are included in the comparison.",
            "description": EN,
            "tasteReview": [
                "Event: Musinsa Mujinjang 26 winter Black Friday ends 2 December at 24:00 (D-1 countdown on 1 December). Next-day items guarantee arrival on 5 December if paid before midnight tonight",
                "A The North Face NJ1DS75A 1996 Retro Nuptse: 419,000 won, no discount. 4.7 from 9 reviews, 443 likes, 55 questions, 100+ sold in a month, 20,000+ views. Recycled down 80/20, stowable hood, regular fit. Size 95(M) chest 115.6, front 57.8, back 64.8. CJ Logistics, one per person",
                "B Discovery Vertes goose down DMDJ87066: 439,000 to 395,100 (10%, coupon price), 2026 FW. Arrives 3 December, 99% probability, ships within three days, Logen. No reviews, 52 likes, 3 questions",
                "C Discovery Safari down DMDJ59056: 349,000 to 171,010 (51%). 5.0 from 15 reviews, 485 likes, 200+ sold in a month, free returns, 5 December guarantee",
                "Payment benefits: Toss Pay with Samsung card 8,000 off above 100,000 on next-day items; Kakao Pay with Pay Money 15,000 off above 200,000 and 10,000 above 300,000; Toss Pay with bank account 15,000 off above 250,000; Musinsa Pay with Hana card 16,000 off above 200,000",
                "Checkout examples: Nuptse 419,000 - 15,000 = 404,000; Vertes 395,100 - 15,000 = 380,100 (stacking and limits at checkout)",
            ],
            "tips": "Prices and benefits were read directly from Musinsa product pages between 09:00 and 09:20 KST on 1 December 2026 and can change with the event, stock and coupon conditions. Arrival dates depend on when you pay and where you ship. Product images are official Musinsa photography. This article is part of the Coupang Partners programme and may earn a commission on purchases through the links.",
        },
        "ja": {
            "title": "無尽蔵D-1、40万ウォン台ダウン2着を実測 — ヌプシ419,000ウォン vs ヴェルテス395,100ウォン",
            "summary": "ムシンサ「無尽蔵26 冬ブラックフライデー」は12月2日24時に終了する。12月1日の商品ページ実測で、ノースフェイス1996レトロヌプシNJ1DS75Aは419,000ウォン(割引なし・レビュー4.7/9件・12/5到着保証)、ディスカバリー・ヴェルテス・グースダウンDMDJ87066は439,000ウォンから10%引きの395,100ウォン(12/3到着・レビューなし)、ディスカバリー・サファリ・ダウンは349,000ウォンから51%引きの171,010ウォン(レビュー5.0/15件)。ヌプシはリサイクルダウン80/20に収納式フード、ヴェルテスはグースダウンと速い配送が強み。カカオペイ×ペイマネー20万ウォン以上1万5,000ウォン引きなどの決済特典まで計算して比較した。",
            "description": JA,
            "tasteReview": [
                "イベント: 無尽蔵26 冬ブラックフライデー、12月2日24時終了(12月1日カウントダウンD-1)。翌日発送対象は今夜0時までの決済で12月5日到着保証",
                "A ノースフェイスNJ1DS75A 1996レトロヌプシ: 419,000ウォン割引なし。レビュー4.7(9件)、いいね443、問い合わせ55、月間販売100着以上、閲覧2万回以上。リサイクルダウン(ダウン80・フェザー20)、襟収納フード、レギュラーフィット。95(M)胸幅115.6・前丈57.8・後丈64.8。CJ大韓通運、1人1着",
                "B ディスカバリー・ヴェルテス・グースダウンDMDJ87066: 439,000→10%→395,100ウォン(クーポン適用価格)、2026 FW。12月3日到着予定・到着確率99%・3営業日以内発送・ロゼン。レビュー0、いいね52、問い合わせ3",
                "C ディスカバリー・サファリ・ダウンDMDJ59056: 349,000→51%→171,010ウォン。レビュー5.0(15件)、いいね485、月間販売200着以上、無料返品、12月5日到着保証",
                "決済特典: トスペイ×サムスンカード翌日発送10万以上8,000ウォン、カカオペイ×ペイマネー20万以上1万5,000ウォン・30万以上1万ウォン、トスペイ×口座25万以上1万5,000ウォン、ムシンサペイ×ハナカード翌日発送20万以上1万6,000ウォン",
                "計算例: ヌプシ419,000-15,000=404,000ウォン / ヴェルテス395,100-15,000=380,100ウォン(重複・上限は決済画面で確認)",
            ],
            "tips": "価格と特典は2026年12月1日09:00〜09:20 KSTにムシンサ商品ページで直接確認した値で、イベント終了・在庫・クーポン条件により変わります。到着予定日は決済時点と配送先で変わります。商品画像はムシンサ公式の商品画像です。本記事はクーパンパートナーズ活動の一環で、リンク経由の購入時に手数料を受け取ります。",
        },
        "zh": {
            "title": "无신사无尽藏D-1，40万韩元级羽绒服实测——Nuptse 419,000韩元 vs Vertes 395,100韩元",
            "summary": "Musinsa无尽藏26冬季黑色星期五将于12月2日24时结束。12月1日商品页面实测：北面1996 Retro Nuptse NJ1DS75A为419,000韩元无折扣（评分4.7/9条、保障12月5日送达），Discovery Vertes鹅绒DMDJ87066由439,000韩元降10%至395,100韩元（12月3日到达、暂无评价），Discovery Safari羽绒由349,000韩元降51%至171,010韩元（评分5.0/15条）。Nuptse为再生羽绒80/20并带可收纳帽，Vertes主打鹅绒与更快配送。文中还计算了Kakao Pay满20万减1.5万韩元等支付优惠。",
            "description": ZH,
            "tasteReview": [
                "活动：Musinsa无尽藏26冬季黑五，12月2日24时结束（12月1日倒计时D-1）。次日达商品今晚0时前结算保障12月5日送达",
                "A 北面NJ1DS75A 1996 Retro Nuptse：419,000韩元无折扣。评分4.7（9条）、点赞443、咨询55、近一月销量100件以上、浏览2万次以上。再生羽绒（绒80·羽20）、可收纳帽、常规版型。95(M)胸宽115.6·前长57.8·后长64.8。CJ大韩通运，每人限1件",
                "B Discovery Vertes鹅绒DMDJ87066：439,000→10%→395,100韩元（优惠券价），2026秋冬。12月3日到达、概率99%、三日内发货、Logen。无评价、点赞52、咨询3",
                "C Discovery Safari羽绒DMDJ59056：349,000→51%→171,010韩元。评分5.0（15条）、点赞485、近一月销量200件以上、免费退货、保障12月5日送达",
                "支付优惠：Toss Pay配三星卡次日达满10万减8,000；Kakao Pay配Pay Money满20万减1.5万、满30万减1万；Toss Pay配账户满25万减1.5万；Musinsa Pay配Hana卡次日达满20万减1.6万",
                "结算示例：Nuptse 419,000-15,000=404,000韩元；Vertes 395,100-15,000=380,100韩元（叠加与上限以结算页为准）",
            ],
            "tips": "价格与优惠为2026年12月1日09:00至09:20（KST）在Musinsa商品页面直接读取，可能因活动结束、库存与优惠券条件变化。到达日期取决于结算时间与配送地址。商品图片为Musinsa官方图片。本文属Coupang Partners活动，通过链接购买时我们会获得少量佣金。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
