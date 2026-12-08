#!/usr/bin/env python3
"""트랙2 — 2026-12-09(수) 12월 홈카페 에스프레소 머신 A vs B: 브레빌 BES876 vs 필립스 라떼고 5500 (4개국어).

실측 근거 (2026-12-09 08:2x~08:5x KST)
 - 브레빌 바리스타 익스프레스 임프레스 BES876 (breville.com/ko-kr/product/bes876): 공식 1,300,000원.
   SSG(브랜드관) 1,250,000원 — 즉시할인 50,000원, 2026.12.27까지, 12/11 도착 예정, 리뷰 4.9(147).
   다나와 실버 최저 1,250,000원(2026.12.08 갱신, 30몰) · 에누리 실버 최저 1,250,000원, 삼성카드 1,235,000원(2026.12.09 갱신).
   스펙: 반자동, 15bar/9bar, 1850W, 2L, 원두 250g, 25단 코니컬 버, 스마트 도징, 임프레스 탬핑 10kg·7도,
   54mm 포터필터 18g, PID 93도, 130도 스팀, 330x410x380mm, 11kg, 압력게이지, 2잔 동시.
 - 필립스 라떼고 5500 EP5547/93 (philips.co.kr): 20가지 핫·아이스 레시피, LatteGo 자동우유(0.26L, 10초 세척·식기세척기),
   세라믹 그라인더 12단, 15bar, 1.8L, 원두 275g, 8kg, 246x371x433mm, 1400W, TFT, 프로필 4+게스트,
   아쿠아클린 최대 5,000잔, 퀵스타트, 저소음 40% 감소(Quiet Mark), 2년 무상보증, 에너지 A등급.
   가격: SSG 베르수니코리아 999,000 → 949,950원(즉시할인 49,050원, 12/16 04:00까지, 12/14 도착),
   올리브영 1,028,500원, 에누리 최저 846,170원(2026.12.08, 무료배송), G마켓 862,200원+3,000원.
 - 드롱기 마그니피카 에보 ECAM290.31.SB (delonghi.com/ko-kr): 5 원터치(에스프레소·커피·롱·도피오+·스팀),
   15bar, 1450W, 1.8L, 250g, 13단, 수동 스팀완드, 9.44kg, 240x440x360mm, 컬러 아이콘 터치.
   가격: 다나와 최저 699,560원(2026.12.09 갱신), G마켓 769,500원(2026.12.07), 컬리 868,620원.
 - 브레빌 BES870: 공식 1,200,000원, 신세계몰 1,100,000원(2026.12.08), 30일 최저 846,000원(2026.11.28),
   다나와 블랙 1,140,000원(삼성카드, 12/08). 스펙: 18단, 1560W, 2L, 250g, 자동 도징, 스마트 탬핑 없음.
 - 이미지: 브레빌 공식 제품·연출컷 5장(assets.breville.com), 필립스 공식 제품컷 1장(images.philips.com),
   드롱기 공식 제품·연출컷 2장(dam.delonghi.com). AI 생성 0장.
"""
from brand_bf_common import publish, q

SLUG = "breville-bes876-vs-philips-lattego-5500-ep5547-espresso-machine-december-2026-12-09"
P = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object/public/post-images/"
C = P + "cf-1209-cover.jpg"
G1 = P + "cf-1209-breville-tamp.jpg"
G2 = P + "cf-1209-breville-side.jpg"
G3 = P + "cf-1209-breville-two.jpg"
G4 = P + "cf-1209-breville-black.jpg"
G5 = P + "cf-1209-philips.jpg"
G6 = P + "cf-1209-delonghi.jpg"
G7 = P + "cf-1209-delonghi-home.jpg"

KO = """커피 한 잔이 5천 원을 넘어간 지 오래다. 그래서 12월이 되면 홈카페를 다시 계산하는 사람이 늘어난다. 올해는 계산이 조금 달라졌다. 원두값과 우유값이 올랐고, 기계값도 올랐다. 30만 원대 전자동은 사라졌고, 반자동 대표 모델은 120만 원을 넘는다. 대신 12월 초에 카드 할인과 즉시할인이 겹치면서, 100만 원 안쪽에서 '어느 방식'을 고르느냐의 문제로 좁혀졌다.

그래서 오늘 아침 실제 결제 금액으로 두 대를 나란히 놓았다. 손으로 내리는 브레빌 바리스타 익스프레스 임프레스(BES876)와 버튼 하나로 끝나는 필립스 라떼고 5500(EP5547/93)이다. 정가 차이는 30만 원이지만, 지금 실제로 내는 돈은 그보다 좁다.

1. 오늘 실제로 내는 돈
- 브레빌 BES876 실버: 공식가 1,300,000원. SSG 브랜드관에서 5만 원 즉시할인으로 1,250,000원(12월 27일까지, 12월 11일 도착 예정, 리뷰 4.9/147건). 가격비교 최저도 1,250,000원으로 같고, 삼성카드로 결제하면 1,235,000원까지 내려간다(에누리, 12월 9일 갱신). 블랙·화이트는 1,300,000원 그대로다.
- 필립스 EP5547/93: 공식 판매가 999,000원. 베르수니코리아가 직접 파는 SSG에서 4% 즉시할인(49,050원)이 붙어 949,950원, 12월 16일 오전 4시까지다. 배송은 12월 14일 도착 예정. 올리브영은 1,028,500원, 오픈마켓 최저는 846,170원(무료배송, 판매처 1곳, 12월 8일 기준)까지 내려간 기록이 있다.
- 차이: 공식 판매가 기준 300,050원. 오픈마켓 최저가로 비교하면 403,830원. 배송일은 브레빌이 사흘 빠르다.

정리하면 이렇다. 크리스마스 전에 받으려면 브레빌은 이번 주 안에, 필립스는 12월 중순 이전에 결제해야 한다.

2. 두 기계는 같은 일을 다른 순서로 한다
브레빌은 5단계를 사람이 확인한다. 원두를 넣고 도징 다이얼을 돌리면 그라인더가 마지막 분쇄량을 기억해 같은 양을 다시 내려준다. 포터필터를 탬핑 스테이션에 올리면 10kg의 압력이 7도 각도로 눌러준다. 54mm 바스켓에 18g이 들어가고, 9bar로 93도의 물이 지나간다. 우유는 130도 스팀으로 직접 만든다. 제조사 표현으로 '원두에서 에스프레소까지 1분 이내'다.

필립스는 이 다섯 단계가 버튼 하나에 들어 있다. 원두통에 원두를 넣고 화면에서 라떼를 고르면 분쇄·도징·압착·추출·우유 거품이 순서대로 진행된다. 우유통(LatteGo)은 0.26L이고 두 부품으로 분리돼 10초 안에 씻기고 식기세척기에도 들어간다. 핫 커피와 아이스 커피를 합쳐 20가지 레시피가 화면에 있고, 프로필 4개를 저장할 수 있다. 예열을 기다리지 않고 바로 추출하는 퀵스타트 기능도 있다.

핵심 차이는 '재현성'과 '조절'이다. 반자동은 원두를 바꾸면 분쇄도를 25단계 안에서 다시 맞추고, 도징량과 추출 시간을 직접 조절한다. 잘 맞으면 카페 수준의 한 잔이 나오고, 안 맞으면 시큼하거나 쓰다. 전자동은 그 조절 폭이 12단계로 좁은 대신, 누가 눌러도 같은 맛이 나온다.

3. 한 잔 원가와 기계값 회수
여기는 가정이 필요하다. 원두 1kg을 25,000원에 산다고 하면 그램당 25원, 더블샷 18g이면 450원이다. 우유 1L를 2,800원에 사면 200ml 라떼 한 잔에 560원. 합쳐서 1,010원이다. 카페 라떼를 5,500원으로 가정하면 한 잔에 4,490원이 남는다.

하루 한 잔씩 30일이면 월 13만 4,700원이다. 기계값을 이 차이로 나누면 브레빌 1,250,000원은 278잔, 약 9.3개월. 필립스 949,950원은 212잔, 약 7.1개월. 드롱기 마그니피카 에보(699,560원)는 156잔, 약 5.2개월이다. 아메리카노만 마신다면 원가가 450원으로 떨어져 카페(4,500원 가정)와의 차이가 4,050원이 되고, 브레빌 회수 기간은 10개월 안팎으로 늘어난다.

숫자보다 중요한 것은 두 가지다. 기계를 사면 마시는 잔 수가 늘어나는 경향이 있다는 점, 그리고 원두값과 우유값이 계속 오르고 있다는 점이다. 회수 기간은 '지금 마시는 만큼' 마셨을 때의 계산일 뿐이다.

4. 스펙을 같은 줄에 놓으면
- 방식: 브레빌 반자동 / 필립스 전자동 / 드롱기 전자동(수동 스팀)
- 가격(12/9 실제): 브레빌 1,250,000원 / 필립스 949,950원 / 드롱기 699,560원
- 그라인더: 브레빌 코니컬 버 25단 + 스마트 도징 / 필립스 세라믹 12단 / 드롱기 13단
- 탬핑: 브레빌 10kg 자동(7도) / 필립스·드롱기 내부 압착
- 추출: 브레빌 9bar·93도 PID / 필립스 15bar·향 추출 시스템(90~98도) / 드롱기 15bar
- 우유: 브레빌 수동 스팀완드(130도) / 필립스 LatteGo 자동 / 드롱기 수동 스팀완드
- 물탱크·원두통: 브레빌 2L·250g / 필립스 1.8L·275g / 드롱기 1.8L·250g
- 소비전력: 브레빌 1,850W / 필립스 1,400W / 드롱기 1,450W
- 크기·무게: 브레빌 330×410×380mm·11kg / 필립스 246×371×433mm·8kg / 드롱기 240×440×360mm·9.44kg
- 레시피: 브레빌 수동(에스프레소·아메리카노·스팀) / 필립스 20가지 / 드롱기 5가지 원터치

필립스의 15bar는 펌프 최대 압력이고, 실제 추출은 9bar 안팎에서 이뤄진다. 브레빌이 9bar를 강조하는 것도 같은 이유다. 숫자가 큰 쪽이 더 진한 커피를 만든다는 뜻은 아니다.

5. 어느 쪽을 골라야 하나
- 아침에 5분이 아깝다: 필립스. 버튼 한 번, 우유통 세척 10초, 예열 대기 없음.
- 원두를 자주 바꾸고 맛을 맞춰보고 싶다: 브레빌. 분쇄 25단계, 18g 도징, 9bar 압력계로 변수를 눈으로 확인한다.
- 라떼·카푸치노 비중이 높다: 필립스. 자동 우유 거품의 결이 일정하고, 손님에게도 실수가 없다.
- 에스프레소·아메리카노 위주다: 브레빌이나 드롱기. 우유를 거의 안 쓴다면 비싼 자동 우유 시스템은 낭비다.
- 두 대 모두 단점은 같다. 원두가 신선하지 않으면 값비싼 기계도 맛을 구제하지 못한다. 로스팅일이 2~3주 안쪽인 원두를 200~250g 단위로 사는 편이 기계 차이보다 체감이 크다.

6. 관리 부담
반자동은 손이 간다. 사용 후 백플러시(물 역세척)를 매일, 그라인더 버 청소를 주 1회, 디스케일링을 월 1회 잡아야 한다. 포터필터와 바스켓은 완전히 말려 보관해야 한다. 대신 부품이 단순하고, 고장 나면 원인을 찾기 쉽다.

전자동은 자동 세척 프로그램이 있어 편하다. 필립스는 아쿠아클린 필터를 쓰면 최대 5,000잔까지 석회질 제거를 건너뛸 수 있고, 추출 그룹을 분리해 물로 헹구는 주 1회 관리가 기본이다. 드롱기도 같은 방식이다. 다만 우유통과 드립 트레이는 어느 기계든 매일 비우고 씻어야 한다.

7. 중간 선택지 두 개
- 드롱기 마그니피카 에보 ECAM290.31.SB 699,560원(다나와 최저, 12월 9일 갱신). 원터치 5가지(에스프레소·커피·롱·도피오+·스팀), 컬러 아이콘 터치, 1.8L, 9.44kg. 우유는 수동 스팀완드라 라떼는 손이 간다. 대신 70만 원 아래에서 전자동을 시작하는 가격이다.
- 브레빌 바리스타 익스프레스 BES870 1,100,000원(신세계몰, 12월 8일). 임프레스의 전 세대다. 18단 분쇄, 자동 도징, 1,560W. 스마트 탬핑과 도징 메모리가 빠진다. 30일 최저는 846,000원(11월 28일)까지 내려간 기록이 있으니 급하지 않다면 가격을 지켜볼 만하다.

8. 결제 전에 확인할 다섯 가지
- 배송일: 브레빌 12월 11일, 필립스 12월 14일 도착 예정. 선물용이면 이 날짜가 먼저다.
- 보증: 필립스는 2년 무상. 브레빌·드롱기는 판매처 표기와 국내 A/S 센터를 확인해야 한다.
- 카드 조건: 브레빌 1,235,000원은 삼성카드 기준, 필립스 949,950원은 SSG 즉시할인 기준이다. 다른 카드로 결제하면 금액이 달라진다.
- 구성품: 브레빌은 54mm 포터필터, 밀크저그, 필터 바스켓 2종, 정수 필터, 청소 용품이 기본이다. 필립스는 아쿠아클린 필터 1개와 LatteGo 뚜껑이 들어간다.
- 설치 공간: 브레빌은 폭 330mm에 높이 410mm로 상부 여유가 필요하고, 필립스는 깊이 433mm다. 수납장 아래에 넣을 계획이면 높이를 먼저 재야 한다.

9. 정리
같은 100만 원 안에서 갈리는 것은 '맛의 상한'과 '아침의 시간'이다. 브레빌은 원두와 분쇄를 다루는 사람에게 상한을 열어주고, 필립스는 그 시간을 버튼 하나로 줄여준다. 라떼를 하루 한 잔 마시고 1분이 아깝다면 949,950원짜리 필립스가 합리적이고, 주말에 원두를 바꿔가며 18g과 9bar를 맞춰보는 게 즐겁다면 1,250,000원짜리 브레빌이 남는 선택이다. 70만 원 아래에서 시작하고 싶다면 드롱기 마그니피카 에보가 그 자리를 채운다.
"""

EN = """A decent cup of coffee has cost more than 5,000 won in Seoul for a while now, so every December more people run the home-cafe arithmetic again. This year the numbers changed. Beans and milk cost more, and so do the machines: the 300,000-won automatic is gone, and the reference semi-automatic now sits above 1.2 million won. What has narrowed instead is the decision itself, because early-December card discounts and instant rebates now bring both styles under one million won.

So here are two machines at the prices you would actually pay this morning: the Breville Barista Express Impress (BES876), which you work by hand, and the Philips LatteGo 5500 (EP5547/93), which finishes with one button. The list-price gap is 300,000 won. The real gap is smaller.

1. What you pay today
- Breville BES876 in silver: list price 1,300,000 won. SSG's brand store takes 50,000 won off instantly for 1,250,000 won (through December 27, delivery expected December 11, 4.9 stars from 147 reviews). The lowest price-comparison figure is the same 1,250,000 won, and a Samsung Card brings it to 1,235,000 won (Enuri, updated December 9). Black and white remain at 1,300,000 won.
- Philips EP5547/93: official price 999,000 won. SSG, sold directly by Versuni Korea, applies a 4% instant discount of 49,050 won for 949,950 won until 4 a.m. on December 16, with delivery expected December 14. Olive Young lists 1,028,500 won, and the lowest open-market figure on record is 846,170 won with free shipping from a single seller (December 8).
- The gap: 300,050 won at official prices, 403,830 won against the open-market low. Breville delivers three days earlier.

In practice, if the machine has to arrive before Christmas, order the Breville this week and the Philips before mid-December.

2. The same job in a different order
Breville asks you to confirm five steps. You turn the dose dial, and the grinder remembers the last dose and repeats it. You lock the portafilter into the tamping station, where 10kg of pressure is applied at the barista's 7-degree angle. Eighteen grams go into a 54mm basket and 93-degree water passes through at 9 bar. You steam the milk yourself at 130 degrees. The manufacturer's claim is "from beans to espresso in under a minute."

Philips puts those five steps behind one button. Fill the hopper, pick a latte on the screen, and grinding, dosing, tamping, extraction and milk frothing run in sequence. The LatteGo milk carafe holds 0.26 litres, splits into two parts, rinses in under 10 seconds and is dishwasher safe. The screen offers 20 hot and iced recipes, with four saved profiles, and Quick Start means no warm-up wait.

The trade is reproducibility against control. A semi-automatic lets you re-dial grind across 25 steps, change the dose and watch pressure on a gauge; when it is right you get a cafe-level shot, and when it is wrong it is sour or bitter. An automatic narrows the adjustment to 12 grind steps but gives the same result whoever presses the button.

3. Cost per cup and payback
This needs assumptions. At 25,000 won per kilogram of beans, a gram costs 25 won and an 18g double shot costs 450 won. Milk at 2,800 won per litre makes a 200ml latte cost 560 won. The cup costs 1,010 won. Against a 5,500-won cafe latte, that leaves 4,490 won per cup.

One cup a day for 30 days saves 134,700 won a month. Divide the machine price by that: the Breville at 1,250,000 won takes 278 cups, about 9.3 months; the Philips at 949,950 won takes 212 cups, about 7.1 months; the De'Longhi Magnifica Evo at 699,560 won takes 156 cups, about 5.2 months. If you drink only americanos, the ingredient cost falls to 450 won and the gap to a 4,500-won cafe americano is 4,050 won, stretching the Breville's payback to around ten months.

Two things matter more than the arithmetic. Owning a machine tends to increase how much you drink, and beans and milk keep getting more expensive. The payback period only holds at your current habit.

4. The specifications side by side
- Type: Breville semi-automatic; Philips automatic; De'Longhi automatic with a manual steam wand
- Price (December 9, actual): Breville 1,250,000 won; Philips 949,950 won; De'Longhi 699,560 won
- Grinder: Breville conical burr, 25 steps with smart dosing; Philips ceramic, 12 steps; De'Longhi 13 steps
- Tamping: Breville automatic at 10kg and 7 degrees; Philips and De'Longhi tamp internally
- Extraction: Breville 9 bar with PID at 93 degrees; Philips 15 bar pump with aroma extraction at 90-98 degrees; De'Longhi 15 bar
- Milk: Breville manual steam wand at 130 degrees; Philips LatteGo automatic; De'Longhi manual steam wand
- Tank and hopper: Breville 2L and 250g; Philips 1.8L and 275g; De'Longhi 1.8L and 250g
- Power: Breville 1,850W; Philips 1,400W; De'Longhi 1,450W
- Size and weight: Breville 330x410x380mm and 11kg; Philips 246x371x433mm and 8kg; De'Longhi 240x440x360mm and 9.44kg
- Recipes: Breville manual (espresso, americano, steam); Philips 20; De'Longhi five one-touch

Philips' 15 bar is maximum pump pressure; extraction happens near 9 bar. That is also why Breville advertises 9 bar. A bigger number does not mean stronger coffee.

5. Which one fits
- If five minutes in the morning is precious: Philips. One button, a 10-second milk rinse, no warm-up.
- If you change beans and chase flavour: Breville. Twenty-five grind steps, an 18g dose and a pressure gauge you can read.
- If lattes dominate: Philips. The automatic foam is consistent and guests cannot get it wrong.
- If you drink espresso and americanos: Breville or De'Longhi. Paying for an automatic milk system you never use is waste.
- Both share one weakness: stale beans defeat an expensive machine. Buying 200-250g bags roasted within two to three weeks changes the cup more than the machine does.

6. Maintenance
A semi-automatic asks for work: a backflush daily, a burr brush-out weekly, descaling monthly, and a portafilter and basket dried fully before storage. In exchange the parts are simple and faults are easy to trace.

An automatic brings cleaning programs. With an AquaClean filter, Philips skips descaling for up to 5,000 cups, and the weekly routine is rinsing the removable brew group and washing the drip tray. De'Longhi works the same way. Milk carafes and drip trays on any machine should be emptied and washed daily.

7. Two middle options
- De'Longhi Magnifica Evo ECAM290.31.SB at 699,560 won (Danawa low, updated December 9). Five one-touch drinks (espresso, coffee, long, doppio+, steam), a colour icon touch panel, 1.8L, 9.44kg. Milk is a manual wand, so lattes take effort, but this is where automatic starts below 700,000 won.
- Breville Barista Express BES870 at 1,100,000 won (Shinsegae Mall, December 8). The previous generation: 18 grind steps, automatic dosing, 1,560W, without the smart tamping and dose memory. Its 30-day low hit 846,000 won on November 28, so if you are not in a hurry the price is worth watching.

8. Five things to check before paying
- Delivery: Breville December 11, Philips December 14. For a gift, the date decides first.
- Warranty: Philips offers two years. Confirm the Breville and De'Longhi terms and the Korean service centre with the seller.
- Card terms: the Breville's 1,235,000 won assumes a Samsung Card; the Philips' 949,950 won is SSG's instant discount. Other cards change both numbers.
- Box contents: the Breville includes a 54mm portafilter, milk jug, two filter baskets, a water filter and cleaning tools. The Philips includes one AquaClean filter and a LatteGo lid.
- Counter space: the Breville is 330mm wide and 410mm tall with overhead clearance needed; the Philips is 433mm deep. Measure the height before planning to slide either under a cabinet.

9. The short version
Within the same million won, the choice is between the ceiling of the cup and the time it takes. Breville opens the ceiling for someone who wants to work with beans and grind; Philips turns that work into one button. If you drink one latte a day and a minute matters, the 949,950-won Philips is the rational buy. If swapping beans on a weekend and dialling 18g at 9 bar sounds like fun, the 1,250,000-won Breville is the one you keep. Below 700,000 won, the De'Longhi Magnifica Evo fills the gap.
"""

JA = """ソウルでコーヒー1杯が5,000ウォンを超えて久しい。だから12月になるとホームカフェの計算をやり直す人が増える。今年は数字が変わった。豆も牛乳も値上がりし、機械も上がった。30万ウォン台の全自動は消え、半自動の代表機は120万ウォンを超える。代わりに12月初旬はカード割引と即時割引が重なり、100万ウォン以内で「どの方式か」を選ぶ問題に絞られた。

そこで今朝の実際の支払額で2台を並べた。手で淹れるブレビル・バリスタエクスプレス・インプレス（BES876）と、ボタン一つで終わるフィリップス・ラテゴ5500（EP5547/93）だ。定価差は30万ウォンだが、実際に払う額の差はもっと小さい。

1. 今日実際に払う額
- ブレビルBES876シルバー：定価1,300,000ウォン。SSGブランドストアで5万ウォン即時割引の1,250,000ウォン（12月27日まで、12月11日到着予定、レビュー4.9/147件）。価格比較の最安も1,250,000ウォンで同じ、サムスンカードなら1,235,000ウォン（エヌリ、12月9日更新）。ブラックとホワイトは1,300,000ウォンのまま。
- フィリップスEP5547/93：公式販売価格999,000ウォン。ベルスニコリア直販のSSGで4%即時割引（49,050ウォン）が付き949,950ウォン、12月16日午前4時まで。配送は12月14日到着予定。オリーブヤングは1,028,500ウォン、オープンマーケットの最安記録は送料無料846,170ウォン（販売店1社、12月8日時点）。
- 差額：公式販売価格で300,050ウォン、オープン最安で比べると403,830ウォン。配送はブレビルが3日早い。

クリスマス前に受け取りたいなら、ブレビルは今週中、フィリップスは12月中旬までに決済する必要がある。

2. 同じ仕事を違う順番で
ブレビルは5段階を人が確認する。ダイヤルを回すとグラインダーが前回の粉量を記憶して同じ量を出す。ポルタフィルターをタンピングステーションに置くと10kgの圧力がバリスタの7度の角度でかかる。54mmバスケットに18g、9barで93度の湯が通る。ミルクは130度のスチームで自分で作る。メーカーの表現は「豆からエスプレッソまで1分以内」。

フィリップスはその5段階をボタンの裏に入れた。ホッパーに豆を入れ、画面でラテを選べば、挽き・計量・押圧・抽出・ミルクフォームが順に進む。ラテゴのミルク容器は0.26L、2部品に分かれ10秒以内で洗え、食洗機にも対応する。画面には温かいものとアイスを合わせて20レシピ、プロフィール4件を保存できる。予熱を待たないクイックスタートもある。

違いは再現性と調整幅だ。半自動は豆を変えたら25段階で挽きを合わせ直し、粉量と抽出時間を自分で決める。合えばカフェ水準、外せば酸っぱいか苦い。全自動は調整が12段階に狭い代わり、誰が押しても同じ味になる。

3. 1杯の原価と元が取れるまで
ここは仮定が要る。豆1kgを25,000ウォンとすると1g25ウォン、ダブルショット18gで450ウォン。牛乳1L2,800ウォンなら200mlラテで560ウォン。合わせて1,010ウォンだ。カフェラテを5,500ウォンと仮定すると1杯4,490ウォンが残る。

1日1杯30日で月134,700ウォン。機械代をこの差で割ると、ブレビル1,250,000ウォンは278杯で約9.3か月、フィリップス949,950ウォンは212杯で約7.1か月、ドロンギ・マニフィカエボ699,560ウォンは156杯で約5.2か月。アメリカーノだけなら原価450ウォン、カフェ4,500ウォンとの差4,050ウォンで、ブレビルの回収は10か月前後に延びる。

数字より大事なことが二つある。機械を買うと飲む杯数が増える傾向があること、豆と牛乳は上がり続けていることだ。回収期間は今の習慣で飲んだ場合の計算にすぎない。

4. 仕様を同じ行に並べる
- 方式：ブレビル半自動／フィリップス全自動／ドロンギ全自動（手動スチーム）
- 価格（12/9実際）：ブレビル1,250,000ウォン／フィリップス949,950ウォン／ドロンギ699,560ウォン
- グラインダー：ブレビル・コニカルバー25段＋スマートドージング／フィリップス・セラミック12段／ドロンギ13段
- タンピング：ブレビル10kg自動（7度）／フィリップス・ドロンギは内部で押圧
- 抽出：ブレビル9bar・93度PID／フィリップス15bar・アロマ抽出（90〜98度）／ドロンギ15bar
- ミルク：ブレビル手動スチームワンド（130度）／フィリップス・ラテゴ自動／ドロンギ手動ワンド
- タンク・ホッパー：ブレビル2L・250g／フィリップス1.8L・275g／ドロンギ1.8L・250g
- 消費電力：ブレビル1,850W／フィリップス1,400W／ドロンギ1,450W
- サイズ・重量：ブレビル330×410×380mm・11kg／フィリップス246×371×433mm・8kg／ドロンギ240×440×360mm・9.44kg
- レシピ：ブレビル手動（エスプレッソ・アメリカーノ・スチーム）／フィリップス20種／ドロンギ5種ワンタッチ

フィリップスの15barはポンプ最大圧で、実際の抽出は9bar前後。ブレビルが9barを強調するのも同じ理由だ。数字が大きいほど濃いコーヒーになるわけではない。

5. どちらを選ぶか
- 朝の5分が惜しい：フィリップス。ボタン一つ、ミルク容器の洗浄10秒、予熱待ちなし。
- 豆を替えて味を詰めたい：ブレビル。挽き25段、18g、圧力計で変数を見える化。
- ラテやカプチーノ中心：フィリップス。自動フォームの質が安定し、来客でも失敗しない。
- エスプレッソとアメリカーノ中心：ブレビルかドロンギ。使わない自動ミルクに金を払うのは無駄。
- 共通の弱点：豆が古ければ高価な機械でも味は救えない。焙煎から2〜3週間以内の豆を200〜250g単位で買うほうが、機械の差より体感が大きい。

6. 手入れ
半自動は手がかかる。使用後のバックフラッシュを毎日、バーの掃除を週1回、デスケールを月1回。ポルタフィルターとバスケットは完全に乾かして保管する。代わりに部品が単純で、故障の原因を追いやすい。

全自動は洗浄プログラムがある。フィリップスはアクアクリーンフィルターで最大5,000杯までデスケールを省略でき、抽出ユニットを外して週1回水洗いするのが基本。ドロンギも同じ方式だ。ミルク容器とドリップトレイはどの機械でも毎日洗う。

7. 中間の選択肢
- ドロンギ・マニフィカエボECAM290.31.SB 699,560ウォン（ダナワ最安、12月9日更新）。ワンタッチ5種（エスプレッソ・コーヒー・ロング・ドピオ+・スチーム）、カラーアイコンタッチ、1.8L、9.44kg。ミルクは手動ワンドなのでラテは手間だが、70万ウォン以下で全自動を始める価格だ。
- ブレビル・バリスタエクスプレスBES870 1,100,000ウォン（新世界モール、12月8日）。インプレスの前世代。18段、自動ドージング、1,560Wで、スマートタンピングとドーズメモリーがない。30日最安は846,000ウォン（11月28日）まで下がった記録があり、急がないなら様子を見る価値がある。

8. 支払い前に確認する5つ
- 配送：ブレビル12月11日、フィリップス12月14日到着予定。贈り物ならこの日付が先。
- 保証：フィリップスは2年無償。ブレビルとドロンギは販売店の表示と国内サービス拠点を確認する。
- カード条件：ブレビルの1,235,000ウォンはサムスンカード基準、フィリップスの949,950ウォンはSSGの即時割引基準。他のカードでは金額が変わる。
- 同梱物：ブレビルは54mmポルタフィルター、ミルクジャグ、フィルターバスケット2種、浄水フィルター、清掃用品。フィリップスはアクアクリーンフィルター1個とラテゴのふた。
- 設置スペース：ブレビルは幅330mm・高さ410mmで上部の余裕が必要、フィリップスは奥行き433mm。収納棚の下に入れるなら高さを先に測る。

9. まとめ
同じ100万ウォンの中で分かれるのは「味の上限」と「朝の時間」だ。ブレビルは豆と挽きを扱いたい人に上限を開き、フィリップスはその時間をボタン一つに縮める。1日1杯のラテで1分が惜しければ949,950ウォンのフィリップスが合理的、週末に豆を替えて18gと9barを合わせるのが楽しいなら1,250,000ウォンのブレビルが残る選択だ。70万ウォン以下で始めたいならドロンギ・マニフィカエボがその席を埋める。
"""

ZH = """在首尔，一杯咖啡超过5,000韩元已经很久了，所以每到12月，重新计算“家庭咖啡馆”账本的人就多起来。今年的数字变了：咖啡豆和牛奶涨价，机器也涨了。30万韩元档的全自动不见了，半自动代表机型超过120万韩元。倒是12月初的银行卡折扣与立减叠加，把问题收窄成“在100万韩元以内选哪种方式”。

于是我们按今早实际支付价把两台机器放在一起：需要手动操作的 Breville Barista Express Impress（BES876），和一键完成的 Philips LatteGo 5500（EP5547/93）。标价差30万韩元，实际差价更小。

1. 今天实际要付的钱
- Breville BES876 银色：官方价1,300,000韩元。SSG品牌店立减5万韩元后1,250,000韩元（截至12月27日，预计12月11日送达，评价4.9/147条）。比价最低同为1,250,000韩元，用三星卡可至1,235,000韩元（Enuri，12月9日更新）。黑、白两色仍为1,300,000韩元。
- Philips EP5547/93：官方售价999,000韩元。由Versuni Korea直营的SSG给4%立减（49,050韩元）后949,950韩元，截至12月16日凌晨4点，预计12月14日送达。Olive Young为1,028,500韩元，开放平台最低记录为846,170韩元包邮（单一卖家，12月8日）。
- 差额：按官方价300,050韩元，按开放平台最低价403,830韩元。配送上Breville早三天。

要在圣诞节前收到，Breville需要本周下单，Philips要在12月中旬前付款。

2. 同样的工作，不同的顺序
Breville让人确认五个步骤：转动粉量旋钮，磨豆机会记住上次粉量并重复；把手柄压入压粉位，10公斤压力按咖啡师的7度角压下；54mm粉碗装18克，93度水以9bar通过；牛奶用130度蒸汽自己打。厂方说法是“从豆到浓缩咖啡不到一分钟”。

Philips把这五步放进一个按钮：豆仓加豆，屏幕选拿铁，研磨、计量、压粉、萃取、奶泡依次完成。LatteGo奶缸0.26升，两件式结构10秒冲净并可用洗碗机。屏幕有冷热共20种配方，可存4个用户档案，Quick Start无需等待预热。

差别在于“可复现”与“可调节”。半自动可以换豆后重新在25档中调研磨，自己决定粉量与萃取时间；调对了是咖啡店水准，调错了就酸或苦。全自动把调节缩到12档，但谁按都是同一个味道。

3. 一杯的成本与回本时间
这里需要假设。咖啡豆1公斤25,000韩元，则每克25韩元，双份18克为450韩元；牛奶1升2,800韩元，200毫升为560韩元。一杯拿铁成本1,010韩元。以咖啡店拿铁5,500韩元计算，每杯省下4,490韩元。

每天一杯、每月30杯可省134,700韩元。用机器价除以这个数：Breville 1,250,000韩元需278杯，约9.3个月；Philips 949,950韩元需212杯，约7.1个月；De'Longhi Magnifica Evo 699,560韩元需156杯，约5.2个月。若只喝美式，原料成本降到450韩元，与4,500韩元美式的差为4,050韩元，Breville回本拉长到约十个月。

比算术更重要的是两点：买了机器往往会喝得更多；豆和奶还在涨价。回本周期只是按现在的习惯计算。

4. 规格并排
- 方式：Breville半自动／Philips全自动／De'Longhi全自动（手动蒸汽）
- 价格（12/9实际）：Breville 1,250,000／Philips 949,950／De'Longhi 699,560韩元
- 磨豆：Breville锥形磨盘25档＋智能粉量／Philips陶瓷12档／De'Longhi 13档
- 压粉：Breville 10公斤自动（7度）／Philips、De'Longhi内部压粉
- 萃取：Breville 9bar、93度PID／Philips 15bar、香氛萃取（90—98度）／De'Longhi 15bar
- 牛奶：Breville手动蒸汽棒（130度）／Philips LatteGo自动／De'Longhi手动蒸汽棒
- 水箱与豆仓：Breville 2L、250g／Philips 1.8L、275g／De'Longhi 1.8L、250g
- 功率：Breville 1,850W／Philips 1,400W／De'Longhi 1,450W
- 尺寸与重量：Breville 330×410×380mm、11kg／Philips 246×371×433mm、8kg／De'Longhi 240×440×360mm、9.44kg
- 配方：Breville手动（浓缩、美式、蒸汽）／Philips 20种／De'Longhi 5种一键

Philips的15bar是泵的最大压力，实际萃取在9bar上下，这也是Breville强调9bar的原因。数字更大并不意味着咖啡更浓。

5. 该选哪一台
- 早晨五分钟很宝贵：Philips。一个按钮、奶缸10秒清洗、无需预热。
- 常换豆、想调味道：Breville。25档研磨、18克粉量、压力表把变量显示出来。
- 以拿铁、卡布为主：Philips。自动奶泡稳定，来客也不会失手。
- 以浓缩、美式为主：Breville或De'Longhi。不喝奶却为自动奶系统付费是浪费。
- 共同弱点：豆不新鲜，再贵的机器也救不了味道。买烘焙后两三周内、200—250克包装的豆，比机器差异更能感知。

6. 维护
半自动要动手：每天反冲洗，每周清磨盘，每月除垢，手柄和粉碗要完全晾干。好处是结构简单，故障容易定位。

全自动有清洗程序。Philips用AquaClean滤芯可最多5,000杯免除垢，每周取出冲煮组件水洗一次即可；De'Longhi同理。奶缸和滴水盘无论哪台都要每天倒空清洗。

7. 两个中间选择
- De'Longhi Magnifica Evo ECAM290.31.SB 699,560韩元（Danawa最低，12月9日更新）。5种一键（浓缩、咖啡、长萃、双份+、蒸汽）、彩色图标触屏、1.8L、9.44kg。牛奶为手动蒸汽棒，做拿铁要动手，但这是70万韩元以下进入全自动的价格。
- Breville Barista Express BES870 1,100,000韩元（新世界商城，12月8日）。上一代，18档研磨、自动粉量、1,560W，没有智能压粉与粉量记忆。其30日最低曾到846,000韩元（11月28日），不急的话值得观察价格。

8. 付款前确认五件事
- 配送：Breville 12月11日、Philips 12月14日预计送达。送礼的话日期优先。
- 保修：Philips两年免费保修；Breville与De'Longhi需确认卖家标注与国内服务中心。
- 银行卡条件：Breville的1,235,000韩元基于三星卡，Philips的949,950韩元基于SSG立减，换卡金额会变。
- 随机附件：Breville含54mm手柄、拉花缸、两种粉碗、滤水器与清洁工具；Philips含1个AquaClean滤芯与LatteGo盖。
- 摆放空间：Breville宽330mm、高410mm，上方需留空；Philips深433mm。想塞进橱柜下方，先量高度。

9. 小结
同样是100万韩元以内，分岔在于“味道的上限”和“早晨的时间”。Breville把上限交给愿意折腾豆与研磨的人，Philips把这段时间压缩成一个按钮。每天一杯拿铁、连一分钟都嫌麻烦，949,950韩元的Philips更合理；周末换豆、把18克与9bar调到满意才有乐趣，就选1,250,000韩元的Breville；想从70万韩元以下开始，De'Longhi Magnifica Evo正好补位。
"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "product",
    "store": "K-Trend Living",
    "priceKrw": 1250000,
    "releaseDate": "2026-12-09",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5, G6, G7],
    "affiliateUrl": q("브레빌 바리스타 익스프레스 임프레스 BES876"),
    "affiliatePlatform": "Coupang",
    "exampleItems": [
        {"name": "브레빌 바리스타 익스프레스 임프레스 BES876 실버", "brand": "Breville", "priceKrw": 1250000,
         "imageUrl": C, "category": "커피머신",
         "affiliateUrl": q("브레빌 바리스타 익스프레스 임프레스 BES876"),
         "note": "공식 1,300,000원 · SSG 1,250,000원(12/11 도착) · 삼성카드 1,235,000원 · 25단·10kg 탬핑"},
        {"name": "필립스 라떼고 5500 EP5547/93", "brand": "Philips", "priceKrw": 949950,
         "imageUrl": G5, "category": "커피머신",
         "affiliateUrl": q("필립스 라떼고 5500 EP5547/93"),
         "note": "공식 999,000 → 949,950원(12/16까지) · 오픈마켓 최저 846,170원 · 20가지 레시피 · 2년 무상"},
        {"name": "드롱기 마그니피카 에보 ECAM290.31.SB", "brand": "De'Longhi", "priceKrw": 699560,
         "imageUrl": G6, "category": "커피머신",
         "affiliateUrl": q("드롱기 마그니피카 에보 ECAM290.31.SB"),
         "note": "다나와 최저 699,560원(12/9) · G마켓 769,500원 · 5가지 원터치 · 수동 스팀"},
        {"name": "브레빌 바리스타 익스프레스 BES870", "brand": "Breville", "priceKrw": 1100000,
         "imageUrl": P + "cf-1209-bes870.jpg", "category": "커피머신",
         "affiliateUrl": q("브레빌 바리스타 익스프레스 BES870"),
         "note": "공식 1,200,000원 · 신세계몰 1,100,000원(12/8) · 30일 최저 846,000원(11/28) · 18단"},
    ],
    "i18n": {
        "ko": {
            "title": "125만 원 브레빌 반자동 vs 95만 원 필립스 전자동 — 12월 홈카페, 하루 한 잔이면 어느 쪽인가",
            "summary": "12월 9일 오전 실제 결제가 기준으로 브레빌 바리스타 익스프레스 임프레스(BES876)는 SSG 1,250,000원(삼성카드 1,235,000원), 필립스 라떼고 5500(EP5547/93)은 공식 판매 999,000원에서 4% 즉시할인을 받아 949,950원이다. 차이는 300,050원, 오픈마켓 최저로 비교하면 403,830원이다. 브레빌은 25단 분쇄·18g 도징·10kg 자동 탬핑·9bar 93도 추출로 조절 폭이 넓고, 필립스는 버튼 하나로 20가지 레시피를 만들고 LatteGo 우유통을 10초에 씻는다. 원두 1kg 25,000원, 우유 1L 2,800원을 가정하면 라떼 한 잔 원가는 1,010원이고, 카페 5,500원과 비교할 때 기계값 회수는 브레빌 약 9.3개월, 필립스 약 7.1개월이다. 70만 원대 드롱기 마그니피카 에보와 110만 원대 브레빌 BES870도 함께 비교했다.",
            "description": KO,
            "tasteReview": [
                "브레빌 BES876(breville.com/ko-kr, 12/9): 공식 1,300,000원 · SSG 1,250,000원(즉시할인 50,000원, 12/27까지, 12/11 도착, 리뷰 4.9/147) · 다나와 실버 최저 1,250,000원(12/8, 30몰) · 에누리 삼성카드 1,235,000원(12/9) · 블랙·화이트 1,300,000원",
                "브레빌 스펙: 반자동, 15bar 펌프·9bar 추출, 1850W, 2L, 원두 250g, 25단 코니컬 버, 스마트 도징·도징 메모리, 임프레스 탬핑 10kg·7도, 54mm 포터필터 18g, PID 93도, 130도 스팀, 330×410×380mm, 11kg, 압력게이지, 2잔 동시 추출",
                "필립스 EP5547/93(philips.co.kr, 12/9): 공식 999,000원 → SSG 베르수니코리아 949,950원(4%·49,050원, 12/16 04:00까지, 12/14 도착) · 올리브영 1,028,500원 · 에누리 최저 846,170원(12/8, 무료배송) · G마켓 862,200원+3,000원",
                "필립스 스펙: 전자동, 20가지 핫·아이스 레시피, LatteGo 자동우유 0.26L(2부품·10초 세척·식기세척기), 세라믹 그라인더 12단, 15bar, 1.8L, 원두 275g, 1400W, TFT·프로필 4+게스트, 아쿠아클린 최대 5,000잔, 퀵스타트, 저소음 40% 감소, 2년 무상, 8kg, 246×371×433mm",
                "드롱기 ECAM290.31.SB(delonghi.com/ko-kr): 5가지 원터치(에스프레소·커피·롱·도피오+·스팀), 컬러 아이콘 터치, 15bar, 1450W, 1.8L, 250g, 13단, 수동 스팀완드, 9.44kg, 240×440×360mm. 가격: 다나와 699,560원(12/9), G마켓 769,500원(12/7), 컬리 868,620원",
                "브레빌 BES870: 공식 1,200,000원, 신세계몰 1,100,000원(12/8), 다나와 블랙 1,140,000원(삼성카드), 30일 최저 846,000원(11/28). 18단·1560W·2L·자동 도징, 스마트 탬핑 없음",
                "원가 가정: 원두 1kg 25,000원 → 18g 450원 · 우유 1L 2,800원 → 200ml 560원 = 라떼 1,010원 · 카페 5,500원 가정 시 4,490원 절약 · 하루 1잔 30일 134,700원 · 회수 278잔(9.3개월)/212잔(7.1개월)/156잔(5.2개월)",
                "이미지: 브레빌 공식 컷 5장(제품·탬핑 연출·측면·2잔 연출·블랙) + 필립스 공식 제품컷 1장 + 드롱기 공식 제품·연출컷 2장. AI 생성 0장, 실물 사진만 사용",
            ],
            "tips": "가격과 배송일은 2026년 12월 9일 오전에 브레빌 공식 사이트, 필립스 공식 사이트, SSG, 다나와, 에누리, 올리브영에서 확인한 값이며 카드 조건·쿠폰·재고에 따라 달라집니다. 오픈마켓 최저가는 판매처가 1곳뿐인 경우가 있어 공식 판매가와 함께 표기했습니다. 한 잔 원가와 회수 기간은 원두 1kg 25,000원·우유 1L 2,800원·카페 라떼 5,500원을 가정한 계산으로, 실제 지출과 다를 수 있습니다. 15bar·9bar 같은 압력 수치는 측정 지점이 달라 단순 비교할 수 없습니다. 이 글은 정보 제공 목적이며 쿠팡 파트너스 링크로 일정액의 수수료를 받을 수 있습니다.",
        },
        "en": {
            "title": "Breville at 1.25m won vs Philips at 950,000 won — which home espresso machine to buy this December",
            "summary": "Measured on the morning of December 9, the Breville Barista Express Impress (BES876) costs 1,250,000 won at SSG, or 1,235,000 won with a Samsung Card, while the Philips LatteGo 5500 (EP5547/93) lists at 999,000 won and falls to 949,950 won with a 4% instant discount. The gap is 300,050 won, or 403,830 won against the open-market low. Breville gives control: 25 grind steps, an 18g dose, 10kg automatic tamping and a 9 bar, 93-degree extraction. Philips gives one button, 20 recipes and a LatteGo carafe that rinses in 10 seconds. Assuming beans at 25,000 won per kilo and milk at 2,800 won per litre, a latte costs about 1,010 won to make and the machine pays for itself in roughly 9.3 months (Breville) or 7.1 months (Philips) against a 5,500-won cafe latte. Also compared: the 700,000-won De'Longhi Magnifica Evo and the 1.1m-won Breville BES870.",
            "description": EN,
            "tasteReview": [
                "Breville BES876 (breville.com/ko-kr, 12/9): list 1,300,000 won; SSG 1,250,000 won (50,000 instant discount to 12/27, delivery 12/11, 4.9 stars/147 reviews); Danawa low 1,250,000 won from 30 sellers (12/8); Enuri Samsung Card 1,235,000 won (12/9); black and white 1,300,000 won",
                "Breville specs: semi-automatic, 15 bar pump with 9 bar extraction, 1,850W, 2L tank, 250g hopper, 25-step conical burr, smart dosing with dose memory, Impress tamping at 10kg and 7 degrees, 54mm portafilter with 18g, PID at 93 degrees, 130-degree steam, 330x410x380mm, 11kg, pressure gauge, two cups at once",
                "Philips EP5547/93 (philips.co.kr, 12/9): list 999,000 won, SSG by Versuni Korea 949,950 won (4%, 49,050 won, through 4 a.m. 12/16, delivery 12/14); Olive Young 1,028,500 won; Enuri low 846,170 won (12/8, free shipping); Gmarket 862,200 won plus 3,000 shipping",
                "Philips specs: automatic, 20 hot and iced recipes, LatteGo automatic milk at 0.26L (two parts, 10-second rinse, dishwasher safe), 12-step ceramic grinder, 15 bar, 1.8L tank, 275g hopper, 1,400W, TFT with four profiles plus guest, AquaClean up to 5,000 cups, Quick Start, 40% quieter, two-year warranty, 8kg, 246x371x433mm",
                "De'Longhi ECAM290.31.SB (delonghi.com/ko-kr): five one-touch drinks (espresso, coffee, long, doppio+, steam), colour icon touch panel, 15 bar, 1,450W, 1.8L, 250g, 13 steps, manual steam wand, 9.44kg, 240x440x360mm. Prices: Danawa 699,560 won (12/9), Gmarket 769,500 won (12/7), Kurly 868,620 won",
                "Breville BES870: list 1,200,000 won, Shinsegae Mall 1,100,000 won (12/8), Danawa black 1,140,000 won with Samsung Card, 30-day low 846,000 won (11/28). 18 steps, 1,560W, 2L, automatic dosing, no smart tamping",
                "Cost assumptions: beans 25,000 won per kilo makes an 18g dose 450 won; milk 2,800 won per litre makes 200ml 560 won, so a latte costs 1,010 won. Against a 5,500-won cafe latte that saves 4,490 won a cup; one cup a day for 30 days is 134,700 won, paying back 278 cups (9.3 months), 212 cups (7.1 months) or 156 cups (5.2 months)",
                "Images: five official Breville shots (product, tamping scene, side, two-cup scene, black), one official Philips product image and two official De'Longhi shots (product and lifestyle). No AI-generated images",
            ],
            "tips": "Prices and delivery dates were read on the morning of December 9, 2026 from Breville's and Philips' Korean sites, SSG, Danawa, Enuri and Olive Young, and change with card terms, coupons and stock. Some open-market lows come from a single seller, so the official price is shown alongside. Cost per cup and payback assume beans at 25,000 won per kilo, milk at 2,800 won per litre and a 5,500-won cafe latte, and may differ from your spending. Pressure figures such as 15 bar and 9 bar are measured at different points and cannot be compared directly. This is information, and the Coupang Partners links earn a small commission.",
        },
        "ja": {
            "title": "125万ウォンのブレビル半自動 対 95万ウォンのフィリップス全自動 — 12月のホームカフェ、1日1杯ならどちらか",
            "summary": "12月9日朝の実際の支払額では、ブレビル・バリスタエクスプレス・インプレス（BES876）はSSGで1,250,000ウォン（サムスンカード1,235,000ウォン）、フィリップス・ラテゴ5500（EP5547/93）は定価999,000ウォンから4%即時割引で949,950ウォン。差は300,050ウォン、オープン最安では403,830ウォン。ブレビルは25段の挽き・18g・10kg自動タンピング・9bar93度で調整幅が広く、フィリップスはボタン一つで20レシピ、ラテゴのミルク容器は10秒で洗える。豆1kg25,000ウォン、牛乳1L2,800ウォンと仮定するとラテ1杯の原価は約1,010ウォン、カフェ5,500ウォンとの比較で回収はブレビル約9.3か月、フィリップス約7.1か月。70万ウォン台のドロンギ・マニフィカエボと110万ウォンのブレビルBES870も比較した。",
            "description": JA,
            "tasteReview": [
                "ブレビルBES876（breville.com/ko-kr、12/9）：定価1,300,000ウォン、SSG 1,250,000ウォン（5万ウォン即時割引、12/27まで、12/11到着、レビュー4.9/147件）、ダナワ最安1,250,000ウォン（12/8、30店）、エヌリのサムスンカード1,235,000ウォン（12/9）、ブラック・ホワイトは1,300,000ウォン",
                "ブレビル仕様：半自動、15barポンプ・9bar抽出、1,850W、2L、豆250g、25段コニカルバー、スマートドージングとドーズメモリー、インプレスタンピング10kg・7度、54mmポルタフィルター18g、PID93度、130度スチーム、330×410×380mm、11kg、圧力計、2杯同時",
                "フィリップスEP5547/93（philips.co.kr、12/9）：定価999,000ウォン、SSGベルスニコリア949,950ウォン（4%・49,050ウォン、12/16午前4時まで、12/14到着）、オリーブヤング1,028,500ウォン、エヌリ最安846,170ウォン（12/8、送料無料）、Gマーケット862,200ウォン＋3,000ウォン",
                "フィリップス仕様：全自動、温冷20レシピ、ラテゴ自動ミルク0.26L（2部品・10秒洗浄・食洗機対応）、セラミック12段、15bar、1.8L、豆275g、1,400W、TFT・プロフィール4＋ゲスト、アクアクリーン最大5,000杯、クイックスタート、騒音40%減、2年無償、8kg、246×371×433mm",
                "ドロンギECAM290.31.SB（delonghi.com/ko-kr）：ワンタッチ5種（エスプレッソ・コーヒー・ロング・ドピオ+・スチーム）、カラーアイコンタッチ、15bar、1,450W、1.8L、250g、13段、手動スチームワンド、9.44kg、240×440×360mm。価格はダナワ699,560ウォン（12/9）、Gマーケット769,500ウォン（12/7）、カリ868,620ウォン",
                "ブレビルBES870：定価1,200,000ウォン、新世界モール1,100,000ウォン（12/8）、ダナワのブラック1,140,000ウォン（サムスンカード）、30日最安846,000ウォン（11/28）。18段・1,560W・2L・自動ドージング、スマートタンピングなし",
                "原価の仮定：豆1kg25,000ウォンで18gは450ウォン、牛乳1L2,800ウォンで200mlは560ウォン、ラテ1杯1,010ウォン。カフェ5,500ウォンなら1杯4,490ウォンの節約、1日1杯30日で134,700ウォン、回収は278杯（9.3か月）、212杯（7.1か月）、156杯（5.2か月）",
                "画像：ブレビル公式5枚（製品・タンピング・側面・2杯・ブラック）、フィリップス公式製品1枚、ドロンギ公式2枚（製品・生活シーン）。AI生成0枚、実物写真のみ",
            ],
            "tips": "価格と配送日は2026年12月9日午前にブレビル公式、フィリップス公式、SSG、ダナワ、エヌリ、オリーブヤングで確認した値で、カード条件・クーポン・在庫により変わります。オープン最安は販売店が1社のみの例があるため公式価格を併記しました。1杯の原価と回収期間は豆1kg25,000ウォン・牛乳1L2,800ウォン・カフェラテ5,500ウォンを仮定した計算で、実際の支出とは異なる場合があります。15barと9barは測定点が異なり単純比較できません。情報提供が目的で、Coupangパートナーズのリンクから少額の手数料を得ます。",
        },
        "zh": {
            "title": "125万韩元Breville半自动 对 95万韩元Philips全自动 — 12月家庭咖啡馆，每天一杯选哪台",
            "summary": "以12月9日上午实际支付价计，Breville Barista Express Impress（BES876）在SSG为1,250,000韩元（三星卡1,235,000韩元），Philips LatteGo 5500（EP5547/93）官方价999,000韩元，叠加4%立减后为949,950韩元。差价为300,050韩元，按开放平台最低价为403,830韩元。Breville提供25档研磨、18克粉量、10公斤自动压粉与9bar、93度萃取；Philips一键完成20种配方，LatteGo奶缸10秒冲洗。假设咖啡豆每公斤25,000韩元、牛奶每升2,800韩元，一杯拿铁成本约1,010韩元，与咖啡店5,500韩元相比，回本约9.3个月（Breville）或7.1个月（Philips）。文中同时比较70万韩元档的De'Longhi Magnifica Evo与110万韩元的Breville BES870。",
            "description": ZH,
            "tasteReview": [
                "Breville BES876（breville.com/ko-kr，12/9）：官方1,300,000韩元；SSG 1,250,000韩元（立减5万，截至12/27，12/11送达，评价4.9/147条）；Danawa银色最低1,250,000韩元（12/8，30家）；Enuri三星卡1,235,000韩元（12/9）；黑、白1,300,000韩元",
                "Breville规格：半自动，15bar泵、9bar萃取，1,850W，2L水箱，250克豆仓，25档锥形磨盘，智能粉量与记忆，Impress压粉10公斤、7度，54mm手柄18克，PID 93度，130度蒸汽，330×410×380mm，11kg，压力表，双杯同时",
                "Philips EP5547/93（philips.co.kr，12/9）：官方999,000韩元；SSG（Versuni Korea）949,950韩元（4%、49,050韩元，截至12/16 04:00，12/14送达）；Olive Young 1,028,500韩元；Enuri最低846,170韩元（12/8，包邮）；Gmarket 862,200韩元＋3,000韩元",
                "Philips规格：全自动，冷热共20种配方，LatteGo自动奶0.26L（两件式、10秒冲洗、可洗碗机），陶瓷磨盘12档，15bar，1.8L，275克豆仓，1,400W，TFT、4个档案＋访客，AquaClean最多5,000杯，Quick Start，噪音降低40%，两年保修，8kg，246×371×433mm",
                "De'Longhi ECAM290.31.SB（delonghi.com/ko-kr）：5种一键（浓缩、咖啡、长萃、双份+、蒸汽），彩色图标触屏，15bar，1,450W，1.8L，250g，13档，手动蒸汽棒，9.44kg，240×440×360mm。价格：Danawa 699,560韩元（12/9）、Gmarket 769,500韩元（12/7）、Kurly 868,620韩元",
                "Breville BES870：官方1,200,000韩元，新世界商城1,100,000韩元（12/8），Danawa黑色1,140,000韩元（三星卡），30日最低846,000韩元（11/28）。18档、1,560W、2L、自动粉量，无智能压粉",
                "成本假设：豆每公斤25,000韩元时18克为450韩元；牛奶每升2,800韩元时200毫升为560韩元，拿铁1,010韩元。与5,500韩元咖啡店拿铁相比每杯省4,490韩元，每天一杯30天为134,700韩元，回本278杯（9.3个月）、212杯（7.1个月）、156杯（5.2个月）",
                "图片：Breville官方5张（产品、压粉场景、侧面、双杯、黑色）、Philips官方产品1张、De'Longhi官方2张（产品与生活场景）。零AI生成，仅使用实拍图",
            ],
            "tips": "价格与配送日为2026年12月9日上午在Breville、Philips韩国官网及SSG、Danawa、Enuri、Olive Young确认，随银行卡条件、优惠券与库存变动。部分开放平台最低价仅有一个卖家，故同时标注官方价。每杯成本与回本周期基于豆每公斤25,000韩元、牛奶每升2,800韩元、咖啡店拿铁5,500韩元的假设，与实际支出可能不同。15bar与9bar测量点不同，不能直接比较。本文为信息提供，Coupang Partners链接可获得少量佣金。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
