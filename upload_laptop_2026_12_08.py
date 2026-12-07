#!/usr/bin/env python3
"""트랙2 — 2026-12-08(화) 300만원대 AI 노트북 A vs B: 맥북 프로 14 M6 vs 갤럭시 북6 프로 16 (4개국어).

실측 근거 (2026-12-08 08:2x~09:0x KST)
 - 애플 온라인 스토어(kr) 맥북 프로 구입 페이지: 14형 3,290,000원부터(16GB/1TB), 16형 4,990,000원부터.
   보도(10/28): 329만원, 교육 할인 312만 9,000원, 11/6 출시. 24GB/1TB 출시가 3,630,000원(에누리).
 - 삼성닷컴 제품 페이지(NT960XJG-KC71G) 구조화 데이터: 기준가 3,360,000원, 재고 있음, 2026-12-08 확인.
   같은 페이지 혜택: 카드 7% 결제일 할인, 베스트 리뷰 올리브영 5만원. KC71G 사양: Ultra X7 358H, 16GB, 512GB.
 - 에누리 가격비교 KC71G 512GB: 최저 2,968,000원(전자48, 무료배송), 갱신 2026.12.08.
 - 다나와 KC51G(울트라5·16/512): 최저 2,734,070원, 하이마트 삼성카드 2,648,000원, 갱신 2026.12.08.
 - 32GB/1TB(KD72G) 삼성닷컴 기준가 4,190,000원.
 - 이미지: 애플 공식 제품 갤러리 3장 + 삼성닷컴 공식 제품 이미지·삼성 뉴스룸 보도자료 4장. AI 생성 0장.
"""
from brand_bf_common import publish, q

SLUG = "macbook-pro-14-m6-vs-galaxy-book6-pro-16-nt960xjg-kc71g-price-2026-12-08"
P = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object/public/post-images/"
C = P + "lp-1208-cover.jpg"
G1 = P + "lp-1208-apple-1.jpg?v=2"
G2 = P + "lp-1208-sam-1.jpg?v=2"
G3 = P + "lp-1208-apple-2.jpg?v=2"
G4 = P + "lp-1208-sam-2.jpg?v=2"
G5 = P + "lp-1208-apple-3.jpg?v=2"
G6 = P + "lp-1208-sam-3.jpg?v=2"
G7 = P + "lp-1208-sam-4.jpg?v=2"

KO = """2026년 노트북 시장에서 가장 자주 나온 질문은 "AI가 되느냐"가 아니라 "왜 이렇게 비싸졌느냐"다. 메모리 가격이 오르면서 같은 이름의 노트북이 1년 사이 60만~90만 원씩 올랐다. 애플은 지난 6월 메모리 가격 급등으로 맥북 프로 14의 출고가를 329만 원까지 올렸고, 그 가격이 M6 세대에도 그대로 이어졌다. 삼성 갤럭시 북6 프로 16형도 출시 당시 260만 원대에서 시작했지만 지금 기준가는 336만 원이다.

그래서 300만 원대 예산으로 노트북 한 대를 고르는 사람은 결국 두 모델을 놓고 멈춘다. 14인치 맥북 프로 M6(16GB·1TB·329만 원)와 16인치 갤럭시 북6 프로(코어 울트라 X7·16GB·512GB·기준가 336만 원)다. 12월 8일 오전에 두 회사 공식 스토어와 가격비교 사이트에서 결제 가격을 다시 확인했다.

1. 오늘 실제로 내는 돈
- 맥북 프로 14 M6, 16GB·1TB: 애플 온라인 스토어 3,290,000원. 교육 할인 스토어는 3,129,000원부터(재학·재직 인증 필요). 오픈마켓 최저가가 348만 원대로 오히려 공식가보다 비싸다. 애플 제품은 출시 직후 공식가가 사실상 최저가인 경우가 많다.
- 갤럭시 북6 프로 16 NT960XJG-KC71G, 울트라 X7·16GB·512GB: 삼성닷컴 기준가 3,360,000원(재고 있음). 같은 페이지에 카드 7% 결제일 할인이 걸려 있어 삼성카드로 결제하면 3,124,800원이 된다.
- 오픈마켓 최저가: 에누리 기준 2,968,000원(전자48, 무료배송, 12월 8일 갱신). 삼성닷컴 기준가보다 39만 2,000원 낮다.
- 한 단계 아래 구성: 갤럭시 북6 프로 16 NT960XJG-KC51G(울트라 5·16GB·512GB)는 다나와 최저 2,734,070원, 하이마트에서 삼성카드로 결제하면 2,648,000원이다.
- 한 단계 위 구성: 맥북 프로 14 M6 24GB·1TB는 3,630,000원, 갤럭시 북6 프로 16 32GB·1TB(NT960XJG-KD72G)는 4,190,000원이다.

정리하면 이렇다. 정가로만 보면 맥북이 7만 원 싸고, 실제 시장가로 보면 갤럭시가 32만 2,000원 싸다. 저장 장치는 맥북이 두 배(1TB 대 512GB)다. 같은 돈을 냈을 때 "용량"을 사느냐 "할인"을 받느냐의 차이다.

2. 스펙을 같은 줄에 놓으면
- 칩: 애플 M6는 2나노 공정에 12코어 CPU(슈퍼 코어 2·성능 코어 4·효율 코어 6)와 12코어 GPU, 듀얼 16코어 뉴럴엔진을 얹었다. 인텔 코어 울트라 X7 358H는 18A 공정에 16코어(성능 4·효율 8·저전력 효율 4)·16스레드, 최대 4.8GHz, 18MB 캐시다.
- AI 연산: 갤럭시 쪽 NPU는 최대 50 TOPS(인텔 표기), 내장 GPU 아크 B390은 122 TOPS(INT8)를 표기한다. 애플은 뉴럴엔진 성능을 TOPS로 공개하지 않는다. 대신 "M5 대비 온디바이스 AI 작업 최대 25% 향상, 뉴럴엔진 최대 1.9배"라는 자사 비교 수치를 내놨다.
- 메모리: 둘 다 16GB가 기본이고 둘 다 판매 후 업그레이드가 안 된다. 맥북은 16GB에서 153GB/s, 24GB·32GB 구성에서 170GB/s다. 갤럭시는 LPDDR5X 온보드다.
- 저장 장치: 맥북 1TB 기본·최대 4TB. 갤럭시 512GB 기본이고, 비어 있는 M.2 슬롯이 하나 있어 나중에 SSD를 추가할 수 있다. 맥북은 저장 장치 추가가 불가능하다.
- 화면: 맥북은 14.2인치 미니LED(Liquid Retina XDR) 3024×1964, 120Hz 가변, HDR 1600니트·SDR 1000니트다. 갤럭시는 16인치 다이내믹 AMOLED 2X 2880×1800, 30~120Hz 가변, 터치 지원, HDR 1000니트·SDR 500니트다.
- 배터리: 맥북 72.4Wh, 동영상 스트리밍 최대 24시간(무선 인터넷 16시간). 갤럭시 78.07Wh, 동영상 재생 최대 30시간(제조사 표기).
- 무게·두께: 맥북 1.55kg·15.5mm, 갤럭시 1.59kg·11.9mm.
- 포트: 맥북 썬더볼트4 3개, HDMI, SDXC 카드 슬롯, 맥세이프 3, 헤드폰 잭. 갤럭시 썬더볼트4 2개, USB-A 1개, HDMI 2.1(8K60·5K120), 헤드폰 잭.
- 무선: 맥북 와이파이 7·블루투스 6, 갤럭시 와이파이 7·블루투스 5.4.
- 카메라: 맥북 1200만 화소 센터 스테이지(데스크 뷰), 갤럭시 200만 화소 FHD.
- 소프트웨어: 맥북 macOS 27, 갤럭시 윈도우 11 홈(Copilot+ PC).

3. 숫자만으로 결론이 안 나는 이유
TOPS와 뉴럴엔진은 단위가 다르다. 갤럭시의 50 TOPS는 NPU 단독 수치이고, GPU 122 TOPS를 더하면 플랫폼 전체 숫자는 170 TOPS가 넘는다. 애플은 뉴럴엔진과 GPU를 합친 수치를 공개하지 않는다. 그래서 "누가 AI를 더 잘하느냐"를 이 표만으로 정할 수 없다.

제조사가 내놓은 비교 수치도 기준 모델이 다르다. M6의 "그래픽 30% 향상"은 M5(10코어 GPU·32GB)와의 비교이고, 인텔의 122 TOPS는 INT8 피크값이다. 실제 체감은 돌리는 모델과 메모리 대역폭에서 갈린다. 로컬에서 70억~200억 파라미터 모델을 돌리는 사람이라면 TOPS보다 메모리 용량과 대역폭이 먼저다. 그 기준에서는 맥북 24GB(170GB/s)와 갤럭시 32GB 구성이 출발점이고, 16GB 기본형은 둘 다 빠듯하다.

4. 실사용에서 갈리는 다섯 가지
첫째, 화면 크기와 터치다. 16인치 AMOLED에 터치가 필요하면 답은 하나다. 문서 두 개를 나란히 놓거나, 강의 자료에 직접 필기하는 용도라면 갤럭시가 맞다. 반대로 색 정확도와 HDR 밝기가 중요한 영상·사진 작업은 맥북의 1600니트 미니LED가 낫다.

둘째, 화상회의다. 맥북은 1200만 화소 센터 스테이지 카메라에 6스피커, 마이크 3개다. 갤럭시는 200만 화소 카메라에 쿼드 스피커다. 재택 회의가 하루 두세 번 있는 직업이라면 이 차이는 하드웨어 스펙표보다 크게 체감된다.

셋째, 포트와 확장이다. SD 카드를 바로 꽂아야 하는 사진 작업은 맥북이 편하다. USB-A 장치(보안 키, 무선 마우스 수신기, 오래된 프린터)를 그대로 쓰는 사무실이라면 갤럭시가 편하다.

넷째, 저장 장치와 업그레이드다. 맥북 1TB는 넉넉하지만 한 번 사면 끝이다. 갤럭시 512GB는 지금은 좁지만, 나중에 1TB SSD를 10만 원대에 추가할 수 있다. 4년 이상 쓰면서 영상 소스를 쌓는 사람은 이 차이를 계산에 넣어야 한다.

다섯째, 배터리와 무게다. 갤럭시는 제조사 표기 30시간, 두께 11.9mm다. 맥북은 24시간, 15.5mm다. 실사용 배터리는 표기와 다르게 나오지만, 하루 종일 충전기 없이 쓰는 출장이 잦다면 두 모델 모두 후보이고, 어느 쪽이든 16인치급 성능을 1.5kg대로 들고 다닐 수 있다는 점이 2026년 노트북의 달라진 부분이다.

5. 어떤 사람이 어느 쪽인가
- 앱 개발·서버 개발·빌드가 하루의 절반: 맥북. Xcode 빌드가 M5 대비 최대 1.3배 빠르고, 유닉스 기반 터미널과 배터리 24시간이 강점이다. 다만 도커와 여러 언어 런타임을 같이 돌린다면 16GB는 부족하다. 24GB(363만 원)를 권한다.
- 영상 편집·사진 보정: 맥북. ProRes 인코딩·디코딩 엔진과 1600니트 HDR 화면, SDXC 슬롯이 한 몸처럼 쓰인다. 윈도우 전용 플러그인이 필수라면 예외다.
- 오피스·인강·필기·큰 화면: 갤럭시. 16인치 터치 AMOLED와 2,734,070원(울트라 5 구성)이라는 가격은 300만 원 예산에서 가장 넓은 화면을 준다.
- 윈도우 전용 업무(사내 프로그램, CAD, 한글 문서 양식): 갤럭시. 이 조건은 가격과 무관하게 결정된다.
- 5년 이상 오래 쓰고 중고 가치도 따진다: 맥북. 중고 시세 방어는 여전히 애플이 앞선다.

6. 12월에 사는 타이밍과 함정
애플은 연말 할인을 거의 하지 않는다. 대신 교육 할인 스토어(312만 9,000원)와 보상 판매가 있다. 중고 맥북이 있다면 보상 판매 견적을 먼저 받는 편이 낫다. 애플 공식가가 오픈마켓보다 낮은 역전 현상은 연말에도 이어진다.

삼성은 카드 할인이 사실상의 할인이다. 기준가 336만 원에서 7% 결제일 할인을 빼면 312만 4,800원이고, 여기에 삼성닷컴 쿠폰과 사은품이 붙는다. 다만 오픈마켓 최저가(296만 8,000원)가 더 낮으므로, 카드 혜택과 배송·AS를 함께 보고 결정해야 한다.

주의할 점이 하나 있다. 두 모델 모두 메모리가 온보드라 16GB로 사면 16GB로 끝난다. 2026년의 AI 기능은 메모리를 먼저 먹는다. 3년 뒤를 생각한다면 맥북은 24GB, 갤럭시는 32GB 구성을 봐야 하고, 그 순간 예산은 363만 원과 419만 원으로 올라간다. 300만 원 예산을 지키겠다면 16GB를 받아들이고 용도를 좁히는 판단이 필요하다.

가격은 매일 바뀐다. 이 글의 숫자는 2026년 12월 8일 오전에 애플 온라인 스토어, 삼성닷컴 제품 페이지, 에누리·다나와에서 확인한 값이다. 결제 전에 판매 페이지에서 카드 조건과 재고를 다시 확인하는 것이 안전하다.

한 줄로 정리하면 이렇다. 300만 원 이하로 가장 넓은 화면과 윈도우가 필요하면 갤럭시 북6 프로(울트라 5 구성 273만 원대), 330만 원을 쓰더라도 배터리·화상회의·영상 작업·중고 가치를 원하면 맥북 프로 14 M6다. 두 모델의 실제 결제가 차이는 32만 원, 그 32만 원이 사는 것은 저장 장치 512GB와 macOS다.
"""

EN = """The question laptop buyers asked most in 2026 was not whether a machine runs AI but why everything got so expensive. Memory prices pushed same-name models up by 600,000 to 900,000 won in a year. Apple raised the 14-inch MacBook Pro to 3.29 million won in June as memory prices surged, and the M6 generation kept that price. Samsung's 16-inch Galaxy Book6 Pro launched in the 2.6 million won range and now lists at 3.36 million won.

So anyone shopping with a three-million-won budget ends up comparing two machines: the 14-inch MacBook Pro M6 (16GB, 1TB, 3.29 million won) and the 16-inch Galaxy Book6 Pro (Core Ultra X7, 16GB, 512GB, 3.36 million won list). On the morning of December 8 we re-checked checkout prices on both companies' stores and on Korean price-comparison sites.

1. What you actually pay today
- MacBook Pro 14 M6, 16GB/1TB: 3,290,000 won at the Apple Online Store. The education store starts at 3,129,000 won with verification. Open-market listings run around 3.48 million won, above the official price. For Apple, the official price is usually the floor right after launch.
- Galaxy Book6 Pro 16 NT960XJG-KC71G, Ultra X7/16GB/512GB: 3,360,000 won list at Samsung.com, in stock. The page carries a 7% card instant discount, which brings a Samsung Card payment to 3,124,800 won.
- Open-market low: 2,968,000 won on Enuri (seller Jeonja48, free shipping, updated December 8), 392,000 won below Samsung's list price.
- One tier down: Galaxy Book6 Pro 16 NT960XJG-KC51G (Ultra 5, 16GB, 512GB) at a Danawa low of 2,734,070 won, or 2,648,000 won at Hi-Mart with a Samsung Card.
- One tier up: MacBook Pro 14 M6 24GB/1TB at 3,630,000 won, Galaxy Book6 Pro 16 32GB/1TB (NT960XJG-KD72G) at 4,190,000 won.

At list, the Mac is 70,000 won cheaper. At real market prices, the Galaxy is 322,000 won cheaper. The Mac doubles the storage, 1TB against 512GB. For the same money you either buy capacity or take the discount.

2. The specs side by side
- Chip: Apple's M6 is built on a 2nm process with a 12-core CPU (2 super cores, 4 performance, 6 efficiency), a 12-core GPU and a dual 16-core Neural Engine. Intel's Core Ultra X7 358H is built on 18A with 16 cores (4 performance, 8 efficient, 4 low-power efficient), 16 threads, up to 4.8GHz and 18MB of cache.
- AI compute: the Galaxy's NPU is rated up to 50 TOPS by Intel and its Arc B390 integrated GPU at 122 TOPS (INT8). Apple does not publish a TOPS figure for the Neural Engine, offering instead its own comparisons to M5: up to 25% faster on-device AI tasks and up to 1.9x on the Neural Engine.
- Memory: both start at 16GB and neither can be upgraded later. The Mac runs 153GB/s at 16GB and 170GB/s at 24GB or 32GB. The Galaxy uses on-board LPDDR5X.
- Storage: the Mac starts at 1TB and goes to 4TB with no slot. The Galaxy starts at 512GB with one free M.2 slot for a later SSD.
- Display: the Mac has a 14.2-inch mini-LED Liquid Retina XDR at 3024x1964, 120Hz variable, 1600 nits HDR and 1000 nits SDR. The Galaxy has a 16-inch Dynamic AMOLED 2X at 2880x1800, 30-120Hz, touch-enabled, 1000 nits HDR and 500 nits SDR.
- Battery: 72.4Wh in the Mac, up to 24 hours of video streaming and 16 hours of web. 78.07Wh in the Galaxy, up to 30 hours of video by the manufacturer's figure.
- Size and weight: 1.55kg and 15.5mm for the Mac, 1.59kg and 11.9mm for the Galaxy.
- Ports: three Thunderbolt 4, HDMI, SDXC, MagSafe 3 and a headphone jack on the Mac; two Thunderbolt 4, one USB-A, HDMI 2.1 (8K60, 5K120) and a headphone jack on the Galaxy.
- Wireless: Wi-Fi 7 and Bluetooth 6 on the Mac, Wi-Fi 7 and Bluetooth 5.4 on the Galaxy.
- Camera: 12MP Center Stage with Desk View on the Mac, 2MP FHD on the Galaxy.
- Software: macOS 27 versus Windows 11 Home on a Copilot+ PC.

3. Why the numbers do not settle it
TOPS and Neural Engines are not the same unit. The Galaxy's 50 TOPS is the NPU alone, and adding the GPU's 122 TOPS puts the platform above 170 TOPS. Apple publishes no combined figure. No table like this can answer which machine is better at AI.

The manufacturer comparisons also use different baselines. Apple's 30% graphics gain compares with an M5 with a 10-core GPU and 32GB, and Intel's 122 TOPS is an INT8 peak. Real-world results depend on the model and memory bandwidth. If you run 7B to 20B parameter models locally, capacity and bandwidth matter before TOPS. On that measure the Mac at 24GB (170GB/s) and the Galaxy at 32GB are the starting points, and both 16GB base models are tight.

4. Five things that decide it in daily use
Screen and touch: if you need a 16-inch AMOLED touch panel, there is one answer. For side-by-side documents or handwriting on lecture notes, the Galaxy wins. For color accuracy and HDR brightness in video and photo work, the Mac's 1600-nit mini-LED is better.

Video calls: the Mac has a 12MP Center Stage camera, six speakers and three microphones. The Galaxy has a 2MP camera and quad speakers. For someone on two or three calls a day, that gap shows up more than a spec sheet.

Ports: SD cards favor the Mac. Offices full of USB-A devices, from security keys to old printers, favor the Galaxy.

Storage and upgrades: the Mac's 1TB is roomy but final. The Galaxy's 512GB is tight but expandable with a 100,000-won-class 1TB SSD. If you plan to keep the machine four years and pile up video footage, price that in.

Battery and weight: 30 hours and 11.9mm by the manufacturer for the Galaxy, 24 hours and 15.5mm for the Mac. Real battery life differs from the label, but both let you carry 16-inch-class performance at around 1.5kg.

5. Who should buy which
- App or server developers who build half the day: the Mac. Xcode builds up to 1.3x faster than M5, with a Unix terminal and 24-hour battery. If you run Docker and several runtimes, 16GB is not enough; budget for 24GB at 3.63 million won.
- Video editing and photo work: the Mac, with its ProRes engine, 1600-nit HDR screen and SDXC slot. The exception is a Windows-only plug-in workflow.
- Office work, online classes and a big screen: the Galaxy. A 16-inch touch AMOLED at 2,734,070 won for the Ultra 5 build is the most screen per won at this budget.
- Windows-only corporate software, CAD or Hangul form templates: the Galaxy, regardless of price.
- Keeping a machine five years or more and caring about resale: the Mac.

6. December timing and traps
Apple rarely discounts at year-end. It offers the education store at 3,129,000 won and trade-in. If you have an old Mac, get a trade-in quote first. The inversion where the official price sits below open-market listings tends to persist through December.

Samsung's card discount is the real discount. Seven percent off the 3.36 million won list brings it to 3,124,800 won, before coupons and gifts. The open-market low of 2,968,000 won is still lower, so weigh card benefits, delivery and after-sales together.

One caution: both machines have soldered memory, so 16GB is what you keep. AI features in 2026 eat memory first. Planning three years out means 24GB on the Mac or 32GB on the Galaxy, which raises the budget to 3.63 million and 4.19 million won. Holding a three-million-won budget means accepting 16GB and narrowing the workload.

 Prices change daily. The numbers here were read on the morning of December 8, 2026, from the Apple Online Store, Samsung's product page and the Korean comparison sites Enuri and Danawa. Check the card terms and stock on the seller's page before paying.

In one line: under three million won with Windows and the biggest screen, the Galaxy Book6 Pro Ultra 5 at around 2.73 million won; if you will spend 3.3 million for battery, video calls, video work and resale value, the MacBook Pro 14 M6. The real checkout gap is 322,000 won, and what that buys is 512GB of storage and macOS.
"""

JA = """2026年のノートPC市場で最も多かった質問は「AIが動くか」ではなく「なぜこんなに高くなったのか」だった。メモリ価格の上昇で、同じ名前のモデルが1年で60万〜90万ウォン上がった。アップルは6月のメモリ急騰でMacBook Pro 14を329万ウォンまで値上げし、M6世代もその価格を引き継いだ。サムスンのGalaxy Book6 Pro 16インチも発売時は260万ウォン台だったが、いまの基準価格は336万ウォンだ。

300万ウォン台の予算で1台選ぶ人は、結局この2台で止まる。14インチMacBook Pro M6（16GB・1TB・329万ウォン）と、16インチGalaxy Book6 Pro（Core Ultra X7・16GB・512GB・基準336万ウォン）。12月8日午前、両社の公式ストアと韓国の価格比較サイトで支払価格を確認し直した。

1. 今日実際に払う金額
- MacBook Pro 14 M6 16GB/1TB: Appleオンラインストアで3,290,000ウォン。教育ストアは認証のうえ3,129,000ウォンから。オープンマーケットは348万ウォン前後で公式価格より高い。アップルは発売直後、公式価格が実質的な最安になることが多い。
- Galaxy Book6 Pro 16 NT960XJG-KC71G（Ultra X7・16GB・512GB）: サムスンドットコム基準価格3,360,000ウォン（在庫あり）。同ページにカード7%分割払い割引があり、サムスンカードなら3,124,800ウォン。
- オープンマーケット最安: エヌリで2,968,000ウォン（チョンジャ48、送料無料、12月8日更新）。サムスンの基準価格より39万2,000ウォン安い。
- 一つ下の構成: Galaxy Book6 Pro 16 NT960XJG-KC51G（Ultra 5・16GB・512GB）はダナワ最安2,734,070ウォン、ハイマートでサムスンカード決済なら2,648,000ウォン。
- 一つ上の構成: MacBook Pro 14 M6 24GB/1TBは3,630,000ウォン、Galaxy Book6 Pro 16 32GB/1TB（NT960XJG-KD72G）は4,190,000ウォン。

定価ならMacが7万ウォン安く、実売ならGalaxyが32万2,000ウォン安い。ストレージはMacが2倍（1TB対512GB）。同じ金額で「容量」を買うか「値引き」を取るかの違いだ。

2. スペックを同じ行に並べると
- チップ: Apple M6は2ナノプロセスで12コアCPU（スーパー2・高性能4・高効率6）、12コアGPU、デュアル16コアNeural Engine。Intel Core Ultra X7 358Hは18Aプロセスで16コア（P4・E8・LP E4）・16スレッド、最大4.8GHz、18MBキャッシュ。
- AI演算: GalaxyのNPUは最大50 TOPS（インテル表記）、内蔵GPU Arc B390は122 TOPS（INT8）。アップルはNeural EngineのTOPSを公表せず、M5比でオンデバイスAI最大25%向上、Neural Engine最大1.9倍という自社比較を出す。
- メモリ: どちらも16GB基本で、後から増設できない。Macは16GBで153GB/s、24GB・32GBで170GB/s。GalaxyはLPDDR5Xオンボード。
- ストレージ: Macは1TB基本・最大4TBで増設不可。Galaxyは512GB基本で、空きM.2スロットが1つあり後からSSDを追加できる。
- 画面: Macは14.2インチminiLED（Liquid Retina XDR）3024×1964、120Hz可変、HDR 1600ニット・SDR 1000ニット。Galaxyは16インチDynamic AMOLED 2X 2880×1800、30〜120Hz可変、タッチ対応、HDR 1000ニット・SDR 500ニット。
- バッテリー: Mac 72.4Wh、動画ストリーミング最大24時間（Web 16時間）。Galaxy 78.07Wh、動画再生最大30時間（メーカー表記）。
- サイズ・重量: Mac 1.55kg・15.5mm、Galaxy 1.59kg・11.9mm。
- ポート: MacはThunderbolt 4が3つ、HDMI、SDXC、MagSafe 3、ヘッドホン。GalaxyはThunderbolt 4が2つ、USB-A 1つ、HDMI 2.1（8K60・5K120）、ヘッドホン。
- 無線: MacはWi-Fi 7・Bluetooth 6、GalaxyはWi-Fi 7・Bluetooth 5.4。
- カメラ: Macは1200万画素センターステージ（デスクビュー）、Galaxyは200万画素FHD。
- OS: macOS 27 対 Windows 11 Home（Copilot+ PC）。

3. 数字だけでは決まらない理由
TOPSとNeural Engineは単位が違う。Galaxyの50 TOPSはNPU単体で、GPUの122 TOPSを足せばプラットフォーム全体は170 TOPSを超える。アップルは合算値を出さない。この表だけで「どちらがAIに強いか」は決められない。

メーカーの比較値も基準が違う。M6の「グラフィック30%向上」はM5（10コアGPU・32GB）との比較で、インテルの122 TOPSはINT8のピーク値だ。体感は動かすモデルとメモリ帯域で決まる。ローカルで7B〜20Bのモデルを動かすなら、TOPSより容量と帯域が先に効く。その基準ではMacの24GB（170GB/s）とGalaxyの32GBが起点で、16GB基本構成はどちらも厳しい。

4. 実使用で分かれる5点
画面とタッチ: 16インチAMOLEDタッチが必要なら答えは一つ。資料を並べる、講義資料に書き込む用途はGalaxy。色精度とHDRの明るさが要る映像・写真はMacの1600ニットminiLED。

ビデオ会議: Macは1200万画素センターステージに6スピーカー、マイク3つ。Galaxyは200万画素にクアッドスピーカー。1日2〜3回会議がある仕事では、スペック表以上に差が出る。

ポート: SDカードはMac、USB-A機器（セキュリティキー、古いプリンタ）が多い職場はGalaxy。

ストレージと拡張: Macの1TBは広いが一度きり。Galaxyの512GBは狭いが、10万ウォン台の1TB SSDを後から足せる。4年以上使って映像素材を溜めるなら計算に入れたい。

バッテリーと重量: Galaxyはメーカー表記30時間・11.9mm、Macは24時間・15.5mm。実使用は表記と違うが、16インチ級の性能を1.5kg前後で持ち歩けるのは2026年の変化だ。

5. どちらを買うべきか
- アプリ・サーバー開発で半分はビルド: Mac。XcodeビルドはM5比最大1.3倍、Unixターミナルと24時間バッテリー。Dockerや複数ランタイムを回すなら16GBでは足りず、24GB（363万ウォン）を勧める。
- 動画編集・写真現像: Mac。ProResエンジン、1600ニットHDR、SDXCスロット。Windows専用プラグインが必須なら例外。
- オフィス・オンライン講義・書き込み・大きな画面: Galaxy。16インチタッチAMOLEDと2,734,070ウォン（Ultra 5）は、この予算で最も広い画面。
- Windows専用業務（社内システム、CAD、ハングル文書様式）: Galaxy。価格と無関係に決まる。
- 5年以上使って resale も見る: Mac。

6. 12月に買うタイミングと落とし穴
アップルは年末セールをほぼしない。代わりに教育ストア（312万9,000ウォン）と下取りがある。古いMacがあるなら下取り見積もりを先に。公式価格がオープンマーケットより安い逆転は年末も続く。

サムスンはカード割引が実質の値引きだ。基準336万ウォンから7%を引くと312万4,800ウォン、そこにクーポンと特典が乗る。ただしオープン最安296万8,000ウォンの方が安いので、カード特典と配送・サポートを合わせて判断したい。

注意点が一つ。両モデルともメモリはオンボードで、16GBで買えば16GBで終わる。2026年のAI機能はまずメモリを食う。3年後を見るならMacは24GB、Galaxyは32GB構成で、予算は363万ウォンと419万ウォンに上がる。300万ウォンを守るなら16GBを受け入れ、用途を絞る判断が要る。

価格は毎日変わる。本記事の数字は2026年12月8日午前にAppleオンラインストア、サムスンドットコム、エヌリ・ダナワで確認した値だ。支払い前に販売ページでカード条件と在庫を再確認したい。

一言でいえば、300万ウォン以下で最も広い画面とWindowsが要るならGalaxy Book6 Pro（Ultra 5構成273万ウォン台）、330万ウォンでもバッテリー・会議・映像・下取りを取るならMacBook Pro 14 M6。実際の支払差は32万ウォンで、その32万ウォンが買うのは512GBのストレージとmacOSだ。
"""

ZH = """2026年笔记本市场最常见的问题不是“能不能跑AI”，而是“为什么这么贵”。内存价格上涨，让同名机型一年内涨了60万至90万韩元。苹果6月因内存价格飙升把MacBook Pro 14提高到329万韩元，M6这一代延续了该价格。三星Galaxy Book6 Pro 16英寸发布时是260万韩元档，如今标价336万韩元。

于是300万韩元预算的人最终停在这两款：14英寸MacBook Pro M6（16GB、1TB、329万韩元）与16英寸Galaxy Book6 Pro（酷睿Ultra X7、16GB、512GB、标价336万韩元）。12月8日上午，我们在两家官网与韩国比价网站重新确认了实付价格。

1. 今天实际要付的钱
- MacBook Pro 14 M6 16GB/1TB：苹果在线商店3,290,000韩元。教育商店认证后3,129,000韩元起。开放平台最低约348万韩元，反而高于官网价。苹果产品发布初期，官网价往往就是最低价。
- Galaxy Book6 Pro 16 NT960XJG-KC71G（Ultra X7、16GB、512GB）：三星官网标价3,360,000韩元（有货）。页面有7%银行卡即时折扣，用三星卡实付3,124,800韩元。
- 开放平台最低：Enuri 2,968,000韩元（Jeonja48，免运费，12月8日更新），比三星标价低39.2万韩元。
- 低一档：Galaxy Book6 Pro 16 NT960XJG-KC51G（Ultra 5、16GB、512GB）在Danawa最低2,734,070韩元，Hi-Mart用三星卡2,648,000韩元。
- 高一档：MacBook Pro 14 M6 24GB/1TB为3,630,000韩元，Galaxy Book6 Pro 16 32GB/1TB（NT960XJG-KD72G）为4,190,000韩元。

按标价，Mac便宜7万韩元；按实价，Galaxy便宜32.2万韩元。Mac的存储是两倍（1TB对512GB）。同样的钱，你是买容量还是拿折扣。

2. 规格并排看
- 芯片：苹果M6采用2纳米工艺，12核CPU（2超级核、4性能核、6能效核）、12核GPU、双16核神经引擎。英特尔酷睿Ultra X7 358H采用18A工艺，16核（4P、8E、4低功耗E）、16线程、最高4.8GHz、18MB缓存。
- AI算力：Galaxy的NPU最高50 TOPS（英特尔口径），内置GPU Arc B390为122 TOPS（INT8）。苹果不公开神经引擎的TOPS，只给出对比M5的自有数据：端侧AI任务最快提升25%，神经引擎最高1.9倍。
- 内存：两者都是16GB起步，且都不能后期升级。Mac在16GB时153GB/s，24GB和32GB时170GB/s。Galaxy为板载LPDDR5X。
- 存储：Mac 1TB起步，最高4TB，无插槽。Galaxy 512GB起步，留有一个空的M.2插槽可后加SSD。
- 屏幕：Mac为14.2英寸miniLED（Liquid Retina XDR）3024×1964、120Hz可变、HDR 1600尼特、SDR 1000尼特。Galaxy为16英寸Dynamic AMOLED 2X 2880×1800、30—120Hz可变、支持触控、HDR 1000尼特、SDR 500尼特。
- 电池：Mac 72.4Wh，视频流媒体最长24小时（网页16小时）。Galaxy 78.07Wh，视频播放最长30小时（厂商标称）。
- 尺寸重量：Mac 1.55kg、15.5mm；Galaxy 1.59kg、11.9mm。
- 接口：Mac为3个Thunderbolt 4、HDMI、SDXC、MagSafe 3、耳机孔；Galaxy为2个Thunderbolt 4、1个USB-A、HDMI 2.1（8K60、5K120）、耳机孔。
- 无线：Mac为Wi-Fi 7与蓝牙6；Galaxy为Wi-Fi 7与蓝牙5.4。
- 摄像头：Mac为1200万像素人物居中（桌面视角）；Galaxy为200万像素FHD。
- 系统：macOS 27 对 Windows 11 家庭版（Copilot+ PC）。

3. 为什么数字定不了结论
TOPS与神经引擎不是同一单位。Galaxy的50 TOPS是NPU单项，加上GPU的122 TOPS，平台合计超过170 TOPS。苹果不公布合计数。仅凭这张表无法判断谁更擅长AI。

厂家的对比基准也不同。M6“图形提升30%”是相对M5（10核GPU、32GB），英特尔的122 TOPS是INT8峰值。实际体验取决于所跑的模型和内存带宽。若本地运行70亿至200亿参数模型，容量与带宽比TOPS更先起作用。按此标准，Mac的24GB（170GB/s）与Galaxy的32GB才是起点，两者的16GB基础款都偏紧。

4. 日常使用中的五个分水岭
屏幕与触控：需要16英寸AMOLED触控，答案只有一个。并排看文档、在讲义上直接书写，选Galaxy；对色彩与HDR亮度敏感的影像与照片工作，选Mac的1600尼特miniLED。

视频会议：Mac有1200万像素人物居中、6扬声器与3麦克风；Galaxy为200万像素与四扬声器。每天两三次会议的人，这一差距比规格表更明显。

接口：SD卡选Mac；办公室里USB-A设备多（安全密钥、旧打印机），选Galaxy。

存储与升级：Mac的1TB宽松但一次到顶；Galaxy的512GB偏紧，但可后加10万韩元级的1TB SSD。若要用四年以上并积累视频素材，要算进去。

电池与重量：Galaxy标称30小时、11.9mm；Mac为24小时、15.5mm。实测会有差异，但两者都能以1.5公斤左右携带16英寸级性能。

5. 谁该买哪一款
- 应用与服务器开发、每天一半时间在构建：Mac。Xcode构建比M5最快快1.3倍，Unix终端与24小时电池。若跑Docker和多种运行时，16GB不够，建议24GB（363万韩元）。
- 视频剪辑与照片处理：Mac，ProRes引擎、1600尼特HDR与SDXC插槽。仅限Windows插件的流程例外。
- 办公、网课、手写、大屏：Galaxy。16英寸触控AMOLED与2,734,070韩元（Ultra 5）是这个预算下最大的屏幕。
- Windows专用业务（内部系统、CAD、韩文文书格式）：Galaxy，与价格无关。
- 用五年以上并在意二手价：Mac。

6. 12月购买的时机与陷阱
苹果几乎不做年末促销，只有教育商店（312.9万韩元）与折抵换购。若有旧Mac，先拿折抵报价。官网价低于开放平台的反常现象在年末也会持续。

三星的银行卡折扣就是实质降价。标价336万韩元减7%为312.48万韩元，再加优惠券与赠品。但开放平台最低296.8万韩元更低，需把卡权益、配送与售后一起衡量。

注意一点：两者内存均为板载，买16GB就是16GB。2026年的AI功能首先吃内存。考虑三年后，Mac要看24GB、Galaxy要看32GB，预算会升到363万与419万韩元。若守住300万韩元，就要接受16GB并收窄用途。

价格每天变化。本文数字为2026年12月8日上午在苹果在线商店、三星官网以及Enuri、Danawa确认的值。付款前请再确认银行卡条件与库存。

一句话：300万韩元以内、需要最大屏幕与Windows，选Galaxy Book6 Pro（Ultra 5约273万韩元）；愿意花330万韩元换电池、视频会议、影像工作与二手价值，选MacBook Pro 14 M6。实际差价32.2万韩元，换来的是512GB存储与macOS。
"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "product",
    "store": "K-Trend Picks",
    "priceKrw": 3290000,
    "releaseDate": "2026-12-08",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5, G6, G7],
    "affiliateUrl": q("맥북 프로 14 M6 16GB 1TB"),
    "affiliatePlatform": "Coupang",
    "exampleItems": [
        {"name": "애플 맥북 프로 14 M6 (16GB / 1TB)", "brand": "Apple", "priceKrw": 3290000, "imageUrl": G1,
         "affiliateUrl": q("맥북 프로 14 M6 16GB 1TB"),
         "note": "애플 공식 3,290,000원 · 교육 할인 3,129,000원 · 14.2인치 미니LED 1600니트 · 1.55kg · 24시간"},
        {"name": "삼성 갤럭시 북6 프로 16 NT960XJG-KC71G", "brand": "Samsung", "priceKrw": 2968000, "imageUrl": G2,
         "affiliateUrl": q("갤럭시북6 프로 NT960XJG-KC71G"),
         "note": "에누리 최저 2,968,000원(전자48·무료배송, 12/8) · 삼성닷컴 기준 3,360,000원 · 카드 7% 시 3,124,800원"},
        {"name": "삼성 갤럭시 북6 프로 16 NT960XJG-KC51G (울트라 5)", "brand": "Samsung", "priceKrw": 2734070, "imageUrl": G6,
         "affiliateUrl": q("갤럭시북6 프로 NT960XJG-KC51G"),
         "note": "다나와 최저 2,734,070원 · 하이마트 삼성카드 2,648,000원 · 16GB/512GB · NPU 47TOPS(다나와 표기)"},
        {"name": "애플 맥북 프로 14 M6 (24GB / 1TB)", "brand": "Apple", "priceKrw": 3630000, "imageUrl": G3,
         "affiliateUrl": q("맥북 프로 14 M6 24GB 1TB"),
         "note": "출시가 3,630,000원 · 메모리 대역폭 170GB/s · 로컬 AI·도커 작업 시 권장 구성"},
    ],
    "i18n": {
        "ko": {
            "title": "329만원 맥북 프로 M6 vs 336만원 갤럭시 북6 프로 16 — 300만원대 AI 노트북, 12월에 사면 어느 쪽인가",
            "summary": "2026년 메모리 가격 상승으로 300만원대 노트북이 기본이 됐다. 12월 8일 실측 기준 맥북 프로 14 M6(16GB·1TB)는 애플 공식 3,290,000원, 갤럭시 북6 프로 16 NT960XJG-KC71G(울트라 X7·16GB·512GB)는 삼성닷컴 기준 3,360,000원에 카드 7% 할인 시 3,124,800원, 오픈마켓 최저 2,968,000원이다. 정가로는 맥북이 7만원 싸고, 실제 시장가로는 갤럭시가 32만2,000원 싸다. 저장 장치는 맥북이 1TB로 두 배, 갤럭시는 512GB지만 M.2 슬롯이 남아 있다. 화면은 맥북 14.2인치 미니LED 1600니트, 갤럭시 16인치 AMOLED 터치 1000니트. 둘 다 16GB 기본에 온보드라 업그레이드는 불가능하다.",
            "description": KO,
            "tasteReview": [
                "애플 온라인 스토어(2026-12-08): 맥북 프로 14형 3,290,000원부터(M6·16GB·1TB), 16형 4,990,000원부터. 10/28 발표·11/6 출시, 교육 할인 3,129,000원, 미국가 $1,999",
                "맥북 프로 14 M6 사양: 2nm, 12코어 CPU(슈퍼2·성능4·효율6)·12코어 GPU·듀얼 16코어 뉴럴엔진, 16GB(153GB/s)/24·32GB(170GB/s), 1TB~4TB, 14.2인치 3024×1964 120Hz, HDR 1600·SDR 1000니트, 72.4Wh·동영상 24시간·웹 16시간, 96W급 30분 50%, TB4×3·HDMI·SDXC·MagSafe3, Wi-Fi 7·BT6, 12MP 센터스테이지, 6스피커, 1.55kg·15.5mm, macOS 27, R-C-APL-A3536",
                "애플 자사 비교(M5 대비): GPU 최대 30%, 온디바이스 AI(LLM 프롬프트) 최대 25%, 뉴럴엔진 최대 1.9배, Xcode 빌드 최대 1.3배",
                "삼성닷컴 NT960XJG-KC71G(2026-12-08): 기준가 3,360,000원, 재고 있음, 카드 7% 결제일할인, 베스트리뷰 올리브영 5만원, 삼성 AI 구독. 사양 Ultra X7 358H·16GB LPDDR5X 온보드·512GB",
                "에누리 KC71G 512GB(2026.12.08 갱신): 최저 2,968,000원(전자48, 무료배송) · G마켓삼성카드 3,015,800원 · 최고 3,435,790원",
                "다나와 KC51G(2026.12.08 갱신): 최저 2,734,070원, 하이마트 삼성카드 2,648,000원. KC71G 삼성닷컴 기준 3,360,000원, 1TB 구성변경 3,342,270원(에누리)",
                "갤럭시 북6 프로 16 사양: 인텔 코어 울트라 X7 358H(18A, 16코어 4P+8E+4LPE·16스레드·4.8GHz·18MB·25W/65~80W), 아크 B390(12 Xe3·122 TOPS INT8), NPU 최대 50 TOPS, 16인치 2880×1800 AMOLED 2X 30~120Hz 터치·반사방지·HDR1000/SDR500, 78.07Wh·동영상 30시간, 65W, TB4×2·USB-A·HDMI2.1(8K60/5K120), Wi-Fi7·BT5.4, 2MP FHD, 쿼드 스피커, 1.59kg·11.9mm, 윈도우11홈·Copilot+, 지문·TPM, SSD 슬롯 1개 여유",
                "상위 구성: 맥북 프로 14 M6 24GB/1TB 3,630,000원(에누리, 시장 최저 3,489,000원) · 갤럭시 북6 프로 16 32GB/1TB NT960XJG-KD72G 4,190,000원(삼성닷컴, 카드 7% 시 3,896,700원)",
                "이미지: 애플 공식 제품 갤러리 3장(store.storeimages.cdn-apple.com) + 삼성닷컴 공식 제품 이미지 1장 + 삼성 뉴스룸 보도자료 3장. AI 생성 0장",
            ],
            "tips": "가격과 재고는 2026년 12월 8일 오전에 애플 온라인 스토어, 삼성닷컴 제품 페이지, 에누리·다나와에서 확인한 값이며 카드 조건·쿠폰·재고에 따라 수시로 바뀝니다. 두 모델 모두 메모리가 온보드로 판매 후 업그레이드가 불가능합니다. 배터리 사용 시간은 제조사 표기이며 실제 사용 환경에 따라 달라집니다. 성능 수치는 제조사 자사 비교 결과로, 동일 조건의 제3자 측정이 아닙니다. 쿠팡 파트너스 링크로 일정액의 수수료를 받을 수 있습니다.",
        },
        "en": {
            "title": "MacBook Pro 14 M6 at 3.29M won vs Galaxy Book6 Pro 16 at 3.36M — which AI laptop to buy in December",
            "summary": "Rising memory prices made three-million-won laptops the norm in 2026. Measured on December 8, the MacBook Pro 14 M6 (16GB/1TB) is 3,290,000 won at Apple, while the Galaxy Book6 Pro 16 NT960XJG-KC71G (Ultra X7, 16GB, 512GB) lists at 3,360,000 won at Samsung, falls to 3,124,800 won with a 7% card discount and bottoms out at 2,968,000 won on the open market. At list the Mac is 70,000 won cheaper; at real prices the Galaxy is 322,000 won cheaper. The Mac doubles storage to 1TB while the Galaxy keeps a free M.2 slot. The Mac has a 14.2-inch mini-LED at 1600 nits; the Galaxy a 16-inch touch AMOLED at 1000 nits. Both start at 16GB with soldered memory.",
            "description": EN,
            "tasteReview": [
                "Apple Online Store (2026-12-08): MacBook Pro 14 from 3,290,000 won (M6, 16GB, 1TB), 16-inch from 4,990,000 won. Announced 10/28, on sale 11/6, education price 3,129,000 won, US price $1,999",
                "MacBook Pro 14 M6 specs: 2nm, 12-core CPU (2 super, 4 performance, 6 efficiency), 12-core GPU, dual 16-core Neural Engine; 16GB at 153GB/s, 24/32GB at 170GB/s; 1TB to 4TB; 14.2-inch 3024x1964 120Hz, 1600 nits HDR and 1000 nits SDR; 72.4Wh, 24 hours video and 16 hours web; 96W fast charge to 50% in 30 minutes; three Thunderbolt 4, HDMI, SDXC, MagSafe 3; Wi-Fi 7 and Bluetooth 6; 12MP Center Stage; six speakers; 1.55kg and 15.5mm; macOS 27; R-C-APL-A3536",
                "Apple's own comparison to M5: GPU up to 30% faster, on-device AI (LLM prompts) up to 25% faster, Neural Engine up to 1.9x, Xcode builds up to 1.3x",
                "Samsung.com NT960XJG-KC71G (2026-12-08): list price 3,360,000 won, in stock, 7% card instant discount, review gift, Galaxy AI subscription. Spec: Ultra X7 358H, 16GB LPDDR5X on board, 512GB",
                "Enuri, KC71G 512GB (updated 2026.12.08): low 2,968,000 won (Jeonja48, free shipping), Gmarket with Samsung Card 3,015,800 won, high 3,435,790 won",
                "Danawa, KC51G (updated 2026.12.08): low 2,734,070 won, Hi-Mart with Samsung Card 2,648,000 won. KC71G list 3,360,000 won; a 1TB configuration at 3,342,270 won on Enuri",
                "Galaxy Book6 Pro 16 specs: Intel Core Ultra X7 358H (18A, 16 cores 4P+8E+4LPE, 16 threads, 4.8GHz, 18MB, 25W base and 65-80W turbo), Arc B390 (12 Xe3 cores, 122 TOPS INT8), NPU up to 50 TOPS, 16-inch 2880x1800 AMOLED 2X 30-120Hz touch, anti-reflective, 1000 nits HDR and 500 nits SDR, 78.07Wh and 30 hours video, 65W charging, two Thunderbolt 4 plus USB-A and HDMI 2.1 (8K60, 5K120), Wi-Fi 7 and Bluetooth 5.4, 2MP FHD camera, quad speakers, 1.59kg and 11.9mm, Windows 11 Home on Copilot+, fingerprint and TPM, one free SSD slot",
                "Higher configurations: MacBook Pro 14 M6 24GB/1TB at 3,630,000 won (Enuri; market low 3,489,000 won); Galaxy Book6 Pro 16 32GB/1TB NT960XJG-KD72G at 4,190,000 won (Samsung; 3,896,700 won with the 7% card discount)",
                "Images: three official Apple product gallery images (store.storeimages.cdn-apple.com), one official Samsung product image and three Samsung Newsroom press images. No AI-generated images",
            ],
            "tips": "Prices and stock were read on the morning of December 8, 2026 from the Apple Online Store, Samsung's product page and the Korean comparison sites Enuri and Danawa, and change with card terms, coupons and stock. Both models have soldered memory that cannot be upgraded. Battery figures are manufacturer claims and vary with use. Performance figures are the manufacturers' own comparisons, not third-party tests under identical conditions. The Coupang Partners links earn a small commission.",
        },
        "ja": {
            "title": "329万ウォンのMacBook Pro M6 対 336万ウォンのGalaxy Book6 Pro 16 — 300万ウォン台AIノートPC、12月に買うならどちらか",
            "summary": "2026年はメモリ価格の上昇で300万ウォン台のノートPCが当たり前になった。12月8日の実測では、MacBook Pro 14 M6（16GB・1TB）はアップル公式3,290,000ウォン、Galaxy Book6 Pro 16 NT960XJG-KC71G（Ultra X7・16GB・512GB）はサムスン基準3,360,000ウォン、カード7%で3,124,800ウォン、オープン最安2,968,000ウォン。定価ではMacが7万ウォン安く、実売ではGalaxyが32万2,000ウォン安い。ストレージはMacが1TBで2倍、Galaxyは512GBだがM.2スロットが1つ空いている。画面はMacが14.2インチminiLED 1600ニット、Galaxyが16インチAMOLEDタッチ1000ニット。どちらも16GB基本でオンボードのため増設できない。",
            "description": JA,
            "tasteReview": [
                "Appleオンラインストア（2026-12-08）: MacBook Pro 14型3,290,000ウォンから（M6・16GB・1TB）、16型4,990,000ウォンから。10/28発表・11/6発売、教育価格3,129,000ウォン、米国価格$1,999",
                "MacBook Pro 14 M6仕様: 2nm、12コアCPU（スーパー2・高性能4・高効率6）・12コアGPU・デュアル16コアNeural Engine、16GB（153GB/s）/24・32GB（170GB/s）、1TB〜4TB、14.2インチ3024×1964 120Hz、HDR1600・SDR1000ニット、72.4Wh・動画24時間・Web16時間、96W級で30分50%、TB4×3・HDMI・SDXC・MagSafe3、Wi-Fi7・BT6、12MPセンターステージ、6スピーカー、1.55kg・15.5mm、macOS 27、R-C-APL-A3536",
                "アップル自社比較（M5比）: GPU最大30%、オンデバイスAI（LLMプロンプト）最大25%、Neural Engine最大1.9倍、Xcodeビルド最大1.3倍",
                "サムスンドットコム NT960XJG-KC71G（2026-12-08）: 基準価格3,360,000ウォン、在庫あり、カード7%分割払い割引、レビュー特典、Galaxy AIサブスク。仕様はUltra X7 358H・16GB LPDDR5Xオンボード・512GB",
                "エヌリ KC71G 512GB（2026.12.08更新）: 最安2,968,000ウォン（チョンジャ48、送料無料）、Gマーケット三星カード3,015,800ウォン、最高3,435,790ウォン",
                "ダナワ KC51G（2026.12.08更新）: 最安2,734,070ウォン、ハイマート三星カード2,648,000ウォン。KC71Gの基準価格3,360,000ウォン、1TB構成3,342,270ウォン（エヌリ）",
                "Galaxy Book6 Pro 16仕様: Intel Core Ultra X7 358H（18A、16コア4P+8E+4LPE・16スレッド・4.8GHz・18MB・25W/65〜80W）、Arc B390（12 Xe3・122 TOPS INT8）、NPU最大50 TOPS、16インチ2880×1800 AMOLED 2X 30〜120Hzタッチ・反射防止・HDR1000/SDR500、78.07Wh・動画30時間、65W、TB4×2・USB-A・HDMI2.1（8K60/5K120）、Wi-Fi7・BT5.4、2MP FHD、クアッドスピーカー、1.59kg・11.9mm、Windows 11 Home・Copilot+、指紋・TPM、SSDスロット1つ空き",
                "上位構成: MacBook Pro 14 M6 24GB/1TB 3,630,000ウォン（エヌリ、市場最安3,489,000ウォン）・Galaxy Book6 Pro 16 32GB/1TB NT960XJG-KD72G 4,190,000ウォン（サムスン、カード7%で3,896,700ウォン）",
                "画像: アップル公式製品ギャラリー3枚（store.storeimages.cdn-apple.com）＋サムスンドットコム公式製品画像1枚＋サムスンニュースルーム提供画像3枚。AI生成0枚",
            ],
            "tips": "価格と在庫は2026年12月8日午前にAppleオンラインストア、サムスンドットコム、エヌリ・ダナワで確認した値で、カード条件・クーポン・在庫により変わります。両モデルともメモリはオンボードで後から増設できません。バッテリー時間はメーカー表記で使用環境により異なります。性能値はメーカーの自社比較であり、同一条件の第三者測定ではありません。Coupangパートナーズのリンクから少額の手数料を得ます。",
        },
        "zh": {
            "title": "329万韩元MacBook Pro M6 对 336万韩元Galaxy Book6 Pro 16 — 300万韩元档AI笔记本，12月该买哪款",
            "summary": "2026年内存涨价让300万韩元档笔记本成为常态。12月8日实测：MacBook Pro 14 M6（16GB/1TB）苹果官网3,290,000韩元；Galaxy Book6 Pro 16 NT960XJG-KC71G（Ultra X7、16GB、512GB）三星标价3,360,000韩元，刷卡7%后3,124,800韩元，开放平台最低2,968,000韩元。按标价Mac便宜7万韩元，按实价Galaxy便宜32.2万韩元。Mac存储翻倍至1TB，Galaxy为512GB但留有一个M.2插槽。Mac为14.2英寸miniLED 1600尼特，Galaxy为16英寸触控AMOLED 1000尼特。两者均16GB起步且内存板载不可升级。",
            "description": ZH,
            "tasteReview": [
                "苹果在线商店（2026-12-08）：MacBook Pro 14英寸3,290,000韩元起（M6、16GB、1TB），16英寸4,990,000韩元起。10/28发布、11/6开售，教育价3,129,000韩元，美国价$1,999",
                "MacBook Pro 14 M6规格：2纳米，12核CPU（2超级、4性能、6能效）、12核GPU、双16核神经引擎；16GB（153GB/s）/24、32GB（170GB/s）；1TB至4TB；14.2英寸3024×1964 120Hz，HDR 1600尼特、SDR 1000尼特；72.4Wh，视频24小时、网页16小时；96W级30分钟充50%；三个Thunderbolt 4、HDMI、SDXC、MagSafe 3；Wi-Fi 7、蓝牙6；1200万像素人物居中；6扬声器；1.55kg、15.5mm；macOS 27；R-C-APL-A3536",
                "苹果官方对比（相对M5）：GPU最高提升30%，端侧AI（LLM提示）最高25%，神经引擎最高1.9倍，Xcode构建最高1.3倍",
                "三星官网 NT960XJG-KC71G（2026-12-08）：标价3,360,000韩元，有货，银行卡7%即时折扣，评价赠礼，Galaxy AI订阅。规格Ultra X7 358H、16GB LPDDR5X板载、512GB",
                "Enuri KC71G 512GB（2026.12.08更新）：最低2,968,000韩元（Jeonja48，免运费），G市场三星卡3,015,800韩元，最高3,435,790韩元",
                "Danawa KC51G（2026.12.08更新）：最低2,734,070韩元，Hi-Mart三星卡2,648,000韩元。KC71G标价3,360,000韩元，1TB配置3,342,270韩元（Enuri）",
                "Galaxy Book6 Pro 16规格：英特尔酷睿Ultra X7 358H（18A，16核4P+8E+4LPE、16线程、4.8GHz、18MB、25W基础/65—80W睿频）、Arc B390（12个Xe3核心、122 TOPS INT8）、NPU最高50 TOPS、16英寸2880×1800 AMOLED 2X 30—120Hz触控、防反射、HDR1000/SDR500、78.07Wh、视频30小时、65W、两个Thunderbolt 4加USB-A与HDMI 2.1（8K60/5K120）、Wi-Fi 7与蓝牙5.4、200万像素FHD、四扬声器、1.59kg、11.9mm、Windows 11家庭版Copilot+、指纹与TPM、空余SSD插槽1个",
                "更高配置：MacBook Pro 14 M6 24GB/1TB 3,630,000韩元（Enuri，市场最低3,489,000韩元）；Galaxy Book6 Pro 16 32GB/1TB NT960XJG-KD72G 4,190,000韩元（三星，刷卡7%后3,896,700韩元）",
                "图片：苹果官方产品图3张（store.storeimages.cdn-apple.com）+三星官网产品图1张+三星新闻室资料图3张。AI生成0张",
            ],
            "tips": "价格与库存为2026年12月8日上午在苹果在线商店、三星官网及Enuri、Danawa确认的值，随银行卡条件、优惠券与库存变动。两款内存均为板载，购买后无法升级。电池时间为厂商标称，实际使用会有差异。性能数字为厂商自家对比，并非同条件第三方测试。Coupang Partners链接可获得少量佣金。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
