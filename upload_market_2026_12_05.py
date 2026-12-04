#!/usr/bin/env python3
"""트랙1 — 2026-12-05(토) 12월 4일 미국 증시 마감 & 빅테크·화제 AI주 리포트 (4개국어).

실측 근거 (2026-12-05 08:2x KST, Yahoo Finance 12/4 종가 / CNBC·Reuters·AP 12/4 보도)
 - ^GSPC 7,297.07(-1.47%, 7,269.20~7,372.14) · ^IXIC 24,186.78(-2.37%, 24,063.13~24,531.22)
   ^DJI 50,760.79(-396.08, -0.77%, 50,641.45~51,372.54) · ^RUT 2,772.90(-0.21%) · ^SOX 9,362.48(-6.40%)
   ^VIX 21.67(+17.39%) · ^TNX 5.022%(전일 5.076%) · DXY 104.945(-0.09%) · GC=F 3,820.10(+1.31%)
   CL=F 83.07(-1.53%) · BTC-USD 44,729.58(-15.21%, 42,716.04~53,490.88) · USD/KRW 1,318.08
   NVDA 138.81(-7.81%, 136.51~141.18, 거래량 334,956,173주, 52주 124.50~243.37) · AVGO 317.18(-7.82%)
   AMD 451.14(-8.02%) · MU 727.08(-4.47%) · ORCL 97.52(-9.44%) · CRWV 47.94(-12.23%) · ANT 126.00(+4.10%)
   MSFT 450.00(-3.66%) · TSLA 410.65(-3.32%) · GOOGL 285.39(-2.17%) · AMZN 254.52(-1.65%)
   META 625.70(-0.29%) · AAPL 345.87(-0.28%)
 - CNBC 12/4: 11월 비농업 -6,000(예상 +86,000, 10월 144,000), 실업률 4.0%(예상 4.1%), 12/9 25bp 인상 94%,
   미시간대 55.7(예상 52.5)·1년 3.5%·5년 3.2%, 오라클 CDS 사상 최고, 테라울프 50억 달러 채권(앤트로픽 데이터센터),
   Kalshi 3월까지 황 퇴진 1/3, 트럼프 "범죄성 없었다"
 - AP 12/4: S&P 500 하락에도 상승 종목이 하락 종목보다 많음
 - 이미지: 데이터 카드 8장(1200×1600, 로컬 PIL), AI 생성 0장.
"""
from brand_bf_common import publish

SLUG = "us-close-december-4-2026-nvidia-10q-delay-ai-infra-selloff-jobs-report-2026-12-05"
P = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object/public/post-images/"
C = P + "mk-1205-cover.jpg"
G1 = P + "mk-1205-nvidia.jpg"
G2 = P + "mk-1205-aiinfra.jpg"
G3 = P + "mk-1205-bigtech.jpg"
G4 = P + "mk-1205-ant.jpg"
G5 = P + "mk-1205-jobs.jpg"
G6 = P + "mk-1205-crypto.jpg"
G7 = P + "mk-1205-week.jpg"

KO = """12월 4일 뉴욕은 AI에 빌린 돈이 먼저 팔린 날이었다. S&P 500은 7,297.07로 1.47%(108.90포인트) 내렸고, 나스닥 종합은 24,186.78로 2.37%(586.24포인트) 빠졌다. 다우 산업지수는 50,760.79로 0.77%(396.08포인트) 하락했다. 한 주 전체로 보면 S&P 500과 다우는 거의 제자리였고, 나스닥만 0.2% 올랐다. 금요일 하루에 그 주의 성과가 대부분 지워졌다.

재미있는 건 지수 안의 구성이다. AP는 S&P 500에서 오른 종목이 내린 종목보다 많았다고 전했다. 그런데도 지수가 1.5% 빠진 것은 무게가 큰 기술주가 함께 밀렸기 때문이다. 러셀2000은 0.21% 내리는 데 그쳤고, 필수소비재 ETF(XLP)는 1% 넘게 올랐다. 크로거가 4%, 맥코믹이 3% 올랐다. 돈이 기술주에서 생활 소비재로 잠시 옮겨 앉은 하루였다.

1. 엔비디아 -7.81%, 실적이 아니라 '서류'가 문제였다
엔비디아는 138.81달러로 7.81% 내렸다. 장중 136.51달러까지 밀렸고 141.18달러에서 반등을 시도했지만 마감까지 회복하지 못했다. 거래량은 3억3,496만 주로 평소의 두 배 안팎이었다. 52주 최고 243.37달러에서 43% 내려온 자리이고, 52주 최저 124.50달러와는 10% 차이다.

직접적인 방아쇠는 Semafor의 보도다. 엔비디아가 이번 분기 10-Q 제출을 늦출 가능성이 있다는 내용이다. 엔비디아는 그동안 실적을 발표하는 같은 날 10-Q를 증권거래위원회(SEC)에 제출해 왔다. 이번에 그 패턴이 깨진 것이다. 10-Q는 법적 효력이 있는 문서라, 지연 자체가 "뭔가 숨기고 있다"는 의심을 만든다.

여기에 이미 오전부터 AI 매도가 진행되고 있었다. 월스트리트저널이 오픈AI가 4분기 내부 매출 목표에 미치지 못하고 있다고 보도했고, 야후파이낸스는 오픈AI의 11월 말 기준 연환산 매출(run rate)이 500억 달러로 두 달 전과 거의 같고 내부 가이던스보다 20% 낮은 수준이라고 전했다.

정치 변수도 붙어 있다. 전날 상원 은행위원회에서 3시간 공개 증언을 한 젠슨 황 최고경영자에 대해 트럼프 대통령은 "범죄성은 없었다"고 말하며 의회가 빨리 마무리해 그가 복귀할 수 있게 해달라고 했다. 반대로 예측시장은 황의 거취를 베팅 대상으로 삼았다. Kalshi는 3월까지 퇴진 확률을 약 3분의 1로 보고 있고, 이는 청문회 전의 20%에서 올라간 수치다. 7월까지는 41%, 2028년 이전은 48%다.

2. 반도체지수 -6.40%, 오라클은 100달러를 잃었다
가장 센 낙폭은 AI 인프라에서 나왔다. 필라델피아 반도체지수(SOX)가 6.40% 내렸고, 반도체 ETF(SOXX)는 6% 빠졌다. 브로드컴이 317.18달러로 7.82%, AMD가 451.14달러로 8.02%, 마이크론이 727.08달러로 4.47% 하락했다. 네오클라우드 코어위브는 47.94달러로 12.23% 밀렸다.

오라클은 97.52달러로 9.44% 빠지며 100달러 아래로 내려갔다. 장중에는 2023년 5월 이후 가장 낮은 수준까지 밀렸다. 오라클의 5년 신용부도스와프(CDS)는 사상 최고치를 새로 썼다. AI 데이터센터를 짓기 위해 빌린 돈의 부도 위험을 채권시장이 가격에 반영하기 시작한 것이다.

이날의 논리는 간단하다. AI 칩을 사고 데이터센터를 짓는 회사는 돈을 빌려야 한다. 그 돈을 갚을 현금흐름이 오픈AI 같은 고객의 매출에서 나온다면, 고객의 매출이 목표에 못 미친다는 보도는 곧 인프라 회사들의 신용 리스크가 된다. 주가가 먼저 반응한 것이지, 아직 실적이 나빠진 것은 아니다.

3. 빅테크도 버티지 못했다 — MSFT -3.66%, TSLA -3.32%
빅테크는 대부분 내렸다. 마이크로소프트가 450.00달러로 3.66%, 테슬라가 410.65달러로 3.32% 하락했다. 알파벳 285.39달러(-2.17%), 아마존 254.52달러(-1.65%), 메타 625.70달러(-0.29%), 애플 345.87달러(-0.28%)였다. 애플과 메타는 낙폭이 작았지만, 지수 하락을 막기에는 무게가 부족했다.

테슬라는 전날 주주총회에서 일론 머스크가 무인 사이버캡 안에서 승객들이 "말할 수 없는 일"을 한다고 발언한 것이 부담이 됐다. 빌 게이츠 전 마이크로소프트 회장은 의회에 서한을 보내 "AI가 곧 대부분의 일에서 사람보다 나아질 것"이라며 법제 정비를 촉구했다. AI 낙관론의 상징이 규제를 먼저 말하는 것도 투자심리에는 부담이다.

반대로 오른 종목도 있었다. 얼타뷰티가 실적과 가이던스 상향으로 6% 넘게 올랐고, 센티널원은 3분기 실적 발표 후 10.5% 급등했다. 프리덤홀딩스는 SEC 사기 혐의로 25% 넘게 빠졌다. 지수는 AI가 끌고 내려갔지만, 개별 종목 장세는 여전히 살아 있었다.

4. 앤트로픽만 +4.10%, 126달러
AI 관련주가 일제히 밀린 날, 앤트로픽은 반대로 갔다. 126.00달러로 4.10% 올랐다. 전날 121.04달러에서 이틀 연속 상승이다.

재료는 자금 조달이다. 파이낸셜타임스는 테라울프가 50억 달러 규모의 하이일드 채권을 발행해 켄터키 데이터센터와 전력 인프라를 짓고, 이를 앤트로픽에 임대할 계획이라고 보도했다. 이 딜은 앤트로픽이 곧 투자등급 신용등급을 받는다는 전제 위에 설계됐다. 같은 날 오라클의 CDS가 사상 최고를 찍은 것과 정확히 반대 방향이다.

남은 일정도 있다. 나스닥100 편입 발표가 12월 11일 장 마감 후 나올 것으로 예상되고, 적용은 12월 18일이다. 편입되면 QQQ 같은 ETF가 기계적으로 주식을 사야 한다. 반대로 12월 15일에는 3억300만 주 규모의 락업이 풀린다. 상승 재료와 하락 재료가 같은 달에 겹쳐 있다.

5. 고용은 -6,000, 실업률은 4.0% — 연준은 그대로 간다
11월 비농업 고용은 6,000건 감소했다. 다우존스가 모은 예상치는 8만6,000건 증가였으니, 방향이 반대다. 10월 증가폭도 14만4,000건으로 하향 수정됐다. 그런데 실업률은 4.0%로 내려왔다. 예상은 4.1%였다.

고용이 줄면 금리 인상 기대가 꺾여야 하는데, 이번에는 시장이 다르게 읽었다. 실업률이 내렸다는 것은 해고가 늘어난 것이 아니라 구직을 포기한 사람이 늘었을 수 있다는 뜻이고, 연준이 금리를 내릴 이유는 더 줄어든다는 해석이다. 연방기금선물은 12월 9일 25bp 인상을 94% 확률로 반영하고 있다. 현재 기준금리는 3.75~4.00%다.

10년물 국채금리는 5.022%로 전일보다 5.4bp 내렸다. 여전히 5% 위다. 미시간대 소비자심리는 55.7로 예상(52.5)을 크게 웃돌았고, 1년 기대인플레이션은 3.5%, 5년은 3.2%로 각각 2월과 3월 이후 가장 낮았다. 소비는 버티고 물가 기대는 내려오는데 고용만 흔들리는 조합이다. 연준 입장에서는 금리를 내릴 명분이 가장 적은 조합이기도 하다.

6. 비트코인 -15%, 2년 만에 5만 달러 아래로
비트코인은 44,729달러로 15.21% 급락했다. 장중 42,716달러까지 밀리며 2024년 8월 이후 처음으로 5만 달러를 내줬다. 12월 3일 양자컴퓨터가 암호를 깰 수 있다는 공포로 12% 빠진 데 이어, 금요일에는 AI 매도까지 겹쳤다. 장 초반 4만9,600달러대에서 버티던 가격이 오후에 무너졌다.

금은 반대로 움직였다. 2월물이 온스당 3,820.10달러로 1.31% 올랐다. 공포가 암호에서 금으로 옮겨간 것이다. 달러지수는 104.945로 0.09% 내렸고, WTI는 83.07달러로 1.53% 하락했다. 원·달러 환율은 1,318.08원으로 원화가 강해졌다. 전일 1,325.58원이었다.

한국의 월요일장에는 이틀치가 한꺼번에 반영된다. 금요일 밤 미국 고용·금리 결과와 주말 사이 크립토·AI 뉴스가 겹치기 때문에, 개장 직후 변동성이 평소보다 클 수 있다.

7. 다음 주, 네 개의 관문
12월 9일: 연방공개시장위원회(FOMC). 25bp 인상이 94% 반영돼 있다.
12월 11일: 나스닥100 편입 발표 예상(장 마감 후). 앤트로픽의 수급이 걸려 있다.
12월 15일: 앤트로픽 락업 3억300만 주 만료.
12월 17일: 마이크론 실적, 하워드 럿닉 상무장관 상원 증언.

한 줄로 정리하면 이렇다. 이날 시장이 판 것은 'AI 인프라에 빌린 돈'이었다. 오라클 CDS, 코어위브 -12%, 비트코인 -15%가 같은 방향을 가리켰다. 반대로 산 것은 금, 필수소비재, 그리고 앤트로픽이었다. 금리가 5%를 넘고 연준이 인상 사이클을 끝내지 않은 국면에서, 다음 주는 AI 실적보다 AI 자금조달이 주가를 가를 가능성이 크다.
"""

EN = """December 4 was the day Wall Street sold the money borrowed for AI. The S&P 500 fell 1.47% to 7,297.07, the Nasdaq Composite dropped 2.37% to 24,186.78, and the Dow Jones Industrial Average lost 396.08 points, or 0.77%, to close at 50,760.79. For the week the S&P 500 and the Dow were roughly flat while the Nasdaq added 0.2% - one Friday erased most of the week's work.

The internals were stranger than the index. The Associated Press noted that more stocks rose than fell within the S&P 500, yet the index dropped 1.5% because the heavily weighted tech names slid together. The Russell 2000 lost just 0.21%, and the consumer staples ETF (XLP) gained more than 1%, with Kroger up 4% and McCormick up 3%. Money moved from tech into staples for a day.

1. Nvidia -7.81%: the problem was a filing, not earnings
Nvidia closed at 138.81, down 7.81%. It traded as low as 136.51 and tried to rebound from 141.18 without holding the gain. Volume was 335 million shares, roughly double the recent pace. The stock sits 43% below its 52-week high of 243.37 and about 10% above its 52-week low of 124.50.

The trigger was a Semafor report that Nvidia may delay its quarterly 10-Q filing. Nvidia has filed its 10-Q with the SEC on the same day it reports earnings; this time the pattern broke. A 10-Q carries legal weight, so a delay alone fuels suspicion that something is being withheld.

The AI selling had already started in the morning. The Wall Street Journal reported that OpenAI is falling short of its internal fourth-quarter revenue targets. Yahoo Finance, citing the report, put OpenAI's annualized revenue run rate at $50 billion at the end of November - roughly flat against two months earlier and 20% below internal guidance.

Politics added to it. After CEO Jensen Huang's three-hour public testimony before the Senate Banking Committee on Thursday, President Trump said he saw "nothing criminal" and urged Congress to wrap up so Huang could get back to work. Prediction markets took the other side: Kalshi puts about a one-in-three chance that Huang is out as CEO by March, up from roughly 20% before the hearing, rising to 41% by July and 48% before 2028.

2. Semiconductors -6.40%; Oracle loses $100
The hardest selling hit AI infrastructure. The Philadelphia Semiconductor Index fell 6.40% and the iShares Semiconductor ETF (SOXX) lost 6%. Broadcom dropped 7.82% to 317.18, AMD 8.02% to 451.14 and Micron 4.47% to 727.08. Neocloud leader CoreWeave fell 12.23% to 47.94.

Oracle slid 9.44% to 97.52, breaking below $100 and touching its lowest level since May 2023 intraday. Its five-year credit default swaps hit a record high. The bond market has begun pricing the default risk of the debt raised to build AI data centers.

The logic is simple. Companies that buy AI chips and build data centers borrow money, and the cash flow to repay it comes from customers such as OpenAI. A report that the customer is missing revenue targets therefore becomes a credit story for the infrastructure builders. Stocks moved first; earnings have not yet deteriorated.

3. Big tech could not hold - MSFT -3.66%, TSLA -3.32%
Microsoft fell 3.66% to 450.00 and Tesla 3.32% to 410.65. Alphabet lost 2.17% to 285.39, Amazon 1.65% to 254.52, Meta 0.29% to 625.70 and Apple 0.28% to 345.87. Apple and Meta held up best but were not heavy enough to keep the index above water.

Tesla carried its own weight: at Thursday's annual shareholder meeting Elon Musk said passengers do "unspeakable things" in Tesla's driverless Cybercabs. Bill Gates, Microsoft's co-founder, sent a letter to Congress saying AI will soon become better than people at most tasks and urging lawmakers to prepare for significant changes. The industry's best-known optimist asking for rules is not what a risk-on tape wants to hear.

Some names rose. Ulta Beauty gained more than 6% on a beat and a guidance raise, SentinelOne jumped 10.5% after quarterly results, and Freedom Holding plunged more than 25% after SEC fraud charges. The index was dragged down by AI, but single-stock trading was alive.

4. Anthropic +4.10% to $126 while AI fell
Anthropic went the other way, rising 4.10% to 126.00 - a second straight gain after 121.04.

The catalyst was financing. The Financial Times reported that TeraWulf will raise $5 billion in high-yield bonds to finance Kentucky data centers and power infrastructure leased to Anthropic. The deal is built on the expectation that Anthropic will soon receive an investment-grade credit rating - exactly the opposite direction from Oracle's record CDS on the same day.

Two dates remain. A Nasdaq-100 inclusion announcement is expected after the close on December 11, effective December 18, which would force ETFs such as QQQ to buy the stock mechanically. On December 15, a lockup covering 303 million shares expires. The bull case and the bear case sit in the same month.

5. Payrolls -6,000, unemployment 4.0% - the Fed stays on course
November nonfarm payrolls fell by 6,000. The Dow Jones consensus was a gain of 86,000, so the number missed in the other direction. October's gain was revised down to 144,000. The unemployment rate, however, fell to 4.0% against an expected 4.1%.

A weaker payroll number should soften rate-hike expectations, but the market read it differently this time. A lower unemployment rate can reflect people leaving the workforce rather than fewer layoffs, which removes one more reason for the Fed to cut. Fed funds futures price a 94% chance of a 25bp hike on December 9; the target range is 3.75-4.00%.

The 10-year Treasury yield fell 5.4bp to 5.022%, still above 5%. The University of Michigan consumer sentiment index rose to 55.7 against a 52.5 consensus. One-year inflation expectations eased to 3.5% and five-year to 3.2%, the lowest since February and March respectively. Consumers are holding up, inflation expectations are drifting lower, and only the labor data is wobbling - the combination that gives the Fed the least reason to cut.

6. Bitcoin -15%, below $50,000 for the first time in two years
Bitcoin fell 15.21% to $44,729, trading as low as $42,716 and breaking below $50,000 for the first time since August 2024. It had already dropped 12% on December 3 on fears that quantum computers could break encryption; Friday added the AI sell-off. Prices that held near $49,600 early in the session gave way in the afternoon.

Gold moved the other way, with the February contract up 1.31% to $3,820.10 an ounce. The dollar index slipped 0.09% to 104.945 and WTI fell 1.53% to $83.07. The dollar-won rate closed near 1,318.08, with the won stronger than Thursday's 1,325.58.

Korean markets on Monday will absorb two days at once - Friday's US jobs and rate signals plus weekend crypto and AI headlines.

7. Next week: four gates
December 9: FOMC, with a 25bp hike 94% priced.
December 11: Nasdaq-100 inclusion announcement expected after the close, which decides Anthropic's index demand.
December 15: Anthropic's 303 million share lockup expires.
December 17: Micron earnings and Commerce Secretary Howard Lutnick's Senate testimony.

In one line: the market sold the money borrowed for AI. Oracle's CDS, CoreWeave -12% and bitcoin -15% pointed the same way. It bought gold, consumer staples and Anthropic. With rates above 5% and the Fed not finished hiking, next week is more likely to be decided by AI financing than by AI earnings.
"""

JA = """12月4日のニューヨークは、AIのために借りた金が先に売られた日だった。S&P500は7,297.07へ1.47%下落、ナスダック総合は24,186.78へ2.37%安、ダウ工業株30種は396.08ドル(0.77%)安の50,760.79で引けた。週間ではS&P500とダウがほぼ横ばい、ナスダックだけが0.2%高だった。金曜1日で週の成果がほぼ消えた。

中身は指数より奇妙だった。AP通信によれば、S&P500では値上がり銘柄が値下がり銘柄より多かった。それでも指数が1.5%下げたのは、時価総額の大きいテクノロジー株がそろって売られたからだ。ラッセル2000は0.21%安にとどまり、生活必需品ETF(XLP)は1%超上昇。クローガーが4%高、マコーミックが3%高だった。

1. エヌビディア -7.81%、問題は決算ではなく「書類」
エヌビディアは138.81ドルで7.81%安。日中は136.51ドルまで下げ、141.18ドルから反発を試みたが戻らなかった。出来高は3億3,496万株で通常の約2倍。52週高値243.37ドルから43%下、52週安値124.50ドルからは10%高い水準だ。

引き金はSemaforの報道だった。エヌビディアが今四半期の10-Q提出を遅らせる可能性があるという。同社は決算発表と同じ日に10-QをSECへ提出してきたが、今回はそのパターンが崩れた。10-Qは法的効力を持つ書類で、遅延そのものが疑惑を呼ぶ。

午前からはAI売りが先行していた。WSJがオープンAIの第4四半期の内部売上目標未達を報じ、Yahoo Financeは11月末時点の年換算売上高が500億ドルで2か月前とほぼ同じ、内部ガイダンスを20%下回ると伝えた。

政治も重なる。前日の上院銀行委員会で3時間の公開証言を行ったジェンスン・フアンCEOについて、トランプ大統領は「犯罪的ではなかった」と述べ、議会に早期終結を求めた。一方、予測市場は逆を見る。Kalshiでは3月までのCEO退任確率が約3分の1で、公聴会前の20%から上昇。7月までが41%、2028年までが48%だ。

2. 半導体指数 -6.40%、オラクルは100ドル割れ
最も売られたのはAIインフラだった。フィラデルフィア半導体指数(SOX)は6.40%安、SOXX ETFは6%安。ブロードコムが317.18ドル(-7.82%)、AMDが451.14ドル(-8.02%)、マイクロンが727.08ドル(-4.47%)。ネオクラウドのコアウィーブは47.94ドルまで12.23%下げた。

オラクルは97.52ドルへ9.44%下落し、100ドルを割り込んだ。日中は2023年5月以来の安値をつけ、5年クレジット・デフォルト・スワップ(CDS)は過去最高を更新した。AIデータセンター建設のために借りた資金のデフォルトリスクを、債券市場が値段に織り込み始めたのだ。

理屈は単純だ。AIチップを買いデータセンターを建てる企業は資金を借りる。返済原資はオープンAIのような顧客の売上だ。顧客の売上が目標未達という報道は、そのままインフラ企業の信用リスクになる。株が先に動いただけで、決算が悪化したわけではない。

3. ビッグテックも持ちこたえられず
マイクロソフトが3.66%安の450.00ドル、テスラが3.32%安の410.65ドル。アルファベット285.39ドル(-2.17%)、アマゾン254.52ドル(-1.65%)、メタ625.70ドル(-0.29%)、アップル345.87ドル(-0.28%)だった。

テスラは前日の株主総会でイーロン・マスク氏が無人のサイバーキャブ内で乗客が「言葉にできないこと」をすると発言したことが重しになった。マイクロソフト共同創業者のビル・ゲイツ氏は議会に書簡を送り、AIがまもなく大半の作業で人間を上回ると述べて法整備を促した。AI楽観論の象徴が規制を口にすることは相場の重しになる。

上がった銘柄もある。ウルタビューティーが好決算とガイダンス引き上げで6%超高、センチネルワンは決算後に10.5%急騰。フリーダム・ホールディングスはSECの詐欺告発で25%超下落した。

4. アンソロピックだけ +4.10%、126ドル
AI関連が一斉安の日、アンソロピックは逆に4.10%高の126.00ドル。前日121.04ドルから2日続伸だ。

材料は資金調達。FTは、テラウルフが50億ドルのハイイールド債を発行し、ケンタッキー州のデータセンターと電力インフラを建設してアンソロピックに賃貸する計画だと報じた。この取引はアンソロピックが近く投資適格の格付けを取得する前提で組まれている。同日にオラクルのCDSが過去最高をつけたのとは正反対だ。

日程も残る。ナスダック100採用の発表は12月11日引け後、反映は12月18日が想定され、実現すればQQQなどのETFが機械的に買う。一方、12月15日には3億300万株のロックアップが解除される。好材料と悪材料が同じ月に並ぶ。

5. 雇用 -6,000人、失業率4.0% — FRBは予定通り
11月の非農業部門雇用者数は6,000人減。ダウ・ジョーンズの予想は8万6,000人増だったので、方向が逆だ。10月は14万4,000人へ下方修正された。ところが失業率は4.0%へ低下し、予想4.1%を下回った。

雇用が減れば利上げ観測が後退するはずだが、今回は読み方が違った。失業率の低下は解雇ではなく労働市場からの退出を映す可能性があり、FRBが利下げする理由をさらに減らす。FF金利先物は12月9日の25bp利上げを94%織り込み、政策金利は3.75〜4.00%だ。

10年債利回りは5.022%へ5.4bp低下したが、5%超は維持。ミシガン大学消費者態度指数は55.7で予想52.5を大きく上回り、1年先の予想インフレ率は3.5%、5年先は3.2%でそれぞれ2月・3月以来の低さだった。消費は持ちこたえ、インフレ期待は下がり、雇用だけが揺れる。FRBにとって利下げの根拠が最も少ない組み合わせだ。

6. ビットコイン -15%、2年ぶりに5万ドル割れ
ビットコインは44,729ドルへ15.21%急落。日中42,716ドルまで下げ、2024年8月以来初めて5万ドルを割った。3日に量子コンピューターが暗号を破り得るという恐怖で12%下げたところに、金曜のAI売りが重なった。朝の4万9,600ドル台から午後に崩れた。

金は逆に動いた。2月限は1.31%高の1オンス3,820.10ドル。恐怖が暗号から金へ移った。ドル指数は104.945へ0.09%安、WTIは83.07ドルへ1.53%安。ウォンは1ドル1,318.08ウォンまで強含んだ(前日1,325.58ウォン)。

韓国市場は月曜に2日分を同時に織り込む。金曜夜の米雇用・金利と週末の暗号資産・AIニュースが重なるため、寄り付き直後の変動は大きくなりやすい。

7. 来週の4つの関門
12月9日：FOMC。25bp利上げが94%織り込み。
12月11日：ナスダック100採用発表(引け後)が想定され、アンソロピックの需給がかかる。
12月15日：アンソロピックの3億300万株ロックアップ解除。
12月17日：マイクロン決算、ラトニック商務長官の上院証言。

一言でいえば、この日市場が売ったのは「AIのために借りた金」だった。オラクルのCDS、コアウィーブ-12%、ビットコイン-15%が同じ方向を指した。買ったのは金、生活必需品、そしてアンソロピック。金利が5%を超えFRBが利上げを終えていない局面で、来週はAI決算よりもAI資金調達が株価を分ける可能性が高い。
"""

ZH = """12月4日的纽约，是"为AI借来的钱"先被卖出的一天。标普500跌1.47%至7,297.07，纳斯达克综合跌2.37%至24,186.78，道琼斯工业指数跌396.08点（0.77%）至50,760.79。按周计算，标普500与道指几乎原地不动，只有纳指涨0.2%——一个周五就抹掉了本周大部分成果。

指数内部比指数本身更奇怪。美联社指出，标普500中上涨的个股多于下跌的个股，但指数仍跌1.5%，因为权重最大的科技股同步下挫。罗素2000仅跌0.21%，日常消费类ETF（XLP）涨逾1%，克罗格涨4%、味好美涨3%。资金一天之内从科技股挪到了必需消费。

1. 英伟达 -7.81%：问题不是业绩，而是"文件"
英伟达收138.81美元，跌7.81%。盘中低见136.51美元，从141.18美元反弹未果。成交3.35亿股，约为近期均量的两倍。股价距52周高点243.37美元低43%，距52周低点124.50美元高约10%。

导火索是Semafor的报道：英伟达可能推迟本季度10-Q的提交。该公司一向在发布业绩当天向SEC提交10-Q，这次打破了惯例。10-Q具法律效力，延迟本身就会引发"是否隐藏了什么"的猜疑。

AI抛售其实从上午就已开始。《华尔街日报》报道OpenAI未达第四季度内部营收目标，雅虎财经称其11月底年化营收约500亿美元，与两个月前基本持平，比内部指引低20%。

政治因素叠加。前一天在参议院银行委员会作证三小时的黄仁勋，被特朗普评价为"没有犯罪"，并呼吁国会尽快收尾让他回去工作。预测市场却给出相反判断：Kalshi认为他在3月前离任的概率约三分之一，高于听证会前的20%，7月前为41%，2028年前为48%。

2. 费半 -6.40%，甲骨文失守100美元
跌得最重的是AI基础设施。费城半导体指数跌6.40%，SOXX ETF跌6%。博通跌7.82%至317.18美元，AMD跌8.02%至451.14美元，美光跌4.47%至727.08美元。新云厂商CoreWeave跌12.23%至47.94美元。

甲骨文跌9.44%至97.52美元，跌破100美元，盘中触及2023年5月以来最低，其五年期信用违约互换（CDS）创历史新高。债券市场开始为"为建AI数据中心而借的钱"定价违约风险。

逻辑很简单：买AI芯片、建数据中心的企业要借钱，还款现金流来自OpenAI这类客户。客户营收不达标的报道，就变成了基础设施企业的信用风险。股价先动，业绩尚未恶化。

3. 大型科技股也没撑住
微软跌3.66%至450.00美元，特斯拉跌3.32%至410.65美元；Alphabet 285.39美元（-2.17%）、亚马逊254.52美元（-1.65%）、Meta 625.70美元（-0.29%）、苹果345.87美元（-0.28%）。

特斯拉承压于马斯克在前一天股东大会上的发言——他说乘客会在无人Cybercab里做"难以启齿的事"。微软联合创始人比尔·盖茨致信国会，称AI很快将在多数工作上超过人类，敦促立法准备。最著名的AI乐观派开始谈监管，对风险偏好不是好消息。

也有上涨个股。Ulta Beauty因业绩超预期并上调指引涨逾6%，SentinelOne财报后涨10.5%，Freedom Holding因SEC欺诈指控跌逾25%。

4. 只有Anthropic逆势 +4.10% 至126美元
在AI股全面下跌的一天，Anthropic反向上涨4.10%至126.00美元，连续第二日走高（前一日121.04美元）。

催化剂是融资。英国《金融时报》报道，TeraWulf将发行50亿美元高收益债，为肯塔基州的数据中心与电力设施融资，并租给Anthropic。该交易建立在Anthropic即将获得投资级评级的预期之上——与同日甲骨文CDS创历史新高正好相反。

日程仍有两项：纳斯达克100纳入公告预计12月11日收盘后发布、12月18日生效，届时QQQ等ETF将机械买入；12月15日则有3.03亿股解禁。利空与利好挤在同一个月。

5. 就业 -6,000，失业率4.0%——美联储照原计划走
11月非农就业减少6,000人，道琼斯共识为增加8.6万人；10月增幅下修至14.4万人。但失业率降至4.0%，低于预期的4.1%。

就业走弱本应压低加息预期，这次市场却另有解读：失业率下降可能反映劳动力退出而非裁员减少，反而减少美联储降息的理由。联邦基金期货反映12月9日加息25个基点的概率为94%，当前目标区间3.75%至4.00%。

10年期美债收益率降5.4个基点至5.022%，仍在5%上方。密歇根大学消费者信心升至55.7（预期52.5），一年期通胀预期降至3.5%、五年期3.2%，分别为2月和3月以来最低。消费坚挺、通胀预期回落、只有就业在动摇——这是最不支持降息的组合。

6. 比特币 -15%，两年来首次跌破5万美元
比特币暴跌15.21%至44,729美元，盘中低见42,716美元，为2024年8月以来首次跌破5万美元。12月3日已因"量子计算可能破解加密"的恐惧跌12%，周五又叠加AI抛售。早盘还在4.96万美元附近，午后失守。

黄金反向上涨，2月合约涨1.31%至每盎司3,820.10美元。美元指数跌0.09%至104.945，WTI跌1.53%至83.07美元。美元兑韩元收于1,318.08，韩元较前一日1,325.58走强。

韩国市场周一将一次性反映两天信息：周五夜间的美国就业与利率信号，以及周末的加密与AI消息。

7. 下周的四道关口
12月9日：FOMC，25个基点加息已被94%定价。
12月11日：纳指100纳入公告预期（收盘后），关系Anthropic的被动需求。
12月15日：Anthropic 3.03亿股解禁。
12月17日：美光财报、商务部长卢特尼克参议院作证。

一句话：这一天市场卖出的是"为AI借来的钱"，甲骨文CDS、CoreWeave -12%、比特币 -15%指向同一方向；买入的是黄金、必需消费和Anthropic。在利率高于5%、美联储尚未结束加息的局面下，下周更可能由"AI融资"而非"AI业绩"决定股价。
"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "report",
    "store": "K-Trend Market",
    "priceKrw": 0,
    "releaseDate": "2026-12-05",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5, G6, G7],
    "affiliateUrl": "https://stock.naver.com/",
    "affiliatePlatform": "Coupang",
    "i18n": {
        "ko": {
            "title": "엔비디아 -7.81%, 나스닥 -2.37% — AI에 빌린 돈부터 팔린 날 (12월 4일 미국 증시 마감)",
            "summary": "12월 4일 미국 증시는 S&P 500 7,297.07(-1.47%), 나스닥 24,186.78(-2.37%), 다우 50,760.79(-0.77%)로 마감했다. 엔비디아가 10-Q 제출 지연 보도(Semafor)와 오픈AI의 4분기 매출 목표 미달 보도(WSJ)로 7.81% 급락한 138.81달러였고, 필라델피아 반도체지수는 6.40%, 브로드컴 -7.82%, AMD -8.02%, 오라클 -9.44%(100달러 붕괴·CDS 사상 최고), 코어위브 -12.23%였다. 마이크로소프트 -3.66%, 테슬라 -3.32%, 애플 -0.28%로 빅테크도 밀렸다. 반면 앤트로픽은 테라울프 50억 달러 데이터센터 채권과 투자등급 기대에 4.10% 올라 126.00달러였다. 11월 비농업 고용은 -6,000건(예상 +86,000), 실업률 4.0%, 12월 9일 25bp 인상 확률 94%, 10년물 5.022%였다. 비트코인은 15.21% 빠져 44,729달러로 2년 만에 5만 달러를 내줬고, 금은 1.31% 올라 3,820.10달러였다.",
            "description": KO,
            "tasteReview": [
                "12/4 종가: S&P500 7,297.07(-108.90, -1.47%, 장중 7,269.20~7,372.14) · 나스닥 24,186.78(-586.24, -2.37%, 24,063.13~24,531.22) · 다우 50,760.79(-396.08, -0.77%, 50,641.45~51,372.54) · 러셀2000 2,772.90(-0.21%) · SOX 9,362.48(-6.40%, 전일 10,002.29) · VIX 21.67(+17.39%)",
                "주간: S&P500·다우 소폭 하락, 나스닥 +0.2%. AP는 S&P500에서 상승 종목이 하락 종목보다 많았다고 보도 — 지수 하락은 대형 기술주 집중 때문",
                "엔비디아(NVDA): 138.81(-7.81%, 장중 136.51~141.18, 거래량 3억3,496만 주, 52주 124.50~243.37, 52주 고점 대비 -43%). Semafor '10-Q 제출 지연 가능' 보도, 통상 실적 발표 당일 10-Q 제출 관행이 깨짐. Kalshi 3월까지 CEO 퇴진 확률 약 1/3(청문회 전 20%), 7월 41%, 2028년 전 48%",
                "오픈AI: WSJ 4분기 내부 매출 목표 미달 보도, 야후파이낸스 11월 말 연환산 매출 500억 달러·두 달 전과 유사·내부 가이던스 대비 20% 낮음",
                "AI 인프라: SOX -6.40%, SOXX -6%, AVGO 317.18(-7.82%), AMD 451.14(-8.02%), MU 727.08(-4.47%), CRWV 47.94(-12.23%), ORCL 97.52(-9.44%·100달러 붕괴·2023년 5월 이후 최저·5년 CDS 사상 최고)",
                "빅테크: MSFT 450.00(-3.66%), TSLA 410.65(-3.32%), GOOGL 285.39(-2.17%), AMZN 254.52(-1.65%), META 625.70(-0.29%), AAPL 345.87(-0.28%). 머스크 사이버캡 발언, 빌 게이츠 의회 서한(AI 대비 촉구)",
                "앤트로픽(ANT): 126.00(+4.10%, 전일 121.04). FT 보도 테라울프 50억 달러 하이일드 채권으로 켄터키 데이터센터·전력 인프라 건설 후 앤트로픽에 임대, 투자등급 획득 전제. 나스닥100 발표 12/11·적용 12/18 예상, 12/15 락업 3억300만 주",
                "고용·금리: 11월 비농업 -6,000(예상 +86,000, 10월 144,000으로 수정), 실업률 4.0%(예상 4.1%), 10년물 5.022%(-5.4bp), 12/9 25bp 인상 확률 94%(CME FedWatch), 기준금리 3.75~4.00%, 미시간대 55.7(예상 52.5)·1년 기대인플레 3.5%·5년 3.2%",
                "크립토·금: BTC 44,729.58(-15.21%, 장중 42,716.04~53,490.88, 2024년 8월 이후 첫 5만 달러 하회), 금 2월물 3,820.10(+1.31%), DXY 104.945(-0.09%), WTI 83.07(-1.53%), 원·달러 1,318.08(전일 1,325.58)",
                "개별: 얼타뷰티 +6%(실적·가이던스 상향), 센티널원 +10.5%(3분기 실적), 크로거 +4%·맥코믹 +3%(필수소비재), 프리덤홀딩스 -25%(SEC 사기 혐의)",
                "일정: 12/9 FOMC, 12/11 나스닥100 발표 예상, 12/15 앤트로픽 락업, 12/17 마이크론 실적·럿닉 상무장관 증언",
            ],
            "tips": "이 글은 공개된 시장 데이터와 보도를 정리한 정보 기록이며 특정 종목의 매매를 권하지 않습니다. 지수·주가는 2026년 12월 4일(미국 동부시간) 정규장 종가로 Yahoo Finance에서 확인했고, 장중 고저는 같은 날 범위입니다. 비트코인은 24시간 거래라 마감 시점(오후 5시 ET) 기준 값이며 거래소별로 차이가 있습니다. 등락률·수치는 매체에 따라 소수점이 다를 수 있습니다. 나스닥100 편입과 락업 일정은 보도와 상장 서류에 기반한 예상입니다. 고용·물가 지표는 미국 노동통계국(BLS)과 미시간대 발표 기준입니다.",
        },
        "en": {
            "title": "Nvidia -7.81%, Nasdaq -2.37%: the day Wall Street sold the money borrowed for AI (Dec 4 close)",
            "summary": "US stocks closed sharply lower on December 4: the S&P 500 fell 1.47% to 7,297.07, the Nasdaq 2.37% to 24,186.78 and the Dow 0.77% to 50,760.79. Nvidia dropped 7.81% to 138.81 after Semafor reported a likely delay to its 10-Q filing and the WSJ reported OpenAI is missing internal fourth-quarter revenue targets. The Philadelphia Semiconductor Index fell 6.40%, Broadcom 7.82%, AMD 8.02%, Oracle 9.44% (below $100, record CDS) and CoreWeave 12.23%. Microsoft fell 3.66%, Tesla 3.32% and Apple 0.28%. Anthropic rose 4.10% to 126.00 on a $5bn TeraWulf data-center bond and investment-grade expectations. November payrolls fell 6,000 versus a forecast 86,000 gain, unemployment was 4.0%, a December 9 quarter-point hike is 94% priced, and the 10-year yield was 5.022%. Bitcoin fell 15.21% to $44,729, below $50,000 for the first time in two years, while gold rose 1.31% to $3,820.10.",
            "description": EN,
            "tasteReview": [
                "12/4 close: S&P 500 7,297.07 (-108.90, -1.47%, intraday 7,269.20-7,372.14), Nasdaq 24,186.78 (-586.24, -2.37%, 24,063.13-24,531.22), Dow 50,760.79 (-396.08, -0.77%, 50,641.45-51,372.54), Russell 2000 2,772.90 (-0.21%), SOX 9,362.48 (-6.40%), VIX 21.67 (+17.39%)",
                "Week: S&P 500 and Dow marginally lower, Nasdaq +0.2%. AP noted more S&P 500 stocks rose than fell; the drop came from heavyweights",
                "Nvidia: 138.81 (-7.81%, range 136.51-141.18, volume 335m shares, 52-week 124.50-243.37, 43% below the high). Semafor reported a likely 10-Q delay; Nvidia normally files on earnings day. Kalshi: about a one-in-three chance Huang is out by March (20% before the hearing), 41% by July, 48% before 2028",
                "OpenAI: WSJ reported the company is missing internal Q4 revenue targets; Yahoo Finance put the annualized run rate at $50bn at end-November, flat versus two months earlier and 20% below internal guidance",
                "AI infrastructure: SOX -6.40%, SOXX -6%, AVGO 317.18 (-7.82%), AMD 451.14 (-8.02%), MU 727.08 (-4.47%), CRWV 47.94 (-12.23%), ORCL 97.52 (-9.44%, below $100, lowest since May 2023, record 5-year CDS)",
                "Big tech: MSFT 450.00 (-3.66%), TSLA 410.65 (-3.32%), GOOGL 285.39 (-2.17%), AMZN 254.52 (-1.65%), META 625.70 (-0.29%), AAPL 345.87 (-0.28%). Musk's Cybercab comment; Bill Gates letter to Congress urging AI preparation",
                "Anthropic: 126.00 (+4.10%, prior 121.04). FT: TeraWulf to raise $5bn in high-yield bonds for Kentucky data centers and power leased to Anthropic, built on an expected investment-grade rating. Nasdaq-100 announcement expected 12/11, effective 12/18; 303m share lockup on 12/15",
                "Jobs and rates: November payrolls -6,000 (consensus +86,000, October revised to 144,000), unemployment 4.0% (expected 4.1%), 10-year 5.022% (-5.4bp), 94% odds of a 25bp hike on 12/9, target range 3.75-4.00%, UMich 55.7 (consensus 52.5), 1-year inflation 3.5%, 5-year 3.2%",
                "Crypto and gold: BTC 44,729.58 (-15.21%, intraday 42,716.04-53,490.88, first sub-$50,000 since August 2024), gold Feb 3,820.10 (+1.31%), DXY 104.945 (-0.09%), WTI 83.07 (-1.53%), USD/KRW 1,318.08 (prior 1,325.58)",
                "Single names: Ulta +6% (beat and raise), SentinelOne +10.5% (Q3), Kroger +4% and McCormick +3% (staples), Freedom Holding -25% (SEC fraud charges)",
                "Calendar: 12/9 FOMC, 12/11 Nasdaq-100 announcement expected, 12/15 Anthropic lockup, 12/17 Micron earnings and Lutnick testimony",
            ],
            "tips": "This article summarizes public market data and reporting and is not investment advice. Index and stock prices are December 4, 2026 regular-session closes from Yahoo Finance; intraday ranges are for the same session. Bitcoin trades 24 hours, so its figure is as of the 5pm ET close and varies by exchange. Percentages and levels can differ slightly between outlets. Nasdaq-100 inclusion and lockup dates are expectations based on reporting and filings. Jobs and inflation data follow the BLS and University of Michigan releases.",
        },
        "ja": {
            "title": "エヌビディア -7.81%、ナスダック -2.37% — AIのために借りた金が先に売られた日(12月4日米国市場)",
            "summary": "12月4日の米国株はS&P500 7,297.07(-1.47%)、ナスダック24,186.78(-2.37%)、ダウ50,760.79(-0.77%)で引けた。エヌビディアは10-Q提出遅延の報道(Semafor)とオープンAIの第4四半期売上目標未達(WSJ)で7.81%安の138.81ドル。フィラデルフィア半導体指数は6.40%安、ブロードコム-7.82%、AMD-8.02%、オラクル-9.44%(100ドル割れ・CDS過去最高)、コアウィーブ-12.23%だった。マイクロソフト-3.66%、テスラ-3.32%、アップル-0.28%。一方アンソロピックはテラウルフの50億ドル債券と投資適格取得期待で4.10%高の126.00ドル。11月非農業雇用は6,000人減(予想8万6,000人増)、失業率4.0%、12月9日の25bp利上げ確率94%、10年債5.022%。ビットコインは15.21%安の44,729ドルで2年ぶりに5万ドルを割り、金は1.31%高の3,820.10ドルだった。",
            "description": JA,
            "tasteReview": [
                "12/4終値: S&P500 7,297.07(-108.90、-1.47%、日中7,269.20〜7,372.14)、ナスダック24,186.78(-586.24、-2.37%、24,063.13〜24,531.22)、ダウ50,760.79(-396.08、-0.77%、50,641.45〜51,372.54)、ラッセル2000 2,772.90(-0.21%)、SOX 9,362.48(-6.40%)、VIX 21.67(+17.39%)",
                "週間: S&P500とダウは小幅安、ナスダック+0.2%。APはS&P500で値上がり銘柄が値下がりより多かったと報道。指数下落は大型ハイテク集中によるもの",
                "エヌビディア: 138.81(-7.81%、日中136.51〜141.18、出来高3億3,496万株、52週124.50〜243.37、高値から43%下)。Semaforが10-Q提出遅延の可能性を報道、従来は決算発表当日に提出。Kalshiは3月までのCEO退任確率約3分の1(公聴会前20%)、7月41%、2028年前48%",
                "オープンAI: WSJが第4四半期の内部売上目標未達を報道、Yahoo Financeは11月末の年換算売上500億ドル・2か月前と同水準・内部ガイダンス比20%低いと伝えた",
                "AIインフラ: SOX -6.40%、SOXX -6%、AVGO 317.18(-7.82%)、AMD 451.14(-8.02%)、MU 727.08(-4.47%)、CRWV 47.94(-12.23%)、ORCL 97.52(-9.44%、100ドル割れ、2023年5月以来の安値、5年CDS過去最高)",
                "ビッグテック: MSFT 450.00(-3.66%)、TSLA 410.65(-3.32%)、GOOGL 285.39(-2.17%)、AMZN 254.52(-1.65%)、META 625.70(-0.29%)、AAPL 345.87(-0.28%)。マスク氏のサイバーキャブ発言、ビル・ゲイツ氏の議会書簡",
                "アンソロピック: 126.00(+4.10%、前日121.04)。FT報道でテラウルフが50億ドルのハイイールド債を発行しケンタッキーのデータセンターと電力設備を建設、アンソロピックへ賃貸。投資適格取得が前提。ナスダック100発表12/11・反映12/18想定、12/15に3億300万株のロックアップ解除",
                "雇用・金利: 11月非農業-6,000(予想+86,000、10月144,000へ修正)、失業率4.0%(予想4.1%)、10年債5.022%(-5.4bp)、12/9の25bp利上げ確率94%、政策金利3.75〜4.00%、ミシガン大55.7(予想52.5)、1年インフレ期待3.5%・5年3.2%",
                "暗号資産・金: BTC 44,729.58(-15.21%、日中42,716.04〜53,490.88、2024年8月以来の5万ドル割れ)、金2月限3,820.10(+1.31%)、ドル指数104.945(-0.09%)、WTI 83.07(-1.53%)、ウォン1,318.08(前日1,325.58)",
                "個別: ウルタビューティー+6%(好決算・ガイダンス引き上げ)、センチネルワン+10.5%、クローガー+4%・マコーミック+3%、フリーダムHD-25%(SEC詐欺告発)",
                "日程: 12/9 FOMC、12/11ナスダック100発表想定、12/15アンソロピックのロックアップ、12/17マイクロン決算・ラトニック商務長官証言",
            ],
            "tips": "本記事は公開された市場データと報道を整理した情報記録であり、個別銘柄の売買を推奨するものではありません。指数・株価は2026年12月4日の米国通常取引終値(Yahoo Finance)、日中高安は同日の範囲です。ビットコインは24時間取引のため米東部時間午後5時時点の値で、取引所により差があります。ナスダック100採用とロックアップ日程は報道・提出書類に基づく見通しです。雇用・物価はBLSとミシガン大学の発表に基づきます。",
        },
        "zh": {
            "title": "英伟达 -7.81%、纳指 -2.37% — 为AI借来的钱先被卖出的一天（12月4日美股收盘）",
            "summary": "12月4日美股收低：标普500跌1.47%至7,297.07，纳指跌2.37%至24,186.78，道指跌0.77%至50,760.79。英伟达因Semafor报道10-Q可能延迟提交、WSJ报道OpenAI第四季度内部营收目标未达，跌7.81%至138.81美元。费城半导体指数跌6.40%，博通-7.82%、AMD -8.02%、甲骨文-9.44%（跌破100美元、CDS创历史新高）、CoreWeave -12.23%。微软-3.66%、特斯拉-3.32%、苹果-0.28%。Anthropic因TeraWulf 50亿美元数据中心债券与投资级评级预期涨4.10%至126.00美元。11月非农减少6,000人（预期增加8.6万），失业率4.0%，12月9日加息25个基点概率94%，10年期收益率5.022%。比特币跌15.21%至44,729美元，两年来首次跌破5万；黄金涨1.31%至3,820.10美元。",
            "description": ZH,
            "tasteReview": [
                "12/4收盘：标普500 7,297.07（-108.90，-1.47%，盘中7,269.20至7,372.14）、纳指24,186.78（-586.24，-2.37%，24,063.13至24,531.22）、道指50,760.79（-396.08，-0.77%，50,641.45至51,372.54）、罗素2000 2,772.90（-0.21%）、费半9,362.48（-6.40%）、VIX 21.67（+17.39%）",
                "周线：标普500与道指小幅下跌，纳指+0.2%。美联社称标普500上涨个股多于下跌个股，指数下跌源于权重科技股",
                "英伟达：138.81（-7.81%，盘中136.51至141.18，成交3.35亿股，52周124.50至243.37，距高点-43%）。Semafor报道10-Q或延迟提交，打破以往财报当日提交惯例。Kalshi：3月前CEO离任概率约三分之一（听证前20%），7月41%，2028年前48%",
                "OpenAI：WSJ报道第四季度内部营收目标未达；雅虎财经称11月底年化营收约500亿美元，与两个月前持平，比内部指引低20%",
                "AI基础设施：费半-6.40%、SOXX -6%、AVGO 317.18（-7.82%）、AMD 451.14（-8.02%）、MU 727.08（-4.47%）、CRWV 47.94（-12.23%）、ORCL 97.52（-9.44%，跌破100美元，2023年5月以来最低，五年期CDS创新高）",
                "大型科技股：MSFT 450.00（-3.66%）、TSLA 410.65（-3.32%）、GOOGL 285.39（-2.17%）、AMZN 254.52（-1.65%）、META 625.70（-0.29%）、AAPL 345.87（-0.28%）。马斯克Cybercab言论、比尔·盖茨致信国会",
                "Anthropic：126.00（+4.10%，前一日121.04）。FT报道TeraWulf发行50亿美元高收益债，为肯塔基数据中心与电力设施融资并租给Anthropic，前提是即将获得投资级评级。纳指100公告预计12/11、12/18生效；12/15解禁3.03亿股",
                "就业与利率：11月非农-6,000（预期+86,000，10月下修至144,000）、失业率4.0%（预期4.1%）、10年期5.022%（-5.4bp）、12/9加息25个基点概率94%、目标区间3.75%至4.00%、密歇根大学55.7（预期52.5）、1年通胀预期3.5%、5年3.2%",
                "加密与黄金：BTC 44,729.58（-15.21%，盘中42,716.04至53,490.88，2024年8月以来首次跌破5万）、2月黄金3,820.10（+1.31%）、美元指数104.945（-0.09%）、WTI 83.07（-1.53%）、美元兑韩元1,318.08（前一日1,325.58）",
                "个股：Ulta +6%（业绩超预期并上调指引）、SentinelOne +10.5%、克罗格+4%、味好美+3%、Freedom Holding -25%（SEC欺诈指控）",
                "日程：12/9 FOMC、12/11纳指100公告预期、12/15 Anthropic解禁、12/17美光财报与卢特尼克作证",
            ],
            "tips": "本文整理公开市场数据与报道，不构成任何个股买卖建议。指数与股价为2026年12月4日常规交易收盘（Yahoo Finance），盘中高低为同日区间。比特币24小时交易，数值为美东时间下午5时，因交易所而异。纳指100纳入与解禁日期为基于报道与文件的预期。就业与通胀数据依据BLS与密歇根大学发布。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
