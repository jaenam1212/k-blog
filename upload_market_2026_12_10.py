#!/usr/bin/env python3
"""트랙1 — 2026-12-10(목) 12/9 미장 마감: 연준 25bp 인상·매파 점도표, 마지막 40분 반등,
엔비디아 10-Q 제출, 브로드콤 AI 가이드 상향, 비트코인 5만 달러 (4개국어).

실측 근거는 make_cards_1210.py 상단 주석과 같음(12/9 16:00 ET 종가, 12/10 08:2x KST 확인).
이미지: 데이터 카드 8장(1200×1600, 로컬 PIL). AI 생성 0장.
"""
from brand_bf_common import publish

SLUG = "us-close-2026-12-09-fed-hawkish-dot-plot-nvidia-10q-filed-broadcom-ai-guide-bitcoin-50000"
P = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object/public/post-images/"
C = P + "mk-1210-cover.jpg"
G1 = P + "mk-1210-board.jpg"
G2 = P + "mk-1210-fed.jpg"
G3 = P + "mk-1210-movers.jpg"
G4 = P + "mk-1210-nvidia.jpg"
G5 = P + "mk-1210-avgo.jpg"
G6 = P + "mk-1210-macro.jpg"
G7 = P + "mk-1210-next.jpg"

KO = """12월 9일 뉴욕 시장은 하루 종일 방향을 잡지 못했다. 연준이 기준금리를 25bp 올린 것은 모두가 알고 있던 일이었고, 시장을 흔든 것은 금리가 아니라 점도표였다. S&P 500은 발표 직후 1.4%까지 밀려 7,157까지 내려갔다. 그런데 3시 20분부터 마지막 40분 동안 그 하락을 전부 되돌리며 7,258.07, +0.01%로 마감했다. 같은 폭의 장중 하락을 끝까지 만회한 것은 올해 4월 이후 처음이다.

1. 마감 숫자
- S&P 500 7,258.07 (+0.99, +0.01%)
- 나스닥 종합 24,063.38 (+37.28, +0.16%)
- 다우존스 50,735.17 (-3.63, -0.01%)
- 나스닥100 +0.6%, 러셀 2000 +0.7%, 필라델피아 반도체지수(SOX) +3.3%
- VIX 20.72 (-5.1%), 장중 23을 넘었다가 마감에 밀렸다

장중 저점은 오후 3시 20분의 7,157이었다. 다우는 한때 600포인트(1.2%) 넘게 빠졌고 나스닥은 1.5% 밀렸다. 반등의 폭은 넓지 않았다. S&P 500 안에서 오른 종목은 243개, 내린 종목은 260개다. 다만 3% 이상 오른 종목이 48개로 3% 이상 내린 11개를 크게 앞섰다. 업종은 소재(+1.3%)와 산업재(+1.1%)가 앞섰고, 테크는 칩이 소프트웨어 하락을 상쇄하며 +0.5%를 냈다. 반대로 임의소비재(-0.8%)와 커뮤니케이션(-0.7%), 헬스케어(-0.7%), 필수소비재(-0.6%)는 내렸다.

2. 연준: 인상은 예고됐고, 점도표는 아니었다
연방공개시장위원회(FOMC)는 만장일치 12-0으로 기준금리를 4.00~4.25%로 올렸다. 올해 두 번째 인상이고, 케빈 워시 의장 취임 이후 두 번째다. 시장이 예상한 것이었다. 문제는 함께 나온 경제전망요약(SEP)이었다.

- 2027년 말 금리 중앙값: 4.6% (9월 전망 4.1%)
- 2027년 인상 횟수: 18명 중 17명이 두 번 이상, 그중 8명이 세 번
- 2026년 성장률: 2.9%로 상향
- 2027년 근원 PCE 물가: 2.7%로 상향
- 물가 목표 복귀 시점: 2028년

9월 점도표에서는 다수가 2027년 말 금리가 이번 인상 수준 이하라고 봤다. 석 달 만에 전망이 뒤집힌 것이다. 프랭클린템플턴의 제프 슐츠는 "25bp 인상은 기정사실이었지만 점도표는 아니었다"고 요약했다.

워시 의장의 기자회견은 매파와 비둘기의 중간이었다. "위원회는 물가 안정을 이룰 것이고, 이는 반복해서 말할 가치가 있는 결의의 표현"이라고 했고, "추가 조치가 필요했다"고 했다. 그러면서도 "물가 상황이 악화되고 있다고 보지 않는다"고 선을 그었다. 금융 여건에 대해서는 "긴축적이라고 보기 어렵다"며 "두 번째 완화의 복용량을 제거했다"고 표현했다. 1월 인상 여부는 열어두었다. 주식시장과 관련해서는 "금융 여건을 볼 때 주식시장부터 보지는 않는다"고 말했다.

채권시장은 이 발언을 다르게 읽었다. 2년물은 결정 직후 6bp까지 올랐다가 4.80%로 마감하며 -2.5bp를 기록했고, 10년물은 7bp 내린 4.96%로 5% 아래로 돌아왔다. 2년물과 10년물의 격차는 13bp로 2024년 12월 이후 가장 평평해졌다. 달러는 -0.2%로 돌아섰고, 금은 2% 오른 3,843달러로 3주 최고를 찍었다. 금리선물은 회의 직후 2027년 11월까지 59bp 인상을 반영했다가 기자회견 뒤 50bp로 내려왔다. 1월 인상 확률은 76%다.

3. 왜 마지막 40분에 샀나
설명은 몇 가지로 나뉜다. 첫째, 인상을 미뤘다면 더 큰 긴축 사이클이 왔을 것이라는 해석이다. 실제로 금리선물은 회의 전보다 인상 기대가 낮아졌다. 둘째, 연준이 경기 침체를 유발하지 않고 물가를 잡을 수 있다는 쪽에 무게가 실렸다. 셋째는 수급이다. 골드만삭스의 추세추종(CTA) 모델이 S&P 500의 장기 추세선을 7,158로 잡고 있었고, 이날 저점이 7,157이었다. 이 선이 깨지면 매도가 쏟아질 수 있었지만, 지켜지자 되돌림 매수가 붙었다.

반대 해석도 만만치 않다. 카이웨스의 셈 카르산은 CNBC에서 "이것은 정책 실수"라며 "시장 아래에서 신용부도스와프 같은 보험 비용이 전방위로 오르고 있다"고 말했다. 앤젤레스 인베스트먼트의 마이클 로젠은 "연준이 움직이지 않았다면 물가 대응 신뢰를 잃었을 것"이라며 "실수가 아니다"라고 반대편에 섰다. 두 해석 모두 연준이 '끝났다'고 말하지 않았다는 점은 같다.

4. 엔비디아: 서류는 나왔고, 각서가 붙었다
엔비디아는 장 마감 직전인 오후 4시 41분(ET)에 분기보고서(10-Q)를 제출했다. 연장 기한 5시 30분의 48분 전이었다. 12월 4일 지연 사유서를 낸 뒤 첫 제출이고, 2006년 이후 첫 지연이었다. 주가는 정규장에서 2.28% 오른 132.82달러로 마감했고, 시간외에서 136달러까지 올랐다.

숫자는 11월 17일 발표와 같다.
- 매출 1,158억 4,400만 달러 (+103% YoY, +20% QoQ)
- 데이터센터 1,076억 1,000만 달러 (+110% YoY, +21% QoQ)
- 순이익 652억 8,700만 달러, 희석 EPS 2.70달러 (조정 2.68달러)
- 매출총이익률 74.8% (전년 73.4%)
- 중국향 호퍼 매출 24억 달러, 미국 매출 729억 달러
- 중국·홍콩·대만 합산 413억 5,000만 달러 (전체의 36%)

문제는 각주다. 회사는 증권거래위원회(SEC), 법무부, 상무부와 "여러 주 당국"이 메가스피드 및 최고경영진의 관계와 관련해 조사 중이라고 적었다. 메가스피드에 대한 대배심 소환장은 2025년 12월에 이미 나왔고, 이번 10-Q에는 메가스피드가 17번 등장한다(7월 서류에는 없었다). 대만에서 진행된 통제 품목 인도와 관련해서는 "과징금과 제재가 발생할 가능성이 합리적으로 있고, 중대할 수 있다"고 밝혔다. 금액은 추정하지 않았고 충당금도 쌓지 않았다.

내부통제에서는 중요 취약점 4개를 인정했고, 공시통제는 "효과가 없었다"고 결론냈다. 다만 이번 분기와 이전 재무제표에 중대한 왜곡표시는 없었다고 했고, 재작성도 없다. 등록서류는 유지된다. 앤트로픽 지분에서 발생한 127억 달러의 평가이익도 이 서류에서 처음 확인됐다. 황 CEO는 별도 8-K에서 연봉을 1달러로 받고, 사임 때 포기한 미베스팅 주식 1억 8,900만 달러어치를 받지 않는다고 밝혔다.

주가가 반등한 이유는 단순하다. 체리레인 인베스트먼트의 릭 메클러는 "제출했다는 사실 자체가 상승 요인"이라며 "이 규모 회사가 제출하지 못하는 것이 진짜 문제"라고 말했다. 10월 고점 대비 낙폭은 여전히 44%다.

5. 브로드콤: AI 목표를 1,250억 달러로
브로드콤은 장 마감 후 회계 4분기 실적을 냈다.
- 매출 354억 4,000만 달러 (+97% YoY), 조정 EPS 3.91달러 (예상 3.81달러)
- AI 매출 223억 달러 (회사 가이드 217억 달러 상회)
- 1분기 가이드 387억 달러 (예상 376억 달러), 1분기 AI 가이드 260억 달러 (+17% QoQ)
- 2027 회계연도 AI 매출 목표 1,250억 달러 (기존 1,150억 달러)
- 매출총이익률 72.6% (3분기 75.0%), 자유현금흐름 매출의 38% (3분기 46%)
- 매출채권 199억 달러 (+62억 달러), 배당 11% 인상해 0.72달러, 자사주 200억 달러 신규

좋은 숫자와 불편한 숫자가 같이 있었다. 커스텀 칩 비중이 커지며 마진이 2.4%p 내렸고, 매출채권이 눈에 띄게 늘었다. 1분기 AI 가이드 증가율 17%는 직전 두 분기(34%, 54%)보다 낮다. 그래도 시간외 주가는 330.17달러로 4.36% 올랐다. 목표 상향이 성장 둔화 우려를 눌렀다.

6. 오늘의 AI 관련주: 칩으로 돈이 돌아왔다
- 마이크론 739.08 (+11.11%): CHIPS법 지원 조건이던 자사주 매입 제한이 9일 만료됐다. 멜리어스의 벤 라이치스는 "현금으로 자기주식 15%를 살 수 있다"고 계산했다.
- 시놉시스 457.33 (+8.94%): 회계 4분기 매출 26억 1,000만 달러, EPS 4.42달러로 예상 상회. 2027년 1분기 가이드도 좋았다.
- AMD +4.5%, 마벨 +4.8%, 인텔 +4.0%, 웨스턴디지털 +5.6%, 슈퍼마이크로 +6.9%, 어플라이드머티리얼즈 +3.0%
- 반대로 마이크로소프트 457.89 (-3.98%, 6월 이후 최악), 세일즈포스 174.77 (-4.70%, 7월 이후 최저), 어도비 208.10 (-5.66%), 옥타 -6.7%(S&P 500 최하위), 포티넷 -4.74%
- 테슬라 349.02 (-4.30%, 11월 20일 이후 최저), 메타 651.17 (-1.43%), 알파벳 282.54 (-0.71%), 애플 352.27 (-0.50%), 아마존 257.55 (-0.72%)

어도비는 장 마감 후 2027 회계연도 매출 전망을 279억~281억 달러로 제시했다. 시장 예상 290억 2,000만 달러에 못 미쳤다. 연간 반복 매출 증가율 가이드도 9.5%에서 3% 수준으로 낮아졌다.

7. 비트코인 5만 달러, 이유는 양자컴퓨터
비트코인은 6.5% 올라 12월 4일 이후 처음으로 5만 달러를 넘었다. 선물은 50,090으로 5.2% 올랐다. 계기는 구글 퀀텀 AI와 스웨덴 KTH 왕립공과대학이 화요일 늦게 공개한 보고서다. 이들은 "양자로 연결된 13대의 컴퓨터, 또는 고전적으로 연결된 37대면 secp256k1 개인키 복구 시간을 21초까지 줄일 수 있다"고 추정했다. 필요한 기술은 아직 존재하지 않는다고 명시했다.

시장은 그동안 양자 위협을 할인해 왔다. 보고서가 나오자 그 할인이 걷혔다. 관련주도 함께 뛰었다. 코인베이스 +8.8%, 로빈후드 +7.2%, 스트래티지 +8.85%, 갤럭시 +9.0%다. 비트코인 보안 컨소시엄은 "이론적 자원 추정일 뿐 오늘 비트코인에 달라지는 것은 없다"고 밝혔고, 개발자들은 양자내성 주소 형식 설계를 공개하며 정식 제안을 2027년 1월 말까지 내겠다고 했다.

8. 매크로 지표는 나빴다
- 11월 기존주택 판매 -6.2%, 연율 349만 채. 2010년 7월 이후 최저다. 모기지 금리 7%대가 거래를 묶고 있다.
- 애틀랜타 연은 4분기 GDP 추적치(GDPNow) 1.51%. 이번 분기 최저이고, 블루칩 컨설서스 2.4%를 밑돈다.
- WTI -0.3%, 브렌트 -1%. 달러/엔은 161을 넘어 개입 경계권에 들어갔다.

9. 오늘(12월 10일) 볼 것
- 11월 소비자물가지수(CPI), 한국시간 22:30. 연준이 "2028년"이라고 말한 물가의 현재 값이다.
- 재무부 30년물 220억 달러 입찰. 장기물 수요가 2s10s 13bp의 다음 시험이다.
- 젠슨 황의 하원 정보위원회 비공개 청문. 10-Q 각서와 같은 주에 열린다.
- 연준 결정 2일차. 1월 인상 확률은 76%로 올라와 있다.

정리하면 세 문장이다. 연준은 내년에 두 번 더 올릴 뜻을 보였고, 시장은 그중 절반을 이미 가격에 넣었다. 엔비디아는 서류를 냈지만 조사와 과징금이라는 새 변수를 남겼다. 돈은 소프트웨어에서 칩으로 돌아왔고, 지수는 제자리에서 하루를 끝냈다."""

EN = """New York could not find a direction on Wednesday. Everyone knew the Federal Reserve would raise rates by a quarter point; what moved the market was not the rate but the dot plot. The S&P 500 fell as much as 1.4% to 7,157 after the decision, then erased the whole loss in the final 40 minutes to close at 7,258.07, up 0.01%. It was the first time since April that the index recovered from an intraday drop that large and finished higher.

1. The close
- S&P 500 7,258.07 (+0.99, +0.01%)
- Nasdaq Composite 24,063.38 (+37.28, +0.16%)
- Dow 50,735.17 (-3.63, -0.01%)
- Nasdaq-100 +0.6%, Russell 2000 +0.7%, Philadelphia Semiconductor Index (SOX) +3.3%
- VIX 20.72 (-5.1%), after trading above 23 in the afternoon

The low came at 3:20 p.m. at 7,157. The Dow was down nearly 600 points (1.2%) and the Nasdaq 1.5%. Breadth stayed weak: 243 S&P 500 stocks rose and 260 fell, though large winners beat large losers 48 to 11. Materials (+1.3%) and industrials (+1.1%) led; technology added 0.5% as chips offset a software slide. Consumer discretionary (-0.8%), communication services (-0.7%), health care (-0.7%) and staples (-0.6%) fell.

2. The Fed: the hike was priced, the dot plot was not
The FOMC voted 12-0 to lift the target range to 4.00%-4.25%, the second hike this year and the second under Chair Kevin Warsh. The Summary of Economic Projections did the damage:
- Median end-2027 rate: 4.6%, up from 4.1% in September
- Seventeen of 18 participants see at least two more hikes; eight see three
- 2026 growth revised up to 2.9%
- 2027 core PCE inflation revised up to 2.7%
- Inflation back at target only in 2028

Warsh walked a middle line. "The committee will deliver price stability, a statement of our resolve that bears repeating," he said, adding that "further action was needed." He also said he does not believe "the inflation situation is deteriorating," that he would be "hard pressed to characterize overall financial conditions as tight," and that the Fed had "removed a second dose of accommodation." On stocks he said his first look at financial conditions is not the equity market.

Bonds read it differently. The 2-year yield rose as much as 6bp on the decision, then closed at 4.80%, down 2.5bp. The 10-year fell 7bp to 4.96%, back below 5%. The 2s10s spread narrowed to 13bp, the flattest since December 2024. The dollar reversed to end down 0.2%, and gold jumped 2% to $3,843, a three-week high. Futures priced 59bp of hikes through November 2027 right after the statement, then settled at 50bp after the press conference. The odds of a January hike are 76%.

3. Why buyers showed up in the last 40 minutes
Three explanations circulate. First, delaying the hike risked a larger tightening cycle later; rate futures actually priced fewer hikes after the meeting than before. Second, investors gave weight to the Fed's chance of cooling inflation without a recession. Third, positioning: Goldman Sachs' trend-following model put the S&P 500's long-term trend line at 7,158, and the intraday low was 7,157. Holding that line brought buyers back.

The other side is loud. Cem Karsan of Kai Wealth called it "a policy mistake" on CNBC, pointing to rising credit default swap costs beneath the market. Michael Rosen of Angeles Investments disagreed: "The Fed risks its credibility on inflation if they didn't act... this is not a mistake." Both camps agree on one thing: the Fed did not say it was finished.

4. Nvidia: the filing arrived, with footnotes
Nvidia filed its delayed 10-Q at 4:41 p.m. ET, 48 minutes before its extended 5:30 deadline and its first late quarterly filing since 2006. The stock closed up 2.28% at $132.82 and traded near $136 after hours.

The numbers match the November 17 release:
- Revenue $115.84 billion (+103% year over year, +20% sequentially)
- Data center $107.61 billion (+110% year over year, +21% sequentially)
- Net income $65.29 billion, diluted EPS $2.70 ($2.68 adjusted)
- Gross margin 74.8%, up from 73.4% a year earlier
- China Hopper revenue $2.4 billion; US revenue $72.9 billion
- China, Hong Kong and Taiwan together $41.35 billion, or 36% of sales

The footnotes are the story. Nvidia disclosed investigations by the SEC, the Justice Department, the Commerce Department and "multiple state authorities" into Megaspeed and the conduct of senior management. A grand jury subpoena to Megaspeed was served in December 2025; Megaspeed appears 17 times in this filing and not at all in July's. On Taiwan deliveries of controlled products involving one customer, the company said potential fines and penalties are "reasonably possible and could be material," with no estimate and nothing accrued.

Nvidia reported four material weaknesses in internal control over financial reporting and concluded its disclosure controls were not effective. It said the weaknesses did not cause a misstatement in this quarter or any earlier period, and there is no restatement; its shelf registration survives. The filing also put a number, $12.7 billion, on the unrealized gain from its Anthropic stake. A separate 8-K said Jensen Huang will take a $1 salary and will not receive roughly $189 million of unvested equity forfeited when he resigned.

Why did the stock rise? "Just the fact that they filed it is what caused the stock to rise," said Rick Meckler of Cherry Lane Investments. "Failure to file would be a sign of true material weakness in a company of this size." Nvidia is still 44% below its October record.

5. Broadcom raises the AI target to $125 billion
After the close, Broadcom reported fiscal fourth-quarter revenue of $35.44 billion (+97%), adjusted EPS of $3.91 against a $3.81 consensus, and AI revenue of $22.3 billion, above its own $21.7 billion guide. It guided the first quarter to $38.7 billion versus $37.6 billion expected, with AI revenue of $26 billion, up 17% sequentially. For fiscal 2027 it raised the AI revenue target to $125 billion from $115 billion.

The mix was less comfortable: gross margin slipped to 72.6% from 75.0% as custom chips grew, free cash flow fell to 38% of sales from 46%, and receivables rose $6.2 billion to $19.9 billion. The stock still rose 4.36% after hours to $330.17. Broadcom also raised its dividend 11% to $0.72 and announced a new $20 billion buyback.

6. The AI trade rotated back into chips
- Micron $739.08 (+11.11%): the CHIPS Act restriction on buybacks expired on December 9. Melius analyst Ben Reitzes estimates Micron has the cash to "buy back 15% of itself."
- Synopsys $457.33 (+8.94%): fiscal fourth-quarter revenue of $2.61 billion and EPS of $4.42 beat estimates, with strong guidance.
- AMD +4.5%, Marvell +4.8%, Intel +4.0%, Western Digital +5.6%, Super Micro +6.9%, Applied Materials +3.0%
- Microsoft $457.89 (-3.98%, its worst day since June), Salesforce $174.77 (-4.70%, lowest since July), Adobe $208.10 (-5.66%), Okta -6.7% (worst in the S&P 500), Fortinet -4.74%
- Tesla $349.02 (-4.30%, lowest since November 20), Meta $651.17 (-1.43%), Alphabet $282.54 (-0.71%), Apple $352.27 (-0.50%), Amazon $257.55 (-0.72%)

After the close Adobe guided fiscal 2027 revenue to $27.9-28.1 billion, below the $29.02 billion consensus, with annual recurring revenue growth slowing to about 3% from 9.5%.

7. Bitcoin above $50,000, on a quantum paper
Bitcoin rose 6.5% and traded above $50,000 for the first time since December 4; futures settled at 50,090, up 5.2%. The trigger was a paper published late Tuesday by Google Quantum AI and Sweden's KTH Royal Institute of Technology, which estimated that 13 quantum-networked machines, or 37 classically networked ones, could cut private-key recovery on secp256k1 to about 21 seconds - using technology that does not yet exist.

The market had been discounting a quantum risk. Crypto stocks rallied: Coinbase +8.8%, Robinhood +7.2%, Strategy +8.85%, Galaxy +9.0%. The Bitcoin Security Consortium said the paper is "a theoretical resource estimate that includes no new machine or experiment, and nothing changes for Bitcoin today." Developers have published a design for a quantum-resistant address format, with formal proposals expected by the end of January 2027.

8. The data was weak
- November existing home sales fell 6.2% to a 3.49 million annual rate, the lowest since July 2010, with mortgage rates above 7%.
- The Atlanta Fed's GDPNow tracker for the fourth quarter slipped to 1.51%, a low for the quarter and below the roughly 2.4% Blue Chip consensus.
- WTI fell 0.3% and Brent 1%. The dollar/yen rate moved above 161, deeper into intervention territory.

9. What to watch on December 10
- November CPI at 8:30 a.m. ET (10:30 p.m. KST), the current reading of the inflation the Fed says returns to target in 2028.
- The Treasury's $22 billion 30-year auction, the next test of long-end demand behind the 13bp 2s10s spread.
- Jensen Huang's classified hearing before the House Intelligence Committee.
- Day two of the Fed decision, with January hike odds at 76%.

In three sentences: the Fed signaled two more hikes next year and the market has priced about half. Nvidia filed its report but left investigations and possible fines on the table. Money rotated out of software and into chips, and the index ended exactly where it started."""

JA = """12月9日のニューヨーク市場は一日中方向感を欠いた。FRBが25bp利上げを決めることは誰もが知っていた。市場を揺らしたのは金利ではなくドットチャートだった。S&P500は発表直後に1.4%下落して7,157まで下げたが、午後3時20分からの最後の40分で下落分をすべて取り戻し、7,258.07(+0.01%)で引けた。これだけの日中下落を最後まで埋めたのは今年4月以来だ。

1. 終値
- S&P500 7,258.07(+0.99、+0.01%)
- ナスダック総合 24,063.38(+37.28、+0.16%)
- ダウ 50,735.17(-3.63、-0.01%)
- ナスダック100 +0.6%、ラッセル2000 +0.7%、フィラデルフィア半導体指数(SOX) +3.3%
- VIX 20.72(-5.1%)。日中は23を超えた

安値は午後3時20分の7,157。ダウは一時600ポイント(1.2%)、ナスダックは1.5%下落した。値幅は広がらなかった。S&P500の上昇243銘柄・下落260銘柄。ただし3%以上上昇した銘柄が48、3%以上下落が11だった。セクターは素材(+1.3%)と資本財(+1.1%)が率い、テクノロジーは+0.5%。一般消費財(-0.8%)、コミュニケーション(-0.7%)、ヘルスケア(-0.7%)、生活必需品(-0.6%)は下げた。

2. FRB 利上げは織り込み済み、ドットが本題
FOMCは12対0の全会一致で4.00~4.25%へ引き上げた。今年2回目、ケビン・ウォーシュ議長の下では2回目である。問題は同時に公表された経済見通し(SEP)だった。
- 2027年末の中央値 4.6%(9月は4.1%)
- 2027年の利上げ回数 18人中17人が2回以上、うち8人が3回
- 2026年成長率 2.9%へ上方修正
- 2027年コアPCE 2.7%へ上方修正
- 物価目標への回帰は2028年

ウォーシュ議長は「委員会は物価安定を実現する。繰り返す価値のある決意の表明だ」「追加措置が必要だった」と述べる一方、「物価状況が悪化しているとは思わない」「金融環境が引き締まり過ぎているとは言い難い」「2回目の緩和分を取り除いた」と語った。1月の利上げは明言しなかった。

債券市場の受け止めは違った。2年債は決定直後に6bp上昇したが4.80%(-2.5bp)で引け、10年債は7bp低下の4.96%と5%を下回った。2年・10年の格差は13bpまで縮み、2024年12月以来のフラット化。ドルは-0.2%、金は2%高の3,843ドルで3週間ぶり高値。金利先物は声明後に2027年11月までの利上げを59bp織り込み、会見後に50bpへ戻した。1月利上げ確率は76%。

3. なぜ最後の40分で買いが入ったか
第一に、利上げを先送りすれば後でより大きな引き締めが必要になるとの解釈。第二に、景気後退なしで物価を抑えられるという見方。第三に需給で、ゴールドマン・サックスのトレンドフォロー型モデルがS&P500の長期トレンド線を7,158と置いており、この日の安値が7,157だった。線を割らなかったことで買い戻しが入った。カイ・ウェルスのセム・カルサン氏はCNBCで「政策の誤りだ」と批判し、アンヘレス・インベストメンツのマイケル・ローゼン氏は「利上げしなければ物価対応の信認を失う。誤りではない」と反論した。

4. エヌビディア 書類は出たが注記が付いた
エヌビディアは東部時間午後4時41分、延長期限の5時30分の48分前に10-Qを提出した。2006年以来の遅延で、提出後は時間外で136ドルまで上昇。通常取引は2.28%高の132.82ドルで引けた。

数字は11月17日の発表と同じだ。売上高1,158億4,400万ドル(+103%)、データセンター1,076億1,000万ドル(+110%)、純利益652億8,700万ドル、EPS2.70ドル、売上総利益率74.8%、中国向けHopper 24億ドル、米国売上729億ドル、中国・香港・台湾で413億5,000万ドル(全体の36%)。

注記が問題だ。SEC、司法省、商務省、複数の州当局がメガスピードや経営陣の関係を調査中と開示した。メガスピードへの大陪審召喚状は2025年12月に出ており、今回の10-Qには17回登場する(7月の書類にはなかった)。台湾での規制品引き渡しについては「制裁金が発生する可能性は合理的にあり、重大になり得る」とし、見積もりも引当てもしていない。内部統制の重要な欠陥4件、開示統制は「有効でない」と結論。ただし過年度を含め虚偽表示はなく、訂正再提出もなく、登録書類は有効だ。アントロピック出資の評価益127億ドルも初めて数字で示された。別の8-Kで、ファンCEOは年俸1ドルとし、辞任時に放棄した未確定株式約1億8,900万ドルを受け取らないとした。

5. ブロードコム AI目標を1,250億ドルへ
引け後発表の第4四半期は売上高354億4,000万ドル(+97%)、調整EPS3.91ドル(予想3.81ドル)、AI売上223億ドル(自社ガイド217億ドル超)。1Qガイドは387億ドル(予想376億ドル)、AIは260億ドル(+17%増)。2027年度のAI売上目標を1,150億ドルから1,250億ドルへ引き上げた。売上総利益率は75.0%から72.6%へ低下、自由現金流は売上の38%(前期46%)、売掛金は62億ドル増の199億ドル。それでも時間外は4.36%高の330.17ドル。配当は11%増の0.72ドル、自社株買い200億ドルを新たに設定した。

6. この日のAI関連株
- マイクロン 739.08(+11.11%)。CHIPS法の自社株買い制限が9日に期限切れ。メリウスは「現金で自己株式15%を買える」と試算。
- シノプシス 457.33(+8.94%)。4Q売上26億1,000万ドル、EPS4.42ドルで予想超え。
- AMD +4.5%、マーベル +4.8%、インテル +4.0%、ウエスタンデジタル +5.6%、スーパーマイクロ +6.9%、アプライド +3.0%
- マイクロソフト 457.89(-3.98%、6月以来の大幅安)、セールスフォース 174.77(-4.70%)、アドビ 208.10(-5.66%)、オクタ -6.7%(S&P500最下位)、フォーティネット -4.74%
- テスラ 349.02(-4.30%)、メタ 651.17(-1.43%)、アルファベット 282.54(-0.71%)、アップル 352.27(-0.50%)、アマゾン 257.55(-0.72%)

7. ビットコイン5万ドル、理由は量子論文
ビットコインは6.5%上昇し、12月4日以来となる5万ドル台を回復。先物は50,090(+5.2%)。きっかけはグーグル・クアンタムAIとスウェーデンKTH王立工科大学が火曜深夜に公表した論文で、量子接続した13台、または古典接続の37台でsecp256k1の秘密鍵復元を約21秒に短縮できると試算した(必要な技術は未存在と明記)。コインベース+8.8%、ロビンフッド+7.2%、ストラテジー+8.85%、ギャラクシー+9.0%。開発陣は量子耐性アドレス形式の設計を公開し、2027年1月末までの正式提案を目指す。

8. 指標は弱かった
- 11月中古住宅販売は6.2%減の年率349万戸、2010年7月以来の低水準。住宅ローン金利7%台が取引を抑える。
- アトランタ連銀の4Q GDPナウキャストは1.51%と四半期の最低。
- WTI -0.3%、ブレント -1%。ドル円は161を超え介入警戒圏に入った。

9. 12月10日の予定
- 11月CPI(韓国時間22:30)
- 財務省30年債220億ドル入札
- ファンCEOの下院情報委員会での非公開証言
- FRB決定2日目、1月利上げ確率76%

要約すれば3文。FRBは来年2回の追加利上げを示し、市場はその半分を織り込んだ。エヌビディアは書類を出したが調査と制裁金という変数を残した。資金はソフトウェアから半導体へ戻り、指数はほぼ横ばいで一日を終えた。"""

ZH = """12月9日纽约市场全天找不到方向。美联储加息25个基点是所有人都知道的事，真正搅动市场的是点阵图而不是利率。标普500在声明后一度下跌1.4%至7,157，随后在最后40分钟抹去全部跌幅，收于7,258.07，涨0.01%。如此幅度的盘中下跌最终收涨，是今年4月以来首次。

1. 收盘
- 标普500 7,258.07(+0.99，+0.01%)
- 纳斯达克综合 24,063.38(+37.28，+0.16%)
- 道指 50,735.17(-3.63，-0.01%)
- 纳斯达克100 +0.6%、罗素2000 +0.7%、费城半导体指数(SOX) +3.3%
- VIX 20.72(-5.1%)，盘中一度升破23

低点出现在下午3点20分的7,157。道指一度跌近600点(1.2%)，纳指跌1.5%。市场宽度依旧偏弱：标普500上涨243只、下跌260只，但涨超3%的有48只，跌超3%的仅11只。板块方面，材料(+1.3%)与工业(+1.1%)领涨，科技+0.5%，芯片抵消了软件的下跌；可选消费(-0.8%)、通信(-0.7%)、医疗(-0.7%)、必需消费(-0.6%)下跌。

2. 美联储：加息已被消化，点阵图没有
FOMC以12比0一致通过，将利率区间上调至4.00%-4.25%，为今年第二次、凯文·沃什主席任内第二次。真正造成冲击的是经济预测摘要：
- 2027年底利率中值4.6%(9月为4.1%)
- 18人中17人预计至少再加两次，其中8人预计三次
- 2026年增长上修至2.9%
- 2027年核心PCE上修至2.7%
- 通胀回到目标要到2028年

沃什在记者会上走中间路线：“委员会将实现物价稳定，这是值得反复强调的决心。”“需要进一步行动。”但他也表示“不认为通胀形势在恶化”，“很难说整体金融环境偏紧”，并称“移除了第二剂宽松”。关于股市，他说判断金融环境时不会先看股市。

债市的解读不同。2年期收益率在声明后一度升6bp，最终收于4.80%，跌2.5bp；10年期跌7bp至4.96%，回到5%下方。2年与10年利差收窄至13bp，为2024年12月以来最平。美元转跌0.2%，黄金涨2%至3,843美元，创三周新高。利率期货在声明后一度计入到2027年11月共59bp加息，记者会后回落至50bp。1月加息概率为76%。

3. 为什么最后40分钟有人买
三种解释。第一，推迟加息可能导致之后更大的紧缩周期，利率期货实际上较会前下调了加息预期。第二，投资者更认可美联储能在不引发衰退的情况下压低通胀。第三，仓位：高盛的顺势模型把标普500的长期趋势线放在7,158，当日低点为7,157，守住该线后出现回补买盘。凯威的塞姆·卡尔桑在CNBC称这是“政策失误”，指出市场下方信用违约互换成本全面上升；安吉利斯投资的迈克尔·罗森则反驳：“不出手才会失去通胀信誉，这不是失误。”

4. 英伟达：文件交了，附注也来了
英伟达于美东时间下午4点41分提交延迟的10-Q，比延长期限5点30分早48分钟，是2006年以来首次延迟。股价收涨2.28%至132.82美元，盘后一度升至136美元。

数字与11月17日公布的一致：营收1,158.4亿美元(+103%)、数据中心1,076.1亿美元(+110%)、净利润652.9亿美元、每股收益2.70美元、毛利率74.8%、对华Hopper收入24亿美元、美国收入729亿美元、中国内地及香港与台湾合计413.5亿美元(占36%)。

问题在附注。公司披露SEC、司法部、商务部及多个州当局正在调查与Megaspeed及高管关系相关事项。针对Megaspeed的大陪审团传票早在2025年12月发出，该名字在本次文件中出现17次(7月文件一次也没有)。关于台湾一批涉及某一客户的控制产品交付，公司称“罚款与处罚是合理可能的，且可能重大”，但未估计金额也未计提。公司承认四项内部控制重大缺陷，并认定披露控制“无效”，但本期及以往财报不存在重大错报，也不重述，注册文件继续有效。文件还首次给出对Anthropic持股的127亿美元未实现收益。另一份8-K显示，黄仁勋年薪降至1美元，并放弃辞职时作废的约1.89亿美元未归属股权。

5. 博通把AI收入目标提高到1,250亿美元
盘后公布的第四财季营收354.4亿美元(+97%)，调整后每股收益3.91美元(预期3.81)，AI收入223亿美元(高于自身217亿美元指引)。第一财季指引387亿美元(预期376亿)，AI收入260亿美元(环比+17%)；2027财年AI收入目标由1,150亿上调至1,250亿美元。毛利率由75.0%降至72.6%，自由现金流占营收38%(上季46%)，应收账款增加62亿至199亿美元。股价盘后仍涨4.36%至330.17美元，股息上调11%至0.72美元，并新设200亿美元回购。

6. 当日AI相关股
- 美光739.08(+11.11%)：CHIPS法案附带的回购限制12月9日到期，Melius估算其现金足以回购15%的股份。
- 新思科技457.33(+8.94%)：第四财季营收26.1亿美元、EPS4.42美元超预期。
- AMD +4.5%、迈威尔+4.8%、英特尔+4.0%、西部数据+5.6%、超微电脑+6.9%、应用材料+3.0%
- 微软457.89(-3.98%，6月以来最差)、赛富时174.77(-4.70%)、Adobe 208.10(-5.66%)、Okta -6.7%(标普500最差)、Fortinet -4.74%
- 特斯拉349.02(-4.30%)、Meta 651.17(-1.43%)、Alphabet 282.54(-0.71%)、苹果352.27(-0.50%)、亚马逊257.55(-0.72%)

7. 比特币重上5万美元，因一篇量子论文
比特币涨6.5%，自12月4日以来首次回到5万美元上方，期货收于50,090(+5.2%)。触发因素是谷歌量子AI与瑞典KTH皇家理工学院周二晚间发布的论文：量子互联的13台机器，或经典互联的37台，可将secp256k1私钥恢复时间缩短到约21秒——所需技术目前尚不存在。Coinbase +8.8%、Robinhood +7.2%、Strategy +8.85%、Galaxy +9.0%。比特币安全联盟称这只是理论资源估算，“今天比特币没有任何变化”；开发者已公开抗量子地址格式设计，正式提案预计2027年1月底前提交。

8. 数据偏弱
- 11月成屋销售下降6.2%，年率349万套，为2010年7月以来最低，房贷利率在7%以上。
- 亚特兰大联储第四季度GDPNow降至1.51%，为季度新低。
- WTI跌0.3%、布伦特跌1%；美元兑日元升破161，进入干预警戒区。

9. 12月10日关注
- 11月CPI(韩国时间22:30)
- 财政部220亿美元30年期国债招标
- 黄仁勋在众议院情报委员会的闭门听证
- 美联储决议次日，1月加息概率76%

三句话总结：美联储示意明年再加两次，市场已计入约一半；英伟达交了文件，却留下调查与罚款的新变量；资金从软件回到芯片，指数原地收平。"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "report",
    "store": "K-Trend Market",
    "priceKrw": 0,
    "releaseDate": "2026-12-10",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5, G6, G7],
    "affiliateUrl": "https://stock.naver.com/",
    "affiliatePlatform": "Coupang",
    "i18n": {
        "ko": {
            "title": "연준은 올렸고 시장은 마지막 40분에 되돌렸다 — 12월 9일 뉴욕 마감과 엔비디아 10-Q",
            "summary": "12월 9일 미국 증시는 S&P 500 7,258.07(+0.01%), 나스닥 24,063.38(+0.16%), 다우 50,735.17(-0.01%)로 제자리에서 끝났다. 연준은 만장일치로 25bp 인상해 4.00~4.25%로 올렸고, 2027년 말 금리 중앙값을 4.1%에서 4.6%로 높인 점도표가 장중 1.4% 하락을 불렀다. S&P 500은 3시 20분 7,157까지 밀린 뒤 마지막 40분에 전부 만회했고, 4월 이후 처음 있는 일이었다. 엔비디아는 마감 48분 전에 10-Q를 내며 매출 1,158억 달러(+103%), 데이터센터 1,076억 달러(+110%)를 확정했지만 SEC·법무부·상무부 조사와 대만 과징금 가능성을 새로 적었다. 브로드콤은 2027년 AI 매출 목표를 1,250억 달러로 올렸고, 마이크론은 자사주 매입 제한 만료로 11.11% 뛰었다. 비트코인은 구글 양자 보고서로 6.5% 올라 5만 달러를 회복했다.",
            "description": KO,
            "tasteReview": [
                "12/9 종가: S&P 500 7,258.07(+0.99, +0.01%) · 나스닥 24,063.38(+37.28, +0.16%) · 다우 50,735.17(-3.63, -0.01%) · 나스닥100 +0.6% · 러셀2000 +0.7% · SOX +3.3% · VIX 20.72(-5.1%)",
                "장중: S&P 저점 7,157(15:20, -1.4%) · 다우 -600p · 나스닥 -1.5% → 마지막 40분 전부 만회, 4월 이후 처음 · 폭 상승 243 / 하락 260, 3%↑ 48 / 3%↓ 11",
                "FOMC: 12-0 만장일치, 25bp 인상 4.00~4.25%(올해 2번째) · 2027년 말 중앙값 4.6%(9월 4.1%) · 17/18명 2회 이상, 8명 3회 · 2026 성장 2.9% · 2027 근원 PCE 2.7% · 물가 목표 복귀 2028",
                "워시 발언: \"price stability ... bears repeating\" · \"further action was needed\" · \"inflation is not deteriorating\" · \"not tight\" · \"removed a second dose of accommodation\" · 주식시장은 금융여건 판단의 첫 지표 아님",
                "채권·FX: 2년 4.80%(-2.5bp) · 10년 4.96%(-7bp) · 2s10s 13bp(2024년 12월 이후 최평탄) · 달러 -0.2% · 달러/엔 161 상회 · 금 3,843달러(+2%) · WTI -0.3% · 브렌트 -1% · 1월 인상 확률 76%",
                "엔비디아: 132.82(+2.28%, 장후 136) · 10-Q 16:41 ET(마감 48분 전) · 매출 115,844M(+103%) · 데이터센터 107,610M(+110%) · 순이익 65,287M · EPS 2.70 · GM 74.8% · 중국향 호퍼 2.4B · 미국 72.9B · 중국+홍콩+대만 41.35B(36%)",
                "엔비디아 각서: SEC·DOJ·상무부·주 당국 조사 · 메가스피드 대배심 소환장(2025-12) · 대만 인도 과징금 '중대할 수 있음' · 중요 취약점 4개·공시통제 무효 · 재작성 없음 · 앤트로픽 평가이익 12.7B · 황 연봉 1달러·1.89억 달러 주식 포기",
                "브로드콤: 매출 35.44B(+97%) · 조정 EPS 3.91 · AI 22.3B · 1Q 가이드 38.7B · 1Q AI 26B(+17% QoQ) · FY27 AI 목표 125B(기존 115B) · GM 72.6% · FCF 38% · 매출채권 19.9B · 배당 0.72(+11%) · 자사주 20B · 장후 330.17(+4.36%)",
                "무버: MU 739.08(+11.11%) · SNPS 457.33(+8.94%) · SMCI +6.9% · WDC +5.6% · AMD +4.5% · NVDA +2.28% · AVGO +1.39% / MSFT 457.89(-3.98%) · CRM 174.77(-4.70%) · ADBE 208.10(-5.66%) · OKTA -6.7% · TSLA 349.02(-4.30%) · META 651.17(-1.43%)",
                "크립토: BTC 5만 달러 상회(+6.5%, 12/4 이후 처음) · 선물 50,090(+5.2%) · COIN +8.8% · HOOD +7.2% · MSTR +8.85% · 구글 퀀텀 AI·KTH(13대 21초) · 양자내성 주소 설계, 제안 2027년 1월 말",
                "지표·일정: 11월 기존주택 판매 -6.2%(연율 349만, 2010년 7월 이후 최저) · GDPNow 1.51% · 12/10 11월 CPI 22:30 KST · 30년물 220억 달러 입찰 · 젠슨 황 하원 정보위 청문",
                "이미지: 데이터 카드 8장(1200×1600, 로컬 PIL, 수치·일정 직접 입력). AI 생성 0장, 실물 사진 0장(지수·가격 자료)",
            ],
            "tips": "수치는 2026년 12월 9일(현지) 정규장 종가와 12월 10일 오전(한국시간) 확인된 공개 보도를 기준으로 합니다. 나스닥100·러셀2000·SOX 등 일부 지수는 보도된 등락률만 사용했고, VIX·금리·금 가격은 매체별 소수점 차이가 있어 대표값을 썼습니다. 점도표와 SEP 수치는 연준 발표와 보도를 대조해 정리했으나 공식 표와 소수 단위에서 차이가 있을 수 있습니다. 브로드콤 시간외 가격은 12월 9일 18시 무렵 기준입니다. 투자 권유가 아닌 정보 제공 목적의 글입니다.",
        },
        "en": {
            "title": "The Fed hiked, the market erased it in 40 minutes — December 9 close and Nvidia's 10-Q",
            "summary": "US stocks finished almost exactly where they started on December 9: S&P 500 7,258.07 (+0.01%), Nasdaq 24,063.38 (+0.16%), Dow 50,735.17 (-0.01%). The Fed hiked 25bp unanimously to 4.00%-4.25% and its dot plot lifted the median end-2027 rate to 4.6% from 4.1%, sending the S&P down as much as 1.4% to 7,157 before a final-40-minute rally erased the loss - the first such recovery since April. Nvidia filed its delayed 10-Q 48 minutes before the deadline, confirming $115.84 billion of revenue (+103%) and $107.61 billion in data center (+110%) while disclosing SEC, DOJ and Commerce investigations and possible material fines over Taiwan shipments. Broadcom raised its fiscal 2027 AI revenue target to $125 billion, Micron jumped 11.11% as its CHIPS Act buyback restriction expired, and bitcoin rose 6.5% back above $50,000 after a Google quantum paper.",
            "description": EN,
            "tasteReview": [
                "Close 12/9: S&P 500 7,258.07 (+0.99, +0.01%); Nasdaq 24,063.38 (+37.28, +0.16%); Dow 50,735.17 (-3.63, -0.01%); Nasdaq-100 +0.6%; Russell 2000 +0.7%; SOX +3.3%; VIX 20.72 (-5.1%)",
                "Intraday: S&P low 7,157 at 3:20pm (-1.4%), Dow -600 points, Nasdaq -1.5%, all erased in the last 40 minutes, first such recovery since April; breadth 243 up / 260 down, 48 large winners vs 11 large losers",
                "FOMC: unanimous 12-0, 25bp to 4.00%-4.25% (second hike this year); median end-2027 4.6% vs 4.1% in September; 17 of 18 see two or more hikes, eight see three; 2026 growth 2.9%; 2027 core PCE 2.7%; target reached in 2028",
                "Warsh: \"price stability ... bears repeating\"; \"further action was needed\"; inflation \"not deteriorating\"; conditions not \"tight\"; \"removed a second dose of accommodation\"; the stock market is not his first look at financial conditions",
                "Rates/FX: 2-year 4.80% (-2.5bp); 10-year 4.96% (-7bp); 2s10s 13bp, flattest since December 2024; dollar -0.2%; dollar/yen above 161; gold $3,843 (+2%); WTI -0.3%; Brent -1%; January hike odds 76%",
                "Nvidia: $132.82 (+2.28%, about $136 after hours); 10-Q at 16:41 ET, 48 minutes before deadline; revenue $115,844M (+103%); data center $107,610M (+110%); net income $65,287M; EPS $2.70; gross margin 74.8%; China Hopper $2.4B; US $72.9B; China, Hong Kong and Taiwan $41.35B (36%)",
                "Nvidia footnotes: SEC, DOJ, Commerce and state authorities investigating; Megaspeed grand jury subpoena served December 2025; Taiwan delivery fines \"reasonably possible and could be material\"; four material weaknesses, disclosure controls not effective; no restatement; $12.7B Anthropic gain; Huang $1 salary, $189M equity forfeited",
                "Broadcom: revenue $35.44B (+97%); adjusted EPS $3.91; AI revenue $22.3B; Q1 guide $38.7B; Q1 AI guide $26B (+17% QoQ); FY2027 AI target $125B from $115B; gross margin 72.6%; FCF 38% of sales; receivables $19.9B; dividend $0.72 (+11%); $20B buyback; after hours $330.17 (+4.36%)",
                "Movers: MU $739.08 (+11.11%); SNPS $457.33 (+8.94%); SMCI +6.9%; WDC +5.6%; AMD +4.5%; NVDA +2.28%; AVGO +1.39% / MSFT $457.89 (-3.98%); CRM $174.77 (-4.70%); ADBE $208.10 (-5.66%); OKTA -6.7%; TSLA $349.02 (-4.30%); META $651.17 (-1.43%)",
                "Crypto: bitcoin above $50,000 (+6.5%, first since December 4); futures 50,090 (+5.2%); COIN +8.8%; HOOD +7.2%; MSTR +8.85%; Google Quantum AI and KTH paper (13 machines, 21 seconds); quantum-resistant address design, proposals by end-January 2027",
                "Data and calendar: November existing home sales -6.2% to a 3.49 million rate, lowest since July 2010; GDPNow 1.51%; December 10 November CPI at 22:30 KST; $22 billion 30-year auction; Jensen Huang's House Intelligence Committee hearing",
                "Images: eight data cards at 1200x1600 built locally with PIL from reported figures and schedule; zero AI-generated images, zero stock photos",
            ],
            "tips": "Figures are based on the December 9, 2026 US close and public reports read on the morning of December 10 in Seoul. Some indices (Nasdaq-100, Russell 2000, SOX) are shown by reported percentage change only, and VIX, yields and gold use representative quotes because outlets differ slightly. Dot-plot and SEP figures were cross-checked against the Fed release and reporting but may differ from the official table in decimal places. Broadcom's after-hours price is as of about 6 p.m. ET on December 9. This is information, not investment advice.",
        },
        "ja": {
            "title": "FRBは利上げし、市場は最後の40分で取り戻した — 12月9日NY引けとエヌビディア10-Q",
            "summary": "12月9日の米国株はS&P500 7,258.07(+0.01%)、ナスダック24,063.38(+0.16%)、ダウ50,735.17(-0.01%)とほぼ横ばいで終えた。FRBは12対0で25bp引き上げ4.00~4.25%とし、2027年末の中央値を4.1%から4.6%へ引き上げたドットがS&P500を一時1.4%安の7,157まで押し込んだが、最後の40分で全戻しした(4月以来)。エヌビディアは期限48分前に10-Qを提出し、売上1,158億ドル(+103%)、データセンター1,076億ドル(+110%)を確定。SEC・司法省・商務省の調査と台湾向け制裁金の可能性を新たに開示した。ブロードコムは2027年度AI売上目標を1,250億ドルへ、マイクロンは自社株買い制限の期限切れで11.11%高、ビットコインはグーグルの量子論文で6.5%高の5万ドル台を回復した。",
            "description": JA,
            "tasteReview": [
                "12/9終値: S&P500 7,258.07(+0.99、+0.01%)、ナスダック24,063.38(+37.28、+0.16%)、ダウ50,735.17(-3.63、-0.01%)、ナスダック100 +0.6%、ラッセル2000 +0.7%、SOX +3.3%、VIX 20.72(-5.1%)",
                "日中: S&P安値7,157(15:20、-1.4%)、ダウ-600pt、ナスダック-1.5% → 最後の40分で全戻し(4月以来)。騰落243上昇/260下落、3%超高48/3%超安11",
                "FOMC: 12対0、25bp→4.00~4.25%(今年2回目)。2027年末中央値4.6%(9月4.1%)、18人中17人が2回以上・8人が3回。2026成長2.9%、2027コアPCE2.7%、物価目標回帰2028年",
                "ウォーシュ: \"price stability ... bears repeating\"、\"further action was needed\"、物価は悪化していない、金融環境は引き締まり過ぎではない、\"removed a second dose of accommodation\"、株価は金融環境判断の第一指標ではない",
                "金利・為替: 2年4.80%(-2.5bp)、10年4.96%(-7bp)、2s10s 13bp(2024年12月以来のフラット)、ドル-0.2%、ドル円161超、金3,843ドル(+2%)、WTI-0.3%、ブレント-1%、1月利上げ確率76%",
                "エヌビディア: 132.82(+2.28%、時間外136)。10-Qは16:41 ET(期限48分前)。売上1,158.44億ドル(+103%)、DC1,076.1億ドル(+110%)、純利益652.87億ドル、EPS2.70、GM74.8%、中国向けHopper24億ドル、米国729億ドル、中国・香港・台湾413.5億ドル(36%)",
                "エヌビディア注記: SEC・司法省・商務省・州当局の調査、メガスピード大陪審召喚状(2025年12月)、台湾向け制裁金は「重大になり得る」、重要欠陥4件・開示統制は無効、訂正なし、アントロピック評価益127億ドル、CEO年俸1ドル・1.89億ドル株式放棄",
                "ブロードコム: 売上354.4億ドル(+97%)、調整EPS3.91、AI223億ドル、1Qガイド387億ドル、1Q AI260億ドル(+17%増)、FY27 AI目標1,250億ドル(従来1,150億)、GM72.6%、FCF38%、売掛金199億ドル、配当0.72ドル(+11%)、自社株買い200億ドル、時間外330.17(+4.36%)",
                "銘柄: MU 739.08(+11.11%)、SNPS 457.33(+8.94%)、SMCI+6.9%、WDC+5.6%、AMD+4.5%、NVDA+2.28%、AVGO+1.39% / MSFT 457.89(-3.98%)、CRM 174.77(-4.70%)、ADBE 208.10(-5.66%)、OKTA-6.7%、TSLA 349.02(-4.30%)、META 651.17(-1.43%)",
                "暗号資産: BTC 5万ドル超(+6.5%、12/4以来)、先物50,090(+5.2%)、COIN+8.8%、HOOD+7.2%、MSTR+8.85%、グーグル・クアンタムAIとKTHの論文(13台・21秒)、量子耐性アドレス設計、提案は2027年1月末",
                "指標・予定: 11月中古住宅販売-6.2%(年率349万戸、2010年7月以来の低水準)、GDPNow1.51%、12/10 11月CPI 22:30 KST、30年債220億ドル入札、ファンCEOの下院情報委証言",
                "画像: データカード8枚(1200×1600、PILでローカル作成)。AI生成0枚、実写0枚",
            ],
            "tips": "数値は2026年12月9日(現地)の通常取引終値と、12月10日午前(韓国時間)に確認した公開報道に基づきます。ナスダック100・ラッセル2000・SOXなどは報道された騰落率のみを使用し、VIX・金利・金は媒体による小数差があるため代表値を用いました。ドットチャートとSEPはFRB発表と報道を突き合わせましたが、公式表と小数で異なる場合があります。ブロードコムの時間外価格は12月9日18時頃。投資勧誘ではなく情報提供です。",
        },
        "zh": {
            "title": "美联储加息，市场在最后40分钟抹平——12月9日纽约收盘与英伟达10-Q",
            "summary": "12月9日美股几乎原地收盘：标普500 7,258.07(+0.01%)、纳斯达克24,063.38(+0.16%)、道指50,735.17(-0.01%)。美联储以12比0一致加息25个基点至4.00%-4.25%，点阵图将2027年底利率中值从4.1%上调至4.6%，令标普500一度跌1.4%至7,157，但最后40分钟全部收复，为4月以来首次。英伟达在期限前48分钟提交10-Q，确认营收1,158.4亿美元(+103%)、数据中心1,076.1亿美元(+110%)，同时披露SEC、司法部、商务部调查及台湾出货可能面临重大罚款。博通将2027财年AI收入目标上调至1,250亿美元，美光因回购限制到期涨11.11%，比特币因谷歌量子论文涨6.5%重回5万美元。",
            "description": ZH,
            "tasteReview": [
                "12/9收盘：标普500 7,258.07(+0.99，+0.01%)、纳斯达克24,063.38(+37.28，+0.16%)、道指50,735.17(-3.63，-0.01%)、纳斯达克100 +0.6%、罗素2000 +0.7%、SOX +3.3%、VIX 20.72(-5.1%)",
                "盘中：标普低点7,157(15:20，-1.4%)、道指-600点、纳指-1.5%，最后40分钟全部收复(4月以来首次)。涨跌243/260，涨超3%的48只、跌超3%的11只",
                "FOMC：12比0，加息25bp至4.00%-4.25%(今年第二次)。2027年底中值4.6%(9月4.1%)，18人中17人预计两次以上、8人三次。2026增长2.9%、2027核心PCE 2.7%、通胀2028年回目标",
                "沃什：\"price stability ... bears repeating\"、\"further action was needed\"、通胀未恶化、金融环境不算紧、\"removed a second dose of accommodation\"、股市不是判断金融环境的第一指标",
                "利率与汇率：2年期4.80%(-2.5bp)、10年期4.96%(-7bp)、2s10s 13bp(2024年12月以来最平)、美元-0.2%、美元兑日元升破161、黄金3,843美元(+2%)、WTI -0.3%、布伦特-1%、1月加息概率76%",
                "英伟达：132.82(+2.28%，盘后136)。10-Q于16:41 ET提交(期限前48分钟)。营收1,158.44亿美元(+103%)、数据中心1,076.1亿美元(+110%)、净利652.87亿美元、EPS2.70、毛利率74.8%、对华Hopper 24亿美元、美国729亿美元、中国内地与香港台湾413.5亿美元(36%)",
                "英伟达附注：SEC、司法部、商务部及州当局调查；Megaspeed大陪审团传票(2025年12月)；台湾出货罚款\"可能重大\"；四项重大缺陷、披露控制无效；不重述；Anthropic收益127亿美元；CEO年薪1美元、放弃1.89亿美元股权",
                "博通：营收354.4亿美元(+97%)、调整EPS3.91、AI收入223亿美元、1Q指引387亿美元、1Q AI 260亿美元(环比+17%)、2027财年AI目标1,250亿美元(原1,150亿)、毛利率72.6%、FCF占38%、应收199亿美元、股息0.72美元(+11%)、回购200亿美元、盘后330.17(+4.36%)",
                "个股：MU 739.08(+11.11%)、SNPS 457.33(+8.94%)、SMCI+6.9%、WDC+5.6%、AMD+4.5%、NVDA+2.28%、AVGO+1.39% / MSFT 457.89(-3.98%)、CRM 174.77(-4.70%)、ADBE 208.10(-5.66%)、OKTA-6.7%、TSLA 349.02(-4.30%)、META 651.17(-1.43%)",
                "加密货币：比特币重上5万美元(+6.5%，12月4日以来首次)、期货50,090(+5.2%)、COIN+8.8%、HOOD+7.2%、MSTR+8.85%；谷歌量子AI与KTH论文(13台、21秒)；抗量子地址设计，提案预计2027年1月底",
                "数据与日程：11月成屋销售-6.2%(年率349万套，2010年7月以来最低)、GDPNow 1.51%、12/10 11月CPI(韩国时间22:30)、220亿美元30年期招标、黄仁勋众议院情报委员会听证",
                "图片：8张数据卡(1200×1600，本地PIL制作)，零AI生成、零实拍",
            ],
            "tips": "数据基于2026年12月9日(当地)收盘及12月10日上午(首尔时间)查阅的公开报道。纳斯达克100、罗素2000、SOX等仅采用报道的涨跌幅，VIX、利率和黄金因各家小数不同采用代表值。点阵图与SEP已与美联储声明和报道核对，小数位可能与官方表格有差异。博通盘后价格为12月9日18时左右。本文仅供信息参考，不构成投资建议。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
