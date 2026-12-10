#!/usr/bin/env python3
"""트랙1 — 2026-12-11(금) 12/10 미장 마감 + 11월 CPI + AI 자금 조달 (4개국어).

실측 근거는 make_cards_1211.py 상단 주석과 같음(12/10 16:00 ET 종가, 12/11 08:2x KST 확인).
이미지: 데이터 카드 8장(1200×1600, 로컬 PIL). AI 생성 0장.
"""
from brand_bf_common import publish

SLUG = "us-close-december-10-2026-nov-cpi-3-7-nscale-anthropic-data-center-halt-ant-nasdaq-100-2026-12-11"
P = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object/public/post-images/"
C = P + "mk-1211-cover.jpg"
G1 = P + "mk-1211-board.jpg"
G2 = P + "mk-1211-cpi.jpg"
G3 = P + "mk-1211-rates.jpg"
G4 = P + "mk-1211-nscale.jpg"
G5 = P + "mk-1211-movers.jpg"
G6 = P + "mk-1211-ant.jpg"
G7 = P + "mk-1211-next.jpg"

KO = """12월 10일 뉴욕은 하루 만에 전날의 판단을 뒤집었다. 수요일 연준이 기준금리를 25bp 올리고 2027년에 두 번 더 올리겠다는 점도표를 냈을 때, 시장은 마지막 40분에 사면서 '물가는 내려가고 있다'는 쪽에 걸었다. 다음 날 아침 8시 30분에 나온 11월 소비자물가가 그 베팅을 흔들었다. 지수는 3% 가까이 밀렸고, 다우는 하루에 1,586포인트 빠지며 11월 5일 이후 가장 나쁜 하루를 보냈다.

1. 마감 숫자
- 다우존스 49,148.59 (-1,586.58, -3.13%)
- S&P 500 7,046.57 (-211.50, -2.91%), 사상 최고 대비 9.9% 아래
- 나스닥 종합 23,334.34 (-729.04, -3.03%), 11월 20일 이후 최대 낙폭
- VIX 26 상회, 장중 25.77에서 더 올라섰다
- 다우는 올해 상승분을 반납한 캐터필러(-7.77%)가 끌었고, S&P 500에서는 보험·금융주가 줄줄이 밀렸다. 메트라이프 -7.56%, 프린시펄파이낸셜 -9.33%, 링컨내셔널 -7.61%, 브라이트하우스파이낸셜 -12.61%, 골드만삭스 -3.13%다. 지역은행 상장지수펀드(KBWB)는 -3%로 최근 고점 대비 20% 넘게 내려왔다.

2. CPI: 세 개의 숫자
- 헤드라인 전년 대비 3.7% (예상 3.7%, 9월과 동일)
- 헤드라인 전월 대비 -0.1% (예상 -0.1%, 6월 이후 첫 하락)
- 근원 전년 대비 2.9% (9월 2.6%에서 상승, 올해 최고 수준)
- 근원 전월 대비 +0.2% (석 달 연속 0.3%에서 둔화)

헤드라인이 내린 이유는 기름값 하나였다. 에너지가 4.6% 빠졌고 휘발유는 8.6% 하락했다. 연료유는 12% 내렸다. 휘발유만으로 헤드라인 월간 상승률에서 0.35%포인트가 깎였다. 기름값을 빼면 물가는 오히려 0.25% 올랐다.

물가가 남아 있는 곳은 식료품과 주거비다. 식료품은 0.5% 올랐고, 집에서 먹는 음식은 0.6% 올랐다. 토마토는 한 달에 11.5%, 1년에 24% 뛰었다. 주거비는 0.4% 올라 12개월 기준 3.7%다. 신차는 0.2% 올랐지만 중고차는 1.6% 내렸다. 임금으로 살 수 있는 양을 뜻하는 실질 주간임금은 0.3% 늘었다.

뱅크오브아메리카 글로벌리서치는 "완만한 둔화지만 물가는 여전히 끈적하다"며 "근본 압력은 지속되고 있고 통화정책은 더 긴축적이어야 한다"고 정리했다. 10월 물가지수는 지난해 셧다운으로 10월 데이터가 비어 있어 연간 비교를 만들 수 없었다. 그래서 3.7%는 9월과 비교한 값이다.

3. 왜 3%가 빠졌나
세 가지가 같은 날 겹쳤다. 첫째, 물가가 예상에 부합했다는 것은 안도가 아니라 실망이었다. 전날 시장은 '물가가 식으면 연준이 2027년 계획을 접을 것'에 걸었는데, 근원 물가가 오히려 올라 그 논리가 약해졌다. 둘째, 연준이 하루 전에 2027년까지 50bp 추가 인상을 점도표로 못 박았다. 셋째, 달러가 1% 급등했다.

달러인덱스는 105.69로 2025년 3월 이후 가장 높았다. 유로는 1.0765로 0.93% 내렸고, 달러/엔은 161.63으로 올랐다. 금 선물은 53.90달러(1.4%) 내린 3,722.20달러로 6거래일 상승을 끝냈다. WTI는 81.91달러로 0.1% 빠졌고 브렌트는 89.56달러였다.

채권은 주식보다 침착했다. 2년물은 4.771%로 0.4bp, 10년물은 4.928%로 0.8bp 내렸다. 30년물은 5.301%로 0.9bp 하락했다. 2년과 10년 격차는 약 15bp로 평탄한 상태가 이어졌다. 위험을 피해 채권으로 돈이 들어오면서도, 장기물에는 추가 인상 경계가 남아 있다는 뜻이다.

인터랙티브브로커스의 스티브 소스닉은 "7,000이 몇 주 전 지지선이었고, 다시 그 선을 시험할 가능성이 높다고 본다"고 말했다. 이날 S&P 500은 7,046.57로 마감해 7,000 위에서 겨우 버텼다.

4. AI 자금: 450억 달러 계약의 공사가 멈췄다
지수를 끝까지 누른 것은 물가가 아니라 AI 인프라 자금이었다. 엔비디아가 지원하는 영국 네오클라우드 Nscale은 웨스트버지니아의 Monarch 컴퓨트 캠퍼스 공사를 멈춘다고 밝혔다. 이 부지는 앤트로픽과 맺은 450억 달러 규모 컴퓨트 계약의 핵심이다.

전면 중단은 아니다. 회사는 "관리형 램프다운"이라며 안전과 규정 준수를 위한 인력만 남기고 단계적으로 철수한다고 설명했다. 앤트로픽이 프로젝트 자금을 확보하는 문제가 정리되면 2027년 1분기에 재개한다는 계획이다. 회사 대변인은 "현재 시장 상황 때문에 자금 조달에 시간이 더 걸리고 있다"고 했다.

Nscale을 둘러싼 소식은 이번 주에만 여러 개였다. 16억 5,000만 달러에 추진하던 AI 소프트웨어 기업 Anyscale 인수를 철회했고, 상장(IPO)을 연기했으며(파이낸셜타임스는 목표 밸류에이션이 350억 달러였다고 전했다), 여러 직무의 채용을 멈추고 인보이스 지급을 미뤘다. FT는 건설과 GPU 구매 자금을 2월까지 확보해야 하며 엔비디아와 신용 보강 방안을 협의 중이라고 보도했다.

머스크는 X에 "AI 부채 위기는 이미 왔다"고 썼다. "메타처럼 광고에서 나이아가라급 현금이 나오는 회사도 부채를 구하는 데 어려움을 겪는다면, 투자등급이 아니고 다른 주 수입도 없는 회사들이 자금을 구할 희망은 거의 없다"는 논리였다.

네오클라우드 주가는 일제히 밀렸다. 코어위브는 6%, 네비우스는 10% 안팎 빠졌고, 어플라이드디지털은 4% 내렸다. 코어위브는 이번 주 30억 달러 지분 매각(제인스트리트 인수)과 43억 달러 인출 조건부 대출로 95억 달러 조달 패키지를 만들었지만, 번스타인은 "자본시장이 닫히는 'AI 겨울'에 대비한 조치"라며 투자의견 '비중축소'를 유지했다.

신용시장도 같은 방향이다. CCC등급 하이일드 채권 유효수익률은 12월 9일 기준 18.37%다. 골드만삭스는 "CCC는 개별 기업의 문제에 가깝고 전체 레버리지드파이낸스로 번지지는 않을 것"이라고 봤지만, 시장은 이날 그 구간의 스트레스를 AI 자금 조달 비용과 함께 읽었다.

5. 빅테크: 일곱 종목이 모두 내렸다
- 마이크로소프트 441.60 (-3.56%)
- 알파벳 271.98 (-3.74%)
- 애플 341.43 (-3.08%)
- 아마존 249.89 (-2.97%)
- 엔비디아 125.57 (-5.46%), 10월 고점 대비 약 47% 아래, 연중 최저 근접
- 메타 649.34 (-0.28%), 테슬라 347.87 (-0.33%) — 이날만큼은 선방

엔비디아는 전날 낸 10-Q에 대한 평가가 엇갈렸다. 뱅크오브아메리카의 비벡 아리아는 "숫자는 버틴다(numbers hold)"고 했고, 멜리어스의 벤 라이치스는 "추가 우려를 크게 만들지 않았다"고 했다. 반대로 시포트리서치의 제이 골드버그는 "나쁜 소식은 회사가 쌓아둔 문제 목록을 그대로 드러냈다는 점"이라고 짚었다. 의회가 이 서류를 수출 위반 단서를 찾으며 다시 읽을 것이라는 점도 부담이다.

6. 오늘의 AI 관련주: 세 개만 봤다
- 브로드콤 322.66 (+1.77%): 회계 4분기 매출 354억 4,000만 달러(+97%), 조정 EPS 3.91달러(예상 3.81달러). AI 매출 223억 달러로 자사 가이드 217억 달러를 넘었다. 1분기 가이드는 387억 달러, 1분기 AI 매출 가이드는 260억 달러(+17% QoQ)다. 2027 회계연도 AI 매출 목표를 1,150억 달러에서 1,250억 달러로 올렸다. 매출총이익률은 72.6%로 3분기 75.0%에서 내렸고, 매출채권은 199억 달러로 늘었다. 그래도 배당 11% 인상(0.72달러), 자사주 200억 달러 신규 매입을 함께 내놓으며 상승을 지켰다.
- 마이크론 709.77 (+1.41%): CHIPS법 지원 조건이던 자사주 매입 제한이 12월 9일 만료됐다. 멜리어스의 벤 라이치스는 "현금으로 자기주식 15%를 살 수 있다"고 계산했다. 같은 메모리에서 샌디스크가 5% 넘게 빠진 것과 대조적이다.
- 앤트로픽 116.20 (-1.92%): 상장 3주 차다. 12월 4일 고점 128.27달러에서 9% 내려왔고, 시가총액은 약 1.5조 달러다. 에버코어 ISI는 12월 9일 아웃퍼폼으로 커버리지를 시작하며 목표주가 160달러(현재가 대비 38% 위)를 제시했다. 오늘 장 마감 후 나스닥100 편입 발표가 예정돼 있고(적용 12월 21일), 12월 15일에는 3억 300만 주 락업 해제가 기다린다. 22V리서치는 첫 해제로 유통주식이 21% 늘어난다고 계산했다.

7. 크립토는 다시 4만 7,000달러
비트코인은 6%대 하락해 4만 7,000~4만 7,500달러로 내려왔다. 장중 한때 4만 8,000달러를 밑돌았다. 24시간 동안 롱 포지션 2억 1,700만 달러가 청산됐다. 코인베이스 -2.5%, 로빈후드 -2%, 스트래티지 -3.5%다. 전날 양자 컴퓨터 보고서로 5만 달러를 회복했던 상승분을 하루 만에 반납한 셈이다.

8. 한국 시장은 아직 이 하락을 반영하지 않았다
12월 10일 한국 증시는 코스피가 1.71% 오른 5,351.09, 코스닥이 1.26% 오른 733.78로 마감했다. 일본 니케이는 0.77% 오른 59,814.04였다. 이 숫자는 뉴욕의 CPI 발표와 AI 자금 충격이 나오기 전, 아시아 시간대의 마감이다. 11일 국내 시장은 이 두 재료를 처음 반영하게 된다.

9. 오늘(12월 11일) 볼 것
- 미국 정부 임시예산 시한, 한국시간 12월 12일 13시 59분(12월 11일 23시 59분 ET). 하원은 3월 19일까지 쓰는 임시예산을 344대 74로 통과시켰고, 상원은 아직 표결하지 않았다. 민주당이 이란 전쟁 권한과 지출 조항을 요구하며 미루고 있다.
- 시카고 연은 굴스비 총재 연설(09:40 ET), 연준 쿡 이사 뉴욕경제인협회(NYABE) 발언(14:15 ET).
- 앤트로픽 나스닥100 편입 발표, 장 마감 후. 적용은 12월 21일 개장이다.

셧다운이 현실화하면 12월 15일 11월 생산자물가, 16일 소매판매, 23일 3분기 GDP 3차와 11월 PCE 발표가 밀린다. PCE는 연준이 물가 목표 복귀 시점으로 말한 2028년을 확인할 첫 근거다. 12월 18일은 선물·옵션 동시 만기(네 마녀의 날), 17일은 마이크론 실적이다.

정리하면 세 문장이다. 물가는 기름값 덕분에 머리 숫자만 내렸고 근원은 올랐다. 연준의 2027년 계획을 시장이 다시 가격에 넣는 날, AI 인프라의 가장 약한 고리에서 자금이 먼저 멈췄다. 지수는 7,000 위에서 버텼지만 12월 15일 락업과 12월 11일 예산 시한이 다음 시험이다."""

EN = """New York reversed Wednesday's judgment in a single session. The Fed had raised rates a quarter point and projected two more hikes in 2027, and the market bought the close anyway, betting that inflation was coming down. The November consumer price report at 8:30 the next morning undercut that bet. The major averages fell nearly 3%, and the Dow lost 1,586 points for its worst day since November 5.

1. The close
- Dow 49,148.59 (-1,586.58, -3.13%)
- S&P 500 7,046.57 (-211.50, -2.91%), now 9.9% below its record
- Nasdaq Composite 23,334.34 (-729.04, -3.03%), its biggest drop since November 20
- VIX above 26, after trading at 25.77

Caterpillar (-7.77%) dragged the Dow into negative territory for the year, and insurers and banks led the S&P 500 lower: MetLife -7.56%, Principal Financial -9.33%, Lincoln National -7.61%, Brighthouse Financial -12.61%, Goldman Sachs -3.13%. The KBW Bank ETF fell 3% and sits more than 20% below its recent high.

2. CPI in three numbers
- Headline 3.7% year over year (3.7% expected, unchanged from September)
- Headline -0.1% month over month (-0.1% expected, first decline since June)
- Core 2.9% year over year, up from 2.6% in September and the highest of 2026
- Core +0.2% month over month, down from three straight months at 0.3%

Gasoline did all the work. Energy fell 4.6%, gasoline dropped 8.6% and fuel oil 12.0%. Gasoline alone shaved 0.35 percentage point from the monthly headline; without it, prices rose about 0.25%. Food rose 0.5%, with food at home up 0.6% and tomatoes up 11.5% in a month and 24% in a year. Shelter rose 0.4% for a 3.7% annual rate. New vehicles added 0.2%; used cars fell 1.6%. Real weekly earnings rose 0.3%.

Bank of America Global Research called it \"a modest cooling, but inflation remains sticky,\" adding that underlying pressures persist and \"monetary policy needs to be tighter.\" There is no annual comparison for October because last year's shutdown left that month's data missing; the 3.7% is measured against September.

3. Why three percent came out
Three things landed together. First, an in-line report was a disappointment rather than a relief: Wednesday's rally assumed cooling inflation would make the Fed's 2027 plan moot, and core inflation rising instead weakened that case. Second, the Fed had just penciled in 50bp of additional tightening through 2027. Third, the dollar jumped 1%.

The dollar index reached 105.69, its highest since March 2025. The euro fell 0.93% to 1.0765 and dollar/yen rose to 161.63. Gold futures lost $53.90, or 1.4%, to $3,722.20, snapping a six-session winning streak. WTI slipped 0.1% to $81.91 and Brent settled at $89.56.

Bonds were calmer than stocks. The 2-year yield fell 0.4bp to 4.771%, the 10-year 0.8bp to 4.928% and the 30-year 0.9bp to 5.301%. The 2s10s spread stayed around 15bp: money moved into duration on risk aversion, yet long-end caution about further hikes remains.

\"7,000 was support a couple weeks ago, and I have a feeling we're more likely to test that support again,\" said Steve Sosnick of Interactive Brokers. The S&P 500 closed at 7,046.57, holding just above it.

4. AI funding: a $45 billion contract stopped building
What really pressed the market was not inflation but AI infrastructure financing. Nscale, the British neocloud backed by Nvidia, halted work on its Monarch Compute Campus in West Virginia, the site at the center of a $45 billion compute contract with Anthropic.

It is not a full stop. Nscale described a \"managed ramp-down,\" keeping only crews needed for safety and compliance and expecting to resume in the first quarter of 2027 once Anthropic secures project financing. \"Current market conditions are causing it to take more time,\" a spokesperson said.

The week brought more: Nscale dropped its $1.65 billion acquisition of AI software company Anyscale, postponed its IPO (the Financial Times reported a $35 billion valuation target), stopped hiring for many roles and delayed invoices. The FT said Nscale must secure construction and GPU financing by February and is in talks with Nvidia about a credit backstop.

\"The AI debt crisis is already here,\" Elon Musk wrote on X, arguing that if Meta, with \"Niagara Falls levels of free cash flow,\" has trouble raising debt, companies that are neither investment grade nor have other income have \"little hope.\"

Neoclouds sold off together: CoreWeave -6%, Nebius about -10%, Applied Digital -4%. CoreWeave assembled a $9.5 billion package this week (a $3 billion equity sale bought by Jane Street and a $4.3 billion delayed draw term loan), which Bernstein read as insurance against capital markets closing in an \"AI winter\" while keeping its underweight rating.

Credit markets point the same way. The ICE BofA CCC & lower high-yield index yielded 18.37% as of December 9. Goldman Sachs argued the CCC bucket is idiosyncratic and unlikely to infect the broader leveraged finance market, but on Thursday the market read that stress together with the cost of financing AI.

5. Big tech: all seven closed lower
- Microsoft $441.60 (-3.56%)
- Alphabet $271.98 (-3.74%)
- Apple $341.43 (-3.08%)
- Amazon $249.89 (-2.97%)
- Nvidia $125.57 (-5.46%), about 47% below its October record and near a 2026 low
- Meta $649.34 (-0.28%) and Tesla $347.87 (-0.33%) held up comparatively

Reaction to Nvidia's delayed 10-Q was split. Bank of America's Vivek Arya said \"numbers hold\"; Melius's Ben Reitzes said it \"didn't seem to rock the boat too much.\" Seaport's Jay Goldberg said \"the bad news is that it highlighted the company's long list of mounting problems.\" Lawmakers are expected to read the filing for export-violation clues, another overhang.

6. Three AI stocks that mattered
- Broadcom $322.66 (+1.77%): fiscal fourth-quarter revenue of $35.44 billion (+97%) and adjusted EPS of $3.91 against $3.81 expected. AI revenue was $22.3 billion, above its own $21.7 billion guide. It guided the first quarter to $38.7 billion with $26 billion of AI revenue (+17% sequentially) and raised its fiscal 2027 AI target to $125 billion from $115 billion. Gross margin slipped to 72.6% from 75.0% and receivables rose to $19.9 billion, but an 11% dividend increase to $0.72 and a new $20 billion buyback kept the stock green.
- Micron $709.77 (+1.41%): the CHIPS Act restriction on buybacks expired on December 9. Melius estimates Micron has the cash to buy back 15% of itself. Sandisk, in the same memory complex, fell more than 5%.
- Anthropic $116.20 (-1.92%): three weeks public, about 9% below its December 4 high of $128.27 and worth roughly $1.5 trillion. Evercore ISI initiated at Outperform on December 9 with a $160 target, 38% above the close. The Nasdaq-100 inclusion announcement comes after Friday's close, effective December 21, and 303 million shares unlock on December 15; 22V Research estimates that first tranche expands the float by about 21%.

7. Crypto back below $48,000
Bitcoin fell about 6% to $47,000-47,500, trading below $48,000 at one point, and roughly $217 million of long positions were liquidated in 24 hours. Coinbase fell 2.5%, Robinhood 2%, Strategy 3.5%. Wednesday's quantum-paper rally above $50,000 was gone in a day.

8. Korea has not priced this yet
On December 10 the Kospi closed up 1.71% at 5,351.09 and the Kosdaq up 1.26% at 733.78, while the Nikkei added 0.77% to 59,814.04. Those closes came before the US inflation print and the AI financing shock; Korean markets face both for the first time on December 11.

9. What to watch on December 11
- US government funding deadline at 11:59 p.m. ET (1:59 p.m. KST on December 12). The House passed a stopgap through March 19 by 344-74; the Senate has not voted, with Democrats demanding limits on Iran war funding.
- Chicago Fed President Austan Goolsbee speaks at 9:40 a.m. ET; Fed Governor Lisa Cook at the NYABE event at 2:15 p.m. ET.
- The Nasdaq-100 inclusion announcement for Anthropic, after the close, effective at the December 21 open.

A shutdown would delay November producer prices on December 15, retail sales on December 16, and the third estimate of third-quarter GDP plus November PCE on December 23. PCE is the first test of the \"2028\" the Fed keeps citing. December 18 is quad witching and December 17 is Micron's earnings.

In three sentences: gasoline pulled the headline down while core inflation rose. On the day the market re-priced the Fed's 2027 path, the weakest link in AI infrastructure stopped spending first. The index held 7,000, but the December 15 unlock and the December 11 budget deadline are the next tests."""

JA = """12月10日のニューヨークは、前日の判断を一日で覆した。水曜にFRBが25bp利上げと2027年の追加2回を示したとき、市場は最後の40分に買って「物価は下がる」に賭けた。翌朝8時30分の11月CPIがその賭けを崩した。指数は3%近く下落し、ダウは1,586ポイント安で11月5日以来の悪い一日となった。

1. 終値
- ダウ 49,148.59(-1,586.58、-3.13%)
- S&P500 7,046.57(-211.50、-2.91%)、史上最高から9.9%下
- ナスダック総合 23,334.34(-729.04、-3.03%)、11月20日以来の大幅安
- VIX 26超(日中25.77から上昇)

ダウはキャタピラー(-7.77%)が年初来マイナスに転じさせ、S&P500では保険・金融が売られた。メットライフ-7.56%、プリンシパル・ファイナンシャル-9.33%、リンカーン・ナショナル-7.61%、ブライトハウス・ファイナンシャル-12.61%、ゴールドマン・サックス-3.13%。地域銀行ETF(KBWB)は-3%で直近高値から20%超下にある。

2. CPIの3つの数字
- 総合 前年比3.7%(予想3.7%、9月と同じ)
- 総合 前月比-0.1%(予想-0.1%、6月以来の下落)
- コア 前年比2.9%(9月2.6%から上昇、今年最高)
- コア 前月比+0.2%(3か月連続0.3%から鈍化)

下げたのはガソリンだけだった。エネルギー-4.6%、ガソリン-8.6%、燃料油-12.0%。ガソリンだけで月次を0.35%ポイント押し下げ、除けば約0.25%上昇していた。食品+0.5%(自宅用+0.6%、トマトは1か月+11.5%、1年+24%)、住居費+0.4%(年率3.7%)、新車+0.2%、中古車-1.6%。実質週給+0.3%。

バンク・オブ・アメリカは「緩やかな鈍化だが物価は粘着的。基調的な圧力は続き、政策はより引き締める必要がある」とした。10月は昨年の政府閉鎖でデータがなく、3.7%は9月との比較だ。

3. なぜ3%下げたか
3つが重なった。第一に、予想通りの結果は安心ではなく失望だった。前日の上昇は「物価鈍化でFRBの2027年計画が不要になる」との前提で、コア上昇がそれを崩した。第二に、FRBが2027年まで50bpの追加利上げを点陣図で示していた。第三に、ドルが1%急騰した。

ドル指数は105.69で2025年3月以来の高値。ユーロは1.0765へ0.93%安、ドル円は161.63。金先物は53.90ドル(1.4%)安の3,722.20ドルで6営業日続伸を止めた。WTIは81.91ドル(-0.1%)、ブレントは89.56ドル。

債券は株より落ち着いていた。2年4.771%(-0.4bp)、10年4.928%(-0.8bp)、30年5.301%(-0.9bp)。2年・10年の差は約15bpでフラットな状態が続く。リスク回避でデュレーションに資金が入りつつ、長期には追加利上げ警戒が残る。

インタラクティブ・ブローカーズのソスニック氏は「7,000が数週間前のサポートで、再び試す可能性が高い」と述べた。S&P500は7,046.57で引け、7,000をわずかに上回った。

4. AI資金 450億ドル契約の工事が止まった
市場を押したのは物価ではなくAIインフラの資金調達だった。エヌビディアが支援する英ネオクラウドNscaleは、ウェストバージニアのMonarchコンピュートキャンパスの工事を停止した。アントロピックとの450億ドル契約の中心地だ。

全面停止ではない。Nscaleは「管理されたランプダウン」と説明し、安全と規制対応の要員だけを残して段階的に縮小、アントロピックの資金確保が済めば2027年1-3月に再開する見込みとした。「市況により資金調達に時間がかかっている」という。

今週だけでも材料が多い。16億5,000万ドルのAnyscale買収を撤回、IPOを延期(FTは目標評価額350億ドルと報道)、多くの職種で採用停止、請求書支払いを遅延。FTは建設とGPU購入の資金を2月までに確保する必要があり、エヌビディアと信用補完を協議中と伝えた。

マスク氏はXに「AIの債務危機はすでに来ている」と投稿。「広告でナイアガラ級の現金が入るメタでも起債に苦労するなら、投資適格でも他の収入もない企業に資金調達の望みはほとんどない」と述べた。

ネオクラウドは軒並み下落。コアウィーブ-6%、ネビウス-10%前後、アプライド・デジタル-4%。コアウィーブは今週30億ドルの株売出(ジェーン・ストリートが引受)と43億ドルのDDTLで95億ドルの調達枠を組んだが、バーンスタインは「資本市場が閉じる『AIの冬』への備え」とし、アンダーウェイトを維持した。

信用市場も同じ方向だ。CCC級ハイイールドの実効利回りは12月9日時点18.37%。ゴールドマンは「CCCは個別要因でレバレッジド・ファイナンス全体に波及しにくい」としたが、木曜の市場はそのストレスをAI調達コストと併せて読んだ。

5. ビッグテック 7銘柄すべて下落
- マイクロソフト 441.60(-3.56%)
- アルファベット 271.98(-3.74%)
- アップル 341.43(-3.08%)
- アマゾン 249.89(-2.97%)
- エヌビディア 125.57(-5.46%)、10月高値から約47%下、年初来安値圏
- メタ 649.34(-0.28%)、テスラ 347.87(-0.33%)は相対的に底堅い

エヌビディアの10-Q評価は分かれた。BofAのアリヤ氏は「数字は持つ」、メリウスのライツェス氏は「新たな懸念を大きく増やさなかった」。シーポートのゴールドバーグ氏は「悪材料は、積み上がった問題リストをそのまま示したこと」と指摘。議会が輸出違反の手がかりを探して再読する点も重しだ。

6. 今日のAI関連株3つ
- ブロードコム 322.66(+1.77%)。4Q売上354.4億ドル(+97%)、調整EPS3.91ドル(予想3.81)。AI売上223億ドルで自社ガイド217億ドル超。1Qガイド387億ドル、AIは260億ドル(前四半期比+17%)。2027年度AI目標を1,150億から1,250億ドルへ。粗利率72.6%(3Q75.0%)、売掛金199億ドルと悪化も、配当11%増(0.72ドル)と200億ドルの自社株買いで上昇を維持。
- マイクロン 709.77(+1.41%)。CHIPS法の自社株買い制限が12月9日に期限切れ。メリウスは「現金で自己株式15%を買える」と試算。同じメモリーのサンディスクが5%超安となったのと対照的。
- アントロピック 116.20(-1.92%)。上場3週間。12月4日高値128.27ドルから9%安、時価総額約1.5兆ドル。エバコアISIは12月9日にアウトパフォームでカバレッジを開始し目標160ドル(38%上)。ナスダック100採用発表が金曜引け後(適用12月21日)、12月15日には3億300万株のロックアップ解除。22Vリサーチは浮動株が約21%増えると試算。

7. 暗号資産は再び4万7,000ドル
ビットコインは6%台下落し4万7,000~4万7,500ドル。一時4万8,000ドルを下回り、24時間でロング2億1,700万ドルが清算された。コインベース-2.5%、ロビンフッド-2%、ストラテジー-3.5%。前日の量子論文で5万ドルを回復した分を一日で返した。

8. 韓国市場はまだ織り込んでいない
12月10日のコスピは1.71%高の5,351.09、コスダックは1.26%高の733.78。日経は0.77%高の59,814.04だった。これは米CPIとAI資金ショックの前、アジア時間の引けだ。11日の韓国市場が初めて両方を織り込む。

9. 12月11日の予定
- 米政府つなぎ予算の期限、韓国時間12月12日13時59分(東部時間11日23時59分)。下院は3月19日までのつなぎ予算を344対74で可決、上院は未採決。民主党がイラン戦争の権限と支出条項を要求している。
- シカゴ連銀グールズビー総裁演説(9:40 ET)、FRBクック理事のNYABE発言(14:15 ET)。
- アントロピックのナスダック100採用発表(引け後)、適用は12月21日寄り付き。

政府閉鎖が現実になれば12月15日の11月PPI、16日の小売売上高、23日の3Q GDP3次推計と11月PCEが遅れる。PCEはFRBが言う「2028年」を確かめる最初の根拠だ。12月18日は先物・オプション同時満期、17日はマイクロンの決算。

要約すれば3文。物価はガソリンで見出しだけ下がりコアは上がった。市場がFRBの2027年計画を再び織り込んだ日、AIインフラの最も弱い環で資金が先に止まった。指数は7,000上を保ったが、12月15日のロックアップ解除と12月11日の予算期限が次の試練だ。"""

ZH = """12月10日纽约用一天推翻了前一天的判断。周三美联储加息25个基点并给出2027年再加两次的点阵图时，市场在最后40分钟买入，押注通胀正在回落。次日早上8点30分公布的11月CPI动摇了这一押注。三大指数跌近3%，道指单日下跌1,586点，为11月5日以来最差的一天。

1. 收盘
- 道琼斯 49,148.59(-1,586.58，-3.13%)
- 标普500 7,046.57(-211.50，-2.91%)，较历史高点低9.9%
- 纳斯达克综合 23,334.34(-729.04，-3.03%)，11月20日以来最大跌幅
- VIX 升破26(盘中曾报25.77)

道指被卡特彼勒(-7.77%)拖入年内负值；标普500中保险与银行领跌：大都会人寿-7.56%、信安金融-9.33%、林肯国民-7.61%、Brighthouse Financial-12.61%、高盛-3.13%。KBW银行ETF跌3%，较近期高点低逾20%。

2. CPI的三个数字
- 总体同比3.7%(预期3.7%，与9月持平)
- 总体环比-0.1%(预期-0.1%，6月以来首次下降)
- 核心同比2.9%(9月2.6%，今年最高)
- 核心环比+0.2%(此前连续三个月0.3%)

下降几乎全部来自汽油：能源-4.6%、汽油-8.6%、燃油-12.0%。仅汽油就拉低月度总体0.35个百分点，剔除后物价约上涨0.25%。食品+0.5%(家庭食品+0.6%，番茄单月+11.5%、同比+24%)、住房+0.4%(同比3.7%)、新车+0.2%、二手车-1.6%，实际周薪+0.3%。

美银全球研究称“温和降温，但通胀依然黏性”，并认为基础压力持续、货币政策需要更紧。由于去年政府停摆导致10月数据缺失，3.7%是与9月比较的结果。

3. 为什么跌了3%
三件事同一天叠加。第一，符合预期不是安慰而是失望：周三的上涨建立“通胀降温会让美联储的2027年计划作废”之上，核心通胀上升削弱了这一逻辑。第二，美联储刚在点阵图中锁定到2027年再加50个基点。第三，美元急升1%。

美元指数升至105.69，为2025年3月以来最高；欧元跌0.93%至1.0765，美元兑日元升至161.63。黄金期货跌53.90美元(1.4%)至3,722.20美元，结束六连涨。WTI跌0.1%至81.91美元，布伦特报89.56美元。

债市比股市平静。2年期跌0.4个基点至4.771%，10年期跌0.8个基点至4.928%，30年期跌0.9个基点至5.301%。2年与10年利差约15个基点：避险资金流向久期，但长端仍保留进一步加息的风险溢价。

Interactive Brokers的索斯尼克表示：“7,000是几周前的支撑位，我认为很可能再次测试。”标普500收于7,046.57，勉强守住7,000。

4. AI融资：450亿美元合同的工地停了
真正压住市场的是AI基础设施融资，而不是通胀。英伟达支持的英国新云公司Nscale暂停了西弗吉尼亚Monarch计算园区的施工，该园区正是与Anthropic 450亿美元算力合同的核心。

这不是全面停工。Nscale称正在进行“受控的逐步缩减”，只保留安全与合规人员，待Anthropic解决项目融资后于2027年第一季度复工。公司发言人称“当前市场环境使融资需要更多时间”。

本周坏消息不断：撤回16.5亿美元收购AI软件公司Anyscale、推迟IPO(FT称目标估值350亿美元)、多岗位停止招聘、延迟支付发票。FT称其须在2月前落实建设与GPU采购资金，并正与英伟达商谈信用支持。

马斯克在X上写道“AI债务危机已经到来”：如果连广告现金流如尼亚加拉瀑布的Meta都难以发债，那么既非投资级、又没有其他收入来源的公司“几乎没有希望”。

新云股集体下跌：CoreWeave -6%、Nebius约-10%、Applied Digital -4%。CoreWeave本周完成95亿美元融资包(30亿美元由Jane Street认购的股权与43亿美元延迟提款定期贷款)，伯恩斯坦认为这是为资本市场关闭的“AI寒冬”买保险，维持减持评级。

信用市场同向。ICE BofA CCC及以下高收益指数12月9日有效收益率18.37%。高盛认为CCC更多是个体问题、难以传染至整个杠杆融资市场，但周四市场把该板块的压力与AI融资成本一起定价。

5. 大型科技股：七家全部下跌
- 微软 441.60(-3.56%)
- Alphabet 271.98(-3.74%)
- 苹果 341.43(-3.08%)
- 亚马逊 249.89(-2.97%)
- 英伟达 125.57(-5.46%)，较10月高点低约47%，接近年内低点
- Meta 649.34(-0.28%)、特斯拉 347.87(-0.33%)相对抗跌

对英伟达延迟提交的10-Q评价分化。美银的Arya称“数字站得住”，Melius称“没有增加太多新担忧”；Seaport的Goldberg则称“坏消息是它把公司堆积的问题清单原样摊开”。国会将细读该文件寻找出口违规线索，也是压力。

6. 三只值得看的AI股
- 博通 322.66(+1.77%)：第四财季营收354.4亿美元(+97%)、调整后每股收益3.91美元(预期3.81)。AI收入223亿美元，高于自身217亿美元指引。第一财季指引387亿美元，AI收入260亿美元(环比+17%)；2027财年AI目标由1,150亿上调至1,250亿美元。毛利率由75.0%降至72.6%、应收升至199亿美元，但股息上调11%至0.72美元并新设200亿美元回购，股价收涨。
- 美光 709.77(+1.41%)：CHIPS法案附带的回购限制12月9日到期，Melius估算其现金可回购15%股份。同属存储的闪迪跌超5%，形成反差。
- Anthropic 116.20(-1.92%)：上市三周，较12月4日高点128.27美元低9%，市值约1.5万亿美元。Evercore ISI于12月9日以跑赢大盘启动覆盖，目标价160美元(较收盘高38%)。周五盘后将公布纳入纳斯达克100(12月21日生效)，12月15日有3.03亿股解禁，22V Research估算首批解禁使流通盘增加约21%。

7. 加密再回4.7万美元
比特币跌约6%至4.7万至4.75万美元，盘中一度跌破4.8万美元，24小时内约2.17亿美元多头被清算。Coinbase -2.5%、Robinhood -2%、Strategy -3.5%。周三因量子论文重返5万美元的涨幅一天内回吐。

8. 韩国市场尚未反映
12月10日韩国综合指数涨1.71%至5,351.09，科斯达克涨1.26%至733.78，日经涨0.77%至59,814.04。这些是CPI与AI融资冲击之前的亚洲收盘，12月11日韩国市场将首次同时消化两者。

9. 12月11日关注
- 美国联邦拨款截止：美东时间12月11日23:59(韩国时间12月12日13:59)。众议院以344对74通过维持至3月19日的临时拨款，参议院尚未表决，民主党要求限制伊朗战争拨款与相关条款。
- 芝加哥联储主席古尔斯比9:40(ET)讲话，美联储理事库克14:15(ET)在NYABE活动发言。
- Anthropic纳入纳斯达克100的公告，盘后发布，12月21日开盘生效。

若政府停摆，12月15日11月PPI、16日零售销售、23日三季度GDP终值与11月PCE将推迟。PCE是验证美联储所说“2028年”的第一份证据。12月18日为四巫日，17日美光财报。

三句话总结：汽油让总体通胀数字下降，核心却上升；在市场重新给美联储2027年路径定价的当天，AI基础设施最薄弱的环节先停了钱；指数守住7,000，但12月15日解禁与12月11日预算截止是下一道考验。"""

KO_SECTIONS = [
    {"heading": "CPI를 읽는 세 가지 기준", "body": "첫째, 헤드라인과 근원을 나눠 본다. 이번 달 헤드라인 -0.1%는 유가가 만든 숫자이고, 연준이 보는 것은 근원 2.9%다. 둘째, 전월 대비와 전년 대비를 함께 본다. 근원은 월간으로 둔화(0.3%→0.2%)됐지만 연간으로는 올랐다(2.6%→2.9%). 셋째, 3개월 흐름을 본다. 근원은 석 달 연속 0.3%를 기록한 뒤 이번에 0.2%로 내려왔다. 물가 안정에 필요한 월간 상승률은 대략 0.17% 수준이므로, 0.2%는 여전히 목표보다 조금 높다."},
    {"heading": "셧다운이 시장에 닿는 경로", "body": "연방정부 자금이 끊기면 통계 발표가 먼저 멈춘다. 12월 15일 생산자물가, 16일 소매판매, 23일 3분기 GDP 3차와 11월 PCE가 밀린다. 연준은 PCE를 물가 판단의 기준으로 삼기 때문에, PCE가 밀리면 1월 회의의 판단 근거도 함께 흐려진다. 지난해 10월에도 셧다운으로 CPI가 발표되지 않아 이번에도 10월 연간 비교가 비어 있다. 반대로 예산이 통과되면 3월 19일까지는 다시 이 이벤트가 없다."},
]

KO_FAQ = [
    {"q": "근원 CPI가 올랐는데 왜 물가가 둔화됐다고 하나요?", "a": "헤드라인(전체)과 근원(식품·에너지 제외)이 반대로 움직였기 때문입니다. 11월 전체 물가는 휘발유 -8.6%, 에너지 -4.6% 덕분에 전월 대비 0.1% 내렸지만, 변동이 큰 품목을 뺀 근원은 0.2% 올랐고 연간으로는 2.6%에서 2.9%로 높아졌습니다. 시장과 연준이 추세를 판단할 때 보는 쪽은 근원입니다."},
    {"q": "Nscale 공사 중단이 엔비디아 실적에 바로 영향이 있나요?", "a": "이번 분기 숫자에 즉시 반영되는 사건은 아닙니다. Nscale은 앤트로픽과의 450억 달러 계약 부지를 2027년 1분기에 재개할 계획이라고 밝혔습니다. 다만 엔비디아가 Nscale의 신용 보강을 협의 중이라는 보도가 나왔고, 시장은 이를 AI 인프라 수요의 자금 조달 리스크로 읽었습니다. 계약 자체가 취소됐다는 발표는 아직 없습니다."},
    {"q": "앤트로픽 주가는 왜 실적이 아니라 일정에 흔들리나요?", "a": "상장 3주 차라 유통 물량이 적고, 향후 1년간 락업 해제와 지수 편입이 몰려 있기 때문입니다. 12월 15일 3억 300만 주가 풀리고, 12월 21일 나스닥100 편입이 적용됩니다. 공급이 늘어나는 일정과 수요를 만들어 주는 일정이 같은 달에 겹쳐 있습니다."},
    {"q": "달러가 1% 오르면 왜 주식이 3% 빠지나요?", "a": "달러 강세는 두 경로로 작용합니다. 미국 금리가 더 오를 것이라는 신호이기 때문에 주식의 할인율이 올라가고, 달러로 표시된 원자재·신흥국 자산의 가치가 함께 내려갑니다. 이날 금 -1.4%, 유로 -0.93%, 달러/엔 161.63이 같은 방향으로 움직였습니다."},
    {"q": "한국 증시는 언제 이 하락을 반영하나요?", "a": "12월 10일 코스피는 1.71% 오른 5,351.09로 마감했습니다. 이는 미국 CPI 발표(한국시간 12월 10일 22시 30분)와 Nscale 소식이 나오기 전의 마감입니다. 12월 11일 국내 시장이 이 두 재료를 처음 반영합니다."},
]

EN_SECTIONS = [
    {"heading": "Three ways to read this CPI", "body": "First, split headline from core: the -0.1% headline was gasoline, while the Fed watches core at 2.9%. Second, read monthly and annual together: core slowed month over month (0.3% to 0.2%) but rose year over year (2.6% to 2.9%). Third, look at the three-month trend: core ran at 0.3% for three months before easing to 0.2%. Price stability needs roughly 0.17% a month, so 0.2% is still slightly above target."},
    {"heading": "How a shutdown reaches the market", "body": "When federal funding lapses, statistics stop first: November producer prices on December 15, retail sales on December 16, and the third estimate of third-quarter GDP plus November PCE on December 23. Because the Fed uses PCE as its inflation gauge, a delay also blurs the case for the January meeting. Last year's shutdown left October without data, which is why no annual comparison exists this time. If a stopgap passes, the next deadline is March 19."},
]

EN_FAQ = [
    {"q": "Core inflation rose, so why is inflation described as cooling?", "a": "Headline and core moved in opposite directions. Headline CPI fell 0.1% in November on gasoline -8.6% and energy -4.6%, while core rose 0.2% for the month and accelerated to 2.9% from 2.6% year over year. Markets and the Fed read the core trend, not the headline."},
    {"q": "Does the Nscale halt hit Nvidia's earnings right away?", "a": "Not in this quarter's numbers. Nscale said it expects to resume the site tied to its $45 billion Anthropic contract in the first quarter of 2027. Nvidia is reported to be discussing a credit backstop for Nscale, and the market read the news as financing risk for AI infrastructure demand. No cancellation of the contract has been announced."},
    {"q": "Why does Anthropic's stock move on schedules rather than results?", "a": "It has been public for three weeks, the float is small, and both lock-up expirations and index inclusion are packed into the next year. About 303 million shares unlock on December 15 and Nasdaq-100 inclusion takes effect on December 21, so supply events and demand events fall in the same month."},
    {"q": "Why does a 1% dollar move knock 3% off stocks?", "a": "A stronger dollar signals higher US rates, which raises the discount rate on equities, and it lowers the dollar value of commodities and emerging-market assets. On Thursday gold fell 1.4%, the euro 0.93% and dollar/yen rose to 161.63, all in the same direction."},
    {"q": "When will Korean markets reflect this selloff?", "a": "The Kospi closed up 1.71% at 5,351.09 on December 10, before the US CPI release (10:30 p.m. KST) and the Nscale news. Korean markets face both for the first time on December 11."},
]

JA_SECTIONS = [
    {"heading": "CPIを読む3つの基準", "body": "第一に、見出しとコアを分ける。今回は見出し-0.1%がガソリンによるもので、FRBが見るのはコア2.9%だ。第二に、前月比と前年比を併せて見る。コアは前月比で鈍化(0.3%→0.2%)したが、前年比では上昇(2.6%→2.9%)した。第三に3か月の流れを見る。コアは3か月連続0.3%のあと0.2%に鈍化した。物価安定に必要な月次は約0.17%で、0.2%はなお目標を少し上回る。"},
    {"heading": "政府閉鎖が市場に届く経路", "body": "連邦資金が切れると統計が先に止まる。12月15日の生産者物価、16日の小売売上高、23日の3Q GDP3次推計と11月PCEが遅れる。FRBはPCEを物価判断の基準にするため、遅れは1月会合の根拠もぼやけさせる。昨年10月も閉鎖でCPIが出ず、今回も10月の前年比較が空白だ。つなぎ予算が通れば次の期限は3月19日になる。"},
]

JA_FAQ = [
    {"q": "コアが上がったのに、なぜ物価は鈍化と言えるのですか", "a": "見出しとコアが逆方向に動いたためです。11月の総合はガソリン-8.6%、エネルギー-4.6%で前月比0.1%下がりましたが、変動の大きい品目を除くコアは0.2%上昇し、前年比は2.6%から2.9%へ高まりました。市場とFRBが見るのはコアの趨勢です。"},
    {"q": "Nscaleの工事停止はエヌビディアの業績にすぐ響きますか", "a": "今四半期の数字に直接反映される事象ではありません。Nscaleはアントロピックとの450億ドル契約の用地を2027年1-3月に再開する予定としています。エヌビディアがNscaleの信用補完を協議中との報道があり、市場はAIインフラ需要の資金調達リスクとして受け止めました。契約の取消しは発表されていません。"},
    {"q": "アントロピック株はなぜ業績ではなく日程で動くのですか", "a": "上場3週間で流通株が少なく、今後1年にロックアップ解除と指数採用が集中しているためです。12月15日に3億300万株が解除され、12月21日にナスダック100採用が適用されます。供給が増える日程と需要を生む日程が同じ月に重なっています。"},
    {"q": "ドルが1%上がると、なぜ株が3%下がるのですか", "a": "ドル高は米金利の先高観を示し、株式の割引率を押し上げます。同時にドル建ての商品や新興国資産の価値を下げます。この日は金-1.4%、ユーロ-0.93%、ドル円161.63と、すべて同じ方向でした。"},
    {"q": "韓国市場はいつこの下落を織り込みますか", "a": "12月10日のコスピは1.71%高の5,351.09で引けました。これは米CPI(韓国時間12月10日22時30分)とNscaleのニュースの前の引けです。12月11日の韓国市場が初めて両方を織り込みます。"},
]

ZH_SECTIONS = [
    {"heading": "解读这份CPI的三个角度", "body": "第一，分开总体与核心：-0.1%的总体是汽油造成的，美联储看的是核心2.9%。第二，月度与年度一起读：核心环比放缓(0.3%→0.2%)，同比却上升(2.6%→2.9%)。第三，看三个月趋势：核心连续三个月0.3%后降至0.2%。物价稳定大致需要每月0.17%，0.2%仍略高于目标。"},
    {"heading": "政府停摆如何传导到市场", "body": "联邦资金中断时，统计最先停止：12月15日生产者价格、16日零售销售、23日三季度GDP终值与11月PCE都将推迟。美联储以PCE判断通胀，推迟也会模糊1月会议的判断依据。去年10月同样因停摆没有CPI，这也是本次缺少10月同比的原因。若临时拨款通过，下一个期限是3月19日。"},
]

ZH_FAQ = [
    {"q": "核心通胀上升，为什么还说物价降温？", "a": "因为总体与核心方向相反。11月总体CPI因汽油-8.6%、能源-4.6%而环比下降0.1%，但剔除食品能源的核心环比上涨0.2%、同比由2.6%升至2.9%。市场与美联储关注的是核心趋势。"},
    {"q": "Nscale停工会影响英伟达当期业绩吗？", "a": "不会直接反映在本季度数字中。Nscale表示与Anthropic 450亿美元合同相关的园区计划于2027年第一季度复工。有报道称英伟达正与其商谈信用支持，市场将其解读为AI基础设施需求的融资风险，目前并未宣布合同取消。"},
    {"q": "为什么Anthropic股价跟着日程而不是业绩波动？", "a": "上市仅三周、流通盘小，未来一年解禁与指数纳入集中。12月15日有3.03亿股解禁，12月21日纳入纳斯达克100生效，供给事件与需求事件集中在同一个月。"},
    {"q": "美元涨1%，为什么股票跌3%？", "a": "美元走强意味着美国利率预期更高，抬高了股票贴现率，同时压低以美元计价的大宗商品与新兴市场资产。当日黄金-1.4%、欧元-0.93%、美元兑日元升至161.63，方向一致。"},
    {"q": "韩国股市何时反映这轮下跌？", "a": "12月10日韩国综合指数涨1.71%收于5,351.09，这是美国CPI(韩国时间12月10日22:30)与Nscale消息之前的收盘。12月11日韩国市场将首次同时消化两者。"},
]

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "report",
    "store": "K-Trend Market",
    "priceKrw": 0,
    "releaseDate": "2026-12-11",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5, G6, G7],
    "affiliateUrl": "https://stock.naver.com/",
    "affiliatePlatform": "Coupang",
    "i18n": {
        "ko": {
            "title": "물가는 3.7%, 근원은 2.9% — CPI 다음 날 다우 -1,586p, AI 자금이 먼저 멈췄다 (12월 10일 마감)",
            "summary": "12월 10일 미국 증시는 다우 49,148.59(-3.13%), S&P 500 7,046.57(-2.91%), 나스닥 23,334.34(-3.03%)로 급락했다. 11월 CPI는 헤드라인 3.7%, 전월 대비 -0.1%로 예상에 부합했지만 근원 물가가 2.9%로 올해 최고를 기록했고, 전날 연준의 매파 점도표와 달러 1% 급등이 겹쳤다. 엔비디아가 지원하는 Nscale이 앤트로픽과의 450억 달러 계약 부지인 웨스트버지니아 데이터센터 공사를 중단하면서 캐터필러(-7.77%), 코어위브(-6%), 네비우스(-10%)가 밀렸다. 엔비디아 -5.46%, 마이크로소프트 -3.56%로 빅테크 7종목이 모두 내렸고, 브로드콤(+1.77%)과 마이크론(+1.41%)만 올랐다.",
            "description": KO,
            "tasteReview": [
                "12/10 종가: 다우 49,148.59(-1,586.58, -3.13%, 11/5 이후 최악) · S&P 500 7,046.57(-211.50, -2.91%) · 나스닥 23,334.34(-729.04, -3.03%) · VIX 26 상회",
                "11월 CPI: 헤드라인 3.7% y/y · -0.1% m/m(6월 이후 첫 하락) · 근원 2.9% y/y(5개월 최고) · +0.2% m/m · 에너지 -4.6% · 휘발유 -8.6% · 식료품 +0.5% · 주거비 +0.4% · 중고차 -1.6%",
                "CPI 세부: 휘발유가 헤드라인에서 0.35%p 차감, 제외 시 +0.25% · 토마토 +11.5% m/m·+24% y/y · 실질 주간임금 +0.3% · 슈퍼코어 +0.45%",
                "금리·FX: 2년 4.771%(-0.4bp) · 10년 4.928%(-0.8bp) · 30년 5.301%(-0.9bp) · 2s10s 15bp · 달러인덱스 105.69(+1.00%, 2025년 3월 이후 최고) · EUR 1.0765(-0.93%) · USD/JPY 161.63",
                "원자재: 금 선물 3,722.20달러(-53.90, -1.4%, 6거래일 상승 마감) · WTI 81.91달러(-0.1%) · 브렌트 89.56달러",
                "AI 자금: Nscale 웨스트버지니아 Monarch 캠퍼스 관리형 램프다운(앤트로픽 450억 달러 계약) · 2027년 1분기 재개 예정 · Anyscale 16.5억 달러 인수 철회 · IPO 연기(목표 350억 달러) · 2월까지 자금 확보 필요",
                "무버: NVDA 125.57(-5.46%) · MSFT 441.60(-3.56%) · GOOGL 271.98(-3.74%) · AAPL 341.43(-3.08%) · AMZN 249.89(-2.97%) · META 649.34(-0.28%) · TSLA 347.87(-0.33%) · CAT 530.20(-7.77%) · CRWV -6% · NBIS -10% · URI -10.24% · MET -7.56%",
                "AI 3주: AVGO 322.66(+1.77%, AI 매출 223억 달러·FY27 목표 1,250억 달러) · MU 709.77(+1.41%, CHIPS법 자사주 제한 만료) · ANT 116.20(-1.92%, 에버코어 160달러·12/15 3.03억 주 락업·12/21 나스닥100 편입)",
                "크립토: BTC 4만 7,000~4만 7,500달러(-6%대) · 장중 4만 8,000달러 하회 · 롱 2.17억 달러 청산 · COIN -2.5% · HOOD -2% · MSTR -3.5%",
                "한국·아시아: 12/10 코스피 5,351.09(+1.71%) · 코스닥 733.78(+1.26%) · 니케이 59,814.04(+0.77%) — 모두 CPI·AI 충격 이전 마감",
                "일정: 12/11 23:59 ET 셧다운 시한(하원 344-74 통과·상원 미표결) · 굴스비 09:40 ET · 쿡 14:15 ET · 12/15 PPI · 12/16 소매판매 · 12/17 마이크론 · 12/18 네 마녀 · 12/23 GDP3차·PCE",
                "이미지: 데이터 카드 8장(1200×1600, 로컬 PIL). AI 생성 0장, 실물 사진 0장(지수·가격 자료)",
            ],
            "tips": "수치는 2026년 12월 10일(현지) 정규장 종가와 12월 11일 오전(한국시간) 확인된 공개 보도를 기준으로 합니다. 11월 CPI는 미 노동통계국(BLS) 발표값이며, 10월은 지난해 셧다운으로 연간 비교가 없어 9월과 비교했습니다. 금은 12월물 선물 정산가, 유가는 1월물 기준입니다. Nscale의 재개 시점과 자금 조달 조건은 회사 발표와 WSJ·FT·블룸버그 보도를 대조해 정리했으며 확정 계약 내용과 다를 수 있습니다. 투자 권유가 아닌 정보 제공 목적의 글입니다.",
            "sections": KO_SECTIONS,
            "faq": KO_FAQ,
        },
        "en": {
            "title": "Inflation at 3.7%, core at 2.9%: the Dow fell 1,586 points the day after the Fed — and AI funding stopped first",
            "summary": "US stocks sold off hard on December 10: Dow 49,148.59 (-3.13%), S&P 500 7,046.57 (-2.91%) and Nasdaq 23,334.34 (-3.03%). November CPI matched forecasts at 3.7% headline and -0.1% month over month, but core inflation rose to 2.9%, the highest of 2026, while the Fed's hawkish dot plot and a 1% jump in the dollar did the rest. Nvidia-backed Nscale halted construction at its West Virginia site tied to a $45 billion Anthropic contract, dragging Caterpillar (-7.77%), CoreWeave (-6%) and Nebius (-10%). All seven mega-caps closed lower, with Nvidia -5.46% and Microsoft -3.56%, while Broadcom (+1.77%) and Micron (+1.41%) were the only gainers.",
            "description": EN,
            "tasteReview": [
                "Close 12/10: Dow 49,148.59 (-1,586.58, -3.13%, worst since Nov 5); S&P 500 7,046.57 (-211.50, -2.91%); Nasdaq 23,334.34 (-729.04, -3.03%); VIX above 26",
                "November CPI: headline 3.7% y/y; -0.1% m/m (first decline since June); core 2.9% y/y (highest since July); +0.2% m/m; energy -4.6%; gasoline -8.6%; food +0.5%; shelter +0.4%; used cars -1.6%",
                "CPI detail: gasoline subtracted 0.35pp from the monthly headline, about +0.25% without it; tomatoes +11.5% m/m and +24% y/y; real weekly earnings +0.3%; supercore +0.45%",
                "Rates/FX: 2-year 4.771% (-0.4bp); 10-year 4.928% (-0.8bp); 30-year 5.301% (-0.9bp); 2s10s 15bp; dollar index 105.69 (+1.00%, highest since March 2025); EUR/USD 1.0765 (-0.93%); USD/JPY 161.63",
                "Commodities: gold futures $3,722.20 (-$53.90, -1.4%, ending a six-session streak); WTI $81.91 (-0.1%); Brent $89.56",
                "AI funding: Nscale begins managed ramp-down at its West Virginia Monarch campus tied to the $45bn Anthropic contract, resuming in Q1 2027; Anyscale $1.65bn deal dropped; IPO postponed (reportedly a $35bn target); financing needed by February",
                "Movers: NVDA $125.57 (-5.46%); MSFT $441.60 (-3.56%); GOOGL $271.98 (-3.74%); AAPL $341.43 (-3.08%); AMZN $249.89 (-2.97%); META $649.34 (-0.28%); TSLA $347.87 (-0.33%); CAT $530.20 (-7.77%); CRWV -6%; NBIS -10%; URI -10.24%; MET -7.56%",
                "AI three: AVGO $322.66 (+1.77%, AI revenue $22.3bn and a $125bn FY2027 target); MU $709.77 (+1.41% as the CHIPS Act buyback restriction expired); ANT $116.20 (-1.92%, Evercore $160 target, 303m shares unlocking Dec 15, Nasdaq-100 entry Dec 21)",
                "Crypto: bitcoin $47,000-47,500 (about -6%), briefly below $48,000; $217m of longs liquidated; COIN -2.5%; HOOD -2%; MSTR -3.5%",
                "Korea and Asia: Kospi 5,351.09 (+1.71%), Kosdaq 733.78 (+1.26%), Nikkei 59,814.04 (+0.77%) - all closed before the CPI and AI shock",
                "Calendar: Dec 11 11:59pm ET shutdown deadline (House passed 344-74, Senate hasn't voted); Goolsbee 9:40am ET; Cook 2:15pm ET; Dec 15 PPI; Dec 16 retail sales; Dec 17 Micron; Dec 18 quad witching; Dec 23 GDP third estimate and PCE",
                "Images: eight data cards at 1200x1600 built locally with PIL; zero AI-generated images, zero stock photos",
            ],
            "tips": "Figures are based on the December 10, 2026 US close and public reports read on the morning of December 11 in Seoul. CPI values come from the Bureau of Labor Statistics; there is no annual October comparison because last year's shutdown left that month without data, so the 3.7% is measured against September. Gold is the December futures settlement and oil the January contract. Nscale's restart timing and financing terms were cross-checked against the company's statement and reporting by the WSJ, FT and Bloomberg and may differ from the final contract. This is information, not investment advice.",
            "sections": EN_SECTIONS,
            "faq": EN_FAQ,
        },
        "ja": {
            "title": "物価3.7%、コア2.9% — FRB翌日にダウ1,586ポイント安、AIの資金が先に止まった",
            "summary": "12月10日の米国株は急落し、ダウ49,148.59(-3.13%)、S&P500 7,046.57(-2.91%)、ナスダック23,334.34(-3.03%)となった。11月CPIは総合3.7%、前月比-0.1%と予想通りだったが、コアが2.9%で今年最高となり、前日のタカ派的なドットチャートとドル1%高が重なった。エヌビディア支援のNscaleがアントロピックとの450億ドル契約のウェストバージニア・データセンター工事を停止し、キャタピラー(-7.77%)、コアウィーブ(-6%)、ネビウス(-10%)が下落。ビッグテック7銘柄はすべて下げ、エヌビディア-5.46%、マイクロソフト-3.56%に対し、ブロードコム(+1.77%)とマイクロン(+1.41%)だけが上昇した。",
            "description": JA,
            "tasteReview": [
                "12/10終値: ダウ49,148.59(-1,586.58、-3.13%、11/5以来の悪化)、S&P500 7,046.57(-211.50、-2.91%)、ナスダック23,334.34(-729.04、-3.03%)、VIX26超",
                "11月CPI: 総合3.7% y/y、-0.1% m/m(6月以来の下落)、コア2.9% y/y(5か月ぶり高水準)、+0.2% m/m、エネルギー-4.6%、ガソリン-8.6%、食品+0.5%、住居費+0.4%、中古車-1.6%",
                "CPI詳細: ガソリンが月次見出しを0.35pp押し下げ、除けば+0.25%、トマト+11.5% m/m・+24% y/y、実質週給+0.3%、スーパーコア+0.45%",
                "金利・為替: 2年4.771%(-0.4bp)、10年4.928%(-0.8bp)、30年5.301%(-0.9bp)、2s10s 15bp、ドル指数105.69(+1.00%、2025年3月以来の高値)、ユーロ1.0765(-0.93%)、ドル円161.63",
                "商品: 金先物3,722.20ドル(-53.90、-1.4%、6営業日続伸を終了)、WTI 81.91ドル(-0.1%)、ブレント89.56ドル",
                "AI資金: NscaleがウェストバージニアMonarchキャンパスを管理型ランプダウン(アントロピック450億ドル契約)、2027年1-3月再開予定、Anyscale 16.5億ドル買収撤回、IPO延期(目標350億ドル)、2月までの資金確保が必要",
                "銘柄: NVDA 125.57(-5.46%)、MSFT 441.60(-3.56%)、GOOGL 271.98(-3.74%)、AAPL 341.43(-3.08%)、AMZN 249.89(-2.97%)、META 649.34(-0.28%)、TSLA 347.87(-0.33%)、CAT 530.20(-7.77%)、CRWV -6%、NBIS -10%、URI -10.24%、MET -7.56%",
                "AI3銘柄: AVGO 322.66(+1.77%、AI売上223億ドル・FY27目標1,250億ドル)、MU 709.77(+1.41%、CHIPS法の自社株買い制限終了)、ANT 116.20(-1.92%、エバコア160ドル・12/15に3.03億株解除・12/21ナスダック100採用)",
                "暗号資産: BTC 4万7,000~4万7,500ドル(-6%台)、一時4万8,000ドル割れ、ロング2.17億ドル清算、COIN -2.5%、HOOD -2%、MSTR -3.5%",
                "韓国・アジア: 12/10コスピ5,351.09(+1.71%)、コスダック733.78(+1.26%)、日経59,814.04(+0.77%)。いずれもCPI・AIショック前の引け",
                "予定: 12/11 23:59 ET政府閉鎖期限(下院344対74可決・上院未採決)、グールズビー9:40 ET、クック14:15 ET、12/15 PPI、12/16小売売上高、12/17マイクロン、12/18クアッドウィッチング、12/23 GDP3次・PCE",
                "画像: データカード8枚(1200×1600、PILでローカル作成)。AI生成0枚、実写0枚",
            ],
            "tips": "数値は2026年12月10日(現地)の通常取引終値と、12月11日午前(韓国時間)に確認した公開報道に基づきます。CPIは米労働統計局(BLS)の発表値で、10月は昨年の政府閉鎖によりデータがなく9月との比較です。金は12月限先物の清算値、原油は1月限です。Nscaleの再開時期と資金調達条件は会社発表とWSJ・FT・ブルームバーグ報道を突き合わせて整理したもので、確定契約と異なる場合があります。投資勧誘ではなく情報提供です。",
            "sections": JA_SECTIONS,
            "faq": JA_FAQ,
        },
        "zh": {
            "title": "通胀3.7%、核心2.9%——美联储次日道指跌1,586点，AI资金最先停摆",
            "summary": "12月10日美股大跌：道指49,148.59(-3.13%)、标普500 7,046.57(-2.91%)、纳斯达克23,334.34(-3.03%)。11月CPI总体3.7%、环比-0.1%符合预期，但核心升至2.9%为今年最高，加上前一日美联储的鹰派点阵图与美元急升1%。英伟达支持的Nscale暂停与Anthropic 450亿美元合同相关的西弗吉尼亚数据中心施工，拖累卡特彼勒(-7.77%)、CoreWeave(-6%)、Nebius(-10%)。七家大型科技股全部下跌，英伟达-5.46%、微软-3.56%，仅博通(+1.77%)与美光(+1.41%)上涨。",
            "description": ZH,
            "tasteReview": [
                "12/10收盘：道指49,148.59(-1,586.58，-3.13%，11月5日以来最差)、标普500 7,046.57(-211.50，-2.91%)、纳斯达克23,334.34(-729.04，-3.03%)、VIX升破26",
                "11月CPI：总体3.7% y/y、-0.1% m/m(6月以来首次下降)、核心2.9% y/y(五个月最高)、+0.2% m/m、能源-4.6%、汽油-8.6%、食品+0.5%、住房+0.4%、二手车-1.6%",
                "CPI细节：汽油拉低月度总体0.35个百分点，剔除后约+0.25%；番茄+11.5% m/m、+24% y/y；实际周薪+0.3%；超级核心+0.45%",
                "利率与汇率：2年期4.771%(-0.4bp)、10年期4.928%(-0.8bp)、30年期5.301%(-0.9bp)、2s10s 15bp、美元指数105.69(+1.00%，2025年3月以来最高)、欧元1.0765(-0.93%)、美元兑日元161.63",
                "大宗商品：黄金期货3,722.20美元(-53.90，-1.4%，结束六连涨)、WTI 81.91美元(-0.1%)、布伦特89.56美元",
                "AI融资：Nscale对西弗吉尼亚Monarch园区实施受控缩减(Anthropic 450亿美元合同)，计划2027年一季度复工；撤回16.5亿美元收购Anyscale；推迟IPO(目标估值350亿美元)；2月前需落实融资",
                "个股：NVDA 125.57(-5.46%)、MSFT 441.60(-3.56%)、GOOGL 271.98(-3.74%)、AAPL 341.43(-3.08%)、AMZN 249.89(-2.97%)、META 649.34(-0.28%)、TSLA 347.87(-0.33%)、CAT 530.20(-7.77%)、CRWV -6%、NBIS -10%、URI -10.24%、MET -7.56%",
                "三只AI股：AVGO 322.66(+1.77%，AI收入223亿美元、2027财年目标1,250亿美元)、MU 709.77(+1.41%，CHIPS法案回购限制到期)、ANT 116.20(-1.92%，Evercore 160美元、12/15解禁3.03亿股、12/21纳入纳斯达克100)",
                "加密：比特币4.7万至4.75万美元(约-6%)，盘中跌破4.8万；约2.17亿美元多头被清算；COIN -2.5%、HOOD -2%、MSTR -3.5%",
                "韩国与亚洲：12/10韩国综合指数5,351.09(+1.71%)、科斯达克733.78(+1.26%)、日经59,814.04(+0.77%)，均为CPI与AI冲击前的收盘",
                "日程：12/11 23:59 ET政府停摆期限(众议院344对74通过、参议院未表决)、古尔斯比9:40 ET、库克14:15 ET、12/15 PPI、12/16零售销售、12/17美光、12/18四巫日、12/23 GDP终值与PCE",
                "图片：8张数据卡(1200×1600，本地PIL制作)，零AI生成、零实拍",
            ],
            "tips": "数据基于2026年12月10日(当地)收盘及12月11日上午(首尔时间)查阅的公开报道。CPI取自美国劳工统计局(BLS)，因去年政府停摆缺少10月数据，3.7%与9月比较。黄金为12月合约结算价，原油为1月合约。Nscale的复工时间与融资条件已与公司声明及WSJ、FT、彭博报道核对，可能与最终合同不同。本文仅供信息参考，不构成投资建议。",
            "sections": ZH_SECTIONS,
            "faq": ZH_FAQ,
        },
    },
}

if __name__ == "__main__":
    publish(POST)
