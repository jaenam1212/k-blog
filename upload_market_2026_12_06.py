#!/usr/bin/env python3
"""트랙1 — 2026-12-06(일) 주간 미국 증시·AI 빅테크 결산 & 다음 주 관전 포인트 (4개국어).

실측 근거 (2026-12-06 08:2x KST, Yahoo Finance 일별 종가 / CNBC·Reuters·AP·WSJ·FT·연합뉴스 보도)
 - 12/4 종가: S&P 500 7,297.07(-1.47%) · 나스닥 24,186.78(-2.37%) · 다우 50,760.79(-0.77%)
   러셀2000 2,772.90(-0.21%) · SOX 9,362.48(-6.40%) · VIX 21.67(+17.39%)
 - 주간(11/27→12/4): S&P -0.01% · 나스닥 +0.24% · 다우 -0.03% · SOX +1.91% · VIX 23.81→21.67
   NVDA -7.76% · MSFT -8.69% · AAPL -3.53% · GOOGL +3.79% · AMZN +0.16% · META -0.52%
   TSLA +2.66% · MU +12.38% · AMD +6.26% · ORCL -8.97% · CRWV +8.58% · ANT +37.14%
 - NVDA Form 12b-25(12/4): 11/8 이사회 독립 조사, ICFR 중요 취약점, 대만 수출 재검토, 10-Q 기한 12/9
 - MSFT: 2020년 3월 이후 최악 주간(-8.69%), 시총 -$320B, 11/4 대비 -19.0%, Outlook 장애 1~2%p,
   상업용 RPO $677B(+73%), 2분기 Capex $50B 초과 예상, OpenAI 연환산 매출 약 $50B(내부 목표 -20%)
 - ANT: 12/4 $126.00(+4.10%, 사상 최고 종가), 나스닥100 Fast Entry 12/21 적용(전체 명단 12/11),
   JPMorgan 패시브 매수 약 $12.7B, 12/15 락업 3.03억 주, 시총 약 $1.6T
 - BTC: 12/5 토요일 저점 $40,833, 현재 $42,73x, 11/4 대비 -50%, 사상 최고 대비 -66%,
   ETF 13거래일 순유출 $52.4억, 실현손실 $50억(12/4), 청산 $36.2억, F&G 8
 - 한국: 코스피 12/4 5,241.55(-5.01%), 코스닥 711.39(-5.92%), 양 시장 매도 사이드카,
   주간 코스피 +6.63%(4,915.68→5,241.55)
 - 이미지: 데이터 카드 8장(1200×1600, 로컬 PIL), AI 생성 0장.
"""
from brand_bf_common import publish

SLUG = "us-week-wrap-december-2026-nvidia-10q-deadline-msft-worst-week-bitcoin-weekend-crash-2026-12-06"
P = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object/public/post-images/"
C = P + "mk-1206-cover.jpg"
G1 = P + "mk-1206-scoreboard.jpg"
G2 = P + "mk-1206-nvidia.jpg"
G3 = P + "mk-1206-msft.jpg"
G4 = P + "mk-1206-aiinfra.jpg"
G5 = P + "mk-1206-ant.jpg"
G6 = P + "mk-1206-bitcoin.jpg"
G7 = P + "mk-1206-week.jpg"

KO = """12월 첫 주 미국 증시는 지수만 보면 아무 일도 없었다. S&P 500은 11월 27일 7,297.49에서 12월 4일 7,297.07로 0.01% 내렸고, 다우는 0.03% 빠졌으며, 나스닥은 0.24% 올랐다. 그런데 그 안에서 마이크로소프트는 8.69%, 엔비디아는 7.76% 빠졌고, 마이크론은 12.38%, 앤트로픽은 37.14% 올랐다. 지수가 제자리인 동안 두 종목에서 6,000억 달러 가까운 시가총액이 사라졌다.

1. 금요일에 한 주가 지워졌다
12월 4일 하루에 S&P 500은 1.47%, 나스닥은 2.37%, 다우는 0.77% 내렸다. 필라델피아 반도체지수는 6.40% 급락했고, VIX는 21.67로 17.39% 뛰었다. 주간으로는 반도체지수가 오히려 1.91% 올랐다는 점이 이 시장의 성격을 말해준다. 12월 1일부터 3일까지 사흘간 오른 것이 금요일 하루에 대부분 반납됐다.

같은 날 AP는 S&P 500에서 오른 종목이 내린 종목보다 많았다고 전했다. 지수가 1.47% 빠진 것은 무게가 큰 기술주가 함께 밀렸기 때문이다. 러셀2000은 0.21% 내리는 데 그쳤다. 지수는 AI가 끌고 갔지만, 시장 전체가 무너진 것은 아니었다.

2. 엔비디아: 10-Q 지연은 '서류 문제'가 아니었다
12월 4일 엔비디아는 138.81달러로 7.81% 내렸다. 주간으로는 7.76% 하락이다. 시가총액 감소는 약 2,900억 달러. 52주 최고 243.37달러에서 43% 내려온 자리다.

방아쇠는 12월 4일 증권거래위원회(SEC)에 제출된 지연 사유서(Form 12b-25)였다. 회사는 11월 8일 이사회가 젠슨 황 최고경영자와 전 메가스피드 임원의 관계를 독립 조사하기 시작했다고 적었다. 조사 범위에는 황 CEO와 임직원의 관계, 전 임원 아제이 푸리와 슈퍼마이크로 전 영업 책임자의 관계, 수출 통제 규정 위반 여부가 포함됐다.

더 무거운 것은 회계 쪽이다. 엔비디아는 내부회계관리제도(ICFR)에서 중요한 취약점을 확인했다고 밝혔다. "경영진이 적절한 톤 앳 더 톱(기업문화의 기준)을 세우지 못했다"는 문구도 그대로 들어갔다. 2026 회계연도 10-K에 대한 경영진의 내부통제 평가와 프라이스워터하우스쿠퍼스(PwC)의 감사보고서 일부는 더 이상 신뢰할 수 없다고도 했다.

12월 9일이 마지막 기한이다. 미국 규정상 10-Q는 분기 종료 후 40일 안에 내야 하고, 지연 사유서를 내면 5일을 더 받는다. 이 기한을 넘기면 '정시 제출'로 간주되지 않는다. 2006년 9월 이후 첫 지연이고, 11월 한 달 주가는 25% 빠져 2022년 이후 가장 나쁜 달이었다.

3. 마이크로소프트: 2020년 3월 이후 최악의 한 주
마이크로소프트는 450.00달러로 마감하며 주간 8.69% 내렸다. 종가 기준으로 2020년 3월 이후 가장 나쁜 한 주다. 시가총액 약 3,200억 달러가 빠졌고, 11월 4일 사상 최고 종가(555.80달러) 대비 19.0% 낮은 자리다.

악재는 두 개였다. 첫째, 11월 마이크로소프트 365 아웃룩 장애다. 회사는 보상 크레딧 때문에 이번 분기 M365 상업용 클라우드 성장률이 1~2%포인트 깎이고 매출 약 5억 달러가 줄 수 있다고 설명했다. 둘째, 오픈AI다. 11월 말 연환산 매출 약 500억 달러는 두 달 전과 비슷하고 내부 목표보다 20% 낮다. 마이크로소프트는 오픈AI 지분 약 27%와 2,500억 달러 규모의 Azure 계약을 함께 들고 있다.

반대 재료도 있다. 상업용 수주잔고(RPO)는 73% 늘어 6,770억 달러다. 1분기 매출은 19% 늘어 923억 달러, Azure는 48% 성장했다. 문제는 속도다. 2분기 설비투자는 500억 달러를 넘을 예정인데, 1분기 잉여현금흐름은 186억 달러로 줄었다. 투자은행 평균 목표가는 636달러로 현재가 대비 41% 위에 있다. 시장과 월가의 시각이 이만큼 벌어진 것도 드문 일이다.

4. AI 인프라는 팔리고, 메모리는 사졌다
금요일 낙폭은 AI에 돈을 빌려 쓰는 쪽에서 컸다. 오라클이 97.52달러로 9.44% 빠지며 100달러를 잃었고, 2023년 5월 이후 가장 낮은 자리로 갔다. 5년 신용부도스와프(CDS)는 사상 최고를 새로 썼다. 네오클라우드 코어위브는 12.23% 밀렸고, AMD -8.02%, 브로드컴 -7.82%, 마이크론 -4.47%였다.

그런데 주간으로 보면 반대다. 마이크론은 12.38%, AMD는 6.26%, 코어위브는 8.58% 올랐다. 금요일 하루의 급락이 사흘간의 상승을 깎아낸 모양이다. 논리는 이렇다. AI 모델 회사의 매출이 둔화되면 데이터센터 투자가 줄고, 그 돈으로 사던 칩과 메모리 수요가 흔들린다. 다만 메모리 가격 자체는 아직 꺾이지 않았다는 것이 이번 주 가격이 보여준 차이다.

12월 9일 브로드콤이 4분기 실적을 낸다. 시장 예상은 매출 348억 달러(전년 대비 93% 증가), 주당순이익 3.82달러다. AI 인프라 수요가 실제 숫자로 확인되는 첫 관문이다.

5. 앤트로픽: 사상 최고 종가 126달러, 편입은 12월 21일
앤트로픽은 126.00달러로 4.10% 올랐다. 11월 19일 상장 이후 가장 높은 종가다. 장중 126.94달러까지 갔고, 11월 25일 저점 73.85달러에서 두 배 가까이 올라왔다. 주간 상승률은 37.14%, 시가총액은 약 1조 6,000억 달러다.

재료는 나스닥100 편입이다. 나스닥은 12월 3일 장 마감 후 앤트로픽이 12월 21일 개장 전부터 나스닥100 구성종목이 된다고 발표했다. 신규 상장사가 15거래일 만에 들어가는 '패스트 엔트리(Fast Entry)' 경로다. 전체 편입·편출 명단은 12월 11일 장 마감 후 나온다.

수급 효과는 크다. 나스닥100을 추종하는 상품이 200개가 넘고 운용자산이 8,000억 달러를 웃돈다. JP모건은 지수 추종 자금이 사야 할 앤트로픽 물량을 약 127억 달러로 추정했다. 다만 유통주식(플로트)이 적어 같은 금액이 가격을 더 크게 밀어올릴 수 있다.

반대편 일정도 같은 달에 있다. 12월 15일 1차 락업 3억300만 주가 풀린다. 지수 편입을 앞두고 사야 하는 돈과, 팔 수 있게 되는 물량이 같은 달에 겹쳐 있다. 회사는 아직 다음 실적 발표일도 공개하지 않았다.

6. 비트코인: 주말에 한 번 더 무너졌다
비트코인은 주말에 추가로 밀렸다. 12월 5일(토) 장중 40,833달러까지 내려 2024년 1월 이후 가장 낮은 가격을 기록했고, 12월 6일 오전 현재 42,700달러대에서 거래되고 있다. 11월 4일 대비 약 50%, 2025년 10월 6일 사상 최고가 126,200달러 대비 약 66% 낮은 수준이다.

방아쇠는 암호기술에 대한 공포였다. 12월 2일 미국 국가안보국(NSA)과 사이버보안청(CISA) 등이 포스트퀀텀 암호로의 전환을 서두르라는 공동 성명을 냈고, AI가 암호를 깰 수 있다는 우려가 퍼졌다. 12월 3일 비트코인 핵심 개발자 9명은 "포스트퀀텀 서명을 최우선 과제로 삼겠다"는 성명을 냈다. 2027년 1월 말까지 제안서 초안을 내겠다는 계획이다.

수급은 더 나쁘다. 미국 현물 비트코인 ETF는 11월 17일부터 12월 4일까지 13거래일 동안 52억 4,000만 달러 순유출을 기록했다. 12월 4일 하루에만 5억 3,570만 달러가 빠졌고, 그중 5억 2,840만 달러가 블랙록 IBIT에서 나왔다. 온체인 분석업체 글래스노드는 12월 4일 실현손실이 50억 달러로 사상 최대라고 집계했다. 코인글래스 기준 24시간 청산은 36억 2,000만 달러, 약 50만 계정이 강제 청산됐다. 공포·탐욕 지수는 8로 '극단적 공포' 구간이다.

스탠다드차타드는 2027년 비트코인 전망을 20만 달러에서 10만 달러로 반값으로 낮췄다. 이유로 든 것은 AI·양자컴퓨팅 리스크와, 분산 구조라 업그레이드 합의가 느리다는 점이다.

7. 한국 증시: 금요일 -5%, 그래도 한 주는 +6.63%
한국 시장은 이 흐름을 하루 먼저, 더 세게 맞았다. 12월 4일 코스피는 276.72포인트(5.01%) 내린 5,241.55로 마감했다. 장중 5,682.55까지 올랐다가 오후에 방향을 바꿔 5,226.87까지 밀렸다. 하루 변동 폭이 455포인트였다. 코스닥은 5.92% 내린 711.39로 마감했고, 오후 2시 13분 코스닥, 2시 43분 유가증권시장에 매도 사이드카가 잇따라 발동됐다.

외국인은 유가증권시장에서 9,330억원을 순매도했다(연합뉴스 집계). 한국경제는 1조 3,462억원으로 집계했다. 삼성전자는 6.07% 내린 188,800원, SK하이닉스는 6.28% 내린 1,253,000원이었다.

그런데 주간으로 보면 코스피는 11월 27일 4,915.68에서 12월 4일 5,241.55로 6.63% 올랐다. 12월 1~3일의 급등이 금요일 급락을 상쇄하고 남았다. 원·달러 환율은 1,322.7원이었다.

다음 주 한국 시장에는 두 가지가 겹친다. 12월 9일 미국 FOMC 결과가 10일 아침 국내장에 반영되고, 12월 10일은 선물·옵션 동시만기일(네 마녀의 날)이다. 여기에 미국 정부 임시예산이 12월 11일 종료된다.

8. 다음 주: FOMC·CPI·엔비디아 10-Q가 같은 주에
12월 7일(월) 소비자신용이 나오고, 미국 주식의 23시간 거래(23/5)가 12월 6일 일요일 오후 9시(미 동부시간)부터 시작된다.
12월 8일(화) 룰루레몬·오토존·시놉시스 실적.
12월 9일(수) 연방공개시장위원회(FOMC)가 기준금리를 25bp 올려 4.00~4.25%로 맞출 것으로 94% 반영돼 있다. 점도표와 케빈 워시 의장 기자회견이 함께 나온다. 같은 날 엔비디아 10-Q 기한, 브로드컴·어도비 실적이 겹친다.
12월 10일(목) 11월 소비자물가지수(CPI)가 나온다. 시장 예상은 전월 대비 -0.1%, 전년 대비 3.7%다. 코스트코 실적도 같은 날이다.
12월 11일(금) 미 정부 임시예산이 끝나고, 나스닥100 정기변경 전체 명단이 장 마감 후 발표된다.
12월 15일(화) 앤트로픽 락업 3억300만 주가 풀리고, 12월 17일(목) 마이크론 실적이 분기 실적 시즌을 마무리한다.

한 줄로 정리하면 이렇다. 이번 주 시장은 'AI의 실적'이 아니라 'AI의 자금과 통제'를 다시 값 매겼다. 엔비디아는 서류가, 오라클은 부채가, 마이크로소프트는 고객의 성장이 흔들렸다. 반대로 앤트로픽은 지수 편입이라는 기계적 매수로, 마이크론은 아직 꺾이지 않은 메모리 가격으로 올랐다. 다음 주는 12월 9일 하루에 그 답의 절반이 나온다.
"""

EN = """The first week of December looked like nothing happened, if you only watched the index. The S&P 500 slipped 0.01% from 7,297.49 on November 27 to 7,297.07 on December 4, the Dow lost 0.03% and the Nasdaq gained 0.24%. Underneath, Microsoft fell 8.69% and Nvidia 7.76%, while Micron rose 12.38% and Anthropic 37.14%. Roughly $600 billion of market value moved out of two companies while the index stood still.

1. Friday erased the week
On December 4 alone the S&P 500 fell 1.47%, the Nasdaq 2.37% and the Dow 0.77%. The Philadelphia Semiconductor Index dropped 6.40% and the VIX jumped 17.39% to 21.67. For the week, the semiconductor index was still up 1.91%, which says a lot about this market: three days of gains from December 1 to 3 were handed back in one session.

The Associated Press noted that more S&P 500 stocks rose than fell that day. The index fell 1.47% because the heaviest weights fell together; the Russell 2000 lost only 0.21%. AI dragged the benchmark, not the whole market.

2. Nvidia: the delayed 10-Q was not a paperwork problem
Nvidia closed at 138.81, down 7.81% on the day and 7.76% on the week, shedding about $290 billion in market value. The stock sits 43% below its 52-week high of 243.37.

The trigger was the Form 12b-25 Nvidia filed with the SEC on December 4. The company disclosed that its board began an independent investigation on November 8 into CEO Jensen Huang's relationship with a former Megaspeed executive. The probe also covers Huang's relationships with employees, a relationship between former executive Ajay Puri and a former Super Micro sales leader, and possible violations of export control rules.

The accounting disclosure is heavier. Nvidia identified material weaknesses in its internal control over financial reporting, including that senior management "failed to set an appropriate tone at the top." It also said management's conclusion on internal controls in the fiscal 2026 10-K and the related part of PricewaterhouseCoopers' audit report should no longer be relied upon.

December 9 is the last day. US rules require a 10-Q within 40 days of quarter-end, and a late-filing notice buys five more days. Miss that and the report is no longer treated as timely. It is Nvidia's first late filing since September 2006, and November's 25% decline was its worst month since 2022.

3. Microsoft: worst week since March 2020
Microsoft closed at 450.00, down 8.69% on the week - its worst weekly close since March 2020. About $320 billion of market value disappeared, and the stock is 19.0% below its November 4 record close of 555.80.

Two things landed in the same week. First, the November Microsoft 365 Outlook outage: the company said customer credits will cut 1 to 2 percentage points from M365 commercial cloud growth this quarter and reduce revenue by close to $500 million. Second, OpenAI: its annualized revenue at the end of November was about $50 billion, roughly flat against two months earlier and 20% below internal targets. Microsoft holds about 27% of OpenAI alongside a $250 billion Azure commitment from the company.

There is a bull case too. Commercial remaining performance obligation rose 73% to $677 billion. Fiscal first-quarter revenue grew 19% to $92.3 billion and Azure grew 48%. The issue is pace: capital spending is expected to exceed $50 billion in the December quarter, while first-quarter free cash flow fell to $18.6 billion. The average analyst target is $636, about 41% above the current price - an unusually wide gap for a company this closely followed.

4. AI infrastructure was sold, memory was bought
Friday's damage concentrated on the companies that borrow to build AI. Oracle fell 9.44% to 97.52, losing the $100 level and touching its lowest since May 2023; its five-year credit default swap hit a record. CoreWeave dropped 12.23%, AMD 8.02%, Broadcom 7.82% and Micron 4.47%.

The week tells the opposite story. Micron rose 12.38%, AMD 6.26% and CoreWeave 8.58%. The logic: if AI model companies miss revenue targets, data-center spending slows and demand for the chips and memory bought with that money wobbles. What this week's prices show is that memory pricing itself has not yet turned.

Broadcom reports fiscal fourth-quarter results on December 9. Consensus is revenue of about $34.8 billion, up 93%, and earnings of $3.82 per share. It is the first hard test of whether AI infrastructure demand shows up in the numbers.

5. Anthropic: record close at $126, index entry on December 21
Anthropic rose 4.10% to 126.00, its highest close since listing on November 19. It traded as high as 126.94 intraday and is nearly double its November 25 low of 73.85. The stock gained 37.14% for the week, putting its market value near $1.6 trillion.

The catalyst was Nasdaq-100 inclusion. After the close on December 3, Nasdaq said Anthropic will join the index before the market opens on December 21 under its Fast Entry rules for large new listings, which can qualify after as few as 15 trading days. The full list of additions and deletions comes after the close on December 11.

The flow effect is large. More than 200 products track the Nasdaq-100 with over $800 billion in assets. J.P. Morgan estimated index funds will need to buy about $12.7 billion of Anthropic stock. A small public float means the same dollars can move the price further.

The other calendar item sits in the same month: a first lockup covering 303 million shares expires on December 15. Money that must buy before inclusion and shares that become sellable arrive in the same month. The company has not yet announced its next earnings date.

6. Bitcoin: one more leg down over the weekend
Bitcoin fell further over the weekend. It traded as low as $40,833 on Saturday, December 5, its lowest since January 2024, and was around $42,700 on the morning of December 6. That is about 50% below its November 4 level and about 66% below the October 6, 2025 record of $126,200.

The trigger was a scare about cryptography. On December 2 the US National Security Agency, CISA and the Office of the National Cyber Director issued a joint statement urging a faster move to post-quantum cryptography, and fears spread that AI advances could break the math protecting wallets. On December 3, nine core Bitcoin developers said post-quantum signatures are now their top priority, targeting draft proposals by the end of January 2027.

Flows are worse. US spot bitcoin ETFs saw $5.24 billion of net outflows over the 13 trading days from November 17 to December 4. Friday alone lost $535.7 million, of which $528.4 million came from BlackRock's IBIT. Glassnode put Friday's realized losses at $5 billion, a record. CoinGlass counted $3.62 billion of liquidations in 24 hours, hitting about 500,000 accounts. The Fear and Greed Index sits at 8, or extreme fear.

Standard Chartered halved its 2027 bitcoin forecast to $100,000 from $200,000, citing AI and quantum computing risks and the difficulty of coordinating an upgrade in a decentralized network.

7. Korea: -5% on Friday, still +6.63% for the week
Korea took the same shock a day earlier and harder. The KOSPI closed at 5,241.55 on December 4, down 276.72 points or 5.01%, after trading as high as 5,682.55 and then sliding to 5,226.87. The intraday range was 455 points. The Kosdaq fell 5.92% to 711.39, and sell-side sidecars triggered on both markets in the afternoon.

Foreign investors sold a net 933 billion won on the main board, according to Yonhap; the Korea Economic Daily put the figure at 1.35 trillion won. Samsung Electronics fell 6.07% to 188,800 won and SK Hynix 6.28% to 1,253,000 won.

For the week, though, the KOSPI rose 6.63% from 4,915.68 on November 27. The rally of December 1 to 3 more than covered Friday's drop. The dollar-won rate was 1,322.7.

Two things stack up for Korea next week. The December 9 FOMC outcome reaches the local market on the morning of December 10, which is also the December futures and options expiry, Korea's quad witching. And the US government funding deadline falls on December 11.

8. Next week: FOMC, CPI and Nvidia's 10-Q in five days
December 7: October consumer credit; 23-hour US stock trading (23/5) begins at 9 p.m. ET on Sunday, December 6.
December 8: earnings from Lululemon, AutoZone and Synopsys.
December 9: the FOMC is 94% priced to raise rates 25bp to 4.00-4.25%, with the dot plot and Chair Kevin Warsh's press conference. Same day: Nvidia's 10-Q deadline, and results from Broadcom and Adobe.
December 10: November CPI, expected at -0.1% month on month and 3.7% year on year, plus Costco earnings.
December 11: the US government funding deadline and Nasdaq's full annual reconstitution list after the close.
December 15: Anthropic's 303 million share lockup expires. December 17: Micron closes out the earnings season.

In one line: this week the market repriced not AI earnings but AI funding and controls. Nvidia's paperwork, Oracle's debt and Microsoft's biggest customer all wobbled. Anthropic rose on mechanical index buying, and Micron on memory prices that have not yet turned. Half of that answer arrives on December 9.
"""

JA = """12月最初の週の米国株は、指数だけを見れば何も起きていないように見えた。S&P500は11月27日の7,297.49から12月4日には7,297.07へ0.01%下げ、ダウは0.03%安、ナスダックは0.24%高だった。ところが中身では、マイクロソフトが8.69%、エヌビディアが7.76%下落し、マイクロンは12.38%、アンソロピックは37.14%上昇した。指数が横ばいの間に、2銘柄から約6,000億ドルの時価総額が消えた。

1. 金曜日に一週間分が消えた
12月4日だけでS&P500は1.47%、ナスダックは2.37%、ダウは0.77%下げた。フィラデルフィア半導体指数は6.40%急落し、VIXは17.39%高の21.67。週間では半導体指数が1.91%高だったという事実が、この市場の性格を物語る。12月1日から3日までの3日分の上昇が、金曜の1日でほぼ返上された。

AP通信は同日、S&P500で値上がり銘柄が値下がりより多かったと伝えた。指数が1.47%下げたのは、時価総額の大きいハイテクがそろって売られたためだ。ラッセル2000の下落は0.21%にとどまった。指数をAIが押し下げたのであって、市場全体が崩れたわけではない。

2. エヌビディア：10-Qの遅延は「書類の問題」ではなかった
エヌビディアは138.81ドルで7.81%安。週間では7.76%安、時価総額の減少は約2,900億ドル。52週高値243.37ドルから43%下の水準だ。

引き金は12月4日に米証券取引委員会（SEC）へ提出された遅延通知書（Form 12b-25）だった。同社は11月8日、取締役会がジェンセン・フアンCEOとメガスピード元幹部との関係について独立調査を始めたと開示した。調査対象には、フアンCEOと従業員との関係、元幹部アジェイ・プリとスーパーマイクロ元営業責任者との関係、輸出管理規則違反の可能性も含まれる。

重いのは会計の部分だ。エヌビディアは財務報告に関する内部統制（ICFR）に重要な欠陥を確認し、「経営陣が適切なトーン・アット・ザ・トップを確立できなかった」と明記した。2026年度10-Kにおける経営陣の内部統制評価と、PwCの監査報告書の該当部分も信頼できないとした。

12月9日が最後の期限だ。米国の規則では10-Qは四半期終了後40日以内に提出し、遅延通知で5日間の延長が認められる。これを過ぎると「適時提出」とはみなされない。2006年9月以来の遅延であり、11月の株価は25%下落して2022年以来の悪い月になった。

3. マイクロソフト：2020年3月以来の最悪の週
マイクロソフトは450.00ドルで引け、週間8.69%安。終値ベースで2020年3月以来の悪い週だ。時価総額は約3,200億ドル減り、11月4日の最高値終値（555.80ドル）から19.0%低い。

悪材料は同じ週に二つ重なった。一つは11月のMicrosoft 365 Outlook障害。同社は補償クレジットにより今四半期のM365商用クラウド成長率が1〜2ポイント下がり、売上が約5億ドル減る可能性があると説明した。もう一つはOpenAIだ。11月末の年換算売上は約500億ドルで2か月前とほぼ同じ、内部目標を20%下回る。マイクロソフトはOpenAI株約27%と2,500億ドル規模のAzure契約を同時に抱える。

強気材料もある。商用受注残（RPO）は73%増の6,770億ドル。第1四半期売上は19%増の923億ドル、Azureは48%成長した。問題はスピードだ。第2四半期の設備投資は500億ドル超の見込みで、第1四半期のフリーキャッシュフローは186億ドルに減った。アナリスト平均目標株価は636ドルで現在値より41%高い。これほど注目される企業としては異例の開きだ。

4. AIインフラは売られ、メモリは買われた
金曜の下げはAIのために借金する側に集中した。オラクルは9.44%安の97.52ドルで100ドルを割れ、2023年5月以来の安値。5年クレジット・デフォルト・スワップ（CDS）は過去最高を更新した。ネオクラウドのコアウィーブは12.23%安、AMDは8.02%安、ブロードコムは7.82%安、マイクロンは4.47%安だった。

しかし週間では逆だ。マイクロンは12.38%、AMDは6.26%、コアウィーブは8.58%上昇した。金曜1日の急落が3日分の上昇を削った形だ。論理はこうだ。AIモデル企業の売上が鈍ればデータセンター投資が減り、その資金で買っていたチップやメモリの需要が揺らぐ。ただしメモリ価格そのものはまだ折れていない、というのが今週の値動きの答えだ。

12月9日にはブロードコムが第4四半期決算を発表する。市場予想は売上348億ドル（前年比93%増）、1株利益3.82ドル。AIインフラ需要が数字で確認できる最初の関門だ。

5. アンソロピック：最高値終値126ドル、採用は12月21日
アンソロピックは4.10%高の126.00ドル。11月19日の上場以来最も高い終値だ。日中は126.94ドルまで上げ、11月25日の安値73.85ドルからほぼ2倍。週間上昇率は37.14%、時価総額は約1兆6,000億ドル。

材料はナスダック100への採用だ。ナスダックは12月3日の取引終了後、アンソロピックが12月21日の取引開始前からナスダック100の構成銘柄になると発表した。新規上場企業が最短15取引日で入れる「ファスト・エントリー」の枠組みだ。追加・削除の全リストは12月11日の取引終了後に出る。

資金流入の効果は大きい。ナスダック100を追随する商品は200本超、運用資産は8,000億ドルを超える。JPモルガンは指数追随資金が買う必要のあるアンソロピック株を約127億ドルと試算した。流通株式が少ないため、同じ金額でも価格をより大きく動かし得る。

同じ月に逆向きの予定もある。12月15日に最初のロックアップ、3億300万株が解除される。採用前に買わなければならない資金と、売れるようになる株が同じ月に重なる。次の決算発表日はまだ公表されていない。

6. ビットコイン：週末にもう一段下げた
ビットコインは週末にさらに下げた。12月5日（土）の日中に40,833ドルまで下落し、2024年1月以来の安値をつけた。12月6日朝は42,700ドル台。11月4日比で約50%安、2025年10月6日の最高値126,200ドル比で約66%安だ。

引き金は暗号技術への不安だった。12月2日、米国家安全保障局（NSA）とサイバーセキュリティ・インフラ安全保障局（CISA）などがポスト量子暗号への移行を急ぐよう共同声明を出し、AIが暗号を破り得るとの懸念が広がった。12月3日にはビットコインの中核開発者9人が「ポスト量子署名を最優先課題とする」と表明し、2027年1月末までに提案の草案をまとめる方針を示した。

需給はさらに悪い。米国の現物ビットコインETFは11月17日から12月4日までの13取引日で52億4,000万ドルの純流出。12月4日だけで5億3,570万ドルが流出し、うち5億2,840万ドルがブラックロックのIBITだった。オンチェーン分析のグラスノードは12月4日の実現損失を50億ドルと集計し、過去最大とした。コイングラスによると24時間の清算は36億2,000万ドル、約50万口座が強制決済された。恐怖・強欲指数は8で「極度の恐怖」だ。

スタンダードチャータードは2027年のビットコイン見通しを20万ドルから10万ドルへ半減させた。理由としてAI・量子コンピューティングのリスクと、分散型ゆえにアップグレードの合意に時間がかかる点を挙げた。

7. 韓国：金曜は-5%、それでも週間は+6.63%
韓国市場は同じ衝撃を一日早く、より強く受けた。12月4日のコスピは276.72ポイント（5.01%）安の5,241.55で引けた。日中は5,682.55まで上げたが午後に反転し、5,226.87まで下げた。一日の変動幅は455ポイント。コスダックは5.92%安の711.39で、午後に両市場で売りサイドカーが発動した。

外国人は有価証券市場で9,330億ウォンを純売りした（聯合ニュース集計）。韓国経済新聞は1兆3,462億ウォンと集計した。サムスン電子は6.07%安の188,800ウォン、SKハイニックスは6.28%安の1,253,000ウォンだった。

それでも週間ではコスピは11月27日の4,915.68から12月4日の5,241.55へ6.63%上昇した。12月1〜3日の急騰が金曜の急落を上回った。ドル・ウォンは1,322.7ウォン。

来週の韓国市場には二つが重なる。12月9日のFOMC結果が10日朝の国内市場に反映され、12月10日は先物・オプション同時満期日（四つの魔女の日）。さらに米政府の暫定予算が12月11日に切れる。

8. 来週：FOMC・CPI・エヌビディア10-Qが同じ週に
12月7日：10月の消費者信用。米国株の23時間取引（23/5）が12月6日午後9時（米東部時間）に始まる。
12月8日：ルルレモン、オートゾーン、シノプシスの決算。
12月9日：FOMCが25bp利上げで4.00〜4.25%へ誘導すると94%織り込み。ドットプロットとケビン・ウォーシュ議長の会見も出る。同じ日にエヌビディアの10-Q期限、ブロードコムとアドビの決算が重なる。
12月10日：11月CPI（前月比-0.1%、前年比3.7%予想）とコストコ決算。
12月11日：米政府の暫定予算期限、ナスダック100の定期見直し全リストが取引終了後に発表。
12月15日：アンソロピックの3億300万株ロックアップ解除。12月17日：マイクロンの決算で決算シーズンが終わる。

一行でまとめるとこうだ。今週市場が値付けし直したのは「AIの業績」ではなく「AIの資金調達と統制」だった。エヌビディアは書類、オラクルは負債、マイクロソフトは最大顧客の成長が揺らいだ。逆にアンソロピックは指数採用による機械的な買いで、マイクロンはまだ折れていないメモリ価格で上がった。その答えの半分は12月9日に出る。
"""

ZH = """12月第一周的美股，只看指数像是什么都没发生。标普500从11月27日的7,297.49跌到12月4日的7,297.07，跌幅0.01%，道指跌0.03%，纳指涨0.24%。但内部却截然相反：微软跌8.69%、英伟达跌7.76%，美光涨12.38%、Anthropic涨37.14%。指数原地不动的一周里，两家公司蒸发了约6,000亿美元市值。

1. 一天抹掉了一周的涨幅
仅12月4日一天，标普500跌1.47%、纳指跌2.37%、道指跌0.77%。费城半导体指数暴跌6.40%，VIX涨17.39%至21.67。但按周计算，半导体指数仍上涨1.91%——12月1日至3日的三天涨幅，被周五一天几乎全部吐回。

美联社指出，当天标普500上涨个股多于下跌个股。指数跌1.47%是因为权重最大的科技股同时下跌，罗素2000仅跌0.21%。是AI拖累了指数，而不是整个市场崩了。

2. 英伟达：10-Q延迟不是“文件问题”
英伟达收于138.81美元，跌7.81%，周跌7.76%，市值蒸发约2,900亿美元。股价较52周高点243.37美元低43%。

导火索是12月4日提交给美国证交会（SEC）的延迟申报通知（Form 12b-25）。公司披露，董事会自11月8日起对首席执行官黄仁勋与前Megaspeed高管的关系启动独立调查。调查范围还包括黄仁勋与员工的关系、前高管Ajay Puri与超微电脑前销售负责人的关系，以及是否违反出口管制规定。

更重的是会计部分。英伟达认定财务报告内部控制（ICFR）存在重大缺陷，并写明“管理层未能建立恰当的基调（tone at the top）”。公司还表示，2026财年10-K中管理层对内部控制的结论以及普华永道审计报告的相关部分不再可信。

12月9日是最后期限。美国规则要求10-Q在季度结束后40天内提交，提交延迟通知可再获5天。逾期就不再被视为“按时提交”。这是英伟达自2006年9月以来首次延迟，11月股价跌25%，为2022年以来最差月份。

3. 微软：2020年3月以来最差的一周
微软收于450.00美元，周跌8.69%，为2020年3月以来最差的周收盘。市值蒸发约3,200亿美元，较11月4日历史最高收盘价555.80美元低19.0%。

两个利空在同一周落地。其一是11月的Microsoft 365 Outlook故障：公司表示补偿额度将使本季度M365商用云增速减少1至2个百分点，营收减少近5亿美元。其二是OpenAI：11月底年化营收约500亿美元，与两个月前基本持平，比内部目标低20%。微软同时持有OpenAI约27%的股份和2,500亿美元的Azure合同。

也有利多。商用剩余履约义务（RPO）增长73%至6,770亿美元；第一财季营收增19%至923亿美元，Azure增48%。问题在速度：第二财季资本开支预计超过500亿美元，而第一财季自由现金流降至186亿美元。分析师平均目标价636美元，比现价高41%——对这样被密切跟踪的公司而言，分歧异常之大。

4. AI基础设施被卖，内存被买
周五的跌幅集中在借钱建AI的公司。甲骨文跌9.44%至97.52美元，失守100美元，创2023年5月以来最低；其五年期信用违约互换（CDS）创历史新高。CoreWeave跌12.23%，AMD跌8.02%，博通跌7.82%，美光跌4.47%。

但按周看正好相反：美光涨12.38%，AMD涨6.26%，CoreWeave涨8.58%。逻辑是：AI模型公司营收放缓，数据中心投资就会收缩，用那笔钱买的芯片和内存需求随之动摇。而本周价格显示，内存价格本身尚未转向。

12月9日博通公布第四财季业绩。市场预期营收约348亿美元（同比增93%），每股收益3.82美元。这是AI基础设施需求第一次以硬数字接受检验。

5. Anthropic：历史最高收盘126美元，12月21日纳入指数
Anthropic涨4.10%至126.00美元，为11月19日上市以来最高收盘价，盘中最高126.94美元，较11月25日低点73.85美元接近翻倍。周涨37.14%，市值约1.6万亿美元。

催化剂是纳入纳斯达克100。12月3日收盘后，纳斯达克宣布Anthropic将于12月21日开盘前加入该指数，走的是大型新股“快速纳入”（Fast Entry）通道，最快15个交易日即可符合条件。完整的纳入与剔除名单将在12月11日收盘后公布。

资金效应很大。跟踪纳斯达克100的产品超过200只，资产规模超过8,000亿美元。摩根大通估算指数基金需买入约127亿美元的Anthropic股票。由于流通盘小，同样的金额能把价格推得更高。

同一个月份还有反向日程：12月15日首批3.03亿股解禁。纳入前必须买入的资金与可以卖出的股票撞在同一个月。公司尚未公布下一次财报日期。

6. 比特币：周末又跌了一段
比特币周末继续走低。12月5日（周六）盘中最低40,833美元，为2024年1月以来最低，12月6日上午在42,700美元附近。较11月4日约低50%，较2025年10月6日历史高点126,200美元低约66%。

导火索是对密码学的担忧。12月2日，美国国家安全局（NSA）、CISA等发布联合声明，敦促加快向抗量子密码迁移，市场担心AI可能破解钱包的加密。12月3日，9位比特币核心开发者表示将把抗量子签名列为最高优先事项，计划在2027年1月底前提出草案。

资金面更差。美国现货比特币ETF在11月17日至12月4日的13个交易日净流出52.4亿美元；12月4日单日流出5.357亿美元，其中5.284亿美元来自贝莱德IBIT。链上分析机构Glassnode统计12月4日已实现亏损50亿美元，创历史纪录。CoinGlass统计24小时清算36.2亿美元，约50万个账户被强平。恐慌与贪婪指数为8，处于“极度恐慌”。

渣打银行将2027年比特币预测从20万美元下调一半至10万美元，理由是AI与量子计算风险，以及去中心化网络升级协调缓慢。

7. 韩国：周五跌5%，但全周涨6.63%
韩国市场早一天、更猛烈地承受了同一冲击。12月4日KOSPI收于5,241.55，跌276.72点（5.01%），盘中最高5,682.55后午后转为下跌，最低5,226.87，全天振幅455点。KOSDAQ跌5.92%至711.39，两个市场下午先后触发卖出熔断（sidecar）。

据韩联社统计，外资在主板净卖出9,330亿韩元；韩国经济新闻统计为1.3462万亿韩元。三星电子跌6.07%至188,800韩元，SK海力士跌6.28%至1,253,000韩元。

不过按周计算，KOSPI从11月27日的4,915.68升至5,241.55，涨6.63%，12月1至3日的急涨超过了周五的急跌。美元兑韩元为1,322.7。

下周韩国市场有两件事叠加：12月9日FOMC结果将在10日早间反映到国内盘，而12月10日是期货期权同时到期日（“四巫日”）；美国政府的临时预算将于12月11日到期。

8. 下周：FOMC、CPI与英伟达10-Q挤在同一周
12月7日：10月消费信贷；美股23小时交易（23/5）自12月6日晚9点（美东时间）开始。
12月8日：Lululemon、AutoZone、新思科技财报。
12月9日：FOMC料加息25个基点至4.00%–4.25%，概率94%，同时公布点阵图与主席Kevin Warsh记者会；同日英伟达10-Q期限、博通与Adobe财报。
12月10日：11月CPI（预期环比-0.1%、同比3.7%）与Costco财报。
12月11日：美国政府临时预算到期，纳斯达克100年度调整完整名单在收盘后公布。
12月15日：Anthropic的3.03亿股解禁；12月17日：美光财报为财报季收尾。

一句话：本周市场重估的不是“AI的业绩”，而是“AI的资金与内控”。英伟达是文件、甲骨文是负债、微软是最大客户的增长出了问题；相反，Anthropic靠指数被动买入上涨，美光靠尚未转向的内存价格上涨。答案的一半会在12月9日揭晓。
"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "report",
    "store": "K-Trend Market",
    "priceKrw": 0,
    "releaseDate": "2026-12-06",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5, G6, G7],
    "affiliateUrl": "https://stock.naver.com/",
    "affiliatePlatform": "Coupang",
    "i18n": {
        "ko": {
            "title": "엔비디아 10-Q는 12월 9일이 마지막, MSFT -8.69% — 12월 첫 주 결산과 다음 주 FOMC",
            "summary": "12월 첫 주(11/28~12/4) 미국 증시는 S&P 500 -0.01%, 나스닥 +0.24%, 다우 -0.03%로 지수는 제자리였다. 그러나 마이크로소프트가 주간 8.69% 내려 2020년 3월 이후 최악의 한 주를 기록했고(시총 -3,200억 달러), 엔비디아는 10-Q 지연 사유서에 이사회의 CEO 독립 조사와 내부회계관리제도 중요 취약점이 담기며 7.76% 하락했다. 반대로 앤트로픽은 사상 최고 종가 126.00달러(+4.10%, 주간 +37.14%)를 찍고 나스닥100 편입(12/21 적용)을 확정했고, 마이크론은 12.38% 올랐다. 금요일에는 S&P 500 -1.47%, 나스닥 -2.37%, 필라델피아 반도체 -6.40%였다. 주말 비트코인은 40,833달러까지 밀려 사상 최고 대비 66% 하락했고, 한국 코스피는 12/4 -5.01%(5,241.55)로 마감했지만 주간으로는 6.63% 올랐다. 다음 주는 12/9 FOMC·엔비디아 10-Q 기한·브로드콤 실적, 12/10 CPI, 12/11 미 정부 예산 마감이 겹친다.",
            "description": KO,
            "tasteReview": [
                "12/4 종가: S&P500 7,297.07(-1.47%) · 나스닥 24,186.78(-2.37%) · 다우 50,760.79(-0.77%/-396.08) · 러셀2000 2,772.90(-0.21%) · SOX 9,362.48(-6.40%) · VIX 21.67(+17.39%)",
                "주간(11/27→12/4): S&P -0.01%(7,297.49→7,297.07) · 나스닥 +0.24%(24,129.50→24,186.78) · 다우 -0.03% · SOX +1.91% · VIX 23.81→21.67",
                "엔비디아(NVDA): 138.81(-7.81%, 주간 -7.76%, 시총 약 -2,900억 달러, 52주 124.50~243.37, 고점 대비-43%). 12/4 Form 12b-25 — 11/8 이사회 독립 조사, ICFR 중요 취약점 '톤 앳 더 톱 실패', 2026 10-K 내부통제·PwC 의견 불신뢰, 대만 수출 통제 재검토. 10-Q 연장 기한 12/9. 11월 -25%(2022년 이후 최악), 2006년 9월 이후 첫 지연",
                "마이크로소프트(MSFT): 450.00(-3.66%, 주간 -8.69% = 2020년 3월 이후 최악, 시총 약 -3,200억 달러, 11/4 최고 555.80 대비 -19.0%). 11월 Outlook 장애로 M365 상업용 클라우드 KPI 1~2%p·매출 약 5억 달러 타격, RPO 6,770억 달러(+73%), 1분기 매출 923억(+19%)·Azure +48%, 2분기 Capex 500억 초과 예상, 1분기 FCF 186억. 애널리스트 평균 목표가 636달러",
                "AI 인프라(12/4): ORCL 97.52(-9.44%, 2023년 5월 이후 최저, 5년 CDS 사상 최고, 주간 -8.97%), CRWV 47.94(-12.23%, 주간 +8.58%), AMD 451.14(-8.02%, 주간 +6.26%), AVGO 317.18(-7.82%), MU 727.08(-4.47%, 주간 +12.38%)",
                "앤트로픽(ANT): 126.00(+4.10%, 사상 최고 종가, 장중 126.94, 주간 +37.14%, 시총 약 1조 6,000억 달러). 나스닥 12/3 장 마감 후 Fast Entry 나스닥100 편입 발표 → 12/21 개장 전 적용, 전체 명단 12/11. JP모건 패시브 매수 약 127억 달러 추정, 12/15 락업 3억300만 주",
                "비트코인: 12/5 토요일 저점 40,833달러(2024년 1월 이후 최저), 12/6 오전 42,700달러대. 11/4 대비 약 -50%, 2025-10-06 최고 126,200 대비 약 -66%. 미국 현물 ETF 11/17~12/4 순유출 52.4억 달러(12/4 5.357억, IBIT 5.284억), 12/4 실현손실 50억 달러(사상 최대, Glassnode), 24시간 청산 36.2억 달러·약 50만 계정(CoinGlass), 공포·탐욕 8. 스탠다드차타드 2027년 전망 20만→10만 달러",
                "암호 공포 배경: 12/2 NSA·CISA·ONCD 포스트퀀텀 전환 공동 성명, 12/3 비트코인 개발자 9명(피터 위유·맷 코랄로 등) 포스트퀀텀 서명 최우선 성명, 2027년 1월 말 제안서 초안 목표",
                "한국: 코스피 12/4 5,241.55(-276.72p, -5.01%, 7거래일 만에 하락), 장중 5,682.55→5,226.87, 변동폭 455p, 코스닥 711.39(-5.92%), 양 시장 매도 사이드카(코스닥 14:13·유가증권 14:43), 외국인 KOSPI 순매도 9,330억(연합)/1조3,462억(한경), 삼성전자 188,800원(-6.07%)·SK하이닉스 1,253,000원(-6.28%). 주간 코스피 +6.63%(4,915.68→5,241.55), 원·달러 1,322.7",
                "다음 주: 12/7 소비자신용·23/5 거래 개시(일 21:00 ET), 12/8 룰루레몬·오토존·시놉시스, 12/9 FOMC(+25bp→4.00~4.25%, 확률 94%)·점도표·워시 의장 회견·엔비디아 10-Q 기한·브로드콤(FQ4 매출 348억·EPS 3.82달러 전망)·어도비, 12/10 CPI(-0.1% m/m·3.7% y/y 예상)·코스트코, 12/11 미 정부 임시예산 종료·나스닥100 전체 명단, 12/15 앤트로픽 락업, 12/17 마이크론",
            ],
            "tips": "이 글은 공개된 시장 데이터와 보도를 정리한 정보 기록이며 특정 종목의 매매를 권하지 않습니다. 지수·주가는 2026년 12월 4일(미국 동부시간) 정규장 종가로 Yahoo Finance에서 확인했고, 주간 등락은 11월 27일 종가와 비교했습니다. 엔비디아 10-Q 기한(12월 9일)은 SEC Rule 12b-25에 따른 계산이며 회사가 공시한 날짜가 아닙니다. 비트코인은 24시간 거래라 시점별 값이 다르고, 12월 6일 오전 값은 장중 스냅샷입니다. 앤트로픽 지수 편입 일정과 패시브 매수 추정액은 나스닥 공지와 JP모건 추정에 기반합니다. 다음 주 일정은 각 거래소·발표 기관 안내에 따라 변경될 수 있습니다.",
        },
        "en": {
            "title": "Nvidia's 10-Q is due December 9, Microsoft has its worst week since 2020 — the first week of December and the FOMC ahead",
            "summary": "US indices ended the first week of December almost flat: the S&P 500 fell 0.01%, the Nasdaq rose 0.24% and the Dow slipped 0.03%. Underneath, Microsoft fell 8.69% for its worst week since March 2020 ($320 billion of market value gone), while Nvidia dropped 7.76% after its 10-Q delay notice disclosed a board investigation of the CEO and material weaknesses in internal controls. Anthropic closed at a record $126.00 (+4.10%, +37.14% on the week) and was confirmed for the Nasdaq-100 on December 21, and Micron gained 12.38%. On Friday the S&P 500 fell 1.47%, the Nasdaq 2.37% and the Philadelphia Semiconductor Index 6.40%. Bitcoin slid to $40,833 over the weekend, about 66% below its record, and Korea's KOSPI closed down 5.01% on December 4 but still gained 6.63% for the week. Next week brings the December 9 FOMC, Nvidia's 10-Q deadline and Broadcom's earnings, November CPI on December 10 and the US funding deadline on December 11.",
            "description": EN,
            "tasteReview": [
                "12/4 close: S&P 500 7,297.07 (-1.47%), Nasdaq 24,186.78 (-2.37%), Dow 50,760.79 (-0.77%, -396.08), Russell 2000 2,772.90 (-0.21%), SOX 9,362.48 (-6.40%), VIX 21.67 (+17.39%)",
                "Week (11/27 to 12/4): S&P -0.01% (7,297.49 to 7,297.07), Nasdaq +0.24%, Dow -0.03%, SOX +1.91%, VIX 23.81 to 21.67",
                "Nvidia: 138.81 (-7.81%, -7.76% on the week, about -$290bn in market value, 52-week 124.50-243.37, 43% below the high). Form 12b-25 filed 12/4: board investigation opened 11/8, material weaknesses in ICFR, 'failed to set an appropriate tone at the top,' prior 10-K control conclusion and PwC opinion no longer reliable, Taiwan export control review. 10-Q extension deadline 12/9. November -25%, worst month since 2022; first late filing since September 2006",
                "Microsoft: 450.00 (-3.66%, -8.69% on the week, worst since March 2020, about -$320bn, 19.0% below the 11/4 record of 555.80). November Outlook outage cuts 1-2 points from M365 commercial cloud growth and about $500m of revenue; RPO $677bn (+73%); FQ1 revenue $92.3bn (+19%), Azure +48%; FQ2 capex above $50bn; FQ1 free cash flow $18.6bn; average analyst target $636",
                "AI infrastructure (12/4): ORCL 97.52 (-9.44%, lowest since May 2023, record 5-year CDS, -8.97% on the week), CRWV 47.94 (-12.23%, +8.58% on the week), AMD 451.14 (-8.02%, +6.26%), AVGO 317.18 (-7.82%), MU 727.08 (-4.47%, +12.38%)",
                "Anthropic: 126.00 (+4.10%, record close, intraday 126.94, +37.14% on the week, market value about $1.6tn). Nasdaq announced Fast Entry inclusion after the close on 12/3; joins before the open on 12/21, full list after the close on 12/11. J.P. Morgan estimates about $12.7bn of passive buying; 303m share lockup expires 12/15",
                "Bitcoin: Saturday 12/5 low $40,833 (lowest since January 2024), around $42,700 on the morning of 12/6. About -50% from November 4 and -66% from the October 6, 2025 record of $126,200. US spot ETFs -$5.24bn over the 13 sessions to 12/4 (Friday -$535.7m, IBIT -$528.4m); Glassnode record $5bn realized losses on 12/4; CoinGlass $3.62bn liquidated in 24 hours across about 500,000 accounts; Fear and Greed at 8. Standard Chartered halved its 2027 target to $100,000",
                "Crypto scare: joint US statement on post-quantum migration on 12/2 (NSA, CISA, ONCD); nine Bitcoin developers including Pieter Wuille and Matt Corallo made post-quantum signatures their top priority on 12/3, targeting draft proposals by end-January 2027",
                "Korea: KOSPI 5,241.55 on 12/4 (-276.72 points, -5.01%), intraday 5,682.55 to 5,226.87, range 455 points; Kosdaq 711.39 (-5.92%); sell sidecars on both markets; foreign net selling 933bn won on the main board (Yonhap) versus 1.3462tn won (Korea Economic Daily); Samsung Electronics 188,800 won (-6.07%), SK Hynix 1,253,000 won (-6.28%). KOSPI +6.63% for the week; USD/KRW 1,322.7",
                "Next week: 12/7 consumer credit and the start of 23/5 trading (9 p.m. ET Sunday); 12/8 Lululemon, AutoZone, Synopsys; 12/9 FOMC (+25bp to 4.00-4.25%, 94% priced), dot plot and Warsh press conference, Nvidia 10-Q deadline, Broadcom (FQ4 revenue about $34.8bn, EPS $3.82) and Adobe; 12/10 November CPI (-0.1% m/m, 3.7% y/y expected) and Costco; 12/11 US funding deadline and the full Nasdaq-100 reconstitution list; 12/15 Anthropic lockup; 12/17 Micron",
            ],
            "tips": "This article summarizes public market data and reporting and is not investment advice. Index and stock prices are December 4, 2026 regular-session closes from Yahoo Finance, with weekly moves measured against the November 27 close. Nvidia's December 9 10-Q deadline is calculated under SEC Rule 12b-25, not a date the company announced. Bitcoin trades 24 hours, so values differ by time; the December 6 figure is an intraday snapshot. Anthropic's index schedule follows Nasdaq's announcement and the passive-buying estimate is from J.P. Morgan. Next week's calendar can change.",
        },
        "ja": {
            "title": "エヌビディア10-Qの期限は12月9日、MSFTは2020年以来の最悪週 — 12月最初の週の総括とFOMC",
            "summary": "12月最初の週の米国株はS&P500が0.01%安、ナスダックが0.24%高、ダウが0.03%安とほぼ横ばいだった。しかし中身ではマイクロソフトが週間8.69%安と2020年3月以来の悪い週（時価総額約3,200億ドル減）となり、エヌビディアは10-Q遅延通知で取締役会によるCEO独立調査と内部統制の重要欠陥が判明し7.76%安。一方アンソロピックは最高値終値126.00ドル（+4.10%、週間+37.14%）をつけ、12月21日のナスダック100採用が確定。マイクロンは12.38%高。金曜はS&P500 -1.47%、ナスダック -2.37%、半導体指数 -6.40%だった。週末のビットコインは40,833ドルまで下落して最高値比66%安、韓国コスピは12月4日に5.01%安の5,241.55だが週間では6.63%高。来週は12月9日のFOMCとエヌビディア10-Q期限・ブロードコム決算、12月10日のCPI、12月11日の米政府予算期限が重なる。",
            "description": JA,
            "tasteReview": [
                "12/4終値: S&P500 7,297.07(-1.47%)、ナスダック24,186.78(-2.37%)、ダウ50,760.79(-0.77%、-396.08)、ラッセル2000 2,772.90(-0.21%)、SOX 9,362.48(-6.40%)、VIX 21.67(+17.39%)",
                "週間(11/27→12/4): S&P -0.01%、ナスダック +0.24%、ダウ -0.03%、SOX +1.91%、VIX 23.81→21.67",
                "エヌビディア: 138.81(-7.81%、週間-7.76%、時価総額約2,900億ドル減、52週124.50〜243.37、高値から43%下)。12/4 Form 12b-25 — 11/8取締役会が独立調査開始、ICFRの重要欠陥、「トーン・アット・ザ・トップの失敗」、2026年10-Kの内部統制評価とPwC意見は信頼できない、台湾輸出管理の再検討。10-Q延長期限12/9。11月-25%(2022年以来最悪)、2006年9月以来の遅延",
                "マイクロソフト: 450.00(-3.66%、週間-8.69%は2020年3月以来最悪、約3,200億ドル減、11/4最高値555.80から-19.0%)。11月Outlook障害でM365商用クラウドKPI 1〜2ポイント・売上約5億ドル減、RPO 6,770億ドル(+73%)、第1四半期売上923億ドル(+19%)・Azure +48%、第2四半期Capex 500億ドル超見込み、第1四半期FCF 186億ドル。アナリスト平均目標636ドル",
                "AIインフラ(12/4): ORCL 97.52(-9.44%、2023年5月以来の安値、5年CDS過去最高、週間-8.97%)、CRWV 47.94(-12.23%、週間+8.58%)、AMD 451.14(-8.02%、週間+6.26%)、AVGO 317.18(-7.82%)、MU 727.08(-4.47%、週間+12.38%)",
                "アンソロピック: 126.00(+4.10%、最高値終値、日中126.94、週間+37.14%、時価総額約1兆6,000億ドル)。ナスダックが12/3取引終了後にファスト・エントリーでのナスダック100採用を発表、12/21取引開始前から、全リストは12/11。JPモルガンはパッシブ買い約127億ドルと試算、12/15に3億300万株のロックアップ解除",
                "ビットコイン: 12/5(土)安値40,833ドル(2024年1月以来の安値)、12/6朝は42,700ドル台。11/4比約-50%、2025-10-06最高値126,200比約-66%。米現物ETFは11/17〜12/4に52.4億ドル純流出(12/4 5.357億、IBIT 5.284億)、12/4実現損失50億ドル(過去最大、Glassnode)、24時間清算36.2億ドル・約50万口座(CoinGlass)、恐怖・強欲指数8。スタンダードチャータードは2027年見通しを20万→10万ドルに半減",
                "暗号不安の背景: 12/2にNSA・CISA・ONCDがポスト量子移行の共同声明、12/3にビットコイン開発者9人(ピーター・ウィレ、マット・コラロら)がポスト量子署名を最優先と表明、2027年1月末までに草案",
                "韓国: コスピ12/4 5,241.55(-276.72p、-5.01%)、日中5,682.55→5,226.87、変動幅455p、コスダック711.39(-5.92%)、両市場で売りサイドカー、外国人は有価証券市場で9,330億ウォン純売り(聯合)/1兆3,462億ウォン(韓国経済新聞)、サムスン電子188,800ウォン(-6.07%)・SKハイニックス1,253,000ウォン(-6.28%)。コスピ週間+6.63%、ドル・ウォン1,322.7",
                "来週: 12/7消費者信用・23/5取引開始(日21:00 ET)、12/8ルルレモン・オートゾーン・シノプシス、12/9 FOMC(+25bp→4.00〜4.25%、確率94%)・ドットプロット・ウォーシュ議長会見・エヌビディア10-Q期限・ブロードコム(第4四半期売上348億ドル・EPS3.82ドル予想)・アドビ、12/10 CPI(-0.1% m/m・3.7% y/y予想)・コストコ、12/11米政府暫定予算期限・ナスダック100全リスト、12/15アンソロピックのロックアップ、12/17マイクロン",
            ],
            "tips": "本記事は公開された市場データと報道を整理した情報記録であり、個別銘柄の売買を推奨するものではありません。指数・株価は2026年12月4日の米国通常取引終値(Yahoo Finance)、週間騰落は11月27日終値との比較です。エヌビディアの10-Q期限(12月9日)はSEC Rule 12b-25に基づく計算で、会社が公表した日付ではありません。ビットコインは24時間取引のため時点により値が異なり、12月6日朝の値は日中のスナップショットです。アンソロピックの指数採用日程はナスダックの発表、パッシブ買い推計はJPモルガンによるものです。来週の日程は変更されることがあります。",
        },
        "zh": {
            "title": "英伟达10-Q最后期限12月9日，微软创2020年以来最差一周 — 12月第一周总结与FOMC前瞻",
            "summary": "12月第一周美股几乎持平：标普500跌0.01%、纳指涨0.24%、道指跌0.03%。但内部剧烈分化：微软周跌8.69%，为2020年3月以来最差一周（市值蒸发约3,200亿美元）；英伟达因10-Q延迟通知披露董事会独立调查CEO及内部控制重大缺陷而跌7.76%；Anthropic创历史最高收盘126.00美元（+4.10%，周涨37.14%）并确认12月21日纳入纳斯达克100，美光涨12.38%。周五标普500跌1.47%、纳指跌2.37%、费城半导体指数跌6.40%。周末比特币最低跌至40,833美元，较历史高点低约66%；韩国KOSPI 12月4日跌5.01%至5,241.55，但全周涨6.63%。下周12月9日FOMC、英伟达10-Q期限与博通财报，12月10日CPI，12月11日美国政府预算到期。",
            "description": ZH,
            "tasteReview": [
                "12/4收盘：标普500 7,297.07（-1.47%）、纳指24,186.78（-2.37%）、道指50,760.79（-0.77%，-396.08）、罗素2000 2,772.90（-0.21%）、费半9,362.48（-6.40%）、VIX 21.67（+17.39%）",
                "周线（11/27至12/4）：标普-0.01%、纳指+0.24%、道指-0.03%、费半+1.91%、VIX 23.81至21.67",
                "英伟达：138.81（-7.81%，周-7.76%，市值蒸发约2,900亿美元，52周124.50至243.37，距高点-43%）。12/4 Form 12b-25：11/8董事会启动独立调查、ICFR重大缺陷、“未能建立恰当基调”、2026年10-K内控结论与普华永道意见不再可信、台湾出口管制复核。10-Q延长期限12/9。11月跌25%（2022年以来最差），2006年9月以来首次延迟",
                "微软：450.00（-3.66%，周-8.69%为2020年3月以来最差，蒸发约3,200亿美元，较11/4高点555.80低19.0%）。11月Outlook故障使M365商用云增速减少1至2个百分点、营收减少约5亿美元；RPO 6,770亿美元（+73%）；第一财季营收923亿美元（+19%）、Azure +48%；第二财季资本开支预计超500亿美元；第一财季自由现金流186亿美元；分析师平均目标价636美元",
                "AI基础设施（12/4）：ORCL 97.52（-9.44%，2023年5月以来最低，五年期CDS创历史新高，周-8.97%）、CRWV 47.94（-12.23%，周+8.58%）、AMD 451.14（-8.02%，周+6.26%）、AVGO 317.18（-7.82%）、MU 727.08（-4.47%，周+12.38%）",
                "Anthropic：126.00（+4.10%，历史最高收盘，盘中126.94，周+37.14%，市值约1.6万亿美元）。纳斯达克12/3收盘后宣布以快速纳入方式进入纳斯达克100，12/21开盘前生效，完整名单12/11公布。摩根大通估算被动买入约127亿美元；12/15解禁3.03亿股",
                "比特币：12/5（周六）最低40,833美元（2024年1月以来最低），12/6上午约42,700美元。较11月4日约-50%，较2025-10-06历史高点126,200低约66%。美国现货ETF 11/17至12/4净流出52.4亿美元（12/4单日5.357亿，IBIT 5.284亿）；Glassnode统计12/4已实现亏损50亿美元创纪录；CoinGlass统计24小时清算36.2亿美元、约50万账户；恐慌贪婪指数8。渣打将2027年预测从20万下调至10万美元",
                "加密恐慌背景：12/2美国NSA、CISA等发布抗量子迁移联合声明；12/3九位比特币核心开发者（含Pieter Wuille、Matt Corallo）称抗量子签名列为最高优先，目标2027年1月底前提出草案",
                "韩国：KOSPI 12/4 5,241.55（-276.72点，-5.01%），盘中5,682.55至5,226.87，振幅455点；KOSDAQ 711.39（-5.92%）；两市场触发卖出熔断；外资主板净卖出9,330亿韩元（韩联社）／1.3462万亿韩元（韩国经济新闻）；三星电子188,800韩元（-6.07%）、SK海力士1,253,000韩元（-6.28%）。KOSPI全周+6.63%，美元兑韩元1,322.7",
                "下周：12/7消费信贷、23/5交易开始（美东周日21:00）；12/8 Lululemon、AutoZone、新思科技；12/9 FOMC（+25bp至4.00–4.25%，概率94%）、点阵图与Warsh记者会、英伟达10-Q期限、博通（第四财季营收约348亿美元、EPS 3.82）与Adobe；12/10 11月CPI（预期环比-0.1%、同比3.7%）与Costco；12/11美国政府预算到期、纳斯达克100完整名单；12/15 Anthropic解禁；12/17美光",
            ],
            "tips": "本文整理公开市场数据与报道，不构成任何个股买卖建议。指数与股价为2026年12月4日常规交易收盘（Yahoo Finance），周度涨跌以11月27日收盘为基准。英伟达10-Q的12月9日期限按SEC Rule 12b-25计算，并非公司公布日期。比特币24小时交易，数值因时点而异，12月6日上午为盘中快照。Anthropic的指数日程依据纳斯达克公告，被动买入估算来自摩根大通。下周日程可能变更。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
