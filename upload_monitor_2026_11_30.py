#!/usr/bin/env python3
"""트랙2 — 2026-11-30(월) 마감 고단가 A vs B: 삼성 오디세이 OLED G9 G93SD vs LG 울트라기어 45GX950B.

실측 근거 (2026-11-30 08:35~09:10 KST, 삼성닷컴·LGE.COM·쿠팡 화면 직접 확인)
 - 삼성닷컴 LS49DG930SKXKR: 기준가 1,700,000 → 혜택가 1,539,000 → 쿠폰 -70,000 = 1,469,000
   → 삼성카드 7%(50만↑) -102,830 = 최대 혜택가 1,366,170원. 12개월 무이자 월 113,847원,
   멤버십 1,469P, 12/02부터 순차배송, 평점 4.8(168). 5120×1440 32:9, 240Hz, 0.03ms,
   110PPI, HDMI 2.1·Micro HDMI·DP·USB-C, PIP/PBP, 두께 4.5mm, 3년 OLED 무상보증, 구독 월 42,680원.
 - 삼성 기획전: '모니터 Samsung Week' 2026.11.01~2026.11.30, G-STAR 게이밍 모니터 단독 혜택
   (구글 기프트카드 5만원권 선착순 100명, 콜 오브 듀티 MW4 볼트 에디션), 오디세이 구매 사은품 10.16~11.30.
 - LGE.COM 45GX950B(modelId MD10847826): 2,550,000 → 앱전용 블프 쿠폰팩 -230,000 = 2,320,000
   → 결제일 7% -162,400 = 최대 혜택가 2,157,600원. 현대카드M 특별 캐시백 최대 30만+30만 M포인트.
   배송 12/1~12/31 지정(15시 이전 결제 시 내일), 설치비 무료·폐가전 수거, 평점 5.0(31).
   45형(113cm) 5120×2160 21:9 800R, 275nits 표준·1,300nits 피크(HDR 1.5% APL), MLA+,
   DisplayHDR True Black 400, DCI-P3 98.5%, 1,500,000:1, 125PPI, 5K2K 165Hz / WFHD 330Hz 듀얼모드,
   0.03ms, DP 2.1(UHBR20)·HDMI 2.1×2·USB-C(PD 90W), 7W×2 스피커, AI 업스케일링, UL 트리플 인증.
 - LGE 블프 기획전: 10/29~11/30. 앱전용 6종 쿠폰팩 50/100/150/200/250/300만↑ → 5/10/15/20/23/27만,
   1주문 1장, 11/30까지 발급·사용. 카드 7% 결제일 할인 대상 신한·현대·KB국민·롯데·우리.
 - 쿠팡(11/30): 삼성 LS49DG930SKXKR 1,540,000원 / 방문설치 1,490,000원(1,629,000에서 8%).
   LG 45GX950B 2,560,000원(3,225,000에서 20%, 평점 5.0·3). LG 45GX950A-B 1,884,920원(12/11 도착).
 - 이미지: 공식 제품컷 7장(3:4 900×1200 정규화), AI 생성 0장.
"""
from brand_bf_common import publish, q

SLUG = "ultrawide-oled-monitor-samsung-odyssey-g9-g93sd-vs-lg-ultragear-45gx950b-2026-11-30"
SB = "/images/products/mo-1130-sb-front.jpg"
LG = "/images/products/mo-1130-lg-front.jpg"
SB2 = "/images/products/mo-1130-sb-back.jpg"
LG2 = "/images/products/mo-1130-lg-back.jpg"
SB3 = "/images/products/mo-1130-sb-dim.jpg"
LG3 = "/images/products/mo-1130-lg-curve.jpg"
SB4 = "/images/products/mo-1130-sb-qhd.jpg"

KO = """울트라와이드 OLED 모니터가 100만원대에 들어왔다. 49인치 32:9와 45인치 21:9, 화면 가로 픽셀이 둘 다 5,120인 두 제품의 오늘 최저가 차이는 79만원이다. 같은 기간에 팔리는 같은 급 제품인데, 무엇이 이 차이를 만드는지 삼성닷컴과 LGE.COM, 쿠팡 화면에서 직접 읽었다.

마감은 오늘 밤이다. 삼성위크는 11월 30일, LG 블랙프라이데이도 11월 30일에 끝난다. 11월 30일(월) 오전에 확인한 숫자로 정리했다.

1. 오늘 밤이 마지막이다
삼성닷컴의 '모니터 Samsung Week' 기획전 기간은 2026년 11월 1일부터 11월 30일까지다. 오디세이 게이밍 모니터 구매 사은품 이벤트도 10월 16일부터 11월 30일까지다. 삼성카드 결제일 할인도 이 행사에 묶여 있다.
LGE.COM의 '블랙프라이데이 with 코리아 그랜드 페스티벌'은 10월 29일 시작해 11월 30일 끝난다. 앱 전용 쿠폰 6종은 11월 30일까지 발급·사용해야 하고, 기간이 끝나면 다시 발급되지 않는다.
참고로 쿠팡의 가전·디지털 블랙프라이데이는 11월 29일에 끝났다. 쿠팡 가격은 행사가가 아니라 지금 걸려 있는 판매가다.

2. 같은 5,120, 79만원 차이
삼성 오디세이 OLED G9 G93SD(LS49DG930SKXKR, 124.3cm)의 기준가는 1,700,000원이다. 삼성닷컴에서 혜택가 1,539,000원에 쿠폰 7만원을 적용하면 1,469,000원, 여기에 삼성카드 7% 결제일 할인 102,830원을 더하면 최대 혜택가 1,366,170원이 된다. 50만원 이상 결제 조건을 채워야 나오는 숫자다.
LG 울트라기어 evo AI 올레드 게이밍모니터 45GX950B(113cm)의 판매가는 2,550,000원이다. LGE.COM 앱 전용 블랙프라이데이 쿠폰 23만원을 적용하면 2,320,000원, 결제일 7% 할인 162,400원까지 반영하면 최대 혜택가 2,157,600원이다.
쿠팡은 계산이 다르다. 삼성 G93SD는 1,540,000원에 올라 있고, 방문설치 상품은 1,629,000원에서 8% 내린 1,490,000원이다. LG 45GX950B는 3,225,000원에서 20% 내린 2,560,000원이다.
정리하면 이렇다. 공식몰 최대 혜택가 기준으로 삼성 1,366,170원, LG 2,157,600원으로 차이는 791,430원이다. 쿠팡 기준으로는 1,490,000원과 2,560,000원으로 벌어진다. 이 차이를 만드는 건 해상도와 곡률, 밝기다.

3. 화면 비율이 다르다 — 32:9와 21:9
삼성 G93SD는 49인치 32:9, 5,120×1,440이다. 듀얼 QHD다. 27인치 QHD 모니터 두 대를 붙여 놓은 것과 같은 구성이다. 110PPI, 두께 4.5mm, PIP와 PBP를 지원해 화면을 나눠 쓰거나 다른 기기 두 대를 동시에 띄울 수 있다.
LG 45GX950B는 45인치 21:9, 5,120×2,160이다. 세로 픽셀이 720개 더 많다. 제조사 설명대로 4K UHD보다 약 33% 픽셀이 많고, 16:9 화면보다 약 34% 넓다. 125PPI로 삼성보다 인치당 픽셀이 많아 문서 글자가 더 매끄럽다. 곡률은 800R이다.
무엇을 사는지가 갈린다. 32:9는 옆으로 끝까지 채우는 몰입감이 강하고, 21:9는 세로가 높아 문서·코드·영상 편집에서 위아래로 보이는 정보가 많다. 가로 픽셀은 같고 세로가 다르다.

4. 주사율은 삼성이 앞서고, LG는 모드를 나눴다
삼성 G93SD는 240Hz, 응답속도 0.03ms(GtG)다. HDMI 2.1과 디스플레이포트에서 QHD 기준 240Hz를 낸다. G-Sync 호환과 AMD 프리싱크 프리미엄 프로를 지원한다.
LG 45GX950B는 듀얼 모드다. 5K2K에서는 165Hz, WFHD로 낮추면 330Hz까지 올라간다. 응답속도는 0.03ms(GtG)로 같다. 고해상도 RPG는 5K2K로, FPS·레이싱은 330Hz로 바꿔 쓰는 방식이다. 모드를 바꾸려면 모니터 설정과 그래픽카드 설정을 함께 봐야 한다.
경쟁 게임 위주라면 330Hz 모드가 있는 LG, 한 화면에서 작업과 게임을 같이 하면서 240Hz를 상시로 쓰고 싶다면 삼성이 맞다.

5. 밝기와 색, 눈 편안함
LG 45GX950B는 마이크로 렌즈 어레이+(MLA+)를 넣어 표준 밝기 275니트, 최대 피크 밝기 1,300니트(HDR 1.5% APL)를 낸다. DisplayHDR 트루 블랙 400, DCI-P3 98.5%, 명암비 1,500,000:1이다. 저반사 안티 글레어 패널에 UL의 플리커 프리·불편한 눈부심 감소·저블루라이트 인증을 받았다.
삼성 G93SD는 글레어 프리 처리를 강조한다. 기존 반사 방지 필름보다 54% 더 매트한 화면이라고 제조사는 설명한다. OLED 세이프가드로 표면 온도를 예측해 밝기를 조절하고, 로고와 작업 표시줄을 인식해 번인을 줄이며, 10분간 입력이 없으면 화면을 어둡게 한다.
OLED 모니터는 밝기보다 화면을 오래 켜 두는 환경이 문제다. 문서 작업을 하루 종일 하는 사람이라면 두 회사의 번인 대책과 보증 조건을 먼저 봐야 한다. 삼성은 이 제품에 OLED 3년 무상보증을 내걸고 있다. LG는 무상보증 기간과 올레드케어 적용 여부를 구매 전에 확인하는 편이 좋다.

6. 연결과 설치
LG 45GX950B는 DP 2.1(UHBR 20), HDMI 2.1 두 개, USB-C(PD 90W)를 갖췄다. 케이블이 기본 포함되고, 전문기사가 설치하며 폐가전은 무료로 수거한다. 배송일은 12월 1일부터 12월 31일 사이에서 지정할 수 있고, 오후 3시 이전에 결제하면 다음 날 배송된다.
삼성 G93SD는 HDMI 2.1, 마이크로 HDMI, 디스플레이포트, USB-C 업스트림·다운스트림을 지원한다. 삼성카드 12개월 무이자 할부가 붙고 월 113,847원이다. 배송은 12월 2일부터 순차적으로 나간다.
삼성은 구독도 있다. 이 모델의 구독료는 월 42,680원이다. 구독은 계약 기간이 끝나야 소유권이 넘어오고 중도 해지 시 위약금이 붙는다. 3년 넘게 쓰고 소모품·수리를 묶고 싶다면 계산해 볼 만하다.

7. 사기 전에 확인할 다섯 가지
첫째, 쿠폰 조건이다. LG 앱 전용 쿠폰은 6종이고 한 주문에 한 장만 쓸 수 있다. 23만원 쿠폰은 250만원 이상 결제에 붙는다. 앱에서 미리 받아야 하고, 예산이 소진되면 기간 중이라도 끝날 수 있다.
둘째, 카드 조건이다. 삼성카드 7%는 50만원 이상 결제와 월 누적 100만원 한도가 붙는다. LG 7% 할인은 신한·현대·KB국민·롯데·우리카드다. 두 숫자 모두 '최대 혜택가'이지 결제 화면에 바로 찍히는 금액이 아니다.
셋째, 그래픽카드다. 5,120×1,440 240Hz도, 5K2K 165Hz도 케이블과 GPU가 받쳐 줘야 한다. DP 2.1 케이블과 그래픽카드 조합을 먼저 확인해야 한다.
넷째, 책상이다. 49인치 32:9는 폭이 넓고, 45인치 21:9는 세로가 높다. 곡률 800R은 눈에서 일정 거리를 두고 봐야 편하다. 책상 깊이와 모니터암 사용 여부를 먼저 재 보는 게 좋다.
다섯째, 보증이다. OLED는 번인과 픽셀 불량 기준이 제품마다 다르다. 삼성은 6개월 이내 광점 0개·암점 5개 초과 시 패널 교체 기준을 안내한다. LG는 모델별 보증과 올레드케어 조건을 확인해야 한다.

8. 정리
오늘 밤 기준으로 삼성 오디세이 OLED G9 G93SD는 삼성닷컴 최대 혜택가 1,366,170원, LG 울트라기어 45GX950B는 LGE.COM 최대 혜택가 2,157,600원이다. 791,430원 차이다.
세로 픽셀과 밝기, 화면 비율이 필요하면 LG, 가로로 넓은 화면과 240Hz, 낮은 가격이면 삼성이다. 두 행사 모두 오늘 밤 끝나고, 쿠팡 가격은 별도다.

한 줄 정리
삼성 오디세이 OLED G9 G93SD 1,366,170원(삼성닷컴 최대 혜택가) vs LG 울트라기어 45GX950B 2,157,600원(LGE.COM 최대 혜택가). 차이는 791,430원. 삼성은 32:9 5,120×1,440 240Hz, LG는 21:9 5,120×2,160 165Hz·WFHD 330Hz 듀얼 모드다. 두 행사 모두 11월 30일 마감이다."""

EN = """Ultrawide OLED monitors have reached the million-won range in Korea. A 49-inch 32:9 and a 45-inch 21:9 model, both 5,120 pixels wide, differ by 790,000 won at today's best prices. Those are the numbers read directly from Samsung.com, LGE.COM and Coupang on the morning of 30 November.

Tonight is the deadline. Samsung Week ends on 30 November, and so does LG's Black Friday. These are Monday morning prices.

1. Tonight is the last night
Samsung.com's Monitor Samsung Week runs from 1 to 30 November, and its Odyssey gaming monitor gift event runs from 16 October to 30 November. The Samsung Card statement discount belongs to the same event.
LGE.COM's Black Friday with Korea Grand Festival started on 29 October and ends on 30 November. The six app-only coupons must be issued and used by the 30th and are not reissued afterwards.
For reference, Coupang's appliance and digital Black Friday ended on 29 November, so Coupang prices here are current listings, not event prices.

2. Same 5,120 width, a 790,000 won gap
Samsung's Odyssey OLED G9 G93SD (LS49DG930SKXKR, 124.3cm) lists at 1,700,000 won. Samsung.com shows a benefit price of 1,539,000 won, a 70,000 won coupon takes it to 1,469,000, and a 7% Samsung Card statement discount of 102,830 won brings the maximum benefit price to 1,366,170 won. That requires a payment of at least 500,000 won.
LG's UltraGear evo AI OLED gaming monitor 45GX950B (113cm) sells for 2,550,000 won. The 230,000 won app-only Black Friday coupon takes it to 2,320,000, and a 7% statement discount of 162,400 brings the maximum benefit price to 2,157,600 won.
Coupang works differently. The Samsung G93SD sits at 1,540,000 won, with a visit-installation listing at 1,490,000, 8% off 1,629,000. The LG 45GX950B is 2,560,000 won, 20% off 3,225,000.
So at official-store maximum benefit prices the gap is 1,366,170 against 2,157,600, or 791,430 won. On Coupang it widens: 1,490,000 against 2,560,000. Resolution, curvature and brightness account for it.

3. Different shapes: 32:9 and 21:9
The Samsung G93SD is a 49-inch 32:9 panel at 5,120 by 1,440, effectively two 27-inch QHD monitors side by side. It runs 110PPI, is 4.5mm thick, and supports picture-in-picture and picture-by-picture for two sources.
The LG 45GX950B is a 45-inch 21:9 at 5,120 by 2,160, with 720 more vertical pixels. LG says that is about 33% more pixels than 4K UHD and about 34% wider than 16:9. At 125PPI, text is finer than on the Samsung. The curve is 800R.
What you buy differs: 32:9 fills your peripheral vision horizontally, while 21:9 gives more vertical information for documents, code and video editing. Same width, different height.

4. Samsung leads on refresh; LG splits it into modes
The Samsung G93SD runs 240Hz at 5,120 by 1,440 with a 0.03ms GtG response, over HDMI 2.1 or DisplayPort, with G-Sync compatibility and FreeSync Premium Pro.
The LG 45GX950B has two modes: 165Hz at 5K2K, or 330Hz when dropped to WFHD. Response is also 0.03ms. You switch modes for open-world RPGs versus FPS and racing titles, and both the monitor and the GPU settings must match.
If competitive shooters are the priority, the 330Hz option is LG's advantage. For a single screen that handles work at 240Hz all day, Samsung answers.

5. Brightness, colour and eye comfort
LG's 45GX950B uses micro lens array plus (MLA+) for 275 nits typical and 1,300 nits peak at HDR 1.5% APL, with DisplayHDR True Black 400, DCI-P3 98.5% and a 1,500,000:1 contrast ratio. It carries UL certifications for flicker-free, discomfort glare-free and low blue light.
Samsung emphasises its glare-free treatment, which the company says is 54% more matte than a conventional anti-reflection film. OLED Safeguard predicts surface temperature to adjust brightness, detects logos and taskbars to limit burn-in, and dims the screen after ten minutes of no input.
For OLED monitors the real risk is a screen that stays on all day. If you work on documents from morning to night, read the burn-in policy and warranty first. Samsung puts a three-year OLED warranty on this model; with LG, confirm the warranty and OLED Care terms before ordering.

6. Ports and installation
The LG has DisplayPort 2.1 at UHBR 20, two HDMI 2.1 ports and USB-C with 90W power delivery, cables included, professional installation and free removal of your old appliance. Delivery can be scheduled between 1 and 31 December, or next day for orders before 3 p.m.
The Samsung has HDMI 2.1, micro HDMI, DisplayPort and USB-C upstream and downstream, with 12 months interest-free on Samsung Card at 113,847 won a month. Shipping starts on 2 December.
Samsung also offers a subscription at 42,680 won a month, where ownership transfers at the end of the term and early cancellation carries a penalty. Three years or more with parts and repairs bundled can make the maths work.

7. Five checks before you buy
First, coupons. LG's app pack has six coupons and one applies per order; the 230,000 won coupon needs a 2.5 million won basket. You must claim it in the app, and it can end early if the budget runs out.
Second, cards. Samsung's 7% requires a 500,000 won payment with a monthly cap of 1 million won in discounts. LG's 7% covers Shinhan, Hyundai, KB Kookmin, Lotte and Woori cards. Both headline figures are maximum benefit prices, not what appears at checkout.
Third, the GPU. Neither 240Hz at 5,120 by 1,440 nor 165Hz at 5K2K runs without the right cable and graphics card. Check the DP 2.1 path before buying.
Fourth, the desk. The 49-inch is wide, the 45-inch is tall, and an 800R curve wants distance. Measure desk depth and decide whether you will use a monitor arm.
Fifth, warranty. OLED burn-in and dead-pixel policies differ. Samsung publishes a panel replacement standard within six months for zero bright and more than five dark sub-pixels; with LG, check the model's warranty and OLED Care coverage.

8. Bottom line
Tonight the Samsung Odyssey OLED G9 G93SD is 1,366,170 won at Samsung.com and the LG UltraGear 45GX950B is 2,157,600 won at LGE.COM, a gap of 791,430 won.
Take LG for vertical pixels, brightness and the 21:9 shape; take Samsung for width, 240Hz and a lower price. Both events end tonight, and Coupang prices are separate.

One line
Samsung Odyssey OLED G9 G93SD at 1,366,170 won (Samsung.com maximum benefit) against LG UltraGear 45GX950B at 2,157,600 won (LGE.COM maximum benefit), 791,430 won apart. Samsung is 32:9 5,120 by 1,440 at 240Hz; LG is 21:9 5,120 by 2,160 at 165Hz or WFHD at 330Hz. Both events end on 30 November."""

JA = """ウルトラワイドOLEDモニターが100万ウォン台に入った。49インチ32:9と45インチ21:9、横の画素数がどちらも5,120の2機種の今日の最安値差は79万ウォンだ。同じ時期に売られる同クラスの製品で、何がこの差を生むのかをサムスンドットコム、LGE.COM、쿠팡の画面で直接読んだ。

締切は今夜だ。サムスンウィークは11月30日、LGのブラックフライデーも11月30日に終わる。11月30日（月）午前に確認した数字で整理した。

1. 今夜が最後
サムスンドットコムの「モニター Samsung Week」は2026年11月1日から11月30日まで。オデッセイの購入特典イベントも10月16日から11月30日までだ。サムスンカードの請求割引もこの行事に含まれる。
LGE.COMの「ブラックフライデー with コリア・グランド・フェスティバル」は10月29日開始で11月30日終了。アプリ専用クーポン6種は11月30日までに発行・使用が必要で、期間後は再発行されない。
参考までに、쿠팡の家電・デジタルのブラックフライデーは11月29日に終了した。쿠팡の価格は行事価格ではなく現在の販売価格だ。

2. 同じ5,120で79万ウォンの差
サムスン オデッセイOLED G9 G93SD（LS49DG930SKXKR、124.3cm）の基準価格は1,700,000ウォン。サムスンドットコムの特典価1,539,000ウォンから7万ウォンクーポンで1,469,000ウォン、サムスンカード7%の請求割引102,830ウォンを加えると最大特典価1,366,170ウォンだ。50万ウォン以上の決済が条件になる。
LGウルトラギア evo AI OLEDゲーミングモニター45GX950B（113cm）の販売価格は2,550,000ウォン。LGE.COMのアプリ専用ブラックフライデークーポン23万ウォンで2,320,000ウォン、請求7%割引162,400ウォンで最大特典価2,157,600ウォンになる。
쿠팡は計算が違う。サムスンG93SDは1,540,000ウォン、訪問設置品は1,629,000ウォンから8%引きの1,490,000ウォン。LG 45GX950Bは3,225,000ウォンから20%引きの2,560,000ウォンだ。
整理すると、公式モールの最大特典価でサムスン1,366,170ウォン、LG 2,157,600ウォンで差は791,430ウォン。쿠팡では1,490,000ウォンと2,560,000ウォンに開く。この差を生むのは解像度と曲率、明るさだ。

3. 画面比率が違う — 32:9と21:9
サムスンG93SDは49インチ32:9、5,120×1,440のデュアルQHD。27インチQHD2台を並べた構成と同じで、110PPI、厚さ4.5mm、PIPとPBPに対応し2台の機器を同時に出せる。
LG 45GX950Bは45インチ21:9、5,120×2,160。縦の画素数が720多い。メーカーの説明どおり4K UHDより約33%画素数が多く、16:9より約34%広い。125PPIでサムスンより文字が滑らかだ。曲率は800R。
何を買うかが分かれる。32:9は横いっぱいに広がる没入感、21:9は縦が高く文書・コード・動画編集で上下の情報が多い。横は同じで縦が違う。

4. リフレッシュレートはサムスン、LGはモードを分けた
サムスンG93SDは240Hz、応答0.03ms（GtG）。HDMI 2.1とDisplayPortでQHD 240Hzを出し、G-SYNC互換とFreeSync Premium Proに対応する。
LG 45GX950Bはデュアルモード。5K2Kで165Hz、WFHDに落とすと330Hzまで上がる。応答は同じ0.03ms。高解像度RPGは5K2K、FPS・レースは330Hzと切り替える方式で、モニターとGPU両方の設定を合わせる必要がある。
競技系のゲーム中心なら330HzのあるLG、1画面で作業とゲームを両立し240Hzを常用したいならサムスンが合う。

5. 明るさと色、目の快適さ
LG 45GX950Bはマイクロレンズアレイ＋（MLA+）で標準275ニット、最大ピーク1,300ニット（HDR 1.5% APL）。DisplayHDR True Black 400、DCI-P3 98.5%、コントラスト1,500,000:1。低反射アンチグレアにULのフリッカーフリー・不快な眩しさ低減・低ブルーライト認証を備える。
サムスンG93SDはグレアフリー処理を強調する。従来の反射防止フィルムより54%マットだと説明する。OLEDセーフガードで表面温度を予測して明るさを調整し、ロゴとタスクバーを認識して焼き付きを抑え、10分入力がなければ画面を暗くする。
OLEDモニターは明るさより「つけっぱなし」が問題だ。一日中文書作業をするなら、まず焼き付き対策と保証条件を見るべきだ。サムスンはこの製品にOLED3年無償保証を付けている。LGは無償保証期間とOLEDケアの適用可否を購入前に確認したい。

6. 接続と設置
LG 45GX950BはDP 2.1（UHBR 20）、HDMI 2.1が2つ、USB-C（PD 90W）。ケーブル同梱、専門技師の設置、廃家電の無料回収付き。配送は12月1日から31日で指定でき、午後3時までの決済で翌日配送。
サムスンG93SDはHDMI 2.1、マイクロHDMI、DisplayPort、USB-Cのアップストリーム・ダウンストリーム。サムスンカード12か月無利子で月113,847ウォン。配送は12月2日から順次。
サムスンはサブスクもある。このモデルは月42,680ウォン。契約期間終了で所有権が移り、中途解約は違約金が付く。3年以上使い消耗品と修理をまとめたいなら検討の余地がある。

7. 買う前に確認する5つ
第一にクーポン条件。LGのアプリ専用クーポンは6種で1注文1枚。23万ウォンクーポンは250万ウォン以上の決済が条件だ。アプリで事前取得が必要で、予算が尽きれば期間中でも終了する。
第二にカード条件。サムスンカード7%は50万ウォン以上の決済と月間累計100万ウォンの限度がある。LGの7%は新韓・現代・KB国民・ロッテ・ウリカードだ。どちらも「最大特典価」で、決済画面にそのまま出る金額ではない。
第三にGPU。5,120×1,440の240Hzも5K2Kの165Hzも、ケーブルとGPUが対応して初めて出る。DP 2.1ケーブルとグラフィックカードの組み合わせを先に確認したい。
第四にデスク。49インチ32:9は幅が広く、45インチ21:9は縦が高い。800Rの曲率は距離を取って見る方が楽だ。デスクの奥行きとモニターアームの可否を先に測る。
第五に保証。OLEDは焼き付きと画素不良の基準が製品ごとに違う。サムスンは6か月以内に輝点0・暗点5超でパネル交換基準を案内する。LGはモデル別の保証とOLEDケア条件を確認したい。

8. まとめ
今夜時点でサムスン オデッセイOLED G9 G93SDはサムスンドットコム最大特典価1,366,170ウォン、LGウルトラギア45GX950BはLGE.COM最大特典価2,157,600ウォン。差は791,430ウォンだ。
縦の画素と明るさ、画面比率ならLG、横に広い画面と240Hz、価格ならサムスン。両方の行事は今夜終わり、쿠팡価格は別だ。

一言まとめ
サムスン オデッセイOLED G9 G93SD 1,366,170ウォン（サムスンドットコム最大特典価）対LGウルトラギア45GX950B 2,157,600ウォン（LGE.COM最大特典価）、差は791,430ウォン。サムスンは32:9 5,120×1,440 240Hz、LGは21:9 5,120×2,160 165Hz・WFHD 330Hzのデュアルモード。両方11月30日締切。"""

ZH = """超宽屏OLED显示器已进入百万韩元区间。49英寸32:9与45英寸21:9，两者横向像素都是5,120，今日最低价相差79万韩元。同样时期、同一档位的两款产品，差价来自哪里，以下数字来自三星官网、LGE.COM与쿠팡页面。

今晚是最后期限。三星周结束于11月30日，LG黑色星期五同样11月30日结束。以下为11月30日（周一）上午确认的数值。

1. 今晚是最后机会
三星官网的“显示器 Samsung Week”活动期为2026年11月1日至11月30日，Odyssey游戏显示器赠品活动为10月16日至11月30日，三星卡账单折扣也属于该活动。
LGE.COM“黑色星期五 with 韩国大庆典”从10月29日开始、11月30日结束。应用专用六种优惠券须在30日前领取并使用，过期不再补发。
另外，쿠팡的家电与数码黑色星期五已于11月29日结束，因此쿠팡价格是当前售价，不是活动价。

2. 同样5,120，相差79万
三星Odyssey OLED G9 G93SD（LS49DG930SKXKR，124.3cm）标准价1,700,000韩元。三星官网优惠价1,539,000韩元，再减7万韩元优惠券为1,469,000韩元，加上三星卡7%账单折扣102,830韩元，最大优惠价1,366,170韩元。需满足50万韩元以上支付条件。
LG UltraGear evo AI OLED游戏显示器45GX950B（113cm）售价2,550,000韩元。使用LGE.COM应用专用黑色星期五23万韩元优惠券后为2,320,000韩元，再减7%账单折扣162,400韩元，最大优惠价2,157,600韩元。
쿠팡的算法不同。三星G93SD标价1,540,000韩元，上门安装款从1,629,000韩元降8%至1,490,000韩元。LG 45GX950B从3,225,000韩元降20%至2,560,000韩元。
结论：官方商城最大优惠价为三星1,366,170韩元、LG 2,157,600韩元，相差791,430韩元；在쿠팡则是1,490,000韩元与2,560,000韩元。差距来自分辨率、曲率与亮度。

3. 比例不同——32:9与21:9
三星G93SD为49英寸32:9、5,120×1,440的双QHD，相当于两台27英寸QHD拼接。110PPI，厚度4.5mm，支持PIP与PBP，可同时显示两台设备。
LG 45GX950B为45英寸21:9、5,120×2,160，纵向多720像素。厂方称比4K UHD多约33%像素、比16:9宽约34%。125PPI使文字比三星更细腻，曲率800R。
买点不同：32:9横向铺满带来沉浸感，21:9纵向更高，适合文档、代码与视频剪辑。横向相同，纵向不同。

4. 刷新率三星领先，LG分成两种模式
三星G93SD为240Hz，响应0.03ms（GtG），通过HDMI 2.1与DisplayPort输出QHD 240Hz，支持G-SYNC兼容与FreeSync Premium Pro。
LG 45GX950B为双模式：5K2K下165Hz，切换至WFHD可升至330Hz，响应同为0.03ms。高分辨率RPG用5K2K，FPS与竞速用330Hz，切换时显示器和显卡设置都要对应。
以竞技游戏为主，330Hz的LG更有优势；要一块屏幕全天候以240Hz兼顾工作与游戏，三星更合适。

5. 亮度、色彩与护眼
LG 45GX950B采用微透镜阵列（MLA+），标准亮度275尼特、峰值1,300尼特（HDR 1.5% APL），DisplayHDR True Black 400、DCI-P3 98.5%、对比度1,500,000:1，并获得UL无频闪、低不适眩光、低蓝光认证。
三星G93SD强调防眩处理，厂方称比传统防反射膜更哑光54%。OLED Safeguard可预测表面温度调节亮度，识别标志与任务栏以减少烙印，十分钟无输入则自动变暗。
OLED真正的风险是长时间常亮。若整天处理文档，应先看烙印对策与保修条款。三星为该机型提供OLED三年免费保修；LG则需在购买前确认保修期与OLED Care适用范围。

6. 接口与安装
LG 45GX950B配备DP 2.1（UHBR 20）、两个HDMI 2.1与USB-C（PD 90W），线材随附，专业技师安装并免费回收旧家电。配送可在12月1日至31日之间指定，下午3点前付款次日送达。
三星G93SD配备HDMI 2.1、微型HDMI、DisplayPort与USB-C上行、下行，三星卡12个月免息，月付113,847韩元，12月2日起依次配送。
三星还提供订阅，该机型月付42,680韩元，合同期满才转移所有权，提前解约需付违约金。若打算使用三年以上并捆绑耗材与维修，可以算一算。

7. 购买前五项确认
第一，优惠券条件。LG应用专用券共六种，每单只能用一张，23万韩元券需满250万韩元。必须在应用内提前领取，预算用尽可能提前结束。
第二，银行卡条件。三星卡7%需支付50万韩元以上，每月累计折扣上限100万韩元；LG的7%适用于新韩、现代、KB国民、乐天、友利卡。两个数字都是“最大优惠价”，并非结算页直接显示。
第三，显卡。5,120×1,440 240Hz与5K2K 165Hz都需要线材与显卡支持，先确认DP 2.1与显卡组合。
第四，桌面。49英寸更宽、45英寸更高，800R曲率需要观看距离。先量桌面深度并考虑是否使用显示器支架。
第五，保修。OLED的烙印与坏点标准各不相同。三星公布六个月内亮点0、暗点超过5的换屏标准；LG需确认该型号的保修与OLED Care条款。

8. 结论
今晚三星Odyssey OLED G9 G93SD在三星官网为1,366,170韩元，LG UltraGear 45GX950B在LGE.COM为2,157,600韩元，相差791,430韩元。
需要纵向像素、亮度与21:9选LG；需要横向宽度、240Hz与更低价格选三星。两个活动今晚结束，쿠팡价格另计。

一句话总结
三星Odyssey OLED G9 G93SD 1,366,170韩元（三星官网最大优惠价）对LG UltraGear 45GX950B 2,157,600韩元（LGE.COM最大优惠价），相差791,430韩元。三星为32:9 5,120×1,440 240Hz，LG为21:9 5,120×2,160 165Hz与WFHD 330Hz双模式。两场活动均于11月30日截止。"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "store": "삼성닷컴 · LGE.COM · 쿠팡",
    "priceKrw": 1366170,
    "releaseDate": "2026-11-30",
    "rating": 4.8,
    "imageUrl": SB,
    "images": [SB, LG, SB2, LG2, SB3, LG3, SB4],
    "affiliateUrl": q("49인치 울트라와이드 OLED 모니터"),
    "affiliatePlatform": "Coupang",
    "exampleItems": [
        {"name": "삼성 오디세이 OLED G9 G93SD DQHD 240Hz (LS49DG930SKXKR)", "brand": "Samsung", "priceKrw": 1366170, "imageUrl": SB,
         "url": q("삼성 오디세이 OLED G9 G93SD"), "category": "삼성닷컴 최대 혜택가 1,366,170원 · 11/30 마감"},
        {"name": "LG 울트라기어 evo AI 올레드 45GX950B (5K2K 165Hz)", "brand": "LG", "priceKrw": 2157600, "imageUrl": LG,
         "url": q("LG 울트라기어 45GX950B"), "category": "LG닷컴 최대 혜택가 2,157,600원 · 11/30 마감"},
        {"name": "삼성 오디세이 OLED G9 G93SD 쿠팡 방문설치", "brand": "Samsung", "priceKrw": 1490000, "imageUrl": SB2,
         "url": q("삼성 오디세이 G9 49인치 방문설치"), "category": "쿠팡 1,490,000원 · 1,629,000원에서 8%"},
        {"name": "LG 울트라기어 45GX950B 쿠팡", "brand": "LG", "priceKrw": 2560000, "imageUrl": LG2,
         "url": q("LG 울트라기어 45GX950B 쿠팡"), "category": "쿠팡 2,560,000원 · 3,225,000원에서 20%"},
        {"name": "삼성 오디세이 OLED G8 G81SF 32인치 4K 240Hz", "brand": "Samsung", "priceKrw": 1070000, "imageUrl": SB3,
         "url": q("삼성 오디세이 OLED G8 G81SF"), "category": "쿠팡 1,070,000원 · 16:9 대안"},
        {"name": "LG 울트라기어 39GX950B 39인치 5K2K", "brand": "LG", "priceKrw": 1850700, "imageUrl": LG3,
         "url": q("LG 울트라기어 39GX950B"), "category": "LG닷컴 최대 혜택가 1,850,700원 · 공간이 좁을 때"},
    ],
    "i18n": {
        "ko": {
            "title": "오늘 밤 끝나는 삼성위크·LG 블프 — 49인치 DQHD 137만 vs 45인치 5K2K 216만, 79만원 차이",
            "summary": "11월 30일 오전 삼성닷컴·LGE.COM·쿠팡에서 직접 읽은 값이다. 삼성 오디세이 OLED G9 G93SD(LS49DG930SKXKR)는 삼성닷컴 최대 혜택가 1,366,170원(기준가 1,700,000 → 쿠폰 -70,000 → 삼성카드 7% -102,830), 쿠팡 1,490,000원. LG 울트라기어 45GX950B는 LGE.COM 최대 혜택가 2,157,600원(2,550,000 → 앱쿠폰 -230,000 → 7% -162,400), 쿠팡 2,560,000원. 차이는 791,430원. 삼성은 32:9 5,120×1,440 240Hz, LG는 21:9 5,120×2,160 165Hz·WFHD 330Hz 듀얼 모드. 두 행사 모두 11월 30일 마감이다.",
            "description": KO,
            "tasteReview": [
                "삼성 G93SD: 기준가 1,700,000 → 혜택가 1,539,000 → 쿠폰 -70,000 → 1,469,000 → 삼성카드 7% -102,830 = 1,366,170원. 쿠팡 1,540,000(방문설치 1,490,000). 평점 4.8(168), 12/2부터 순차배송",
                "LG 45GX950B: 2,550,000 → 앱전용 쿠폰 -230,000 → 2,320,000 → 결제일 7% -162,400 = 2,157,600원. 쿠팡 2,560,000(3,225,000에서 20%). 평점 5.0(31), 12/1~12/31 배송 지정",
                "화면: 삼성 32:9 5,120×1,440(110PPI) / LG 21:9 5,120×2,160(125PPI, 800R, 4K UHD 대비 픽셀 33%↑)",
                "주사율: 삼성 240Hz·0.03ms / LG 5K2K 165Hz·WFHD 330Hz 듀얼모드·0.03ms",
                "밝기·포트: LG MLA+ 275/1,300니트·True Black 400·DCI-P3 98.5%·DP 2.1·HDMI 2.1×2·USB-C 90W / 삼성 글레어 프리(반사 54%↓)·OLED 세이프가드·HDMI 2.1·Micro HDMI·DP·USB-C",
                "기간: 삼성 '모니터 Samsung Week' 2026.11.01~11.30, LGE.COM 블프 10.29~11.30·앱쿠폰 11/30 소멸, 쿠팡 가전 블프 11/16~11/29 종료",
            ],
            "tips": "가격은 2026년 11월 30일 08:35~09:10 KST에 삼성닷컴·LGE.COM·쿠팡 상품 화면에서 직접 확인한 값입니다. 표시가는 카드·쿠폰을 반영한 최대 혜택가이며 실제 청구액은 결제 수단과 쿠폰 조건에 따라 달라집니다. 제품 이미지는 삼성닷컴·LGE.COM 공식 제품컷입니다. 이 글은 쿠팡 파트너스 활동의 일환으로 일정액의 수수료를 받을 수 있습니다.",
        },
        "en": {
            "title": "Samsung Week and LG Black Friday End Tonight: 49-inch DQHD at 1.37M vs 45-inch 5K2K at 2.16M, a 790,000 Won Gap",
            "summary": "Read from Samsung.com, LGE.COM and Coupang on the morning of 30 November. Samsung's Odyssey OLED G9 G93SD (LS49DG930SKXKR) is 1,366,170 won at Samsung.com after a 70,000 won coupon and a 7% Samsung Card discount of 102,830, and 1,490,000 won on Coupang. LG's UltraGear 45GX950B is 2,157,600 won at LGE.COM after a 230,000 won app coupon and 7% off, and 2,560,000 won on Coupang. The gap is 791,430 won. Samsung offers 32:9 5,120 by 1,440 at 240Hz; LG offers 21:9 5,120 by 2,160 at 165Hz or WFHD at 330Hz. Both events end on 30 November.",
            "description": EN,
            "tasteReview": [
                "Samsung G93SD: 1,700,000 list, 1,539,000 benefit price, minus 70,000 coupon to 1,469,000, minus 7% Samsung Card 102,830 to 1,366,170 won. Coupang 1,540,000 (1,490,000 with visit installation). Rating 4.8 (168), shipping from 2 December",
                "LG 45GX950B: 2,550,000, minus 230,000 app coupon to 2,320,000, minus 7% 162,400 to 2,157,600 won. Coupang 2,560,000 (20% off 3,225,000). Rating 5.0 (31), delivery schedulable 1 to 31 December",
                "Screen: Samsung 32:9 5,120 by 1,440 at 110PPI versus LG 21:9 5,120 by 2,160 at 125PPI, 800R curve, about 33% more pixels than 4K UHD",
                "Refresh: Samsung 240Hz and 0.03ms versus LG 165Hz at 5K2K or 330Hz at WFHD in dual mode, also 0.03ms",
                "Brightness and ports: LG MLA+ 275 nits typical and 1,300 peak, True Black 400, DCI-P3 98.5%, DP 2.1, two HDMI 2.1, USB-C 90W; Samsung glare-free at 54% more matte, OLED Safeguard, HDMI 2.1, micro HDMI, DP, USB-C",
                "Events: Samsung Monitor Samsung Week 1 to 30 November, LGE.COM Black Friday 29 October to 30 November with app coupons expiring on the 30th, Coupang appliance Black Friday over on 29 November",
            ],
            "tips": "Prices were read from the Samsung.com, LGE.COM and Coupang product pages between 08:35 and 09:10 KST on 30 November 2026. Displayed prices are maximum benefit prices that include card and coupon benefits; your bill depends on the payment method and coupon conditions. Product images are official Samsung.com and LGE.COM photography. This article is part of the Coupang Partners programme and may earn a commission.",
        },
        "ja": {
            "title": "今夜終わるサムスンウィークとLGブラックフライデー — 49インチDQHD 137万 vs 45インチ5K2K 216万、79万ウォンの差",
            "summary": "11月30日午前にサムスンドットコム・LGE.COM・쿠팡で直接読んだ価格。サムスン オデッセイOLED G9 G93SD（LS49DG930SKXKR）はサムスンドットコム最大特典価1,366,170ウォン（クーポン7万、サムスンカード7%の102,830を反映）、쿠팡1,490,000ウォン。LGウルトラギア45GX950BはLGE.COM最大特典価2,157,600ウォン（アプリクーポン23万、7%の162,400を反映）、쿠팡2,560,000ウォン。差は791,430ウォン。サムスンは32:9 5,120×1,440の240Hz、LGは21:9 5,120×2,160の165Hz、WFHDで330Hzのデュアルモード。両方11月30日締切。",
            "description": JA,
            "tasteReview": [
                "サムスンG93SD: 1,700,000 → 1,539,000 → クーポン-70,000 → 1,469,000 → サムスンカード7% -102,830 = 1,366,170ウォン。쿠팡1,540,000（訪問設置1,490,000）。評価4.8（168）、12月2日から順次配送",
                "LG 45GX950B: 2,550,000 → アプリクーポン-230,000 → 2,320,000 → 請求7% -162,400 = 2,157,600ウォン。쿠팡2,560,000（3,225,000の20%引き）。評価5.0（31）、12月1〜31日で配送指定",
                "画面: サムスン32:9 5,120×1,440（110PPI）対LG 21:9 5,120×2,160（125PPI、800R、4K UHD比で画素33%増）",
                "リフレッシュ: サムスン240Hz・0.03ms 対 LG 5K2K 165Hz・WFHD 330Hzのデュアルモード・0.03ms",
                "明るさ・端子: LG MLA+ 275/1,300ニット、True Black 400、DCI-P3 98.5%、DP 2.1、HDMI 2.1×2、USB-C 90W / サムスン グレアフリー（反射54%減）、OLEDセーフガード、HDMI 2.1、マイクロHDMI、DP、USB-C",
                "期間: サムスン「モニターSamsung Week」2026.11.01〜11.30、LGE.COMブラックフライデー10.29〜11.30・アプリクーポンは11/30失効、쿠팡家電は11/29終了",
            ],
            "tips": "価格は2026年11月30日08:35〜09:10 KSTにサムスンドットコム・LGE.COM・쿠팡の商品画面で確認した値です。表示価格はカードとクーポンを反映した最大特典価で、実際の請求額は支払い方法とクーポン条件で変わります。製品画像はサムスンドットコム・LGE.COMの公式カットです。本記事は쿠팡パートナーズの活動の一環として手数料を受け取ることがあります。",
        },
        "zh": {
            "title": "今晚结束的三星周与LG黑五——49英寸DQHD 137万 vs 45英寸5K2K 216万，相差79万",
            "summary": "11月30日上午在三星官网、LGE.COM与쿠팡直接读取的价格。三星Odyssey OLED G9 G93SD（LS49DG930SKXKR）三星官网最大优惠价1,366,170韩元（含7万优惠券与三星卡7%折扣102,830），쿠팡1,490,000韩元。LG UltraGear 45GX950B在LGE.COM为2,157,600韩元（含应用券23万与7%折扣162,400），쿠팡2,560,000韩元。相差791,430韩元。三星为32:9 5,120×1,440 240Hz，LG为21:9 5,120×2,160 165Hz与WFHD 330Hz双模式。两场活动均11月30日截止。",
            "description": ZH,
            "tasteReview": [
                "三星G93SD：1,700,000 → 1,539,000 → 减7万券 → 1,469,000 → 三星卡7%减102,830 = 1,366,170韩元。쿠팡1,540,000（上门安装1,490,000）。评分4.8（168），12月2日起依次配送",
                "LG 45GX950B：2,550,000 → 应用券减230,000 → 2,320,000 → 账单7%减162,400 = 2,157,600韩元。쿠팡2,560,000（3,225,000降20%）。评分5.0（31），可在12月1日至31日指定配送",
                "屏幕：三星32:9 5,120×1,440（110PPI）对LG 21:9 5,120×2,160（125PPI、800R、比4K UHD多约33%像素）",
                "刷新率：三星240Hz、0.03ms 对 LG 5K2K 165Hz、WFHD 330Hz双模式、0.03ms",
                "亮度与接口：LG MLA+ 275/1,300尼特、True Black 400、DCI-P3 98.5%、DP 2.1、HDMI 2.1×2、USB-C 90W；三星防眩（反射减少54%）、OLED Safeguard、HDMI 2.1、微型HDMI、DP、USB-C",
                "期间：三星“显示器 Samsung Week”2026.11.01至11.30，LGE.COM黑五10.29至11.30、应用券11/30失效，쿠팡家电黑五11/16至11/29已结束",
            ],
            "tips": "价格为2026年11月30日08:35至09:10 KST在三星官网、LGE.COM与쿠팡商品页面确认的数值。标示价为含卡与券的最大优惠价，实际账单取决于支付方式与券的条件。产品图片来自三星官网与LGE.COM官方图。本文为쿠팡合作伙伴活动的一部分，可能获得一定佣金。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
