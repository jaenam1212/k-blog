#!/usr/bin/env python3
"""트랙1 — 2026-12-07(월) 12월 둘째 주 빅위크 프리뷰 + 주말 크립토 점검 (4개국어).

실측 근거 (2026-12-07 08:1x~08:5x KST)
 - 선물(12/6 23:11 UTC): ES 7,311.50(+0.09% vs 12/4 7,305.00), NQ 27,000.25(+0.23%)
   CNBC 12/6 18:19 ET: S&P 보합, 나스닥100 +0.4%, 다우 +60p
 - 12/7 08:2x KST: 10년물 5.022%, DXY 104.96, 금 3,827.8(+1.18%), 은 46.77, WTI 82.94, 원·달러 1,316.66
 - 12/4 종가: S&P 7,297.07(-1.47%) · 나스닥 24,186.78(-2.37%) · 다우 50,760.79(-0.77%) · SOX 9,362.48(-6.40%) · VIX 21.67
 - FOMC 12/8~9: +25bp 4.00~4.25%, CME 약 95%, Reuters 설문 93명 전원, MNI 11-1(월러 50bp 반대) 예상
 - CPI 12/10 22:30 KST: -0.1% m/m·3.7% y/y, 근원 +0.2%·2.9% (Kalshi 중앙값), 휘발유 $3.805(11/16)→$3.505(11/30)
 - NVDA 10-Q 연장기한 12/9, 138.81
 - ANT 126.00, 락업 12/15 3억300만 주(약 382억 달러), 나스닥100 12/21, 패시브 약 127억 달러(JPM), 유통주식 7.4%
 - 미 정부 임시예산 12/11 종료
 - BTC 40,833(12/5 저점) → 46,127(12/7 08:21 KST, +7.22%), 일중 42,935~47,126, 12/6 고점 47,247/47,314
 - 이미지: 데이터 카드 8장(1200×1600, 로컬 PIL), AI 생성 0장.
"""
from brand_bf_common import publish

SLUG = "december-big-week-preview-fomc-cpi-nvidia-10q-funding-deadline-anthropic-lockup-bitcoin-rebound-2026-12-07"
P = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object/public/post-images/"
C = P + "mk-1207-cover.jpg"
G1 = P + "mk-1207-countdown.jpg"
G2 = P + "mk-1207-fomc.jpg"
G3 = P + "mk-1207-cpi.jpg"
G4 = P + "mk-1207-nvidia.jpg"
G5 = P + "mk-1207-ant.jpg"
G6 = P + "mk-1207-btc.jpg"
G7 = P + "mk-1207-board.jpg"

KO = """12월 첫 주가 끝난 금요일에 시장은 한 번 크게 흔들렸고, 주말에는 암호화폐가 무너졌다. 그런데 월요일 아침(12월 7일 08시 20분)의 미국 지수 선물은 조용하다. S&P 500 선물 7,311.50으로 12월 4일 종가 7,297.07보다 0.2% 높고, 나스닥100 선물은 27,000.25로 0.2% 올랐다. 토요일 40,833달러까지 내려갔던 비트코인도 46,127달러로 돌아왔다.

조용함은 여기까지다. 이번 주 5일 안에 네 개의 답이 나온다. 12월 9일 수요일에 미국 기준금리 결정과 엔비디아 분기 보고서(10-Q) 기한이 같이 오고, 12월 10일 목요일에는 11월 소비자물가가, 12월 11일 금요일에는 미 정부 임시예산이 끝난다.

1. 금요일에 팔린 것과 남은 것
12월 4일 뉴욕 시장에서 S&P 500은 1.47% 내린 7,297.07, 나스닥 종합은 2.37% 내린 24,186.78, 다우는 0.77% 내린 50,760.79로 마감했다. 필라델피아 반도체지수는 6.40% 급락했고, VIX는 21.67로 17% 넘게 뛰었다. 엔비디아가 7.81% 내리며 시가총액 약 2,900억 달러가 사라졌다.

주말 동안 그 흐름은 두 갈래로 갈렸다. 하나는 비트코인이다. 토요일 저점이 40,833달러까지 내려왔다. 다른 하나는 금리다. 10년물 미국 국채 금리는 월요일 아침 5.022%로 12월 4일 5.08%에서 0.06%포인트 내려왔지만, 여전히 5% 위다. 금은 온스당 3,827.8달러로 12월 1일 3,627.7달러에서 5.5% 올랐다. 달러지수는 104.96, 원·달러 환율은 1,316.66원이다.

한 가지 더. 12월 6일 일요일 밤 9시(미 동부시간)부터 미국 5개 거래소가 하루 23시간, 주 5일 거래를 시작했다. 월요일 정규장 전에 이미 밤사이 가격이 만들어진다는 뜻이다.

2. 12월 9일: 금리와 서류가 같이 나온다
연방공개시장위원회(FOMC)는 12월 8~9일 이틀 회의를 열고, 12월 10일 새벽 4시(한국시간)에 결과를 발표한다. 기준금리를 3.75~4.00%에서 4.00~4.25%로 25bp(0.25%포인트) 올리는 것이 사실상 정해졌다. CME 페드워치 반영 확률은 95% 안팎이고, 로이터가 설문한 경제학자 93명 전원이 같은 답을 했다.

표결은 11대 1이 될 것이라는 관측이 나온다. 크리스토퍼 월러 이사만 50bp 인상을 주장하는 반대표를 던질 수 있다는 것이다. 이번 회의는 금리 숫자보다 그다음에 놓인 두 가지가 중요하다.

첫째, 점도표다. 연준 위원들의 금리 전망을 점으로 보여주는 이 표는 2027년 말 금리가 어디쯤인지 알려준다. 지난 점도표에서는 18명 중 8명이 2027년 말 4.25~4.50%를 봤다. 이번에는 그 숫자가 위로 올라갈 가능성이 크다. 문제는 케빈 워시 의장이 이 점도표 자체를 없애자는 쪽에 서 있다는 점이다. 워시 의장은 앞선 지침(포워드 가이던스)을 거의 주지 않아 왔고, 회견도 30분 안팎으로 짧을 것이라는 예상이 나온다. 점도표가 사라지면 시장은 금리 경로를 읽을 재료 하나를 잃는다. 그 자체가 변동성 재료다.

둘째, 2027년 1월이다. 다음 회의는 2027년 1월 26~27일이다. 시장은 1월 추가 인상 확률을 75% 안팎으로 보고 있다. 이번 주 CPI가 1월 확률을 바꾼다.

참고로 백악관과 연준의 방향은 반대다. 트럼프 대통령은 일요일 "대폭 인하"를 요구했다. 금리를 올리는 연준과 내리라고 요구하는 대통령이 같은 주에 말한다.

3. 12월 10일: 헤드라인은 마이너스, 근원은 그대로
11월 소비자물가지수(CPI)는 12월 10일 밤 10시 30분(한국시간)에 나온다. 시장 중앙값은 전월 대비 -0.1%, 전년 대비 3.7%다. 근원 CPI(식품·에너지 제외)는 전월 대비 +0.2%, 전년 대비 2.9%로 본다.

헤드라인이 마이너스인 이유는 휘발유다. 미국 전국 평균 휘발유 가격은 11월 16일 갤런당 3.805달러에서 11월 30일 3.505달러로 8% 내렸다. 10월 CPI가 전월 대비 +0.4%였던 것과 비교하면 방향이 완전히 뒤집힌다.

여기에 계산상의 이유가 하나 있다. 10월 보고서에는 전년 대비 숫자가 대부분 없었다. 2025년 10월에 정부 셧다운으로 가격을 채집하지 못해 비교할 기준월이 없었기 때문이다. 11월은 작년 가격이 있으니 3.7%라는 연간 숫자가 다시 나온다. 즉 이번 발표는 물가가 꺾였다는 뉴스가 아니라, 물가 수준을 다시 볼 수 있게 되는 뉴스다. 3.7%는 연준 목표 2%보다 1.7%포인트 높다.

발표 순서도 기억해야 한다. CPI는 금리 결정 다음 날 나온다. 이 숫자는 12월 결정을 바꾸지 못한다. 바꿀 수 있는 것은 1월과 3월의 확률이다. 근원이 0.3%로 다시 튀면 1월 인상 쪽으로 무게가 실리고, 0.2%로 내려오면 "한 번 더 하고 멈춘다"는 쪽이 힘을 얻는다.

4. 12월 9일: 엔비디아는 서류가 없으면 '정시'가 아니다
엔비디아는 12월 4일 오후 4시 45분(미 동부시간), 분기 보고서 대신 지연 사유서(Form 12b-25)를 증권거래위원회에 냈다. 대상 분기는 10월 25일 종료된 3분기다. 미국 규정상 대형 가속 신고 기업의 10-Q 기한은 분기 종료 후 40일이고, 이 날짜가 12월 4일이었다. 사유서를 내면 5일이 더 붙는다. 마지막 날이 12월 9일이다.

사유서에 적힌 내용은 재무제표 부정이 아니다. 무너진 것은 숫자를 만드는 통제다. 11월 8일 이사회가 젠슨 황 최고경영자와 전 메가스피드 임원의 관계를 독립 조사하기 시작했고, 그 조사에는 임직원 관계, 전 임원 아제이 푸리와 슈퍼마이크로 전 영업 책임자의 관계, 수출 통제 위반 여부가 함께 들어 있다.

회계 쪽은 더 무겁다. 내부회계관리제도(ICFR)에서 중요한 취약점을 확인했고, 그 내용은 "경영진이 적절한 톤 앳 더 톱(기업문화의 기준)을 세우지 못했다", "이해상충 신고 의무를 지키지 않았다", "제보 핫라인의 결과가 담당자에게 에스컬레이션되지 않았다"는 것이다. 이에 따라 2026 회계연도 10-K의 내부통제 평가와 프라이스워터하우스쿠퍼스(PwC)의 감사 의견 일부, 그리고 4월·7월 분기 보고서의 공시 통제 결론은 더 이상 신뢰할 수 없다고 밝혔다.

주가는 12월 4일 138.81달러로 7.81% 내렸고, 52주 최고 243.37달러 대비 43% 낮다. 11월 한 달 동안 25% 빠져 2022년 이후 가장 나쁜 달을 기록했다.

12월 9일 안에 내면 '정시 제출'로 간주된다. 넘기면 증권법상 등록 서류 사용이 제한되고, 지수 편입과 기관 투자 요건에도 영향을 준다. 같은 날 브로드콤 4분기 실적과 어도비 실적도 나온다. AI 인프라 수요가 숫자로 확인되는 첫 관문이다.

5. 12월 11일: 정부 예산이 끝난다
미 정부는 10월 1일부터 12월 11일까지 임시예산(계속결의안, P.L. 119-103)으로 돌아간다. 이 법이 끝나면 12월 12일부터 펀딩 갭이 시작되고, 해당 기관은 업무를 멈춘다.

2027 회계연도 정규 예산 12개 법안 중 법으로 통과한 것은 하나도 없다. 하원은 12개 위원회 보고를 마쳤지만 본회의 통과는 3개뿐이고, 상원은 0개다. 11월 중간선거에서 승리한 민주당이 1월에 다수당이 되기 때문에, 지금 의회는 임기 마지막 회기다.

협상은 두 갈래다. 국방수권법(NDAA)과 재난구호, 이란 군사작전 관련 수정안까지 담은 큰 패키지, 또는 3월까지 짧게 연장하는 순수 임시예산. 어느 쪽이든 셧다운을 막는다는 목표는 같다. 문제는 시간이다. 의회는 12월 중순 휴회한다.

셧다운이 시장에 미치는 영향은 통계다. 작년 10월 셧다운 때 10월 소비자물가의 기준월이 사라진 것처럼, 연말에 다시 멈추면 12월 고용·물가 발표가 밀리거나 비게 된다. 이번 주 CPI가 3.7%를 회복하는 이유가 작년 셧다운이라는 점을 생각하면, 같은 일이 반복되면 2027년 1월 회의도 숫자 없이 열린다.

6. 앤트로픽: 15일에 382억 달러가 풀리고, 21일에 127억 달러가 들어온다
앤트로픽(ANT)은 12월 4일 126.00달러로 마감했다. 11월 19일 상장 이후 최고 종가이고, 공모가 83달러보다 52% 높다. 52주 범위는 73.85~128.27달러다.

같은 달에 두 개의 큰 일이 겹친다. 12월 15일 화요일에 1차 락업이 풀린다. 최대 3억300만 주(클래스 A 1억7,400만 주 + 클래스 N 1억2,900만 주)가 팔 수 있게 된다. 126달러 기준 시장가치로 약 382억 달러다. 전체 발행주식 132억 2,000만 주의 2.3%다.

12월 21일 월요일에는 나스닥100에 편입된다. 나스닥은 12월 3일 장 마감 후 '패스트 엔트리(Fast Entry)' 방식으로 편입한다고 발표했다. 신규 상장사가 15거래일 만에 들어가는 경로다. 전체 편입·편출 명단은 12월 11일 장 마감 후 나온다. 같은 날 러셀1000에도 들어간다.

지수 추종 자금이 사야 할 물량은 JP모건 추정 약 127억 달러다. 다만 앤트로픽의 유통주식(플로트)은 전체의 7.4%뿐이다. 나스닥 지수 산정 규칙은 유통주식이 33.3%보다 적은 종목의 반영 주식을 유통주식의 3배로 제한한다. 그래서 가중치가 1% 안팎으로 계산되고, 실제 매수는 60억 달러 수준이라는 계산도 나온다. JP모건 숫자의 절반이다.

정리하면 이렇다. 12월 15일 풀리는 물량(382억 달러)이 12월 21일 편입 때문에 새로 사야 하는 돈(127억 달러, 또는 60억 달러)보다 두세 배 크다. '팔 수 있다'는 것이 '판다'는 뜻은 아니다. 그래도 이번 달 앤트로픽 주가를 결정하는 것은 실적이 아니라 이 두 날짜다.

7. 비트코인: 40,833달러에서 46,127달러로
비트코인은 12월 5일 토요일 40,833달러(바이낸스 기준)까지 내려 2024년 1월 이후 가장 낮은 가격을 기록했다. 그로부터 사흘도 안 돼 12월 7일 오전 8시 21분 현재 46,127달러다. 토요일 저점 대비 13% 높고, 하루 등락률은 +7.22%다. 장중 고점은 47,126달러였다.

반등의 방아쇠는 12월 5일 낮 12시 21분(미 동부시간)에 나온 한 문장이었다. 앤트로픽과 오픈AI가 공동성명을 내고 "실험 모델을 시험하다 찾은 암호 취약점은 수학 자체에 원래 있던 것이고, 대중에 즉각적인 위협은 아니다"라고 밝혔다. 두 회사는 자사 시스템을 2027년 상반기에 포스트퀀텀 암호로 옮기겠다고 했다. 다만 비트코인을 지키는 서명 방식이 그 취약점에 해당하는지는 밝히지 않았다.

가격은 두 단계로 움직였다. 첫째, 숏스퀴즈. 4시간 동안 1억 7,400만 달러의 숏 포지션이 청산됐고, 24시간 전체 청산 규모는 9억 4,700만 달러다. 둘째, 심리. 그래도 공포·탐욕 지수는 8로 '극단적 공포' 구간이다. 가격이 13% 올랐는데 심리는 그대로라는 뜻이다.

숙제는 수급이다. 12월 4일 하루 미국 현물 비트코인 ETF에서 5억 3,570만 달러가 순유출됐고, 그중 5억 2,840만 달러가 블랙록 IBIT에서 나왔다. 한 주 동안 약 18억 달러가 빠졌다. 주말 반등이 펀드 자금의 복귀인지 아닌지는 월요일 밤 ETF 흐름에서 처음 확인된다.

이번 주 수요일 FOMC가 시험대다. 12월 7일 기준으로 비트코인은 여전히 일주일 전보다 23% 낮다. 45,700달러 선이 지켜지면 바닥 논쟁이 커지고, 깨지면 토요일 저점이 다시 계산된다.

8. 이번 주에 봐야 할 것
- 월요일(12/7): 10월 소비자신용, 뉴욕연은 1년 기대인플레이션, 미 증시 23시간 거래 첫날.
- 화요일(12/8): FOMC 1일차, 룰루레몬·오토존·시놉시스 실적.
- 수요일(12/9): 엔비디아 10-Q 기한, 브로드콤·어도비 실적.
- 목요일(12/10) 새벽 4시: FOMC 결과와 경제전망, 워시 의장 회견. 밤 10시 30분: 11월 CPI. 같은 날 코스트코 실적, 코스피 선물·옵션 동시만기.
- 금요일(12/11): 미 정부 임시예산 종료, 나스닥100 전체 명단.
- 12/15: 앤트로픽 1차 락업 해제. 12/21: 앤트로픽 나스닥100 편입.

한 줄로 정리하면 이렇다. 이번 주는 지수가 오르내리는 주가 아니라, 시장이 금리와 서류와 예산이라는 세 개의 '규칙'을 다시 확인하는 주다. 금리는 12월 10일 새벽에, 서류는 12월 9일 안에, 예산은 12월 11일 자정 전에 답이 나온다. 그 사이 주말에 무너졌던 비트코인은 먼저 반등했고, 그 반등이 진짜인지는 수요일 금리 결정이 말해준다.
"""

EN = """The first week of December ended with a hard Friday selloff and a weekend collapse in crypto. Yet US equity futures were quiet on Monday morning, December 7, at 8:20 a.m. Seoul time. S&P 500 futures traded at 7,311.50, about 0.2% above Friday's 7,297.07 close, and Nasdaq-100 futures were up 0.2% at 27,000.25. Bitcoin, which fell to $40,833 on Saturday, was back at $46,127.

The quiet ends there. Four answers arrive within five days. Wednesday, December 9 brings both the Federal Reserve's rate decision and Nvidia's quarterly filing deadline. Thursday, December 10 brings November consumer prices. Friday, December 11 is when US government funding runs out.

1. What was sold on Friday, and what was left
On December 4 the S&P 500 fell 1.47% to 7,297.07, the Nasdaq Composite lost 2.37% to 24,186.78 and the Dow dropped 0.77% to 50,760.79. The Philadelphia Semiconductor Index slid 6.40% and the VIX jumped more than 17% to 21.67. Nvidia fell 7.81%, erasing roughly $290 billion of market value.

Over the weekend the story split in two. One half is bitcoin: Saturday's low reached $40,833. The other is rates: the 10-year Treasury yield was 5.022% on Monday morning, down 0.06 percentage points from 5.08% on December 4 but still above 5%. Gold rose to $3,827.8 an ounce, up 5.5% from $3,627.7 on December 1. The dollar index was 104.96 and the won traded at 1,316.66 per dollar.

One more thing: from 9 p.m. Eastern on Sunday, December 6, five US exchanges began trading 23 hours a day, five days a week. Prices now form overnight before the regular session opens.

2. December 9: the rate decision and the filing arrive together
The Federal Open Market Committee meets December 8-9 and announces its decision at 2 p.m. Eastern on December 9, which is 4 a.m. on December 10 in Seoul. A quarter-point hike to a 4.00-4.25% range is effectively settled: CME FedWatch prices it near 95%, and all 93 economists in a Reuters poll agreed.

The vote is expected to go 11-1, with Governor Christopher Waller dissenting in favor of 50 basis points. What matters more than the number is what comes next.

First, the dot plot. The projected policy path tells markets where officials see rates at the end of 2027. In the last version, eight of 18 participants saw 4.25-4.50% by then; those dots are likely to move higher. The complication is that Chair Kevin Warsh has argued against publishing such guidance at all, and he has given little forward guidance in his tenure. His press conference is expected to run about 30 minutes. If the dot plot disappears, the market loses one of its few maps for the rate path, and that itself is a volatility event.

Second, January 2027. The next meeting is January 26-27, and markets price roughly a 75% chance of another hike. Thursday's CPI report will decide whether that probability rises or falls.

Note the split screen: President Trump called on Sunday for a big rate cut, while the Fed is about to hike.

3. December 10: a negative headline, an unchanged core
November CPI is released at 8:30 a.m. Eastern on December 10, which is 10:30 p.m. in Seoul. The market median is -0.1% month over month and 3.7% year over year, with core CPI at +0.2% and 2.9%.

The negative headline is gasoline. The US national average fell from $3.805 a gallon on November 16 to $3.505 on November 30, an 8% drop, a sharp reversal from October's +0.4% monthly reading.

There is also an arithmetic reason. October's report carried almost no annual figures, because no October 2025 prices were collected during that year's government shutdown, leaving no base month. November 2025 prices exist, so the 3.7% annual rate returns. This report is not news that inflation has broken; it is news that the level of inflation becomes visible again. And 3.7% is 1.7 points above the Fed's 2% target.

Mind the order. CPI lands the day after the decision, so it cannot change December. It can change January and March. A core print back at 0.3% would push toward another hike in January; 0.2% would strengthen the case for one more move and a pause.

4. December 9: without the filing, Nvidia is not 'timely'
At 4:45 p.m. Eastern on December 4, Nvidia filed a late-filing notice, Form 12b-25, instead of its quarterly report for the period ended October 25. Under US rules, a large accelerated filer has 40 days after quarter-end, which was December 4. The notice adds five calendar days, making December 9 the last day.

The notice does not restate the financials. What broke is the control around the numbers. On November 8 the board began an independent investigation into CEO Jensen Huang's relationship with a former Megaspeed International executive, covering his relationships with employees, a relationship between former executive Ajay Puri and a former Super Micro sales leader, and possible export control violations.

The accounting side is heavier. Nvidia identified material weaknesses in internal control over financial reporting: senior management "failed to set an appropriate tone at the top," relationships were not disclosed as the code of conduct requires, and outcomes of Speak Up Hotline reports were not escalated to the right people. As a result, the internal-control conclusion in the fiscal 2026 10-K, the related part of PricewaterhouseCoopers' audit opinion, and the disclosure-control conclusions in the April and July quarterly reports should no longer be relied upon.

The stock closed at $138.81 on December 4, down 7.81% and 43% below its 52-week high of $243.37. November's 25% decline was its worst month since 2022.

File by December 9 and the report counts as timely. Miss it and eligibility for certain registration statements, index inclusion and institutional mandates comes under pressure. Broadcom's fiscal fourth-quarter results and Adobe's report land the same day; they are the first hard read on AI infrastructure demand.

5. December 11: government funding ends
The US government has been running on a continuing resolution, P.L. 119-103, that funds agencies from October 1 through December 11. If nothing replaces it, a funding gap starts December 12 and affected agencies stop work.

None of the 12 regular fiscal 2027 appropriations bills has become law. The House has passed three; the Senate has passed none. Democrats won the November midterms and take the majority in January, so this is a lame-duck Congress with days left in session.

Two paths are under negotiation: a broad package carrying the defense authorization bill, disaster relief and an amendment on military operations in Iran, or a narrow stopgap extending funding into March. Either way the goal is to avoid a shutdown; the constraint is time.

The market effect of a shutdown is data. Last October's lapse left the CPI report without a base month; another lapse at year-end would delay or empty December employment and inflation releases. Given that the return of a 3.7% annual rate this week depends on last year's shutdown, a repeat would leave the January Fed meeting without numbers too.

6. Anthropic: $38 billion unlocks on the 15th, $12.7 billion arrives on the 21st
Anthropic (ANT) closed at $126.00 on December 4, its highest close since listing on November 19 and 52% above its $83 IPO price. Its 52-week range is $73.85 to $128.27.

Two large events fall in the same month. On Tuesday, December 15, the first lockup releases up to 303 million shares (174 million Class A and 129 million Class N), worth about $38.2 billion at $126 and equal to 2.3% of the 13.22 billion shares outstanding.

On Monday, December 21, Anthropic joins the Nasdaq-100 before the open, under Nasdaq's Fast Entry rules for large new listings, which can qualify after 15 trading days. Nasdaq announced it after the close on December 3. The full reconstitution list comes after the close on December 11, and Anthropic also enters the Russell 1000 that day.

J.P. Morgan estimates index funds must buy about $12.7 billion. But Anthropic's public float is only about 7.4% of shares, and Nasdaq caps counted shares at three times the float for such companies, which produces an index weight near 1% and some estimates closer to $6 billion of buying.

The point: the $38.2 billion that becomes sellable on December 15 is two to three times the $12.7 billion (or $6 billion) that must be bought by December 21. Being able to sell is not the same as selling. Still, those two dates, not earnings, will set the stock this month.

7. Bitcoin: from $40,833 to $46,127
Bitcoin fell to $40,833 on Saturday, December 5, on Binance, its lowest since January 2024. Within three days it was $46,127 at 8:21 a.m. Seoul time on December 7, about 13% above the Saturday low and up 7.22% in 24 hours. The intraday high was $47,126.

The trigger was one sentence at 12:21 p.m. Eastern on December 5. Anthropic and OpenAI issued a joint statement saying that cryptographic weaknesses their experimental models found "are in the underlying mathematics and have always existed" and "aren't an immediate threat to the public." Both said they are moving their own systems to post-quantum cryptography in the first half of 2027. Neither said whether the signatures securing bitcoin are among the affected systems.

Prices moved in two stages. First a short squeeze: $174 million of short positions were liquidated in four hours, and total liquidations reached $947 million in 24 hours. Second, sentiment, though the Fear and Greed Index is still 8, or extreme fear. Price is up 13% and mood has not moved.

The open question is flows. US spot bitcoin ETFs lost $535.7 million on December 4, of which $528.4 million came from BlackRock's IBIT, and about $1.8 billion over the week. Monday night's ETF flows are the first read on whether fund money joined the weekend bounce.

Wednesday's Fed decision is the test. As of December 7, bitcoin is still about 23% lower than a week ago. If $45,700 holds, the bottom call gets louder; if it breaks, Saturday's low comes back into play.

8. What to watch this week
- Monday, 12/7: October consumer credit, the New York Fed's one-year inflation expectations, and the first day of 23-hour US equity trading.
- Tuesday, 12/8: FOMC day one; Lululemon, AutoZone and Synopsys report.
- Wednesday, 12/9: Nvidia's 10-Q deadline; Broadcom and Adobe report.
- Thursday, 12/10, 4 a.m. Seoul: FOMC decision and projections, Warsh press conference. 10:30 p.m.: November CPI. Also Costco, and Korea's double futures-options expiry.
- Friday, 12/11: US funding deadline; full Nasdaq-100 reconstitution list.
- 12/15: Anthropic's first lockup release. 12/21: Anthropic joins the Nasdaq-100.

In one line: this is not a week about whether the index rises; it is a week in which the market re-checks three sets of rules - rates, filings and funding. Rates answer early on December 10, the filing answers by December 9, the budget answers by midnight on December 11. In between, the bitcoin that broke over the weekend has already bounced, and Wednesday's decision will say whether the bounce is real.
"""

JA = """12月最初の週は金曜に大きく売られ、週末には暗号資産が崩れた。ところが12月7日午前8時20分（韓国時間）の米株先物は静かだ。S&P500先物は7,311.50で12月4日終値7,297.07を0.2%上回り、ナスダック100先物は27,000.25と0.2%高。土曜に40,833ドルまで下げたビットコインも46,127ドルに戻した。

静かなのはここまでだ。今週5日間に4つの答えが出る。12月9日（水）には米国の政策金利の決定とエヌビディアの四半期報告書（10-Q）の期限が重なり、12月10日（木）には11月の消費者物価が、12月11日（金）には米政府の暫定予算が切れる。

1. 金曜に売られたもの、残ったもの
12月4日のニューヨーク市場でS&P500は1.47%安の7,297.07、ナスダック総合は2.37%安の24,186.78、ダウは0.77%安の50,760.79で引けた。フィラデルフィア半導体指数は6.40%下落し、VIXは21.67へ17%超上昇した。エヌビディアは7.81%安となり、時価総額約2,900億ドルが消えた。

週末に物語は二つに分かれた。一つはビットコインで、土曜の安値は40,833ドルだった。もう一つは金利だ。米10年債利回りは月曜朝5.022%と12月4日の5.08%から0.06ポイント下がったが、5%を超えたままだ。金は1オンス3,827.8ドルと12月1日の3,627.7ドルから5.5%上昇。ドル指数は104.96、ドル・ウォンは1,316.66ウォン。

もう一点。12月6日（日）午後9時（米東部時間）から、米国の5取引所が1日23時間・週5日の取引を始めた。通常取引の前に、夜間の価格が作られるということだ。

2. 12月9日、金利と書類が同時に出る
FOMCは12月8〜9日に会合を開き、12月10日午前4時（韓国時間）に結果を発表する。政策金利を3.75〜4.00%から4.00〜4.25%へ25bp引き上げることは事実上決まっている。CMEフェドウォッチの織り込みは約95%、ロイターが調査したエコノミスト93人全員が同じ回答だった。

採決は11対1になり、ウォラー理事だけが50bpを主張して反対する可能性がある。今回重要なのは金利の数字より、その先の二つだ。

第一にドットプロット。委員の金利見通しを示すこの図は2027年末の水準を教える。前回は18人中8人が4.25〜4.50%を見ていた。今回は上振れしそうだ。難しいのは、ウォーシュ議長がこの公表自体に否定的で、先行的指針もほとんど出しておらず、会見も30分程度とみられることだ。ドットが消えれば市場は金利経路を読む材料を一つ失う。それ自体が変動要因になる。

第二に2027年1月。次の会合は1月26〜27日で、市場は追加利上げの確率を75%前後と見る。今週のCPIがその確率を動かす。

なおホワイトハウスとFRBの向きは逆だ。トランプ大統領は日曜に「大幅利下げ」を求めた。利上げをするFRBと、利下げを求める大統領が同じ週に発言している。

3. 12月10日、見出しはマイナス、コアは据え置き
11月CPIは12月10日午後10時30分（韓国時間）に発表される。市場中央値は前月比-0.1%、前年比3.7%、コアは前月比+0.2%、前年比2.9%だ。

見出しがマイナスなのはガソリンである。全米平均は11月16日の1ガロン3.805ドルから11月30日には3.505ドルへ8%下がった。10月が前月比+0.4%だったことと比べると、方向が完全に反転している。

計算上の理由もある。10月分には前年比がほとんど載っていない。2025年10月に政府閉鎖で価格を収集できず、比較する基準月がなかったためだ。11月は前年価格があるので3.7%という年率が戻る。つまり今回の発表は「インフレが折れた」というニュースではなく、「水準が再び見える」というニュースである。3.7%はFRBの目標2%を1.7ポイント上回る。

順序も覚えておきたい。CPIは決定の翌日に出る。12月の決定は変えられない。変えられるのは1月と3月の確率だ。コアが再び0.3%なら1月利上げに、0.2%なら「もう一度で止める」に重心が移る。

4. 12月9日、書類がなければエヌビディアは「適時」ではない
エヌビディアは12月4日午後4時45分（米東部時間）、四半期報告書の代わりに提出遅延通知（Form 12b-25）をSECに提出した。対象は10月25日終了の第3四半期。米国の規則では大規模加速提出企業の10-Q期限は四半期終了後40日で、それが12月4日だった。通知により5日延び、12月9日が最終日になる。

通知の内容は財務諸表の訂正ではない。壊れたのは数字を作る統制だ。11月8日に取締役会がジェンスン・フアンCEOと元メガスピード幹部の関係について独立調査を始め、従業員との関係、元幹部アジェイ・プリとスーパーマイクロ元営業責任者の関係、輸出管理違反の有無も含まれる。

会計面はより重い。内部統制（ICFR）の重大な欠陥を確認し、「経営陣が適切なトーン・アット・ザ・トップを示せなかった」「利益相反の申告義務が守られなかった」「内部通報の結果が適切な担当者へ報告されなかった」と認めた。その結果、2026年度10-Kの内部統制評価、PwCの監査意見の該当部分、4月と7月の四半期報告書の開示統制の結論は依拠できなくなった。

株価は12月4日138.81ドルで7.81%安、52週高値243.37ドルから43%低い。11月は25%下落し、2022年以来の悪い月になった。

12月9日までに出せば「適時」とみなされる。過ぎれば登録書類の使用や指数採用、機関投資家の要件に影響する。同日にはブロードコムの第4四半期決算とアドビの決算も出る。AIインフラ需要が数字で確認される最初の関門だ。

5. 12月11日、政府予算が切れる
米政府は10月1日から12月11日まで暫定予算（継続決議、P.L. 119-103）で動いている。これが切れれば12月12日から資金の空白が始まり、対象機関は業務を止める。

2027年度の本予算12法案で成立したものは一つもない。下院は3本を可決、上院はゼロ。11月の中間選挙で勝った民主党が1月に多数派になるため、今の議会は任期末の会期だ。

交渉は二筋。国防権限法（NDAA）や災害復旧、イラン軍事作戦に関する修正まで含む大きなパッケージか、3月まで延ばす短い暫定予算か。どちらでも目標は閉鎖回避で、制約は時間だ。

閉鎖が市場に与える影響は統計だ。昨年10月の閉鎖でCPIの基準月が消えたように、年末に再び止まれば12月の雇用・物価の発表が遅れるか空になる。今回3.7%が戻る理由が昨年の閉鎖であることを思えば、繰り返せば2027年1月の会合も数字なしで開かれる。

6. アンソロピック、15日に382億ドルが解け、21日に127億ドルが入る
アンソロピック（ANT）は12月4日126.00ドルで引けた。11月19日の上場以来の最高終値で、公開価格83ドルを52%上回る。52週の範囲は73.85〜128.27ドルだ。

同じ月に二つの大きな出来事が重なる。12月15日（火）に最初のロックアップが解除され、最大3億300万株（クラスA 1億7,400万株＋クラスN 1億2,900万株）が売れるようになる。126ドル換算で約382億ドル、発行済み132億2,000万株の2.3%だ。

12月21日（月）にはナスダック100に採用される。ナスダックは12月3日引け後に「ファスト・エントリー」での採用を発表した。新規上場企業が15取引日で入る経路である。全リストは12月11日引け後に出る。同日ラッセル1000にも入る。

指数連動資金の買いはJPモルガン推計で約127億ドル。ただしアンソロピックの浮動株は全体の7.4%にすぎない。ナスダックの算定規則は浮動株が33.3%未満の銘柄の算入株数を浮動株の3倍に制限するため、ウエートは1%前後となり、実際の買いは60億ドル程度という試算もある。

整理すると、12月15日に売れるようになる382億ドルは、12月21日の採用で新たに買う必要のある127億ドル（または60億ドル）の2〜3倍だ。売れることは売ることではない。それでも今月の株価を決めるのは決算ではなくこの二つの日付である。

7. ビットコイン、40,833ドルから46,127ドルへ
ビットコインは12月5日（土）にバイナンスで40,833ドルまで下げ、2024年1月以来の安値をつけた。そこから3日も経たない12月7日午前8時21分には46,127ドル。土曜の安値から13%高く、24時間で+7.22%。日中高値は47,126ドルだった。

引き金は12月5日午後12時21分（米東部時間）の一文だった。アンソロピックとオープンAIが共同声明を出し、「実験モデルの試験中に見つかった暗号の弱点は数学自体に元からあったもので、一般への差し迫った脅威ではない」と述べた。両社は2027年前半に自社システムをポスト量子暗号へ移すという。ビットコインの署名方式が該当するかは明言しなかった。

価格は二段階で動いた。第一にショートスクイーズ。4時間で1億7,400万ドルのショートが清算され、24時間の清算総額は9億4,700万ドル。第二に心理。それでも恐怖・強欲指数は8の「極度の恐怖」だ。価格は13%上がったが心理は動いていない。

課題は資金面だ。12月4日、米現物ビットコインETFから5億3,570万ドルが流出し、うち5億2,840万ドルがブラックロックのIBITだった。一週間で約18億ドルが抜けた。週末の反発にファンド資金が戻ったかは、月曜夜のETF動向で初めて分かる。

試練は水曜のFOMCだ。12月7日時点でビットコインは一週間前より23%低い。45,700ドルが守られれば底値論が強まり、割れれば土曜の安値が再び意識される。

8. 今週見るもの
- 12/7（月）：10月消費者信用、ニューヨーク連銀の1年期待インフレ、米株の23時間取引初日。
- 12/8（火）：FOMC初日、ルルレモン・オートゾーン・シノプシスの決算。
- 12/9（水）：エヌビディア10-Q期限、ブロードコム・アドビ決算。
- 12/10（木）午前4時：FOMC結果と経済見通し、ウォーシュ議長会見。午後10時30分：11月CPI。同日コストコ決算、韓国コスピの先物・オプション同時満期。
- 12/11（金）：米政府暫定予算の期限、ナスダック100全リスト。
- 12/15：アンソロピックのロックアップ解除。12/21：ナスダック100採用。

一行でまとめると、今週は指数の上下の週ではなく、市場が金利・書類・予算という三つの「ルール」を確かめ直す週だ。金利は12月10日未明に、書類は12月9日までに、予算は12月11日深夜に答えが出る。その間に、週末に崩れたビットコインは先に反発した。それが本物かは水曜の決定が教えてくれる。
"""

ZH = """12月第一周以周五的大跌收尾，周末加密货币再度崩塌。但12月7日周一上午8点20分（首尔时间），美股期货却很平静：标普500期货7,311.50，比12月4日收盘7,297.07高约0.2%；纳斯达克100期货27,000.25，涨0.2%。周六一度跌至40,833美元的比特币也回到46,127美元。

平静到此为止。这一周五个交易日内会出四个答案：12月9日（周三）美联储利率决议与英伟达季报（10-Q）期限同日到来，12月10日（周四）公布11月CPI，12月11日（周五）美国政府临时预算到期。

1. 周五卖掉了什么，又留下了什么
12月4日，标普500跌1.47%至7,297.07，纳斯达克综指跌2.37%至24,186.78，道指跌0.77%至50,760.79。费城半导体指数跌6.40%，VIX涨逾17%至21.67。英伟达跌7.81%，市值蒸发约2,900亿美元。

周末行情分成两条线。一是比特币，周六低点40,833美元；二是利率，美国10年期国债收益率周一早间为5.022%，较12月4日的5.08%回落0.06个百分点，但仍在5%以上。黄金报每盎司3,827.8美元，较12月1日的3,627.7美元上涨5.5%。美元指数104.96，美元兑韩元1,316.66。

还有一件事：12月6日周日晚9点（美东时间）起，美国五家交易所开始每周五天、每天23小时交易。常规开盘前，价格已经在夜间形成。

2. 12月9日：利率与文件同时出炉
FOMC于12月8日至9日开会，12月10日凌晨4点（首尔时间）公布结果。将政策利率从3.75%—4.00%上调25个基点至4.00%—4.25%几乎已成定局：CME FedWatch反映的概率约95%，路透调查的93位经济学家全部给出同一答案。

表决预计为11比1，理事沃勒可能主张50个基点而投反对票。比数字更重要的是之后两件事。

第一是点阵图。它显示官员对2027年底利率的预测。上次18人中有8人看到4.25%—4.50%，这次大概率上移。变数在于主席沃什一直主张少给前瞻指引，甚至讨论取消点阵图，记者会预计只有30分钟左右。如果点阵图消失，市场就少了一份解读利率路径的地图，这本身就是波动来源。

第二是2027年1月。下次会议在1月26日至27日，市场给再次加息约75%的概率。本周CPI会改变这个概率。

另需注意：白宫与美联储方向相反。特朗普总统周日要求“大幅降息”，而美联储正准备加息。

3. 12月10日：总体为负，核心不变
11月CPI于12月10日晚10点30分（首尔时间）公布。市场预期环比-0.1%、同比3.7%，核心CPI环比+0.2%、同比2.9%。

总体为负主要来自汽油：全美均价从11月16日的每加仑3.805美元降至11月30日的3.505美元，下跌8%，与10月环比+0.4%形成反转。

还有一个计算原因。10月报告几乎没有同比数据，因为2025年10月政府停摆期间未采集价格，缺少基期。11月有去年价格，3.7%的年率因此回归。所以这次不是“通胀已折返”的消息，而是“通胀水平重新可见”的消息。3.7%比美联储2%的目标高1.7个百分点。

顺序也重要。CPI在决议次日公布，改变不了12月，只能改变1月和3月的概率。核心若重回0.3%，1月加息压力上升；若降至0.2%，“再加一次就停”的观点会占上风。

4. 12月9日：没有文件，英伟达就不算“及时”
12月4日下午4点45分（美东时间），英伟达没有提交季报，而是向SEC提交了延迟通知（Form 12b-25）。对象是10月25日结束的第三季度。按美国规则，大型加速申报企业的10-Q期限为季度结束后40天，即12月4日；提交通知可延长5个日历日，最后期限为12月9日。

通知内容不是财报需要重述，崩塌的是生成数字的内部控制。11月8日董事会启动对黄仁勋CEO与Megaspeed前高管关系的独立调查，涵盖其与员工的关系、前高管Ajay Puri与Supermicro前销售负责人的关系，以及是否违反出口管制。

会计层面更重。公司确认财务报告内部控制（ICFR）存在重大缺陷：高层“未能建立恰当的基调”，未按行为准则披露利益冲突关系，举报热线的处理结果未上报到相应负责人。因此，2026财年10-K中的内控结论、普华永道审计意见的相关部分，以及4月和7月季报的披露控制结论都不再可信。

股价12月4日收于138.81美元，跌7.81%，较52周高点243.37美元低43%。11月下跌25%，为2022年以来最差月份。

在12月9日前提交即视为“及时”。逾期会影响注册文件使用、指数纳入和机构投资资格。同日还有博通第四季度财报与Adobe财报，这是AI基础设施需求第一次以数字形式接受检验。

5. 12月11日：政府资金到期
美国政府目前依据临时拨款法案（P.L. 119-103）运转，覆盖10月1日至12月11日。若没有替代法案，12月12日起出现资金缺口，相关机构将停摆。

2027财年12项常规拨款法案无一成为法律。众议院通过3项，参议院0项。11月中期选举获胜的民主党将于1月成为多数党，因此现在是任期尾声的跛脚鸭国会。

谈判分两条路：包含国防授权法（NDAA）、灾害救助和伊朗军事行动修正案的打包方案，或延长至3月的短期拨款。目标都是避免停摆，限制是时间。

停摆对市场的影响是数据。去年10月的停摆让CPI失去基期；若年底再次停摆，12月就业和通胀数据将延迟或缺失。考虑到本周3.7%的回归正是去年停摆的结果，重演意味着2027年1月会议也在没有数据的情况下召开。

6. Anthropic：15日解禁382亿美元，21日买入127亿美元
Anthropic（ANT）12月4日收于126.00美元，为11月19日上市以来最高收盘，比83美元发行价高52%。52周区间为73.85至128.27美元。

同一个月里两件大事叠加。12月15日（周二）首批锁定期解除，最多3.03亿股（A类1.74亿股＋N类1.29亿股）可售，按126美元计约382亿美元，相当于132.2亿总股本的2.3%。

12月21日（周一）开盘前纳入纳斯达克100。纳斯达克12月3日收盘后宣布以“快速纳入”方式实施，新上市公司可在15个交易日后进入。完整名单于12月11日收盘后公布，同日还将进入罗素1000。

摩根大通估算指数基金需买入约127亿美元。但Anthropic流通股仅约7.4%，纳斯达克对流通比例低于33.3%的公司按流通股3倍计算，权重约为1%，也有估算认为实际买入约60亿美元。

要点是：12月15日可卖的382亿美元，是12月21日必须买入的127亿（或60亿）的两到三倍。可以卖不等于会卖。但决定本月股价的不是财报，而是这两个日期。

7. 比特币：从40,833美元到46,127美元
比特币12月5日（周六）在币安跌至40,833美元，为2024年1月以来最低。不到三天，12月7日上午8点21分报46,127美元，较周六低点高约13%，24小时涨7.22%，盘中高点47,126美元。

导火索是12月5日美东时间下午12点21分的一句话。Anthropic与OpenAI联合声明称，实验模型测试中发现的密码学弱点“存在于底层数学之中，一直存在”，且“不构成对公众的即时威胁”。两家公司表示将在2027年上半年把自家系统迁移至后量子密码，但未说明保护比特币的签名算法是否属于受影响范围。

价格分两步走。先是空头挤压：4小时内1.74亿美元空头被清算，24小时清算总额9.47亿美元。其次是情绪，但恐惧与贪婪指数仍为8（极度恐惧）。价格涨了13%，情绪却没动。

剩下的是资金面。12月4日美国现货比特币ETF净流出5.357亿美元，其中5.284亿美元来自贝莱德IBIT，一周约流出18亿美元。周末反弹是否有基金资金参与，要看周一晚间ETF数据。

周三是考验。截至12月7日，比特币仍比一周前低约23%。守住45,700美元，见底论会增强；跌破，周六低点将重回视野。

8. 本周看点
- 12/7（周一）：10月消费信贷、纽约联储一年期通胀预期、美股23小时交易首日。
- 12/8（周二）：FOMC第一天，Lululemon、AutoZone、新思科技财报。
- 12/9（周三）：英伟达10-Q期限，博通、Adobe财报。
- 12/10（周四）凌晨4点：FOMC结果与经济预测、沃什记者会；晚10点30分：11月CPI；同日Costco财报、韩国KOSPI期货期权同时到期。
- 12/11（周五）：美国政府临时预算到期、纳斯达克100完整名单。
- 12/15：Anthropic首批解禁。12/21：纳入纳斯达克100。

一句话：本周不是指数涨跌的一周，而是市场重新确认利率、文件、预算这三套“规则”的一周。利率在12月10日凌晨给出答案，文件在12月9日前，预算在12月11日午夜前。其间，周末崩塌的比特币已经先行反弹，而周三的决定会说明这轮反弹是真是假。
"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "report",
    "store": "K-Trend Market",
    "priceKrw": 0,
    "releaseDate": "2026-12-07",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5, G6, G7],
    "affiliateUrl": "https://stock.naver.com/",
    "affiliatePlatform": "Coupang",
    "i18n": {
        "ko": {
            "title": "12월 9일 하루에 금리·엔비디아 서류·예산이 겹친다 — 12월 둘째 주 빅위크 프리뷰와 주말 비트코인 반등",
            "summary": "12월 7일(월) 아침 미국 지수 선물은 S&P 500 7,311.50(+0.2%), 나스닥100 27,000.25(+0.2%)로 조용하다. 그러나 이번 주 5일 안에 네 개의 답이 나온다. 12월 9일 FOMC(4.00~4.25%, 25bp 인상 95% 반영)와 엔비디아 10-Q 연장기한, 12월 10일 11월 CPI(-0.1% m/m·3.7% y/y·근원 +0.2%·2.9% 예상), 12월 11일 미 정부 임시예산 종료다. 주말 비트코인은 토요일 40,833달러까지 밀렸다가 앤트로픽·오픈AI의 '즉각적 위협 아님' 공동성명과 숏스퀴즈로 12월 7일 오전 46,127달러(+7.22%)까지 반등했다. 앤트로픽은 12월 15일 락업 3억300만 주(약 382억 달러)가 풀리고 12월 21일 나스닥100에 편입되며 패시브 매수는 약 127억 달러(JPM)다.",
            "description": KO,
            "tasteReview": [
                "12/7 08:20 KST 선물: S&P500 7,311.50(12/4 7,305.00 대비 +0.09%, 현물 7,297.07 대비 +0.2%) · 나스닥100 27,000.25(+0.23%) · 다우 +60p(50,820.8). CNBC 12/6 18:19 ET: S&P 보합·나스닥100 +0.4%",
                "12/7 08:2x KST: 10년물 5.022%(12/4 5.08%) · DXY 104.96(+0.06%) · 금 $3,827.8(+1.18%, 12/1 3,627.7 대비 +5.5%) · 은 $46.77 · WTI $82.94(-0.25%) · 원·달러 1,316.66",
                "12/4 종가: S&P500 7,297.07(-1.47%) · 나스닥 24,186.78(-2.37%) · 다우 50,760.79(-0.77%) · 러셀2000 2,772.91(-0.21%) · SOX 9,362.48(-6.40%) · VIX 21.67(+17.39%)",
                "FOMC 12/8~9 → 12/10 04:00 KST 발표: 3.75~4.00% → 4.00~4.25% +25bp. CME 페드워치 약 95%, 로이터 설문 93명 전원 25bp. MNI 예상 표결 11-1(월러 50bp 반대). 점도표·SEP 발표, 워시 의장 회견 30분 안팎 예상. 10년물 5%대, 3분기 명목성장 6%(RSSMUS). 트럼프 대통령 일요일 '대폭 인하' 요구(WaPo). 다음 회의 2027-01-26~27",
                "CPI 12/10 22:30 KST: 헤드라인 -0.1% m/m·3.7% y/y, 근원 +0.2%·2.9%(Kalshi 중앙값, -0.1% 확률 44%). 10월 CPI +0.4% m/m. 휘발유 전국 평균 $3.805(11/16)→$3.505(11/30), EIA. 10월 보고서는 2025년 셧다운으로 연간치 미발표, 11월에 3.7% 복원",
                "엔비디아: 12/4 Form 12b-25(16:45 ET) 제출, 10-Q 대상 분기 10/25 종료, 원 기한 12/4(40일), 연장 기한 12/9. 사유: 11/8 이사회 독립 조사, ICFR 중요 취약점(톤 앳 더 톱·이해상충 미신고·핫라인 에스컬레이션), 2026 10-K 내부통제·PwC 의견·4월/7월 분기 공시통제 불신뢰, 대만 수출 통제 재검토. NVDA 138.81(-7.81%), 52주 124.50~243.37, 고점 대비 -43%, 11월 -25%",
                "미 예산: 계속결의안 P.L. 119-103이 12/11(금) 종료, 12/12부터 펀딩 갭 가능. FY2027 정규 예산 12개 중 법 통과 0개(하원 3개 통과·상원 0개). NDAA·재난구호·이란 수정안 포함 패키지 vs 3월까지 단기 CR 협상. 올해 세 번째 셧다운 위험",
                "앤트로픽(ANT): 12/4 126.00(+4.10%), 52주 73.85~128.27, 공모가 83달러(11/19 상장). 12/15 1차 락업 최대 3억300만 주(A 1억7,400만+N 1억2,900만)=126달러 기준 약 382억 달러, 발행주식 132.2억 주의 2.3%. 12/21 개장 전 나스닥100 편입(Fast Entry, 12/3 발표), 전체 명단 12/11, 같은 날 러셀1000. JP모건 패시브 매수 약 127억 달러, 유통주식 7.4%·가중치 약 1%로 60억 달러 추정도",
                "비트코인: 12/5(토) 저점 40,833(바이낸스)/40,797(CoinGlass) → 12/6 고점 47,247(블룸버그)/47,314(바이낸스) → 12/7 08:21 KST 46,127(+7.22%), 일중 42,935~47,126. 저점 대비 +13%, 주간 약 -23%. 숏 청산 4시간 1.74억·24시간 9.47억 달러. 12/5 12:21 ET 앤트로픽·오픈AI 공동성명. 12/4 ETF 순유출 5.357억(IBIT 5.284억), 주간 약 18억. F&G 8(12/6). 이더 1,429.75(+7.65%)",
                "12/7(월) 23/5 거래 개시(12/6 21:00 ET, 5개 거래소). 12/7 소비자신용·뉴욕연은 1년 기대인플레이션. 12/8 룰루레몬·오토존·시놉시스. 12/9 브로드콤 FQ4·어도비. 12/10 코스트코·코스피 선물옵션 동시만기. 12/17 마이크론",
            ],
            "tips": "이 글은 공개된 시장 데이터와 보도를 정리한 정보 기록이며 특정 종목의 매매를 권하지 않습니다. 지수·주가는 2026년 12월 4일(미국 동부시간) 정규장 종가로 Yahoo Finance에서 확인했고, 선물·원자재·환율은 12월 7일 08시 20분(한국시간) 조회값입니다. 엔비디아 10-Q 기한(12월 9일)은 SEC Rule 12b-25에 따른 계산이며 회사가 공시한 날짜가 아닙니다. FOMC·CPI 수치는 시장 반영 확률과 기관 전망이고 결과가 아닙니다. 비트코인은 24시간 거래라 시점별 값이 다르며, 금리·지수 일정은 발표 기관 안내에 따라 변경될 수 있습니다.",
        },
        "en": {
            "title": "Rates, Nvidia's filing and the funding deadline all land on December 9 — the big week ahead and bitcoin's weekend rebound",
            "summary": "US equity futures were quiet on Monday morning, December 7: S&P 500 futures at 7,311.50 (+0.2%) and Nasdaq-100 futures at 27,000.25 (+0.2%). Four answers arrive within five days. December 9 brings the FOMC decision (a 25bp hike to 4.00-4.25% is 95% priced) and Nvidia's 10-Q extension deadline. December 10 brings November CPI (-0.1% m/m, 3.7% y/y, core +0.2% and 2.9% expected). December 11 is the US funding deadline. Bitcoin fell to $40,833 on Saturday, then rebounded to $46,127 by the morning of December 7 (+7.22%) after a joint statement from Anthropic and OpenAI and a short squeeze. Anthropic's first lockup releases 303 million shares (about $38 billion at $126) on December 15, six days before it joins the Nasdaq-100, where J.P. Morgan estimates $12.7 billion of passive buying.",
            "description": EN,
            "tasteReview": [
                "12/7 08:20 KST futures: S&P 500 7,311.50 (+0.09% vs the 12/4 futures close of 7,305.00, +0.2% vs the 7,297.07 cash close), Nasdaq-100 27,000.25 (+0.23%), Dow futures +60 points (50,820.8). CNBC at 18:19 ET on 12/6: S&P flat, Nasdaq-100 +0.4%",
                "12/7 08:2x KST: 10-year Treasury 5.022% (5.08% on 12/4), DXY 104.96 (+0.06%), gold $3,827.8 (+1.18%, +5.5% from $3,627.7 on 12/1), silver $46.77, WTI $82.94 (-0.25%), USD/KRW 1,316.66",
                "12/4 close: S&P 500 7,297.07 (-1.47%), Nasdaq composite 24,186.78 (-2.37%), Dow 50,760.79 (-0.77%), Russell 2000 2,772.91 (-0.21%), SOX 9,362.48 (-6.40%), VIX 21.67 (+17.39%)",
                "FOMC 12/8-9, announced 12/10 04:00 KST: 3.75-4.00% to 4.00-4.25%, +25bp. CME FedWatch about 95%; all 93 economists in the Reuters poll expected 25bp. MNI expects an 11-1 vote with Waller dissenting for 50bp. Dot plot and SEP due; Warsh press conference expected to run about 30 minutes. 10-year near 5%; Q3 nominal growth 6% (RSSMUS). Trump called for a big cut on Sunday (WaPo). Next meeting 2027-01-26/27",
                "CPI 12/10 22:30 KST: headline -0.1% m/m and 3.7% y/y, core +0.2% and 2.9% (Kalshi median; 44% chance of exactly -0.1%). October CPI was +0.4% m/m. National average gasoline $3.805 (11/16) to $3.505 (11/30), EIA. October's report omitted annual figures because of the 2025 shutdown; November restores the 3.7% rate",
                "Nvidia: Form 12b-25 filed 12/4 at 16:45 ET for the quarter ended 10/25; original deadline 12/4 (40 days), extended deadline 12/9. Reasons: board investigation opened 11/8, material weaknesses in ICFR (tone at the top, undisclosed conflicts, hotline escalation), prior 10-K control conclusion, the related PwC opinion and the April/July disclosure-control conclusions no longer reliable, Taiwan export control review. NVDA $138.81 (-7.81%), 52-week 124.50-243.37, 43% below the high, November -25%",
                "US funding: continuing resolution P.L. 119-103 expires 12/11 (Friday); a funding gap can begin 12/12. None of the 12 FY2027 bills is law (House passed 3, Senate 0). Talks between a package with the NDAA, disaster relief and an Iran amendment and a narrow CR into March. Third shutdown risk this year",
                "Anthropic (ANT): $126.00 on 12/4 (+4.10%), 52-week 73.85-128.27, IPO at $83 on 11/19. 12/15 first lockup up to 303 million shares (174 million Class A plus 129 million Class N), about $38.2 billion at $126, or 2.3% of 13.22 billion shares. Nasdaq-100 Fast Entry confirmed 12/3, effective before the open on 12/21; full list 12/11, Russell 1000 the same day. J.P. Morgan estimates about $12.7 billion of passive buying; with a 7.4% float and about a 1% weight some estimates are closer to $6 billion",
                "Bitcoin: Saturday 12/5 low $40,833 (Binance) / $40,797 (CoinGlass), Sunday high $47,247 (Bloomberg) / $47,314 (Binance), then $46,127 at 08:21 KST on 12/7 (+7.22%), intraday 42,935-47,126. About +13% off the low, still about -23% on the week. $174 million of shorts liquidated in four hours, $947 million in 24 hours. Joint Anthropic-OpenAI statement at 12:21 ET on 12/5. ETFs lost $535.7 million on 12/4 (IBIT $528.4 million) and about $1.8 billion on the week. Fear and Greed 8 on 12/6. Ether $1,429.75 (+7.65%)",
                "12/7: 23-hour trading begins (21:00 ET on 12/6, five exchanges); October consumer credit; NY Fed one-year inflation expectations. 12/8 Lululemon, AutoZone, Synopsys. 12/9 Broadcom FQ4, Adobe. 12/10 Costco and Korea's double futures-options expiry. 12/17 Micron",
            ],
            "tips": "This article summarizes public market data and reporting and is not investment advice. Index and stock prices are December 4, 2026 regular-session closes from Yahoo Finance; futures, commodities and FX were read at 08:20 KST on December 7, 2026. Nvidia's December 9 deadline is calculated under SEC Rule 12b-25, not a company-announced date. FOMC and CPI figures here are market-implied probabilities and institutional forecasts, not outcomes. Bitcoin trades 24 hours, so values differ by time, and schedules can change.",
        },
        "ja": {
            "title": "12月9日に金利・エヌビディアの書類・予算が重なる — ビッグウィークの予習と週末のビットコイン反発",
            "summary": "12月7日（月）朝の米株先物は静かだ。S&P500先物7,311.50（+0.2%）、ナスダック100先物27,000.25（+0.2%）。だが今週5日間に4つの答えが出る。12月9日のFOMC（4.00〜4.25%への25bp利上げを95%織り込み）とエヌビディアの10-Q延長期限、12月10日の11月CPI（前月比-0.1%・前年比3.7%、コア+0.2%・2.9%予想）、12月11日の米政府暫定予算の期限だ。週末のビットコインは土曜40,833ドルまで下げた後、アンソロピックとオープンAIの共同声明とショートスクイーズで12月7日朝46,127ドル（+7.22%）に反発。アンソロピックは12月15日に最大3億300万株（126ドル換算約382億ドル）が解禁され、12月21日にはナスダック100に採用される。パッシブ買いはJPモルガン推計で約127億ドル。",
            "description": JA,
            "tasteReview": [
                "12/7 08:20 KST先物: S&P500 7,311.50（12/4先物終値7,305.00比+0.09%、現物7,297.07比+0.2%）、ナスダック100 27,000.25（+0.23%）、ダウ先物+60pt（50,820.8）。CNBC 12/6 18:19 ET: S&P横ばい・ナスダック100 +0.4%",
                "12/7 08:2x KST: 米10年債5.022%（12/4は5.08%）、ドル指数104.96（+0.06%）、金3,827.8ドル（+1.18%、12/1の3,627.7から+5.5%）、銀46.77ドル、WTI 82.94ドル（-0.25%）、ドル・ウォン1,316.66",
                "12/4終値: S&P500 7,297.07（-1.47%）、ナスダック総合24,186.78（-2.37%）、ダウ50,760.79（-0.77%）、ラッセル2000 2,772.91（-0.21%）、SOX 9,362.48（-6.40%）、VIX 21.67（+17.39%）",
                "FOMC 12/8〜9、12/10 04:00 KST発表: 3.75〜4.00%から4.00〜4.25%へ+25bp。CMEフェドウォッチ約95%、ロイター調査のエコノミスト93人全員が25bp。MNIは11対1（ウォラー理事が50bp主張）を予想。ドットプロットとSEPを公表、ウォーシュ議長会見は30分程度の見込み。10年債5%台、第3四半期の名目成長6%（RSSMUS）。トランプ大統領は日曜に大幅利下げを要求（WaPo）。次回会合2027年1月26〜27日",
                "CPI 12/10 22:30 KST: ヘッドライン-0.1% m/m・3.7% y/y、コア+0.2%・2.9%（Kalshi中央値、-0.1%の確率44%）。10月CPIは+0.4%。全米ガソリン平均3.805ドル（11/16）→3.505ドル（11/30、EIA）。10月分は2025年の閉鎖で年率を出せず、11月に3.7%が復元",
                "エヌビディア: 12/4 16:45 ETにForm 12b-25提出、対象は10/25終了四半期、本来の期限12/4（40日）、延長期限12/9。理由は11/8の取締役会独立調査、ICFRの重大欠陥（トーン・アット・ザ・トップ、利益相反の未申告、ホットラインの未エスカレーション）、2026年10-Kの内控評価・PwC意見・4月/7月の開示統制が依拠不可、台湾輸出管理の再検討。NVDA 138.81ドル（-7.81%）、52週124.50〜243.37、高値から-43%、11月-25%",
                "米予算: 継続決議P.L. 119-103が12/11（金）に切れ、12/12から資金空白の可能性。FY2027の本予算12本で成立ゼロ（下院3本可決・上院0本）。NDAA・災害復旧・イラン修正を含むパッケージか3月までの短期CRかを交渉。今年3度目の閉鎖リスク",
                "アンソロピック（ANT）: 12/4 126.00ドル（+4.10%）、52週73.85〜128.27、公開価格83ドル（11/19上場）。12/15に最初のロックアップ最大3億300万株（A 1億7,400万＋N 1億2,900万）、126ドル換算約382億ドル、発行済み132.2億株の2.3%。12/21寄り前からナスダック100採用（Fast Entry、12/3発表）、全リストは12/11、同日ラッセル1000。JPモルガンはパッシブ買い約127億ドル、浮動株7.4%・ウエート約1%で60億ドル程度との試算も",
                "ビットコイン: 12/5（土）安値40,833ドル（バイナンス）/40,797ドル（CoinGlass）、12/6高値47,247ドル（ブルームバーグ）/47,314ドル（バイナンス）、12/7 08:21 KSTに46,127ドル（+7.22%）、日中42,935〜47,126。安値から+13%、週間では約-23%。ショート清算は4時間1.74億ドル・24時間9.47億ドル。12/5 12:21 ETにアンソロピックとオープンAIの共同声明。12/4のETF流出5.357億ドル（IBIT 5.284億）、週間約18億ドル。恐怖・強欲指数8（12/6）。イーサ1,429.75ドル（+7.65%）",
                "12/7から23時間取引開始（12/6 21:00 ET、5取引所）。12/7消費者信用・NY連銀1年期待インフレ。12/8ルルレモン・オートゾーン・シノプシス。12/9ブロードコム第4四半期・アドビ。12/10コストコ・韓国コスピの先物オプション同時満期。12/17マイクロン",
            ],
            "tips": "本記事は公開された市場データと報道を整理した情報記録であり、個別銘柄の売買を推奨するものではありません。指数・株価は2026年12月4日の通常取引終値（Yahoo Finance）、先物・商品・為替は12月7日08時20分（韓国時間）の値です。エヌビディアの12月9日期限はSEC Rule 12b-25に基づく計算で、会社が公表した日付ではありません。FOMC・CPIの数値は市場の織り込みと機関予想であり結果ではありません。ビットコインは24時間取引のため時点により値が異なり、日程は変更されることがあります。",
        },
        "zh": {
            "title": "12月9日利率、英伟达文件与政府预算同时到期 — 大周前瞻与周末比特币反弹",
            "summary": "12月7日周一早间美股期货平静：标普500期货7,311.50（+0.2%），纳斯达克100期货27,000.25（+0.2%）。但这一周五个交易日内会出四个答案：12月9日FOMC（加息25个基点至4.00—4.25%，已反映约95%）与英伟达10-Q延长期限；12月10日11月CPI（预计环比-0.1%、同比3.7%，核心+0.2%、2.9%）；12月11日美国政府临时预算到期。比特币周六跌至40,833美元后，在Anthropic与OpenAI联合声明和空头挤压下，12月7日上午回升至46,127美元（+7.22%）。Anthropic将于12月15日解禁最多3.03亿股（按126美元约382亿美元），12月21日纳入纳斯达克100，摩根大通估算被动买入约127亿美元。",
            "description": ZH,
            "tasteReview": [
                "12/7 08:20首尔时间期货：标普500 7,311.50（较12/4期货收盘7,305.00涨0.09%，较现货7,297.07涨0.2%），纳斯达克100 27,000.25（+0.23%），道指期货+60点（50,820.8）。CNBC 12/6 18:19 ET：标普持平，纳斯达克100 +0.4%",
                "12/7 08:2x首尔时间：10年期美债5.022%（12/4为5.08%），美元指数104.96（+0.06%），黄金3,827.8美元（+1.18%，较12/1的3,627.7上涨5.5%），白银46.77美元，WTI 82.94美元（-0.25%），美元兑韩元1,316.66",
                "12/4收盘：标普500 7,297.07（-1.47%），纳指24,186.78（-2.37%），道指50,760.79（-0.77%），罗素2000 2,772.91（-0.21%），费半9,362.48（-6.40%），VIX 21.67（+17.39%）",
                "FOMC 12/8—9，12/10 04:00首尔时间公布：3.75—4.00%升至4.00—4.25%，+25bp。CME FedWatch约95%，路透调查93位经济学家全部预计25bp。MNI预计11比1，沃勒主张50bp并投反对票。点阵图与SEP公布，沃什记者会预计约30分钟。10年期在5%附近，第三季度名义增长6%（RSSMUS）。特朗普周日要求大幅降息（WaPo）。下次会议2027年1月26—27日",
                "CPI 12/10 22:30首尔时间：总体环比-0.1%、同比3.7%，核心+0.2%、2.9%（Kalshi中位数，-0.1%概率44%）。10月CPI环比+0.4%。全美汽油均价3.805美元（11/16）降至3.505美元（11/30，EIA）。10月报告因2025年停摆未公布同比，11月恢复3.7%",
                "英伟达：12/4 16:45 ET提交Form 12b-25，对象为10/25结束季度，原期限12/4（40天），延长期限12/9。原因包括11/8董事会独立调查、ICFR重大缺陷（高层基调、未申报利益冲突、举报热线未上报）、2026年10-K内控结论与普华永道意见及4月/7月披露控制不再可信、台湾出口管制复核。NVDA 138.81美元（-7.81%），52周124.50—243.37，距高点-43%，11月-25%",
                "美国预算：临时拨款P.L. 119-103于12/11（周五）到期，12/12起可能出现资金缺口。FY2027十二项拨款法案无一成为法律（众议院通过3项，参议院0项）。谈判包括含NDAA、灾害救助和伊朗修正案的一揽子方案，或延长至3月的短期法案。今年第三次停摆风险",
                "Anthropic（ANT）：12/4收126.00美元（+4.10%），52周73.85—128.27，11/19以83美元上市。12/15首批解禁最多3.03亿股（A类1.74亿＋N类1.29亿），按126美元约382亿美元，占132.2亿总股本2.3%。纳斯达克12/3确认快速纳入，12/21开盘前生效，完整名单12/11，同日进入罗素1000。摩根大通估算被动买入约127亿美元；流通股7.4%、权重约1%，也有约60亿美元的估算",
                "比特币：12/5（周六）低点40,833美元（币安）/40,797美元（CoinGlass），12/6高点47,247美元（彭博）/47,314美元（币安），12/7 08:21首尔时间46,127美元（+7.22%），盘中42,935—47,126。较低点+13%，全周仍约-23%。空头清算4小时1.74亿美元、24小时9.47亿美元。12/5 12:21 ET Anthropic与OpenAI联合声明。12/4 ETF流出5.357亿美元（IBIT 5.284亿），一周约18亿美元。恐惧贪婪指数8（12/6）。以太坊1,429.75美元（+7.65%）",
                "12/7起23小时交易开始（12/6 21:00 ET，五家交易所）；12/7消费信贷、纽约联储一年期通胀预期。12/8 Lululemon、AutoZone、新思科技。12/9博通第四财季、Adobe。12/10 Costco、韩国KOSPI期货期权同时到期。12/17美光",
            ],
            "tips": "本文整理公开市场数据与报道，不构成任何个股买卖建议。指数与股价为2026年12月4日常规交易收盘（Yahoo Finance），期货、商品与汇率为12月7日08:20（首尔时间）数据。英伟达的12月9日期限按SEC Rule 12b-25计算，并非公司公布日期。FOMC与CPI数字为市场反映概率与机构预测，不是结果。比特币24小时交易，数值因时点而异，日程可能变更。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
