#!/usr/bin/env python3
"""트랙2 — 2026-12-11(금) 65형 TV A vs B: LG 올레드 evo AI C6 vs 삼성 Neo QLED QNH80 (4개국어).

실측 근거 (2026-12-11 08:2x~08:5x KST, LGE.COM 제품 페이지·삼성 공식 판매점·에누리 직접 확인)
 - 행사: LGE.COM 연말결산 파이널 세일 2026.12.01~12.17 · 삼성 TV 홀리데이 세일 2026.12.01~12.31
 - LG 올레드 evo AI C6 65 OLED65C6SNA(스탠드형): 판매가 4,430,000원 → 혜택가 3,990,000원(가격 기준일 26.12.11)
   결합할인 적용 시 3,870,300원 표기. 163cm 올레드 4K, 120Hz(VRR 최대 165Hz), 알파11 AI Gen3,
   돌비비전·HDR10·HLG, 돌비애트모스 40W 2.2ch, 응답 0.1ms 미만, HDMI 4개(eARC), Wi-Fi 6E,
   크기 1,441×826×45.1mm(스탠드 포함 1,441×880×230), 16.6kg(18.4kg), VESA 300×200,
   소비전력 150W(정격 494W), 4등급, 2026-03 출시, 인도네시아 생산, 리뷰 5.0(188)
 - 삼성 Neo QLED QNH80 65 KQ65QNH80AFXKR(스탠드형): 출고가 2,590,000원, 삼성 공식 판매점 2,215,000원(14%),
   오픈마켓 최저 2,156,500원(삼성카드 2,146,500원, 2026-12-11 갱신). 163cm 미니LED 4K, 144Hz,
   NQ4 AI Gen2, HDR10+, 돌비애트모스 30W 2.0ch, HDMI 4개, 무게 17.2kg(17.6kg), 스탠드 폭 1,210mm,
   소비전력 250W, 4등급, 연간 에너지비용 62,000원, 2026-04 출시, 베트남 생산
 - 이미지: LGE.COM 제품 갤러리(앞면·치수·후면) 3장 + 삼성 공식 판매점 제품컷 1장 + 삼성 제공 상세 연출컷 1장.
   AI 생성 0장. 저작 도구는 로컬 PIL(카드 배치·표·문자만).
"""
from brand_bf_common import publish, q

SLUG = "lg-oled-evo-c6-65-oled65c6sna-vs-samsung-neo-qled-qnh80-65-kq65qnh80afxkr-price-2026-12-11"
P = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object/public/post-images/"
C = P + "tv-1211-cover.jpg"
G1 = P + "tv-1211-lg.jpg"
G2 = P + "tv-1211-ss.jpg"
G3 = P + "tv-1211-price.jpg"
G4 = P + "tv-1211-spec.jpg"
G5 = P + "tv-1211-dim.jpg"
G6 = P + "tv-1211-ss-living.jpg"
G7 = P + "tv-1211-check.jpg"

KO = """12월 둘째 주, 65형 TV를 사려고 두 사이트를 나란히 열었다. 한쪽은 3,990,000원, 다른 쪽은 2,156,500원이다. 화면 크기는 둘 다 163cm(65형)이고, 둘 다 4K이며, 둘 다 2026년형이다. 이 183만 원 차이는 화면 크기가 아니라 빛을 만드는 방식에서 나온다. LG는 픽셀이 직접 빛나는 올레드, 삼성은 백라이트를 촘촘히 깐 미니LED다.

두 제품 모두 지금 연말 행사 중이다. LG는 12월 17일까지, 삼성은 12월 31일까지다. 오늘(12월 11일) 오전에 실제 결제 화면 기준으로 확인한 금액과 조건을 정리했다.

1. 오늘 실제로 내는 돈
- LG 올레드 evo AI C6 65(OLED65C6SNA, 스탠드형): 판매가 4,430,000원, LGE.COM 혜택가 3,990,000원. 앱 쿠폰과 카드 혜택을 모두 적용한 값이고, 결합할인까지 붙이면 3,870,300원이 표시된다. 다른 LG 가전을 함께 사는 경우에 해당하는 조건이다.
- 삼성 Neo QLED QNH80 65(KQ65QNH80AFXKR, 스탠드형): 출고가 2,590,000원. 삼성 공식 판매점 판매가가 2,215,000원(14% 할인)이고, 오픈마켓 최저가는 2,156,500원이다. 삼성카드로 결제하면 2,146,500원까지 내려간다.
- 차액은 1,833,500원이다. 같은 크기, 같은 해상도, 같은 연식에서 이 돈이 패널 방식에 붙는다.

두 숫자는 같은 기준이 아니다. LG 값은 자사몰에서 쿠폰을 다 받은 '혜택가'이고, 삼성 값은 오픈마켓 최저가다. 삼성도 삼성닷컴 카드 결제일 할인(7%)과 캐시백을 적용하면 더 내려가고, LG도 쿠폰을 하나라도 빼면 올라간다. 결제 화면에서 조건을 하나씩 끄고 켜며 최종 금액을 봐야 하는 이유다.

2. 같은 163cm라도 놓는 자리가 다르다
65형은 대각선 163cm다. LG C6는 스탠드 제외 가로 1,441mm, 높이 826mm, 깊이 45.1mm이고, 스탠드를 붙이면 높이 880mm, 깊이 230mm가 된다. 스탠드 폭은 470mm다. 삼성 QNH80은 가로 1,443mm, 높이 831mm(스탠드 포함 867mm), 깊이 52mm이고, 스탠드 폭이 1,210mm다.

폭은 2mm 차이지만 스탠드는 74cm 차이다. 삼성 쪽은 TV 장이 최소 1.3m는 되어야 안정적으로 올라간다. 장 폭이 1.2m 안쪽이라면 삼성은 벽걸이로 가야 하고, 벽걸이 변경은 별도 비용이 붙는다(삼성 공식 판매점 기준 10만 원). LG는 스탠드가 좁아 1.5m 장에도 들어간다.

무게는 LG 16.6kg(스탠드 포함 18.4kg), 삼성 17.2kg(17.6kg)이다. 65형을 혼자 옮기는 건 어느 쪽이든 무리다.

3. 올레드가 유리한 장면
- 영화를 어두운 방에서 본다. 올레드는 검은 화면의 픽셀을 끄기 때문에 블랙이 회색으로 뜨지 않는다. 미니LED는 백라이트가 켜진 만큼 검정이 번진다. 명암비는 이 차이에서 갈린다.
- 옆자리에서 본다. 올레드는 시야각이 넓어 거실 소파 양 끝에서 봐도 색이 유지된다. 미니LED는 각도가 벌어지면 밝기와 색이 떨어진다.
- 게임을 한다. LG C6는 VRR 최대 165Hz, 응답속도 0.1ms 미만, G-Sync·FreeSync 호환이다. 삼성 QNH80은 144Hz에 VRR을 지원하지만 응답속도는 공식 표기에 없다.
- 애플 기기를 쓴다. C6는 돌비비전과 에어플레이2를 지원한다. 돌비비전 콘텐츠를 제대로 보려면 이쪽이다.

4. 미니LED가 유리한 장면
- 낮에 밝은 거실에서 본다. 미니LED는 백라이트로 밝기를 밀어붙일 수 있다. 창이 큰 거실, 스포츠 중계, 밝은 예능을 주로 본다면 이쪽이 편하다.
- 뉴스 티커나 채널 로고가 하루 종일 떠 있다. 올레드는 같은 화면을 오래 고정하면 번인 부담이 생긴다. 요즘은 보호 기능이 좋아졌지만, 하루 8시간 이상 같은 채널을 트는 집이라면 미니LED가 안전하다.
- 예산이 정해져 있다. 같은 65형에서 183만 원을 아끼면 사운드바와 설치, 배송까지 얹고도 남는다.
- 전기요금을 본다. LG C6 소비전력은 150W, 삼성 QNH80은 250W다. 삼성은 연간 에너지비용을 62,000원으로 고지한다. 하루 5시간씩 1년을 켜면 100W 차이는 약 180kWh, 누진 구간에 따라 3만 원대 차이가 된다. 두 회사 모두 4등급이라 등급만 봐서는 이 차이가 보이지 않는다.

5. 스펙을 같은 줄에 놓으면
- 패널: 올레드(픽셀 발광) vs 미니LED(백라이트)
- 주사율: 120Hz·VRR 최대 165Hz vs 144Hz
- 화질 엔진: 알파11 AI Gen3 vs NQ4 AI Gen2
- HDR: 돌비비전·HDR10·HLG vs HDR10+
- 사운드: 40W 2.2ch vs 30W 2.0ch
- HDMI: 4개(eARC) vs 4개(eARC)
- 소비전력: 150W(정격 494W) vs 250W
- 무게: 16.6kg vs 17.2kg

숫자만 보면 LG가 사운드와 주사율에서 앞서고, 삼성이 밝기와 가격에서 앞선다. 사운드는 40W 2.2ch라도 TV 아래쪽 스피커라는 한계가 있어, 영화를 제대로 보려면 어느 쪽이든 사운드바가 필요하다. 그러면 40W와 30W의 차이는 생각보다 작아진다.

6. 연말 행사 조건, 어디까지 봐야 하나
LG 연말결산 파이널 세일은 12월 1일부터 17일까지다. 연말결산 쿠폰팩(18만 원·10만 원)과 앱 전용 쿠폰이 있고, 이사·웨딩 인증 쿠폰(3%·4%)은 90일간 쓸 수 있다. 여러 가전을 함께 사면 다품목 카드 캐시백이 붙는데, 신한·NH농협(BC 포함)·우리·롯데·하나 카드로 결제해야 하고 간편결제는 제외된다. 캐시백은 배송 완료 후 다음 달 말에 들어온다. 네이버페이 포인트 최대 50만 원 안내도 함께 붙어 있다.

삼성 TV 홀리데이 세일은 12월 1일부터 31일까지다. 삼성 AI TV 인기 모델에는 최대 20만 원 할인 쿠폰이 나오는데, 대상 모델 목록에 65형 QNH80은 없다. 20만 원 쿠폰 대상은 83형·85형·75형이고, 10만 원 쿠폰도 75형·65형 MH80 계열이다. 대신 카드 결제일 할인 7%와 금액대별 캐시백(최대 50만 원), 100만 원 이상 12개월·200만 원 이상 24개월 무이자 할부가 적용된다.

정리하면 이렇다. LG는 12월 17일이 지나면 쿠폰팩이 사라지고, 삼성은 연말까지 유지된다. LG는 다른 가전을 같이 살 때 유리하고, 삼성은 단품으로 사도 카드 할인이 붙는다.

7. 어느 쪽을 사야 하나
- 영화·드라마가 중심이고 방을 어둡게 만든다: LG C6. 블랙과 명암비가 이 가격대에서 가장 큰 차이를 만든다.
- 낮에 창이 큰 거실, 스포츠·뉴스 중심: 삼성 QNH80. 밝기와 번인 걱정에서 자유롭다.
- PC·콘솔 게임을 165Hz로 즐긴다: LG C6. VRR 165Hz와 0.1ms 응답은 공식 스펙으로 확인된다.
- 200만 원 예산을 넘기기 어렵다: 삼성 QNH80. 남는 돈으로 사운드바와 설치를 붙이는 편이 체감이 크다.
- 거실 장 폭이 1.2m 안쪽이다: LG C6(스탠드 470mm) 또는 벽걸이. 삼성은 스탠드 폭이 1,210mm다.

8. 결제 전에 확인할 것
- 배송·설치: 두 제품 모두 전문 기사 무료 설치가 기본이다. 12월 말 설치는 예약이 먼저 찬다. 25일 전에 쓰려면 이번 주에 결제해야 한다.
- 벽걸이: 삼성은 스탠드형에서 벽걸이로 바꾸면 10만 원이 붙는다(공식 판매점 기준). LG는 설치 환경에 따라 다르다.
- 에너지: 삼성 QNH80 연간 에너지비용 62,000원 고지. LG C6는 소비전력 150W로 표기된다.
- 카드: LG 다품목 캐시백은 지정 카드·간편결제 제외 조건이 있고, 삼성카드 7%는 행사카드 조건이 붙는다.
- 반품: 대형 TV는 개봉·설치 후 단순 변심 반품이 어렵다. 설치 기사 입회 아래 화면 불량(불량 화소·백라이트 얼룩)을 먼저 확인해야 한다.

두 제품 모두 2026년형이고, 두 회사 모두 올해 라인업을 4등급 에너지효율로 냈다. 크기와 해상도가 같다면 결국 어디에 돈을 둘지의 문제다. 어두운 방에서 영화를 보는 시간이 많다면 패널에, 낮의 거실과 예산이라면 밝기와 가격에 두면 된다."""

EN = """This week I opened two stores side by side for a 65-inch TV. One showed 3,990,000 won, the other 2,156,500 won. Both screens measure 163cm, both are 4K, and both are 2026 models. The 1.83 million won gap is not about size; it is about how each set makes light. LG's is an OLED, where each pixel emits its own light. Samsung's is a mini-LED, lit by a dense backlight.

Both are on year-end promotions right now: LG runs to December 17 and Samsung to December 31. Here are the amounts and conditions confirmed at checkout on the morning of December 11.

1. What you actually pay today
- LG OLED evo AI C6 65 (OLED65C6SNA, stand): list 4,430,000 won, LGE.COM benefit price 3,990,000 won, after app coupons and card benefits; with bundle discounts the page shows 3,870,300 won, which applies when buying other LG appliances.
- Samsung Neo QLED QNH80 65 (KQ65QNH80AFXKR, stand): list 2,590,000 won; an official Samsung dealer sells it at 2,215,000 won (14% off), and the lowest open-market price is 2,156,500 won, or 2,146,500 won with a Samsung card.
- The gap is 1,833,500 won for the same size, resolution and model year.

The two numbers are not measured the same way. LG's is a coupon-stacked benefit price on its own store; Samsung's is an open-market low. Samsung also has a 7% card discount and cashback at Samsung.com, and LG's price rises if you skip a coupon. That is why the checkout screen, not the listing, decides the final amount.

2. Same 163cm, different footprint
65 inches is 163cm diagonally. The LG C6 measures 1,441 x 826 x 45.1mm without the stand, 880mm tall and 230mm deep with it, and the stand is 470mm wide. The Samsung QNH80 is 1,443 x 831mm (867mm with the stand) and 52mm deep, on a stand 1,210mm wide.

The panels differ by 2mm; the stands differ by 74cm. Samsung needs a console at least 1.3m wide to sit safely. If your cabinet is under 1.2m, Samsung means wall-mounting, which costs extra (100,000 won at an official dealer), while LG's narrower stand fits a 1.5m cabinet. Weight is 16.6kg (18.4kg with stand) for LG and 17.2kg (17.6kg) for Samsung; neither is a one-person lift.

3. Where OLED wins
- Movies in a dark room: OLED turns pixels off, so black stays black; a mini-LED backlight bleeds. Contrast is decided here.
- Watching from the side: OLED holds colour across a wide angle; mini-LED loses brightness and colour as the angle widens.
- Gaming: the C6 offers VRR up to 165Hz, under 0.1ms response, G-Sync and FreeSync. The QNH80 does 144Hz with VRR but lists no response time.
- Apple devices: the C6 supports Dolby Vision and AirPlay 2.

4. Where mini-LED wins
- A bright living room in daylight: a backlight can push brightness, which helps with big windows, sports and variety shows.
- News tickers and channel logos all day: OLED carries burn-in risk with static elements. Protection has improved, but a household that leaves one channel on for eight hours is safer with mini-LED.
- A fixed budget: saving 1.83 million won covers a soundbar, installation and delivery.
- Power: the C6 draws 150W, the QNH80 250W, and Samsung discloses an annual energy cost of 62,000 won. Five hours a day for a year makes 100W about 180kWh, or roughly 30,000 won depending on your tier. Both are grade 4, so the label does not show this gap.

5. Side by side
- Panel: OLED (pixel emissive) vs mini-LED (backlight)
- Refresh: 120Hz, VRR to 165Hz vs 144Hz
- Processor: Alpha 11 AI Gen3 vs NQ4 AI Gen2
- HDR: Dolby Vision, HDR10, HLG vs HDR10+
- Sound: 40W 2.2ch vs 30W 2.0ch
- HDMI: 4 (eARC) vs 4 (eARC)
- Power: 150W (rated 494W) vs 250W
- Weight: 16.6kg vs 17.2kg

On paper LG leads on sound and refresh rate and Samsung on brightness and price. Even 40W 2.2ch is still a downward-firing TV speaker, so a soundbar is needed for films either way, which shrinks the 40W-versus-30W difference.

6. What the promotions actually require
LG's Final Sale runs December 1-17: a coupon pack (180,000 and 100,000 won), app-only coupons, and moving/wedding coupons (3% and 4%) valid for 90 days. Buying several appliances unlocks multi-item card cashback, but only with Shinhan, NH (including BC), Woori, Lotte and Hana cards; simple payments are excluded and cashback arrives the month after delivery. Up to 500,000 Naver Pay points are advertised as well.

Samsung's TV Holiday Sale runs December 1-31. Popular AI TV models get up to 200,000 won coupons, but the 65-inch QNH80 is not on that list; the 200,000 won coupons cover 83-, 85- and 75-inch models and the 100,000 won coupons cover 75-inch and 65-inch MH80 sets. Instead, there is a 7% card payment discount, tiered cashback up to 500,000 won, and 12-month interest-free instalments above 1 million won (24 months above 2 million).

So LG's coupon pack disappears after December 17 while Samsung holds to year-end. LG rewards buying other appliances together; Samsung discounts a single purchase through the card.

7. Which one to buy
- Films and dramas in a dark room: LG C6. Black level and contrast are the biggest difference at this price.
- A bright living room, sports and news: Samsung QNH80. Brightness, and no burn-in worry.
- PC or console gaming at 165Hz: LG C6, with VRR to 165Hz and sub-0.1ms response in the spec sheet.
- A hard 2 million won ceiling: Samsung QNH80, spending the difference on a soundbar and installation.
- A cabinet under 1.2m: LG C6 (470mm stand) or wall-mount; Samsung's stand is 1,210mm wide.

8. Before checkout
- Delivery and installation: both include professional installation free. Late-December slots fill first, so buying this week is safer for a Christmas setup.
- Wall mount: Samsung charges 100,000 won to switch from stand to wall mount at an official dealer; LG varies with the installation site.
- Energy: Samsung discloses 62,000 won a year for the QNH80; LG lists 150W for the C6.
- Cards: LG's multi-item cashback requires specific cards and excludes simple payments, and Samsung's 7% is tied to participating cards.
- Returns: large TVs are hard to return after unboxing and installation. Check for dead pixels and backlight blotches while the installer is present.

Both are 2026 models and both companies rate this year's sets at grade 4 efficiency. At the same size and resolution, it comes down to where the money goes: into the panel if you watch films in the dark, into brightness and price if your living room is bright."""

JA = """12月第2週、65型テレビを買うために2つのサイトを並べて開いた。片方は3,990,000ウォン、もう片方は2,156,500ウォン。画面はどちらも163cm(65型)、どちらも4K、どちらも2026年モデルだ。183万ウォンの差は大きさではなく、光の作り方から来ている。LGは画素が自ら光る有機EL、サムスンはバックライトを細かく敷いたミニLEDだ。

両方とも年末セール中で、LGは12月17日まで、サムスンは12月31日まで。12月11日午前、決済画面で確認した金額と条件をまとめた。

1. 今日実際に払う金額
- LG 有機EL evo AI C6 65(OLED65C6SNA、スタンド型): 販売価格4,430,000ウォン、LGE.COM特典価格3,990,000ウォン。アプリクーポンとカード特典を全て適用した値で、組み合わせ割引まで付けると3,870,300ウォンと表示される(他のLG家電を同時購入する場合の条件)。
- サムスン Neo QLED QNH80 65(KQ65QNH80AFXKR、スタンド型): 希望小売2,590,000ウォン。サムスン公式販売店は2,215,000ウォン(14%引き)、オープンマーケット最安は2,156,500ウォン、サムスンカード決済で2,146,500ウォン。
- 差額は1,833,500ウォン。同じ大きさ、同じ解像度、同じ年式で、この金額がパネル方式に乗る。

両者は基準が違う。LGは自社モールでクーポンを全て使った「特典価格」、サムスンはオープンマーケット最安値だ。サムスンもサムスンドットコムのカード割引7%とキャッシュバックで下がり、LGもクーポンを外せば上がる。だから決済画面で確認する必要がある。

2. 同じ163cmでも置き方が違う
65型は対角163cm。LG C6はスタンドなしで幅1,441mm、高さ826mm、奥行45.1mm、スタンド込みで高さ880mm、奥行230mm、スタンド幅470mm。サムスンQNH80は幅1,443mm、高さ831mm(スタンド込み867mm)、奥行52mm、スタンド幅1,210mm。

画面の幅は2mm差だが、スタンドは74cm差だ。サムスンは最低1.3mのボードが必要で、1.2m以下なら壁掛け(公式販売店で10万ウォン追加)になる。LGはスタンドが狭く1.5mのボードにも収まる。重量はLG 16.6kg(スタンド込み18.4kg)、サムスン17.2kg(17.6kg)。どちらも一人で運ぶのは無理だ。

3. 有機ELが有利な場面
- 暗い部屋で映画を見る。画素を消すので黒が浮かず、ミニLEDはバックライトの分だけ黒がにじむ。コントラストはここで決まる。
- 斜めから見る。有機ELは視野角が広く、ソファの端でも色が保たれる。
- ゲーム。C6はVRR最大165Hz、応答0.1ms未満、G-Sync/FreeSync対応。QNH80は144Hzで応答時間は公表されていない。
- Apple機器。C6はドルビービジョンとAirPlay 2に対応する。

4. ミニLEDが有利な場面
- 昼の明るいリビング。バックライトで輝度を押し上げられる。大きな窓、スポーツ、バラエティ向き。
- ニュースのティッカーやロゴが一日中出る。有機ELは焼き付きの負担がある。保護機能は改善したが、同じチャンネルを8時間以上つける家はミニLEDが安全だ。
- 予算が決まっている。183万ウォン節約すればサウンドバーと設置、配送まで賄える。
- 電気代。C6は150W、QNH80は250Wで、サムスンは年間エネルギー費用62,000ウォンと表示する。1日5時間で年間約180kWh、累進区間により3万ウォン台の差になる。両方とも4等級なので、ラベルだけでは見えない。

5. スペックを同じ行に置くと
- パネル: 有機EL(画素発光) vs ミニLED(バックライト)
- リフレッシュ: 120Hz・VRR最大165Hz vs 144Hz
- 映像エンジン: α11 AI Gen3 vs NQ4 AI Gen2
- HDR: ドルビービジョン・HDR10・HLG vs HDR10+
- サウンド: 40W 2.2ch vs 30W 2.0ch
- HDMI: 4(eARC) vs 4(eARC)
- 消費電力: 150W(定格494W) vs 250W
- 重量: 16.6kg vs 17.2kg

数字ではLGが音とリフレッシュ、サムスンが輝度と価格で上回る。40W 2.2chでも下向きのTVスピーカーなので、映画用にはどちらもサウンドバーが必要で、40Wと30Wの差は小さくなる。

6. 年末セールの条件
LGのファイナルセールは12月1日~17日。クーポンパック(18万・10万ウォン)、アプリ専用クーポン、引越し・結婚認証クーポン(3%・4%、90日有効)がある。複数家電の同時購入でカードキャッシュバックが付くが、新韓・NH農協(BC含む)・ウリ・ロッテ・ハナカード限定で、簡易決済は除外、キャッシュバックは配送完了の翌月末に支給される。

サムスンのTVホリデーセールは12月1日~31日。人気AI TVに最大20万ウォンのクーポンが出るが、65型QNH80は対象外だ(20万ウォンは83・85・75型、10万ウォンは75型と65型MH80系)。代わりにカード決済日割引7%、金額別キャッシュバック最大50万ウォン、100万ウォン以上12回・200万ウォン以上24回の無利息分割がある。

つまりLGは12月17日を過ぎるとクーポンパックが消え、サムスンは年末まで続く。LGはまとめ買い、サムスンは単品でもカード割引が効く。

7. どちらを買うか
- 暗い部屋で映画・ドラマ中心: LG C6。この価格帯で黒とコントラストの差が最も大きい。
- 昼の明るいリビング、スポーツ・ニュース中心: サムスンQNH80。輝度と焼き付き不安から自由。
- PC・コンソールゲームを165Hzで: LG C6。VRR 165Hzと0.1ms未満は公式スペックで確認できる。
- 200万ウォンの予算上限: サムスンQNH80。差額をサウンドバーと設置に回す方が体感が大きい。
- ボード幅1.2m以下: LG C6(スタンド470mm)か壁掛け。サムスンのスタンドは1,210mm。

8. 決済前の確認
- 配送・設置: 両方とも専門業者の無料設置が基本。12月下旬は予約が先に埋まる。
- 壁掛け: サムスンはスタンドから壁掛けに変えると10万ウォン(公式販売店基準)。LGは設置環境による。
- エネルギー: サムスンQNH80は年間62,000ウォン、LG C6は150W表記。
- カード: LGの多品目キャッシュバックは指定カード限定・簡易決済除外、サムスンの7%は対象カード条件付き。
- 返品: 大型TVは開封・設置後の単純返品が難しい。設置業者の立会いで画素欠け・バックライトむらを確認する。

どちらも2026年モデルで、両社とも今年のラインナップはエネルギー効率4等級だ。大きさと解像度が同じなら、結局どこにお金を置くかの問題になる。暗い部屋で映画を見る時間が多いならパネルに、昼のリビングと予算なら輝度と価格に置けばいい。"""

ZH = """12月第二周，为了买65英寸电视，我并排打开了两个网站。一边3,990,000韩元，另一边2,156,500韩元。屏幕都是163厘米(65英寸)，都是4K，都是2026年款。这183万韩元的差额不在于尺寸，而在于发光方式：LG是每个像素自发光的OLED，三星是密集背光的Mini LED。

两款都在年末促销中：LG到12月17日，三星到12月31日。以下是12月11日上午在结算页面确认的金额与条件。

1. 今天实际要付的钱
- LG OLED evo AI C6 65(OLED65C6SNA，底座款)：标价4,430,000韩元，LGE.COM优惠价3,990,000韩元，已叠加App优惠券与银行卡权益；再叠加组合优惠则显示3,870,300韩元(需同时购买其他LG家电)。
- 三星 Neo QLED QNH80 65(KQ65QNH80AFXKR，底座款)：建议零售价2,590,000韩元，三星官方经销店售价2,215,000韩元(14%折扣)，开放平台最低2,156,500韩元，用三星卡结算可至2,146,500韩元。
- 差额1,833,500韩元。相同尺寸、相同分辨率、相同年份，这笔钱落在面板方式上。

两个数字的口径不同：LG是自家商城叠满优惠券的优惠价，三星是开放平台最低价。三星在三星官网还有7%卡折扣和返现，LG少用一张券价格就会上升。所以最终金额要在结算页确认。

2. 同为163厘米，摆放空间不同
65英寸对角163厘米。LG C6不含底座宽1,441毫米、高826毫米、厚45.1毫米，含底座高880毫米、厚230毫米，底座宽470毫米。三星QNH80宽1,443毫米、高831毫米(含底座867毫米)、厚52毫米，底座宽1,210毫米。

屏幕宽度只差2毫米，底座却差74厘米。三星需要至少1.3米宽的电视柜，柜宽不足1.2米就得壁挂(官方经销店加收10万韩元)；LG底座窄，1.5米柜子即可。重量LG 16.6公斤(含底座18.4公斤)，三星17.2公斤(17.6公斤)，都不适合一人搬运。

3. OLED占优的场景
- 暗室看电影：像素可关闭，黑色不发灰；Mini LED的背光会溢光。对比度在这里分高下。
- 侧面观看：OLED视角广，沙发两端颜色保持；Mini LED随角度损失亮度与色彩。
- 游戏：C6支持VRR最高165Hz、响应低于0.1毫秒、G-Sync/FreeSync；QNH80为144Hz，未公布响应时间。
- 苹果设备：C6支持杜比视界与AirPlay 2。

4. Mini LED占优的场景
- 白天明亮的客厅：背光可以顶亮度，适合大窗、体育赛事与综艺。
- 全天滚动新闻条与台标：OLED有烧屏负担。保护功能已改善，但每天同一频道8小时以上的家庭更适合Mini LED。
- 预算固定：省下183万韩元足以加购回音壁、安装与配送。
- 电费：C6功耗150W，QNH80为250W，三星公示年能耗费用62,000韩元。每天5小时一年约180度电，按阶梯电价约差3万韩元。两者都是4级能效，只看标签看不出差别。

5. 并排看规格
- 面板：OLED(像素发光) vs Mini LED(背光)
- 刷新率：120Hz，VRR最高165Hz vs 144Hz
- 画质芯片：α11 AI Gen3 vs NQ4 AI Gen2
- HDR：杜比视界、HDR10、HLG vs HDR10+
- 音响：40W 2.2声道 vs 30W 2.0声道
- HDMI：4个(eARC) vs 4个(eARC)
- 功耗：150W(额定494W) vs 250W
- 重量：16.6公斤 vs 17.2公斤

数字上LG在音响与刷新率领先，三星在亮度与价格领先。40W 2.2声道仍是向下发声的电视扬声器，看电影两者都需要回音壁，40W与30W的差别会缩小。

6. 促销条件细看
LG年终结算最终促销为12月1日至17日：优惠券包(18万、10万韩元)、App专用券、搬家与结婚认证券(3%、4%，90天有效)。多件家电同购可享银行卡返现，但仅限新韩、NH农协(含BC)、友利、乐天、韩亚卡，简易支付不参与，返现在配送完成后次月底发放。另宣传最多50万Naver Pay积分。

三星电视假日促销为12月1日至31日。热门AI电视最多20万韩元优惠券，但65英寸QNH80不在名单内(20万韩元适用于83、85、75英寸，10万韩元适用于75英寸与65英寸MH80系列)。取而代之的是7%卡结算折扣、按金额最高50万韩元返现，以及100万韩元以上12期、200万韩元以上24期免息分期。

也就是说LG的券包在12月17日后消失，三星持续到年末；LG适合成套购买，三星单件也能享受卡折扣。

7. 该买哪一款
- 暗室看电影、追剧为主：LG C6。这个价位段黑色与对比度差别最大。
- 明亮客厅、体育与新闻为主：三星QNH80。亮度高，且无烧屏顾虑。
- PC或主机游戏要165Hz：LG C6，VRR 165Hz与0.1毫秒响应写在规格表上。
- 预算上限200万韩元：三星QNH80，把差价用在回音壁与安装上更划算。
- 电视柜宽度不足1.2米：LG C6(底座470毫米)或壁挂；三星底座宽1,210毫米。

8. 结算前确认
- 配送与安装：两者均含专业免费安装。12月下旬档期先被订满，想赶在圣诞节前用，这周下单更稳。
- 壁挂：三星由底座改壁挂在官方经销店加收10万韩元，LG视安装环境而定。
- 能耗：三星QNH80公示年能耗费用62,000韩元，LG C6标注150W。
- 银行卡：LG多件返现限指定卡且排除简易支付，三星7%需符合活动卡条件。
- 退货：大屏电视开箱安装后难以无理由退货，应在安装师傅在场时确认坏点与背光不均。

两者都是2026年款，两家今年产品都是4级能效。尺寸与分辨率相同时，问题只剩钱花在哪里：常在暗室看电影就投在面板上，白天客厅为主且看重预算就投在亮度与价格上。"""

KO_SECTIONS = [
    {"heading": "화면 크기보다 먼저 볼 세 가지", "body": "첫째는 시청거리다. 65형은 권장 시청거리가 2m 안팎이다. 소파에서 TV까지 2m가 안 나오면 55형이 낫고, 3m가 넘으면 75형이 체감이 크다. 둘째는 장 폭과 벽 구조다. 스탠드 폭이 470mm와 1,210mm로 갈리므로, 콘솔 폭을 재고 벽걸이 가능 여부를 먼저 정해야 한다. 셋째는 빛이다. 창이 크고 낮에 TV를 오래 켜는 집이라면 패널 방식이 만족도를 가른다."},
    {"heading": "패널 방식 3분 정리", "body": "올레드는 픽셀 하나하나가 빛을 낸다. 검은 화면에서 픽셀을 끄기 때문에 명암비가 사실상 무한대이고, 시야각이 넓고 응답속도가 빠르다. 대신 같은 밝기를 내는 데 더 많은 전력이 들고, 정지 화면이 오래 머물면 번인 부담이 있다. 미니LED는 LCD에 촘촘한 백라이트를 붙여 밝기를 올린 방식이다. 밝고 번인 걱정이 없지만, 어두운 장면에서 빛이 번지는 헤일로가 생기고 각도가 벌어지면 색이 빠진다. 어느 쪽이 '더 좋은' 것이 아니라, 어느 방에서 무엇을 보는지가 답을 정한다."},
]

KO_FAQ = [
    {"q": "65형과 163cm는 같은 크기인가요?", "a": "같습니다. TV 크기는 화면 대각선 길이로 표시하고, 65인치는 약 163cm입니다. 두 제품 모두 163cm(65형) 4K이며 베젤 두께만 조금 다릅니다."},
    {"q": "올레드 번인이 실제로 문제가 되나요?", "a": "같은 화면을 오래 고정할 때 생깁니다. 뉴스 하단 티커, 채널 로고, 게임 HUD가 대표적입니다. 최근 모델은 픽셀 디밍과 화면 이동 같은 보호 기능이 있어 일반적인 영화·드라마 시청에서는 부담이 줄었습니다. 다만 하루 8시간 이상 같은 채널을 트는 환경이라면 미니LED가 안전합니다."},
    {"q": "소비전력 150W와 250W는 전기요금에서 얼마 차이인가요?", "a": "차이는 100W입니다. 하루 5시간, 1년이면 약 180kWh로, 누진 구간에 따라 3만 원 안팎 차이가 납니다. 삼성은 QNH80의 연간 에너지비용을 62,000원으로 고지합니다. 두 제품 모두 에너지효율 4등급이라 등급표만으로는 이 차이를 알 수 없습니다."},
    {"q": "삼성 20만 원 쿠폰은 이 모델에 적용되나요?", "a": "적용되지 않습니다. 삼성 TV 홀리데이 세일의 20만 원 쿠폰 대상은 83형·85형·75형이고, 10만 원 쿠폰은 75형과 65형 MH80 계열입니다. 65형 QNH80은 쿠폰 대상이 아니어서 카드 결제일 할인 7%와 금액대별 캐시백으로 혜택이 계산됩니다."},
    {"q": "행사는 언제 끝나나요?", "a": "LG 연말결산 파이널 세일은 12월 17일, 삼성 TV 홀리데이 세일은 12월 31일까지입니다. LG는 17일이 지나면 쿠폰팩이 사라지고, 삼성은 연말까지 카드 할인이 유지됩니다. 가격과 재고는 확인 시점에 따라 바뀔 수 있습니다."},
]

EN_SECTIONS = [
    {"heading": "Three things before screen size", "body": "First, viewing distance: 65 inches wants about 2m; under that, 55 inches is better, and beyond 3m, a 75-inch set feels like the upgrade. Second, cabinet and wall: the stands are 470mm and 1,210mm wide, so measure the console and decide on wall-mounting first. Third, light: in a home with big windows and daytime viewing, the panel type decides satisfaction."},
    {"heading": "Panel types in three minutes", "body": "OLED lights every pixel itself. Turning pixels off gives effectively infinite contrast, wide viewing angles and fast response, at the cost of higher power for the same brightness and some burn-in risk with static images. Mini-LED puts a dense backlight behind an LCD: brighter, no burn-in, but with halos around bright objects in dark scenes and colour loss at wide angles. Neither is simply better; the room and what you watch decide."},
]

EN_FAQ = [
    {"q": "Is 65 inches the same as 163cm?", "a": "Yes. TV sizes are the diagonal measurement, and 65 inches is about 163cm. Both sets here are 163cm (65-inch) 4K, differing only slightly in bezel."},
    {"q": "Is OLED burn-in a real problem?", "a": "It appears with static elements held in place: news tickers, channel logos, game HUDs. Recent models add pixel dimming and screen shift, which reduces the risk for ordinary film and drama viewing. A household that leaves one channel on for eight hours or more a day is safer with mini-LED."},
    {"q": "What do 150W and 250W mean on a power bill?", "a": "The difference is 100W, or about 180kWh over a year at five hours a day, roughly 30,000 won depending on your tariff tier. Samsung discloses an annual energy cost of 62,000 won for the QNH80. Both are grade 4, so the label alone does not show the gap."},
    {"q": "Does Samsung's 200,000 won coupon apply to this model?", "a": "No. The 200,000 won coupons cover 83-, 85- and 75-inch models and the 100,000 won coupons cover 75-inch and 65-inch MH80 sets; the 65-inch QNH80 is not eligible. Its benefit comes from the 7% card payment discount and tiered cashback."},
    {"q": "When do the promotions end?", "a": "LG's Final Sale runs through December 17 and Samsung's TV Holiday Sale through December 31. LG's coupon pack disappears after the 17th, while Samsung's card discount lasts to year-end. Prices and stock can change at any time."},
]

JA_SECTIONS = [
    {"heading": "画面サイズより先に見る3つ", "body": "第一に視聴距離。65型は約2mが目安で、それ未満なら55型、3mを超えるなら75型の方が体感が大きい。第二にボード幅と壁。スタンド幅が470mmと1,210mmで違うため、設置場所を測り壁掛けの可否を先に決める。第三に光。窓が大きく昼間に長時間見る家では、パネル方式が満足度を分ける。"},
    {"heading": "パネル方式を3分で", "body": "有機ELは画素が自ら光る。黒で画素を消すためコントラストは事実上無限大で、視野角が広く応答も速い。同じ明るさにより電力がかかり、静止画が長時間残ると焼き付きの負担がある。ミニLEDは液晶の背後に細かなバックライトを置く方式で、明るく焼き付きがないが、暗い場面で光がにじむハローが生じ、角度が広がると色が抜ける。どちらが優れているかではなく、どの部屋で何を見るかが答えを決める。"},
]

JA_FAQ = [
    {"q": "65型と163cmは同じですか", "a": "同じです。テレビのサイズは画面の対角線で表し、65インチは約163cmです。今回の2機種はどちらも163cm(65型)4Kで、ベゼル幅だけが少し違います。"},
    {"q": "有機ELの焼き付きは実際に問題になりますか", "a": "同じ画面を長時間固定したときに現れます。ニュースのティッカー、チャンネルロゴ、ゲームのHUDが典型です。最近のモデルはピクセルディミングや画面移動などの保護機能があり、通常の映画・ドラマ視聴では負担が減りました。1日8時間以上同じチャンネルをつける環境ならミニLEDが安全です。"},
    {"q": "150Wと250Wは電気代でどれだけ違いますか", "a": "差は100Wです。1日5時間・1年で約180kWh、累進区間により3万ウォン前後の差になります。サムスンはQNH80の年間エネルギー費用を62,000ウォンと表示します。両方とも4等級のため、ラベルだけでは差が分かりません。"},
    {"q": "サムスンの20万ウォンクーポンはこの機種に使えますか", "a": "使えません。20万ウォンクーポンは83・85・75型、10万ウォンは75型と65型MH80系が対象で、65型QNH80は対象外です。代わりにカード決済日割引7%と金額別キャッシュバックで計算されます。"},
    {"q": "セールはいつまでですか", "a": "LGのファイナルセールは12月17日、サムスンのTVホリデーセールは12月31日までです。LGは17日を過ぎるとクーポンパックが消え、サムスンは年末までカード割引が続きます。価格と在庫は時点により変わります。"},
]

ZH_SECTIONS = [
    {"heading": "尺寸之前先看的三个条件", "body": "第一是观看距离：65英寸约需2米，不足2米选55英寸，超过3米选75英寸体感提升更大。第二是电视柜宽度与墙面：两款底座宽470毫米与1,210毫米，先量柜子再决定能否壁挂。第三是光线：窗户大、白天长时间开机的家庭，面板方式决定满意度。"},
    {"heading": "三分钟看懂面板方式", "body": "OLED每个像素自行发光，显示黑色时关闭像素，对比度近乎无限，视角广、响应快；代价是同等亮度更耗电，静止画面久留会有烧屏负担。Mini LED是在液晶背后加密集背光：更亮、无烧屏，但暗场亮物周围会有光晕，视角变大时色彩衰减。没有绝对更好，房间与观看内容决定答案。"},
]

ZH_FAQ = [
    {"q": "65英寸和163厘米是同一尺寸吗？", "a": "是的。电视尺寸按屏幕对角线计算，65英寸约163厘米。这两款都是163厘米(65英寸)4K，仅边框宽度略有差别。"},
    {"q": "OLED烧屏真的是问题吗？", "a": "在固定画面长时间停留时出现，例如新闻滚动条、台标、游戏HUD。近期机型加入像素调光与画面位移等保护，普通看电影追剧风险已降低。但每天同一频道8小时以上的环境，Mini LED更稳妥。"},
    {"q": "150W与250W在电费上差多少？", "a": "相差100W。每天5小时、一年约180度电，按阶梯电价约差3万韩元。三星公示QNH80年能耗费用62,000韩元。两者都是4级能效，只看标签看不出差距。"},
    {"q": "三星20万韩元优惠券适用于这款吗？", "a": "不适用。20万韩元券覆盖83、85、75英寸，10万韩元券覆盖75英寸与65英寸MH80系列，65英寸QNH80不在其中。它的优惠来自7%卡结算折扣与按金额返现。"},
    {"q": "促销什么时候结束？", "a": "LG年终最终促销到12月17日，三星电视假日促销到12月31日。LG的券包17日后消失，三星的卡折扣持续到年末。价格与库存可能随时变动。"},
]

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "guide",
    "store": "LG전자 · 삼성전자 공식몰",
    "priceKrw": 3990000,
    "releaseDate": "2026-12-11",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5, G6, G7],
    "exampleItems": [
        {"name": "LG 올레드 evo AI C6 65 (OLED65C6SNA, 스탠드형)", "brand": "LG전자", "priceKrw": 3990000,
         "imageUrl": G1, "category": "65형 올레드 TV",
         "affiliateUrl": q("LG 올레드 evo C6 65 OLED65C6SNA"),
         "note": "판매가 4,430,000 → LGE.COM 혜택가 3,990,000원(결합할인 시 3,870,300원) · 120Hz·VRR 165Hz · 40W 2.2ch · 소비전력 150W"},
        {"name": "삼성 Neo QLED QNH80 65 (KQ65QNH80AFXKR, 스탠드형)", "brand": "삼성전자", "priceKrw": 2156500,
         "imageUrl": G2, "category": "65형 미니LED TV",
         "affiliateUrl": q("삼성 Neo QLED QNH80 65 KQ65QNH80AFXKR"),
         "note": "출고가 2,590,000 → 공식 판매점 2,215,000원(14%) · 오픈마켓 최저 2,156,500원 · 144Hz · 30W 2.0ch · 소비전력 250W"},
    ],
    "i18n": {
        "ko": {
            "title": "같은 163cm인데 178만 원 차이 — LG 올레드 C6 65 vs 삼성 Neo QLED QNH80 65, 12월 11일 실측",
            "summary": "같은 65형(163cm) 4K 2026년형 TV 두 대를 12월 11일 오전 실결제 기준으로 비교했다. LG 올레드 evo AI C6(OLED65C6SNA)는 판매가 4,430,000원에서 LGE.COM 혜택가 3,990,000원, 삼성 Neo QLED QNH80(KQ65QNH80AFXKR)은 출고가 2,590,000원에서 공식 판매점 2,215,000원·오픈마켓 최저 2,156,500원이다. 차액 1,833,500원. LG는 12월 17일까지 연말결산 파이널 세일, 삼성은 12월 31일까지 TV 홀리데이 세일을 진행 중이며, 패널 방식(올레드·미니LED), 스탠드 폭(470mm·1,210mm), 소비전력(150W·250W), 사운드(40W·30W)가 실제 선택을 가른다.",
            "description": KO,
            "tasteReview": [
                "가격(12/11 오전 확인): LG C6 65 4,430,000 → 3,990,000원(LGE.COM 혜택가, 결합할인 3,870,300원) / 삼성 QNH80 65 2,590,000 → 공식 판매점 2,215,000원(14%) → 오픈마켓 2,156,500원(삼성카드 2,146,500원) · 차액 1,833,500원",
                "행사: LGE.COM 연말결산 파이널 세일 12/1~12/17(쿠폰팩 18만·10만 원, 앱 전용, 이사 3%·웨딩 4%) · 삼성 TV 홀리데이 세일 12/1~12/31(카드 7%, 캐시백 최대 50만 원, 100만↑12개월·200만↑24개월 무이자)",
                "LG C6 스펙: 163cm 올레드 4K · 120Hz(VRR 최대 165Hz) · 알파11 AI Gen3 · 돌비비전·HDR10·HLG · 돌비애트모스 40W 2.2ch · 응답 0.1ms 미만 · G-Sync·FreeSync · HDMI 4(eARC) · Wi-Fi 6E · 1,441×826×45.1mm(스탠드 880mm) · 16.6kg · 소비전력 150W · 4등급 · 리뷰 5.0(188)",
                "삼성 QNH80 스펙: 163cm 미니LED 4K · 144Hz · NQ4 AI Gen2 · HDR10+ · 돌비애트모스 30W 2.0ch · HDMI 4 · 1,443×831(867)×52mm · 스탠드 폭 1,210mm · 17.2kg · 소비전력 250W · 4등급 · 연간 에너지비용 62,000원",
                "설치: LG 스탠드 폭 470mm vs 삼성 1,210mm — 삼성은 1.2m 이하 장에서 벽걸이 필요, 공식 판매점 기준 벽걸이 전환 10만 원 추가",
                "삼성 쿠폰 주의: 20만 원 쿠폰은 83·85·75형, 10만 원은 75형·65형 MH80 계열 — 65형 QNH80은 쿠폰 대상 아님",
                "LG 조건 주의: 다품목 카드 캐시백은 신한·NH(BC)·우리·롯데·하나 카드, 간편결제 제외, 배송 완료 후 익월 말 지급",
                "소비전력 차 100W = 하루 5시간·1년 약 180kWh, 누진 구간에 따라 3만 원 안팎",
                "이미지: LGE.COM 공식 제품컷 3장(앞면·치수·후면) + 삼성 공식 판매점 제품컷 1장 + 삼성 제공 상세 연출컷 1장. AI 생성 0장",
            ],
            "tips": "가격은 2026년 12월 11일 오전 8시 20~50분에 LGE.COM 제품 페이지와 삼성 공식 판매점·가격비교 사이트에서 직접 확인한 값입니다. LG 혜택가는 앱 쿠폰과 카드 혜택을 모두 적용한 값이며 결합할인·다품목 조건에 따라 달라지고, 삼성 오픈마켓 최저가는 판매처 재고와 카드 조건에 따라 바뀝니다. 쿠폰 대상 모델과 카드 조건은 행사 안내문 기준이므로 결제 화면에서 최종 금액을 확인하세요. 이 글은 정보 제공 목적이며 쿠팡 파트너스 링크로 일정액의 수수료를 받을 수 있습니다.",
            "sections": KO_SECTIONS,
            "faq": KO_FAQ,
        },
        "en": {
            "title": "Same 163cm, 1.83 million won apart — LG OLED C6 65 vs Samsung Neo QLED QNH80 65, priced on December 11",
            "summary": "Two 65-inch (163cm) 4K 2026 TVs compared at the checkout counter on the morning of December 11. The LG OLED evo AI C6 (OLED65C6SNA) lists at 4,430,000 won with an LGE.COM benefit price of 3,990,000 won; the Samsung Neo QLED QNH80 (KQ65QNH80AFXKR) lists at 2,590,000 won, sells for 2,215,000 won at an official dealer and 2,156,500 won at the open-market low. The gap is 1,833,500 won. LG's Final Sale runs to December 17 and Samsung's Holiday Sale to December 31; the real decision comes down to panel type (OLED vs mini-LED), stand width (470mm vs 1,210mm), power draw (150W vs 250W) and sound (40W vs 30W).",
            "description": EN,
            "tasteReview": [
                "Price (checked the morning of 12/11): LG C6 65 4,430,000 to 3,990,000 won (LGE.COM benefit price, 3,870,300 with bundle discount); Samsung QNH80 65 2,590,000 to 2,215,000 won at an official dealer (14%) and 2,156,500 won on the open market (2,146,500 with a Samsung card); gap 1,833,500 won",
                "Promotions: LGE.COM Final Sale December 1-17 (coupon pack 180,000 and 100,000 won, app-only coupons, moving 3% and wedding 4%); Samsung TV Holiday Sale December 1-31 (7% card discount, cashback up to 500,000 won, 12-month interest-free over 1 million won and 24 months over 2 million)",
                "LG C6 specs: 163cm OLED 4K; 120Hz with VRR to 165Hz; Alpha 11 AI Gen3; Dolby Vision, HDR10, HLG; Dolby Atmos 40W 2.2ch; sub-0.1ms response; G-Sync and FreeSync; 4 HDMI with eARC; Wi-Fi 6E; 1,441x826x45.1mm (880mm with stand); 16.6kg; 150W; grade 4; 5.0 from 188 reviews",
                "Samsung QNH80 specs: 163cm mini-LED 4K; 144Hz; NQ4 AI Gen2; HDR10+; Dolby Atmos 30W 2.0ch; 4 HDMI; 1,443x831 (867)x52mm; stand 1,210mm wide; 17.2kg; 250W; grade 4; annual energy cost 62,000 won disclosed",
                "Installation: LG stand 470mm vs Samsung 1,210mm - Samsung needs wall-mounting on cabinets under 1.2m, a 100,000 won change at an official dealer",
                "Samsung coupon caveat: the 200,000 won coupons cover 83, 85 and 75 inches and the 100,000 won coupons 75-inch and 65-inch MH80 sets; the 65-inch QNH80 is not eligible",
                "LG caveat: multi-item card cashback requires Shinhan, NH (including BC), Woori, Lotte or Hana cards, excludes simple payments and pays the month after delivery",
                "100W of power draw over five hours a day is about 180kWh a year, roughly 30,000 won at Korean tiered rates",
                "Images: three LGE.COM official product images (front, dimensions, rear), one official dealer product cut and one Samsung-supplied lifestyle image. Zero AI-generated images",
            ],
            "tips": "Prices were checked directly between 8:20 and 8:50 a.m. on December 11, 2026 on the LGE.COM product page, at an official Samsung dealer and on a price-comparison site. The LG benefit price stacks app coupons and card benefits and varies with bundle and multi-item conditions; the open-market low depends on seller stock and card terms. Coupon eligibility and card conditions follow each promotion's terms, so confirm the final amount at checkout. This is information, and the Coupang Partners links earn a small commission.",
            "sections": EN_SECTIONS,
            "faq": EN_FAQ,
        },
        "ja": {
            "title": "同じ163cmで183万ウォン差 — LG有機EL C6 65 vs サムスンNeo QLED QNH80 65、12月11日実測",
            "summary": "同じ65型(163cm)4K 2026年モデル2台を12月11日午前の決済額で比較した。LG有機EL evo AI C6(OLED65C6SNA)は4,430,000ウォンからLGE.COM特典価格3,990,000ウォン、サムスンNeo QLED QNH80(KQ65QNH80AFXKR)は2,590,000ウォンから公式販売店2,215,000ウォン・オープンマーケット最安2,156,500ウォン。差額1,833,500ウォン。LGは12月17日までファイナルセール、サムスンは12月31日までホリデーセール中で、パネル方式(有機EL・ミニLED)、スタンド幅(470mm・1,210mm)、消費電力(150W・250W)、サウンド(40W・30W)が選択を分ける。",
            "description": JA,
            "tasteReview": [
                "価格(12/11午前確認): LG C6 65 4,430,000→3,990,000ウォン(LGE.COM特典価格、組み合わせ割引時3,870,300ウォン)、サムスンQNH80 65 2,590,000→公式販売店2,215,000ウォン(14%)→オープンマーケット2,156,500ウォン(サムスンカード2,146,500ウォン)、差額1,833,500ウォン",
                "セール: LGE.COMファイナルセール12/1~17(クーポンパック18万・10万ウォン、アプリ専用、引越し3%・結婚4%)、サムスンTVホリデーセール12/1~31(カード7%、キャッシュバック最大50万ウォン、100万以上12回・200万以上24回無利息)",
                "LG C6仕様: 163cm有機EL 4K、120Hz(VRR最大165Hz)、α11 AI Gen3、ドルビービジョン・HDR10・HLG、ドルビーアトモス40W 2.2ch、応答0.1ms未満、G-Sync/FreeSync、HDMI 4(eARC)、Wi-Fi 6E、1,441×826×45.1mm(スタンド880mm)、16.6kg、150W、4等級、レビュー5.0(188)",
                "サムスンQNH80仕様: 163cmミニLED 4K、144Hz、NQ4 AI Gen2、HDR10+、ドルビーアトモス30W 2.0ch、HDMI 4、1,443×831(867)×52mm、スタンド幅1,210mm、17.2kg、250W、4等級、年間エネルギー費用62,000ウォン",
                "設置: LGスタンド470mm vs サムスン1,210mm。1.2m以下のボードでは壁掛けが必要で、公式販売店基準で10万ウォン追加",
                "サムスン注意: 20万ウォンクーポンは83・85・75型、10万ウォンは75型と65型MH80系。65型QNH80は対象外",
                "LG注意: 多品目カードキャッシュバックは新韓・NH(BC)・ウリ・ロッテ・ハナ限定、簡易決済除外、配送完了の翌月末支給",
                "消費電力差100W=1日5時間・1年約180kWh、累進区間により3万ウォン前後",
                "画像: LGE.COM公式3枚(前面・寸法・背面)+サムスン公式販売店1枚+サムスン提供の演出カット1枚。AI生成0枚",
            ],
            "tips": "価格は2026年12月11日午前8時20~50分にLGE.COM製品ページ、サムスン公式販売店、価格比較サイトで直接確認した値です。LGの特典価格はアプリクーポンとカード特典を全て適用した値で、組み合わせ・多品目条件により変わります。サムスンのオープンマーケット最安は販売店在庫とカード条件で変動します。クーポン対象とカード条件は各セールの案内基準のため、決済画面で最終金額を確認してください。情報提供が目的で、Coupangパートナーズのリンクから少額の手数料を得ます。",
            "sections": JA_SECTIONS,
            "faq": JA_FAQ,
        },
        "zh": {
            "title": "同为163厘米却差183万韩元——LG OLED C6 65对比三星 Neo QLED QNH80 65，12月11日实价",
            "summary": "同尺寸65英寸(163厘米)4K 2026年款两台电视，按12月11日上午的结算价比较。LG OLED evo AI C6(OLED65C6SNA)标价4,430,000韩元、LGE.COM优惠价3,990,000韩元；三星 Neo QLED QNH80(KQ65QNH80AFXKR)标价2,590,000韩元、官方经销店2,215,000韩元、开放平台最低2,156,500韩元。差额1,833,500韩元。LG年终最终促销至12月17日，三星假日促销至12月31日；真正决定选择的是面板方式(OLED与Mini LED)、底座宽度(470与1,210毫米)、功耗(150与250W)与音响(40与30W)。",
            "description": ZH,
            "tasteReview": [
                "价格(12/11上午确认)：LG C6 65 4,430,000降至3,990,000韩元(LGE.COM优惠价，叠加组合优惠3,870,300韩元)；三星QNH80 65 2,590,000降至官方经销店2,215,000韩元(14%)、开放平台2,156,500韩元(三星卡2,146,500韩元)；差额1,833,500韩元",
                "促销：LGE.COM年终最终促销12/1-17(优惠券包18万、10万韩元，App专用券，搬家3%、结婚4%)；三星电视假日促销12/1-31(卡7%、返现最高50万韩元、100万以上12期与200万以上24期免息)",
                "LG C6规格：163厘米OLED 4K、120Hz(VRR最高165Hz)、α11 AI Gen3、杜比视界/HDR10/HLG、杜比全景声40W 2.2声道、响应低于0.1毫秒、G-Sync/FreeSync、HDMI 4(eARC)、Wi-Fi 6E、1,441×826×45.1毫米(含底座880毫米)、16.6公斤、150W、4级能效、评分5.0(188条)",
                "三星QNH80规格：163厘米Mini LED 4K、144Hz、NQ4 AI Gen2、HDR10+、杜比全景声30W 2.0声道、HDMI 4、1,443×831(867)×52毫米、底座宽1,210毫米、17.2公斤、250W、4级能效、年能耗费用62,000韩元",
                "安装：LG底座470毫米 vs 三星1,210毫米。柜宽不足1.2米需壁挂，官方经销店加收10万韩元",
                "三星注意：20万韩元券覆盖83、85、75英寸，10万韩元券覆盖75英寸与65英寸MH80系列，65英寸QNH80不在其中",
                "LG注意：多件卡返现限新韩、NH(含BC)、友利、乐天、韩亚卡，排除简易支付，配送完成后次月底发放",
                "功耗差100W：每天5小时一年约180度电，按阶梯电价约3万韩元",
                "图片：LGE.COM官方3张(正面、尺寸、背面)+三星官方经销店1张+三星提供场景图1张，零AI生成",
            ],
            "tips": "价格于2026年12月11日上午8:20至8:50在LGE.COM产品页、三星官方经销店与比价网站直接确认。LG优惠价为叠加App券与银行卡权益后的金额，随组合与多件条件变化；三星开放平台最低价取决于卖家库存与卡条件。优惠券适用范围与卡条件以各活动说明为准，请在结算页确认最终金额。本文仅供信息参考，Coupang Partners链接可获得少量佣金。",
            "sections": ZH_SECTIONS,
            "faq": ZH_FAQ,
        },
    },
}

if __name__ == "__main__":
    publish(POST)
