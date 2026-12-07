#!/usr/bin/env python3
"""트랙1 — 2026-12-08(화) 12/7 미장 마감: 칩 매도·플랫폼 상승·테슬라 합병 결렬·비트코인 반등 (4개국어).

실측 근거 (2026-12-08 08:2x~08:5x KST)
 - 12/7 종가: S&P 500 7,222.54(-1.02%) · 나스닥 23,826.04(-1.49%) · 다우 50,420.61(-0.67%)
   SOX 8,991.85(-3.96%) · 러셀2000 2,725.26(-1.72%) · VIX 23.26(+7.34%) · 나스닥100 -1.64%
 - NVDA 130.87(-5.72%, 거래량 325.8M vs 3개월 평균 198.5M) · TSLA 368.12(-10.36%)
   META 650.60(+3.98%) · MSFT +1.90% · AAPL +1.04% · GOOGL +0.90% · AMZN +0.29%
   MU -6.73% · AMD -4.98% · TSM -4.91% · CRWV -5.65% · SNDK -11.35% · SHOP +3.78%
   SPCX 128.20(-2.89%) · ANT 115.68(-8.19%)
 - 섹터: XLC +1.74%만 상승, XLK -2.23% · XLI -2.19% · XLY -2.18% · SMH -3.96% · IGV -2.14%
 - 매크로: 10년물 5.004% · DXY 104.605 · 금 3,809.90(+0.66%) · 은 45.575(+1.14%) · WTI 81.20 · 원·달러 1,312.42
 - 비트코인: 토 저점 40,810.66 → 월 고점 48,736.65 → 12/8 08:2x 47,793(+3.55%/24h). 주간 -22.6%,
   9주 연속 하락. ETF 주간 -18억 달러(금요일 -5.357억, IBIT -5.284억). 이더 1,455.54(+1.51%)
 - 이미지: 데이터 카드 8장(1200×1600, 로컬 PIL), AI 생성 0장.
"""
from brand_bf_common import publish

SLUG = "us-close-2026-12-07-nvidia-10q-tesla-spacex-merger-ends-meta-muse-eu-bitcoin-rebound"
P = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object/public/post-images/"
C = P + "mk-1208-cover.jpg"
G1 = P + "mk-1208-board.jpg"
G2 = P + "mk-1208-rotation.jpg"
G3 = P + "mk-1208-nvidia.jpg"
G4 = P + "mk-1208-tesla.jpg"
G5 = P + "mk-1208-meta.jpg"
G6 = P + "mk-1208-btc.jpg"
G7 = P + "mk-1208-week.jpg"

KO = """12월 7일 월요일 뉴욕 시장에서 가장 많이 팔린 것은 AI 칩이었고, 가장 많이 산 것은 AI를 파는 플랫폼이었다. S&P 500은 1.02% 내린 7,222.54, 나스닥은 1.49% 내린 23,826.04, 다우는 0.67% 내린 50,420.61로 마감했다. 필라델피아 반도체지수는 3.96% 빠져 9,000선 아래(8,991.85)로 내려왔다.

그런데 같은 날 메타는 3.98% 올랐고 마이크로소프트는 1.90% 올랐다. S&P 500 11개 섹터 가운데 플러스는 커뮤니케이션서비스(+1.74%) 하나뿐이었지만, 그 한 칸이 메타와 알파벳이 있는 칸이다. 'AI가 꺾였다'와 'AI 안에서 자리가 옮겨갔다'는 다른 이야기다.

1. 마감 숫자
- S&P 500 7,222.54 (-74.53, -1.02%) · 장중 7,200.67~7,265.63
- 나스닥 종합 23,826.04 (-360.74, -1.49%) · 10월 고점 대비 13% 이상 낮음
- 나스닥100 -1.64% · 다우 50,420.61 (-340.18, -0.67%) · 러셀2000 2,725.26 (-1.72%)
- 필라델피아 반도체지수(SOX) 8,991.85 (-370.64, -3.96%) — 금요일 -6.40%에 이어 이틀 연속
- VIX 23.26 (+1.59, +7.34%) · 장중 21.33~24.71

같은 시간 매크로는 조용했다. 10년물 미국 국채 금리는 5.004%로 금요일 5.022%에서 소폭 내렸고, 달러지수는 104.605(-0.25%), 금은 온스당 3,809.90달러(+0.66%)다. WTI는 배럴당 81.20달러(-0.48%), 원·달러 환율은 1,312.42원이다. 지수를 민 것은 금리가 아니라 종목이었다.

2. 엔비디아: 서류가 없으면 '정시'가 아니다
엔비디아는 5.72% 내린 130.87달러로 마감했다. 금요일 7.81% 하락에 이어 이틀째다. 거래량은 3억2,580만 주로 3개월 평균(1억9,850만 주)보다 64% 많았다. 장중 저점에서는 10월 고점 대비 45% 넘게 빠졌고, 그 폭은 시가총액 2조 달러가 넘는다.

원인은 실적이 아니라 서류다. 엔비디아는 12월 4일 장 마감 뒤 분기보고서(10-Q) 대신 지연 사유서(Form 12b-25)를 냈다. 대상 분기는 10월 25일에 끝난 3분기이고, 원래 기한은 12월 4일이었다. 사유서를 내면 5일이 붙는다. 마지막 날이 12월 9일 수요일이고, 그날까지 내면 '정시'로 본다. 추가 연장은 없다.

사유서에 적힌 것은 네 가지 내부회계관리제도(ICFR) 중요 취약점이다. 경영진이 기업문화의 기준(톤 앳 더 톱)을 세우지 못했고, 임원들이 코드 오브 컨덕트가 요구하는 관계 신고를 하지 않았고, 그 정보가 재무보고 담당자에게 제때 가지 않았고, 제보 핫라인의 결과가 회계 담당자에게 올라가지 않았다. 회사는 이미 낸 재무제표가 틀렸다는 뜻은 아니라고 밝혔지만, 앞으로 틀릴 수 있다는 경고는 남겼다.

숫자 하나가 이 사안을 키웠다. 대만에 본사를 둔 고객 매출이 10월 25일까지 분기에 303억 달러로, 전체 매출 1,158억 달러의 26%다. 엔비디아는 이 매출을 청구지가 아니라 고객 본사 기준으로 잡았고, 그 변경으로 동남아로 최종 출하된 물량을 가려내기 어려워졌다. 회사는 대만의 통제 품목 출하를 다시 검토하고 있다고 적었다. 로이터는 소식통 두 명을 인용해 미국 증권거래위원회(SEC)가 엔비디아의 회계 문제를 살펴보고 있다고 전했다.

정치 일정도 겹친다. 젠슨 황 최고경영자는 12월 10일 목요일 하원 정보위원회 전체 회의에 비공개로 출석한다. JD 밴스 부통령은 월요일 황 CEO의 지난주 증언이 "의회가 수출 통제를 강화해야 한다"는 쪽을 강조했다고 말했다. 반면 토드 블랜치 법무장관은 일요일 "엔비디아는 지금까지 좋은 기업 시민"이라며 수사가 진행 중이라는 점을 인정했다.

정리하면 이렇다. 12월 9일 안에 10-Q가 나오면 서류 문제는 일단락된다. 나오지 않으면 등록 서류 사용이 제한되고 지수·기관 요건에 영향이 간다. 주가가 반등하려면 실적 전망보다 먼저 '서류가 있다'는 사실이 필요하다.

3. 테슬라: 서류 한 장에 10.36%
테슬라는 10.36% 내린 368.12달러로 마감했다. 스페이스X(SPCX)도 2.89% 내린 128.20달러다. 두 회사는 12월 7일 각각 8-K를 내고 합병 논의를 종료한다고 밝혔다. 테슬라의 공시는 한 문단짜리였다. 특별위원회는 해산됐고, 자문사(에버코어) 계약도 끝났다.

결렬 사유는 가격이다. 양사는 밸류에이션을 포함한 조건에 합의하지 못했다. CNBC는 협상 과정에서 테슬라 주가에 10~30% 프리미엄을 얹는 안이 논의됐지만 그 범위 안에서도 접점이 없었다고 전했다. 공시 직후 테슬라 주가는 협상 사실이 알려지기 전 수준인 370달러 아래로 내려갔다.

증권가는 바로 숫자를 고쳤다. J.P.모건은 목표가를 430달러에서 380달러로 낮췄고, 제프리스는 투자의견을 중립으로 내리며 목표가를 475달러에서 375달러로 바꿨다. CFRA는 보유로 하향했다. 로이터가 인용한 분석에 따르면 테슬라의 선행 주가수익비율(PER)은 193.9배다. 지난 네 분기 영업이익률은 3.5%다.

합병은 테슬라의 밸류에이션 위에 얹혀 있던 재료였다. 그것이 빠지면 남는 것은 사이버캡과 옵티머스다. 둘 다 아직 대량 판매가 아니고, 규제 문턱도 남아 있다. 로이터가 만난 투자자·애널리스트 13명 중 12명은 재개 가능성을 열어뒀지만, 조건으로 꼽은 것은 '더 낮은 테슬라 가격'이었다. 월요일의 10% 하락이 그 조건에 가까워진 셈이라는 분석도 나온다.

4. 오늘의 AI 관련주 세 개
(1) 메타 +3.98% (650.60달러). 메타는 12월 7일 개인용 AI 에이전트 '무스(Muse)'를 유럽연합에 출시했다. 18세 이상이 iOS·Android·muse.ai에서 쓸 수 있고, 왓츠앱으로도 접근된다. 무료이고, 사용량이 많은 사람은 구독한다. 무스는 여행 예약, 메일 발송, 일정 관리, 구매, 환불 협상까지 대신한다. 지난주에는 299달러짜리 하드웨어 '무스 참(Charm)'이 판매를 시작했다. 같은 날 모건스탠리는 비중확대 의견과 720달러 목표가를 유지하며 "시장이 무스를 과소평가한다"고 썼다. 결제 연동 파트너인 쇼피파이는 3.78% 올랐다.

(2) 코어위브 -5.65% (45.23달러). AI 클라우드 사업자인 코어위브는 주식과 채권을 섞은 증권 발행(혼합 쉘프)을 신청했다. 금액과 조건은 공개되지 않았다. AI 인프라 기업의 다음 관문이 수요가 아니라 자금 조달이라는 점을 보여준 하루다.

(3) 마이크론 -6.73% (678.12달러). 번스타인이 메모리 가격 약세를 이유로 마이크론 투자의견을 내렸다. 같은 메모리 업종의 샌디스크는 11.35% 빠졌다. AMD -4.98%, TSMC -4.91%도 같은 방향이었다.

5. 왜 'AI 꺾임'이 아니라 '이동'인가
섹터 등락을 보면 이렇다. 커뮤니케이션서비스 +1.74%가 유일한 플러스이고, 기술 -2.23%, 산업재 -2.19%, 경기소비재 -2.18%, 소재 -1.65%가 뒤를 이었다. 반도체 ETF(SMH)는 -3.96%, 소프트웨어 ETF(IGV)는 -2.14%였다.

여기서 한 가지는 짚어야 한다. 소프트웨어 ETF도 내렸다. 즉 '하드웨어에서 소프트웨어로'라는 단순한 로테이션은 아니다. 정확히는 자본이 'AI를 만드는 회사'에서 'AI를 팔아 현금을 만드는 회사'로, 그중에서도 규모가 큰 플랫폼으로만 좁혀 들어간 것이다. 메타·마이크로소프트·애플·알파벳·아마존이 오르는 동안 나머지 기술주는 팔렸다.

이 구분이 중요한 이유는 다음 주에 있다. 12월 9일 브로드콤 실적과 엔비디아 서류, 12월 10일 CPI가 같은 방향으로 나오면 '이동'이 '축소'로 바뀔 수 있다. 반대로 플랫폼의 AI 매출이 숫자로 확인되면 지수는 좁은 리더십으로도 버틴다.

6. 비트코인: 반등은 샀기 때문이 아니라 팔 것이 없어서였다
비트코인은 12월 8일 오전 8시 20분 현재 4만7,900달러 안팎이다. 24시간 동안 3.55% 올랐고, 이더는 1,455.54달러(+1.51%)다. 토요일 저점 4만810달러에서 월요일 장중 4만8,736달러까지 19% 넘게 반등한 뒤 숨을 고르는 중이다.

이 반등의 성질을 보여주는 지표가 있다. 비트코인 선물 미결제약정은 코인 기준으로 2.9% 줄었다. 달러 기준으로는 2.9% 늘었는데, 이는 가격이 올라서 커진 것이지 새 포지션이 들어온 것이 아니다. 펀딩레이트는 마이너스로 돌아서 숏이 롱에게 비용을 물고 있다. 즉 신규 레버리지가 밀어 올린 것이 아니라, 포지션이 정리되면서 시장가 매수가 나온 반등이다.

원인은 문장이었다. 금요일 미국 국가안보국(NSA)이 포스트퀀텀 암호로 더 빨리 옮기라고 경고했고, 그 과정에서 AI가 암호 취약점을 찾았다는 이야기가 퍼지며 45억 달러 넘는 레버리지가 청산됐다. 주말에 앤트로픽과 오픈AI가 "실험 모델이 찾은 취약점은 수학 자체에 원래 있던 것이고 대중에 즉각적 위협은 아니다"라고 공동성명을 내자 가격이 되돌아왔다.

수급은 아직 반대다. 지난주 미국 현물 비트코인 ETF에서 18억 달러가 빠졌다. 금요일 하루에만 5억3,570만 달러, 그중 블랙록 IBIT가 5억2,840만 달러다. 주간 순유출로는 2025년 2월 이후 최대다. 롱 청산은 68억6,000만 달러, 숏 청산은 23억7,000만 달러였다. 일간 상대강도지수(RSI)는 14 아래까지 내려 기록적인 과매도를 찍었다.

비트코인은 9주 연속 하락했고, 지난주에만 22.6% 빠졌다. 2022년 이후 최장 연속 하락과 같은 길이다. 반등이 추세가 되려면 ETF 자금이 돌아와야 하고, 그 첫 확인은 월요일 밤 집계다. 수요일 새벽 금리 결정이 그 위에 얹힌다.

7. 이번 주: 이름표 세 개
- 12월 8일(화): FOMC 1일차. 룰루레몬·오토존·시놉시스 실적.
- 12월 9일(수): 엔비디아 10-Q 연장기한. 브로드콤 4분기 실적, 어도비 실적.
- 12월 10일(목) 새벽 4시: FOMC 결과와 점도표, 워시 의장 회견. 기준금리는 3.75~4.00%에서 4.00~4.25%로 25bp 인상이 반영 확률 약 95%다.
- 12월 10일(목) 밤 10시 30분: 11월 CPI. 헤드라인 전월 대비 -0.1%, 전년 대비 3.7%, 근원 +0.2%·2.9%가 시장 중앙값이다. 같은 날 젠슨 황이 하원 정보위에 비공개 출석한다.
- 12월 11일(금): 미 정부 임시예산 종료. 나스닥100 전체 명단 발표.
- 12월 15일(화): 앤트로픽 1차 락업 3억300만 주 해제. 같은 회사 주가는 월요일 8.19% 내린 115.68달러였다.
- 12월 21일(월): 앤트로픽 나스닥100 편입.

한 가지 제도 변화도 있었다. 12월 6일 일요일 밤 9시(미 동부시간)부터 미국 5개 거래소가 하루 23시간, 주 5일 거래를 시작했다. 월요일 정규장 전에 이미 밤사이 가격이 만들어진다. 이번 주처럼 새벽에 발표가 몰린 주에는 변동성이 정규장 밖으로 새어 나갈 수 있다.

8. 오늘 아침에 볼 것
한국 시장은 9시에 열린다. 간밤 미국이 반도체를 팔고 플랫폼을 산 하루였으므로, 국내에서는 반도체 대형주와 플랫폼·엔터 쪽 온도차가 먼저 보일 가능성이 크다. 다만 이번 주 후반의 세 가지 답(금리·서류·예산)이 나오기 전까지는 방향을 정하기 어렵다.

정리하면 이렇다. 월요일의 하락은 'AI가 끝났다'는 신호가 아니라, AI 안에서 돈이 갈 곳을 다시 고른 하루였다. 엔비디아는 서류를 내야 하고, 테슬라는 합병 없이 자기 값을 증명해야 하고, 비트코인은 ETF 자금을 되찾아야 한다. 세 가지 모두 이번 주 안에 첫 답이 나온다.
"""

EN = """Monday, December 7 was a day when the most heavily sold thing in New York was AI chips and the most heavily bought thing was the platform that sells AI. The S&P 500 fell 1.02% to 7,222.54, the Nasdaq Composite lost 1.49% to 23,826.04 and the Dow dropped 0.67% to 50,420.61. The Philadelphia Semiconductor Index slid 3.96% and closed below 9,000 at 8,991.85.

Yet Meta rose 3.98% and Microsoft rose 1.90% the same day. Of the S&P 500's 11 sectors only communication services finished green, up 1.74%, and that is the sector that holds Meta and Alphabet. "AI is over" and "money moved inside AI" are different statements.

1. The close
- S&P 500 7,222.54 (-74.53, -1.02%), intraday 7,200.67-7,265.63
- Nasdaq Composite 23,826.04 (-360.74, -1.49%), more than 13% below its October peak
- Nasdaq-100 -1.64%; Dow 50,420.61 (-340.18, -0.67%); Russell 2000 2,725.26 (-1.72%)
- Philadelphia Semiconductor Index (SOX) 8,991.85 (-370.64, -3.96%), a second straight drop after Friday's 6.40% slide
- VIX 23.26 (+1.59, +7.34%), intraday 21.33-24.71

Macro was quiet by comparison. The 10-year Treasury yield was 5.004%, a touch below Friday's 5.022%, the dollar index was 104.605 (-0.25%) and gold was $3,809.90 an ounce (+0.66%). WTI settled at $81.20 (-0.48%) and the dollar traded at 1,312.42 won. Stocks moved the index, not rates.

2. Nvidia: no filing, no "on time"
Nvidia closed at $130.87, down 5.72%, a second day of losses after Friday's 7.81% slide. Volume was 325.8 million shares, about 64% above its three-month average of 198.5 million. At the session low the stock was more than 45% below its October high, a loss of more than $2 trillion in market value.

The cause was paperwork, not earnings. After Friday's close Nvidia filed a Form 12b-25 instead of its quarterly report for the quarter ended October 25, which was due December 4. The notification buys five calendar days, making Wednesday, December 9 the last day to file and still be considered timely. There is no further extension.

The notice lists four material weaknesses in internal control over financial reporting: senior management did not set an appropriate tone at the top; executives did not disclose relationships as the code of conduct requires; that information did not reach the people responsible for financial reporting in time; and outcomes from the Speak Up hotline were not escalated to the right people. Nvidia said the weaknesses did not misstate previously issued financial statements but could cause a material misstatement in the future.

One number explains why this matters. Revenue from customers headquartered in Taiwan was $30.3 billion in the quarter, 26% of total revenue of $115.8 billion. Nvidia now tallies sales by customer headquarters rather than billing location, which made it harder to identify chips ultimately shipped to Southeast Asia. The company said it is re-evaluating certain shipments of controlled products in Taiwan. Reuters, citing two people briefed on the matter, reported that the SEC is examining possible accounting issues at Nvidia.

Politics overlap with the filing. CEO Jensen Huang is due before the full House Intelligence Committee in a closed-door session on Thursday, December 10. Vice President JD Vance said Monday that Huang's testimony last week emphasized that Congress needs to strengthen export controls, while Attorney General Todd Blanche defended Nvidia on Sunday as "a good corporate citizen" and acknowledged an ongoing investigation.

The practical read: if the 10-Q lands by December 9, the filing issue is contained. If it does not, registration statements cannot be used and index and institutional requirements are affected. Before the stock can recover, the market needs the filing more than it needs guidance.

3. Tesla: one filing, 10.36%
Tesla fell 10.36% to $368.12 and SpaceX (SPCX) fell 2.89% to $128.20 after both companies filed 8-Ks on December 7 saying merger discussions had ended. Tesla's filing was a single paragraph: the special committee is dissolved and its advisers, including Evercore, are no longer engaged.

Price was the reason. The two sides could not agree on terms, including valuation. CNBC reported that a premium of 10% to 30% on Tesla's stock was discussed and that the sides could not close the gap even inside that range. After the filing Tesla traded below $370, roughly where it sat before the talks became public.

Analysts moved quickly. J.P. Morgan cut its target to $380 from $430, Jefferies downgraded to neutral and cut its target to $375 from $475, and CFRA downgraded the stock to hold. Tesla trades at about 193.9 times forward earnings, according to Reuters, with an operating margin of 3.5% over the last four quarters.

The merger was a catalyst sitting on top of Tesla's valuation. Without it, the story is the Cybercab and Optimus, neither of which is selling at scale and both of which face engineering and regulatory hurdles. Twelve of the 13 investors and analysts Reuters spoke to said a deal could return, and the condition most named was a lower Tesla price. Monday's 10% drop moves the arithmetic in that direction.

4. Three AI stocks in the news
(1) Meta +3.98% to $650.60. Meta launched its Muse personal AI agent in the European Union on December 7 for users 18 and older on iOS, Android and muse.ai, also reachable through WhatsApp. It is free with paid plans for heavier use, and it can book travel, send email, manage calendars, make purchases and negotiate refunds. A $299 hardware device called Muse Charm went on sale last week. Morgan Stanley kept its Overweight rating and $720 target, arguing the market underappreciates Muse. Shopify, whose Shop Pay is integrated into the agent, rose 3.78%.

(2) CoreWeave -5.65% to $45.23 after the AI cloud provider filed a mixed shelf offering to sell an undisclosed amount of stock and bonds. The next constraint on AI infrastructure is capital, not demand.

(3) Micron -6.73% to $678.12 after Bernstein downgraded the stock on expected weakness in memory pricing. SanDisk fell 11.35%. AMD lost 4.98% and TSMC 4.91%.

5. Why this is a move, not an end
By sector, communication services +1.74% was the only gainer, followed by technology -2.23%, industrials -2.19%, consumer discretionary -2.18% and materials -1.65%. The semiconductor ETF (SMH) fell 3.96% and the software ETF (IGV) fell 2.14%.

That last number matters: software fell too. This was not a clean rotation from hardware to software. Capital narrowed into the largest platforms that monetize AI today, while the rest of tech was sold. The test comes this week: if Broadcom's results and Nvidia's filing on December 9 and CPI on December 10 all disappoint, "a move" becomes "a shrink." If platform AI revenue shows up in the numbers, the index can hold on narrow leadership.

6. Bitcoin: the bounce came from closed positions, not new buyers
Bitcoin traded around $47,900 on the morning of December 8 in Seoul, up 3.55% over 24 hours, with ether at $1,455.54 (+1.51%). It has climbed more than 19% from Saturday's low of $40,810 to Monday's intraday high of $48,736 and is now consolidating.

The derivatives data shows what kind of bounce this is. Bitcoin futures open interest fell 2.9% in coin terms while rising 2.9% in dollar terms, which reflects the higher price rather than new positions. Funding turned negative, meaning shorts pay longs. This was market-order buying as positions closed, not fresh leverage.

The trigger was a sentence. Late last week the NSA urged faster adoption of post-quantum cryptography, rumors about AI finding cryptographic weaknesses spread, and more than $4.5 billion in leveraged positions were liquidated. Over the weekend Anthropic and OpenAI issued a joint statement saying the weaknesses their unreleased models found exist in the mathematics itself and pose no immediate threat to the public. Prices recovered.

Flows still point the other way. U.S. spot bitcoin ETFs lost $1.8 billion last week, including $535.7 million on Friday, of which BlackRock's IBIT accounted for $528.4 million. That was the largest weekly outflow since February 2025. Long liquidations totaled $6.86 billion against $2.37 billion of shorts. The daily relative strength index fell below 14, the most oversold reading on record.

Bitcoin has now fallen nine weeks in a row, losing 22.6% last week, matching the longest losing streak on record from 2022. For the bounce to become a trend, ETF money has to return, and the first read comes with Monday's flow data. Wednesday's rate decision sits on top of that.

7. The week: three labels
- December 8: FOMC day one; Lululemon, AutoZone and Synopsys report.
- December 9: Nvidia's 10-Q deadline; Broadcom fiscal Q4 and Adobe report.
- December 10, 04:00 Seoul time: FOMC decision, dot plot and Chair Warsh's press conference. A 25bp hike to 4.00-4.25% is about 95% priced.
- December 10, 22:30 Seoul time: November CPI. The median expects -0.1% month over month, 3.7% year over year, with core at +0.2% and 2.9%. Jensen Huang appears before the House Intelligence Committee the same day.
- December 11: U.S. funding deadline; Nasdaq-100 annual list.
- December 15: Anthropic's first lockup releases up to 303 million shares. The stock closed Monday at $115.68, down 8.19%.
- December 21: Anthropic joins the Nasdaq-100.

One structural change arrived too. From 9 p.m. ET on Sunday, December 6, five U.S. exchanges began trading 23 hours a day, five days a week. Prices now form overnight before the regular session, and in a week with pre-dawn releases, volatility can spill outside market hours.

8. What to watch this morning
Korea's market opens at 9 a.m. After a night in which the U.S. sold semiconductors and bought platforms, the temperature gap between large chip names and platform and entertainment stocks is the first thing to watch. Direction is hard to set before the week's three answers arrive.

In one line: Monday was not a signal that AI is over. It was a day when money inside AI picked its places again. Nvidia has to file, Tesla has to justify its value without a merger, and bitcoin has to win back ETF money. All three get a first answer this week.
"""

JA = """12月7日（月）のニューヨーク市場で最も売られたのはAI半導体で、最も買われたのはAIを売るプラットフォームだった。S&P500は1.02%安の7,222.54、ナスダック総合は1.49%安の23,826.04、ダウは0.67%安の50,420.61で引けた。フィラデルフィア半導体指数（SOX）は3.96%下落し、9,000を割って8,991.85となった。

同じ日にメタは3.98%高、マイクロソフトは1.90%高だった。S&P500の11セクターでプラスはコミュニケーションサービス（+1.74%）だけだが、そこにメタとアルファベットが入っている。「AIが終わった」と「AIの中で資金の居場所が移った」は別の話だ。

1. 終値
- S&P500 7,222.54（-74.53、-1.02%）、日中7,200.67〜7,265.63
- ナスダック総合 23,826.04（-360.74、-1.49%）、10月高値から13%以上低い
- ナスダック100 -1.64%、ダウ 50,420.61（-340.18、-0.67%）、ラッセル2000 2,725.26（-1.72%）
- SOX 8,991.85（-370.64、-3.96%）— 金曜の-6.40%に続き2日連続
- VIX 23.26（+1.59、+7.34%）、日中21.33〜24.71

マクロは静かだった。米10年債利回りは5.004%で金曜の5.022%から小幅低下、ドル指数は104.605（-0.25%）、金は1オンス3,809.90ドル（+0.66%）。WTIは1バレル81.20ドル（-0.48%）、ドル・ウォンは1,312.42。指数を動かしたのは金利ではなく個別株だった。

2. エヌビディア：書類がなければ「定時」ではない
エヌビディアは5.72%安の130.87ドルで引けた。金曜の7.81%安に続く2日連続の下落だ。出来高は3億2,580万株で、3カ月平均（1億9,850万株）を64%上回った。日中の安値では10月高値から45%以上低く、時価総額にして2兆ドル超が消えた計算になる。

原因は業績ではなく書類だ。エヌビディアは12月4日の取引終了後、四半期報告書（10-Q）の代わりに遅延通知（Form 12b-25）を提出した。対象は10月25日に終わった第3四半期で、本来の期限は12月4日。通知により5営業日ではなく5暦日が加算され、12月9日（水）が期限となる。これ以上の延長はない。

通知に挙げられたのは内部統制（ICFR）の重大な欠陥4件だ。経営陣がトーン・アット・ザ・トップを確立できなかったこと、役員が行動規範の求める関係の申告をしなかったこと、その情報が財務報告の担当者に timely に届かなかったこと、内部通報ホットラインの結果が適切な担当者に上がらなかったこと。過去の財務諸表に誤りはないとしつつ、将来は重大な虚偽表示が起こり得ると警告している。

数字が一つ、この問題を重くしている。台湾に本社を置く顧客からの売上は四半期で303億ドル、総売上1,158億ドルの26%に相当する。エヌビディアは請求地ではなく顧客本社で売上を集計する方式に変えたため、最終的に東南アジアへ出荷された分を判別しにくくなった。同社は台湾での規制品目の出荷を再検討していると記した。ロイターは事情に詳しい2人を引用し、米証券取引委員会（SEC）が会計問題を調べていると報じた。

政治日程も重なる。ジェンセン・フアンCEOは12月10日（木）、下院情報委員会の全体会合に非公開で出席する。バンス副大統領は月曜、先週の証言が議会に輸出管理の強化を促す内容だったと述べた。一方、ブランチ司法長官は日曜、エヌビディアはこれまで良き企業市民だと擁護し、調査が続いていることを認めた。

整理するとこうだ。12月9日までに10-Qが出れば書類問題は一段落する。出なければ登録書類の使用が制限され、指数や機関投資家の要件にも影響する。株価の反転には見通しより先に「書類がある」という事実が要る。

3. テスラ：書類1枚で10.36%
テスラは10.36%安の368.12ドル、スペースX（SPCX）は2.89%安の128.20ドルで引けた。両社は12月7日にそれぞれ8-Kを提出し、合併協議の終了を明らかにした。テスラの開示は1段落だけだった。特別委員会は解散し、助言会社（エバコア）との契約も終了した。

理由は価格だ。両社はバリュエーションを含む条件で合意できなかった。CNBCによれば、テスラ株に10〜30%のプレミアムを乗せる案が協議されたが、その範囲でも接点がなかった。発表後、株価は協議が公になる前の370ドルを下回った。

アナリストはすぐ数字を直した。JPモルガンは目標株価を430ドルから380ドルへ、ジェフリーズは中立へ引き下げて475ドルから375ドルへ、CFRAは保有へ格下げした。ロイターによれば予想PERは約193.9倍、直近4四半期の営業利益率は3.5%だ。

合併はテスラの評価に乗っていた触媒だった。それが外れると残るのはサイバーキャブとオプティマスで、どちらも大量販売には至っていない。ロイターが話を聞いた投資家・アナリスト13人のうち12人が再開の可能性を残したが、条件として挙げたのは「より低いテスラの株価」だった。

4. 話題のAI関連株3銘柄
(1) メタ +3.98%（650.60ドル）。12月7日、個人向けAIエージェント「Muse」をEUで公開した。18歳以上がiOS・Android・muse.aiで利用でき、WhatsAppからも使える。無料で、利用量が多い人は有料プラン。旅行予約、メール送信、予定管理、買い物、返金交渉まで代行する。先週は299ドルのハードウェア「Muse Charm」の販売も始まった。同日モルガン・スタンレーはオーバーウェイトと720ドルの目標株価を維持し、市場はMuseを過小評価していると述べた。決済連携するショッピファイは3.78%高。

(2) コアウィーブ -5.65%（45.23ドル）。AIクラウドの同社は株式と社債を混ぜた発行（混合シェルフ）を申請した。金額は非開示。AIインフラの次の関門が需要ではなく資金調達だと示した一日だ。

(3) マイクロン -6.73%（678.12ドル）。バーンスタインがメモリ価格の弱さを理由に格下げした。同じメモリのサンディスクは11.35%安。AMD -4.98%、TSMC -4.91%も同じ方向だった。

5. 「終わり」ではなく「移動」である理由
セクター別ではコミュニケーションサービス +1.74%だけがプラスで、テクノロジー -2.23%、資本財 -2.19%、一般消費財 -2.18%、素材 -1.65%が続いた。半導体ETF（SMH）は-3.96%、ソフトウェアETF（IGV）は-2.14%だった。

ここは押さえておきたい。ソフトウェアETFも下げている。つまり「ハードからソフトへ」という単純なローテーションではない。資金は「AIを作る会社」から「AIを売って現金を作る会社」へ、その中でも巨大プラットフォームへ絞り込まれた。メタ、マイクロソフト、アップル、アルファベット、アマゾンが上がる間、他のテクノロジーは売られた。

この区別が効くのは今週だ。12月9日のブロードコム決算とエヌビディアの書類、12月10日のCPIが同じ方向なら「移動」は「縮小」に変わり得る。逆にプラットフォームのAI収入が数字で確認されれば、指数は狭いリーダーシップでも持ちこたえる。

6. ビットコイン：買われたのではなく、売るものが尽きた
ビットコインは12月8日午前8時20分（韓国時間）現在、4万7,900ドル前後。24時間で3.55%高、イーサは1,455.54ドル（+1.51%）。土曜の安値4万810ドルから月曜の日中高値4万8,736ドルまで19%以上戻し、いまは一服している。

この反発の性質はデリバティブに出ている。ビットコイン先物の未決済建玉はコイン建てで2.9%減り、ドル建てでは2.9%増えた。価格上昇によるもので、新しい建玉ではない。資金調達率はマイナスに転じ、ショートがロングに支払う状態だ。レバレッジが押し上げたのではなく、建玉整理に伴う成行買いが戻したということだ。

引き金は文章だった。金曜に米国家安全保障局（NSA）がポスト量子暗号への移行を急ぐよう警告し、AIが暗号の弱点を見つけたという話が広がって45億ドル超のレバレッジが清算された。週末にアンソロピックとオープンAIが「未公開モデルが見つけた弱点は数学自体に元からあるもので、一般に差し迫った脅威ではない」と共同声明を出すと価格は戻った。

需給は依然として逆だ。先週、米国の現物ビットコインETFから18億ドルが流出。金曜だけで5億3,570万ドル、うちブラックロックのIBITが5億2,840万ドル。週間の純流出としては2025年2月以来の大きさだ。ロング清算は68億6,000万ドル、ショート清算は23億7,000万ドル。日足RSIは14を下回り、記録的な売られすぎとなった。

ビットコインは9週連続で下落し、先週だけで22.6%安。2022年以来の最長連続安と同じ長さだ。反発がトレンドになるにはETF資金の回帰が要る。最初の確認は月曜夜の集計で、その上に水曜未明の金利決定が乗る。

7. 今週：3つの名前
- 12月8日：FOMC初日。ルルレモン、オートゾーン、シノプシスが決算。
- 12月9日：エヌビディア10-Qの期限。ブロードコム第4四半期、アドビが決算。
- 12月10日 04:00（韓国時間）：FOMC結果とドットプロット、ウォーシュ議長会見。4.00〜4.25%への25bp利上げは約95%織り込み。
- 12月10日 22:30：11月CPI。前月比-0.1%、前年比3.7%、コア+0.2%・2.9%が中央値。同日、フアンCEOが下院情報委員会に非公開出席。
- 12月11日：米政府暫定予算の期限。ナスダック100の全リスト。
- 12月15日：アンソロピックの最初のロックアップ、最大3億300万株が解除。株価は月曜8.19%安の115.68ドル。
- 12月21日：アンソロピックがナスダック100に採用。

制度の変化もあった。12月6日午後9時（米東部時間）から、米5取引所が1日23時間・週5日の取引を始めた。通常取引の前に夜間の価格が作られる。未明の発表が続く今週は、変動が取引時間の外へ漏れ得る。

8. 今朝見るもの
韓国市場は9時に開く。米国が半導体を売りプラットフォームを買った夜のあとだけに、大型半導体株とプラットフォーム・エンタメ株の温度差が先に見えやすい。ただし今週後半の3つの答え（金利・書類・予算）が出るまでは方向を決めにくい。

一言でいえば、月曜の下落は「AIの終わり」ではなく、AIの中で資金が居場所を選び直した一日だった。エヌビディアは書類を出し、テスラは合併なしで価値を示し、ビットコインはETF資金を取り戻さなければならない。3つとも今週、最初の答えが出る。
"""

ZH = """12月7日周一，纽约市场卖得最多的是AI芯片，买得最多的是卖AI的平台。标普500跌1.02%至7,222.54，纳指跌1.49%至23,826.04，道指跌0.67%至50,420.61。费城半导体指数跌3.96%，跌破9,000关口，收于8,991.85。

同一天Meta涨3.98%，微软涨1.90%。标普500十一个板块中只有通信服务上涨1.74%，而Meta和Alphabet就在这个板块里。“AI结束了”和“资金在AI内部换了位置”是两回事。

1. 收盘数字
- 标普500 7,222.54（-74.53，-1.02%），盘中7,200.67—7,265.63
- 纳指 23,826.04（-360.74，-1.49%），较10月高点低逾13%
- 纳斯达克100 -1.64%；道指 50,420.61（-340.18，-0.67%）；罗素2000 2,725.26（-1.72%）
- 费城半导体指数（SOX）8,991.85（-370.64，-3.96%），继周五-6.40%后连续第二天下跌
- VIX 23.26（+1.59，+7.34%），盘中21.33—24.71

宏观反而平静。10年期美债收益率5.004%，略低于周五的5.022%；美元指数104.605（-0.25%）；黄金每盎司3,809.90美元（+0.66%）。WTI每桶81.20美元（-0.48%），美元兑韩元1,312.42。压低指数的是个股，不是利率。

2. 英伟达：没有文件就不算“按时”
英伟达收于130.87美元，跌5.72%，继周五下跌7.81%后连续第二天下挫。成交3.258亿股，比三个月均值1.985亿股高约64%。盘中低点较10月高点下跌逾45%，市值蒸发超过2万亿美元。

原因不是业绩，而是文件。公司在周五收盘后提交了延迟通知（Form 12b-25），替代截至10月25日的季度报告，原定期限为12月4日。通知可延长五个日历日，因此12月9日周三是最后期限，且没有进一步延期。

通知列出四项财务报告内部控制（ICFR）重大缺陷：高管未能确立“高层基调”；高管未按行为准则申报关系；相关信息未及时送达财务报告负责人；举报热线的结果未上报到合适的人。公司表示既往财报并无错报，但未来可能出现重大错报。

一个数字放大了这件事：总部位于台湾的客户贡献本季度营收303亿美元，占1,158亿美元总营收的26%。公司改为按客户总部而非开票地统计收入，使最终运往东南亚的芯片更难辨认。公司称正在重新评估台湾受控产品的出货。路透社援引两位知情人士称，美国证交会（SEC）正在审查英伟达可能的会计问题。

政治日程也撞在一起。黄仁勋将于12月10日周四出席众议院情报委员会全体闭门会议。副总统万斯周一表示，黄上周的证词强调了国会需要加强出口管制；司法部长布兰奇周日则为英伟达辩护，称其“至今是良好的企业公民”，同时承认调查仍在进行。

简要结论：若10-Q在12月9日前提交，文件问题暂时收束；若未提交，注册文件的使用将受限，并影响指数与机构配置要求。股价要反弹，先要有“文件已交”这件事，而不是指引。

3. 特斯拉：一份文件跌10.36%
特斯拉跌10.36%至368.12美元，太空探索技术公司（SPCX）跌2.89%至128.20美元。两家公司12月7日各自提交8-K，宣布合并谈判结束。特斯拉的披露只有一段：特别委员会解散，包括Evercore在内的顾问合约终止。

原因是价格。双方未能就包括估值在内的条件达成一致。CNBC称，谈判中讨论过对特斯拉股票给予10%至30%的溢价，但即便在该区间内也无法弥合。公告后股价跌破370美元，回到谈判公开前的水平。

分析师迅速调整。摩根大通将目标价从430美元下调至380美元，杰富瑞下调至中性并把目标价从475美元降至375美元，CFRA下调至持有。据路透社，特斯拉远期市盈率约193.9倍，过去四个季度营业利润率3.5%。

合并曾是压在特斯拉估值之上的催化剂。它消失后，剩下的是Cybercab和Optimus，两者都未实现规模销售，也仍有监管门槛。路透社采访的13位投资者与分析师中有12位认为交易可能重启，但最常提到的条件是“更低的特斯拉股价”。周一的10%下跌正让这个条件更接近。

4. 今日三只AI相关股
(1) Meta +3.98%（650.60美元）。12月7日，Meta在欧盟推出个人AI代理Muse，18岁以上用户可在iOS、Android和muse.ai使用，也可通过WhatsApp进入。基础免费，用量大的用户可订阅。它能订机票、发邮件、管理日程、购物并协商退款。上周299美元的硬件Muse Charm开始销售。同日摩根士丹利维持增持与720美元目标价，认为市场低估了Muse。接入其支付的Shopify涨3.78%。

(2) CoreWeave -5.65%（45.23美元）。这家AI云公司申请了股票与债券的混合发行（金额未披露）。AI基础设施的下一个关口是融资，而不是需求。

(3) 美光 -6.73%（678.12美元）。伯恩斯坦以内存价格走弱为由下调评级。同属内存的闪迪跌11.35%，AMD跌4.98%，台积电跌4.91%。

5. 为什么是“移动”而不是“终结”
分板块看，通信服务+1.74%是唯一上涨，科技-2.23%、工业-2.19%、可选消费-2.18%、材料-1.65%紧随其后。半导体ETF（SMH）-3.96%，软件ETF（IGV）-2.14%。

这一点必须说明：软件ETF也跌了。所以这不是“硬件到软件”的简单轮动，而是资金从“造AI的公司”收缩到“卖AI并产生现金的公司”，并且只集中在超大型平台。Meta、微软、苹果、Alphabet、亚马逊上涨的同时，其余科技股被卖出。

这个区分在本周才见分晓。若12月9日博通财报与英伟达文件、12月10日CPI同向走弱，“移动”会变成“收缩”；若平台的AI收入在数字上得到确认，指数可以靠狭窄的领涨维持。

6. 比特币：不是被买起，而是卖盘耗尽
12月8日上午8时20分（首尔时间），比特币在4.79万美元附近，24小时涨3.55%，以太坊1,455.54美元（+1.51%）。它从周六低点40,810美元反弹至周一盘中高点48,736美元，涨幅逾19%，目前整理。

衍生品说明了反弹的性质。比特币期货未平仓合约按币计减少2.9%，按美元计增加2.9%，这只是价格上涨的结果，而非新仓位。资金费率转为负值，空头向多头付费。也就是说，推动反弹的是平仓带来的市价买盘，而非新的杠杆。

触发因素是一句话。上周五美国国家安全局（NSA）警告应加快向后量子密码迁移，关于AI发现加密弱点的传闻扩散，逾45亿美元杠杆仓位被清算。周末Anthropic与OpenAI联合声明称，未公开模型发现的弱点源于数学本身，对公众没有即时威胁，价格随之回升。

资金面仍然相反。上周美国现货比特币ETF净流出18亿美元，仅周五就流出5.357亿美元，其中贝莱德IBIT 5.284亿美元，为2025年2月以来最大单周流出。多头清算68.6亿美元，空头清算23.7亿美元。日线RSI跌破14，创下历史最超卖读数。

比特币已连续九周下跌，上周跌22.6%，与2022年创下的最长连跌纪录相同。反弹要成为趋势，需要ETF资金回流，第一个读数来自周一晚间的统计，之后是周三凌晨的利率决定。

7. 本周：三个名字
- 12月8日：FOMC第一天；Lululemon、AutoZone、新思科技财报。
- 12月9日：英伟达10-Q期限；博通第四财季与Adobe财报。
- 12月10日04:00（首尔时间）：FOMC结果、点阵图与沃什主席记者会。加息25个基点至4.00—4.25%已被反映约95%。
- 12月10日22:30：11月CPI，预期环比-0.1%、同比3.7%，核心+0.2%、2.9%。同日黄仁勋出席众议院情报委员会闭门会议。
- 12月11日：美国政府临时预算到期；纳斯达克100完整名单。
- 12月15日：Anthropic首批解禁最多3.03亿股。该股周一跌8.19%至115.68美元。
- 12月21日：Anthropic纳入纳斯达克100。

还有一项制度变化。自12月6日周日晚9时（美东时间）起，美国五家交易所开始每周五天、每天23小时交易。常规交易时段之前就已形成价格，在凌晨消息密集的一周里，波动可能溢出正常交易时段。

8. 今早要看什么
韩国市场9时开盘。隔夜美国卖出半导体、买入平台，因此大型芯片股与平台、娱乐股之间的温差会最先显现。但在本周后半段的三个答案（利率、文件、预算）出来之前，方向很难确定。

一句话：周一的下跌不是AI终结的信号，而是AI内部的资金重新选位的一天。英伟达必须交文件，特斯拉必须在没有合并的情况下证明估值，比特币必须赢回ETF资金。三件事本周都会有第一个答案。
"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "report",
    "store": "K-Trend Market",
    "priceKrw": 0,
    "releaseDate": "2026-12-08",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5, G6, G7],
    "affiliateUrl": "https://stock.naver.com/",
    "affiliatePlatform": "Coupang",
    "i18n": {
        "ko": {
            "title": "엔비디아 -5.7%·테슬라 -10.4% — 칩은 팔리고 플랫폼은 샀다 (12/7 마감)",
            "summary": "12월 7일 뉴욕은 AI 칩을 팔고 AI 플랫폼을 산 하루였다. S&P 500 7,222.54(-1.02%), 나스닥 23,826.04(-1.49%), 다우 50,420.61(-0.67%), 필라델피아 반도체지수 8,991.85(-3.96%)로 9,000선이 무너졌지만 메타 +3.98%, MSFT +1.90%였다. 엔비디아는 10-Q 대신 지연 사유서를 낸 뒤 이틀째 -5.72%(130.87달러)로 밀렸고, 12월 9일이 연장 기한이다. 테슬라는 스페이스X 합병 협상 결렬 8-K 한 장에 -10.36%(368.12달러) 빠졌다. 메타는 무스 EU 출시로 +3.98%, 코어위브는 혼합 발행 신청에 -5.65%, 마이크론은 번스타인 하향에 -6.73%다. 비트코인은 4만7,900달러 안팎(24시간 +3.55%)으로 토요일 저점 대비 19% 반등했지만 주간 기준 22.6% 하락, 9주 연속 약세다.",
            "description": KO,
            "tasteReview": [
                "12/7 종가: S&P500 7,222.54(-74.53, -1.02%, 장중 7,200.67~7,265.63) · 나스닥 23,826.04(-360.74, -1.49%, 10월 고점 대비 -13% 이상) · 다우 50,420.61(-340.18, -0.67%) · 러셀2000 2,725.26(-47.65, -1.72%) · SOX 8,991.85(-370.64, -3.96%) · VIX 23.26(+1.59, +7.34%, 21.33~24.71) · 나스닥100 -1.64%(Schwab Network)",
                "매크로(12/7): 10년물 5.004%(금요일 5.022%) · DXY 104.605(-0.25%) · 금 3,809.90(+0.66%) · 은 45.575(+1.14%) · 구리 5.5695(+0.41%) · WTI 81.20(-0.48%) · 천연가스 3.502 · 원·달러 1,312.42",
                "섹터(SPDR ETF): XLC +1.74%만 상승 · XLK -2.23% · XLI -2.19% · XLY -2.18% · XLB -1.65% · XLE -0.67% · XLU -0.56% · XLRE -0.38% · XLF -0.35% · XLP -0.18% · XLV -0.02% · SMH -3.96% · IGV -2.14%",
                "종목: NVDA 130.87(-5.72%, 거래량 3억2,580만 주=3개월 평균 대비 +64%, 장중 저점 10월 고점 대비 -45%·2조 달러 이상) · TSLA 368.12(-10.36%) · META 650.60(+3.98%, 고점 659.18) · MSFT 458.57(+1.90%) · AAPL 349.46(+1.04%) · GOOGL 287.75(+0.90%) · AMZN 255.26(+0.29%)",
                "하락: MU 678.12(-6.73%, 번스타인 하향·메모리 가격 약세) · AMD 428.69(-4.98%) · TSM 340.80(-4.91%) · AVGO 310.22(-2.19%) · ORCL 94.80(-2.79%) · PLTR 177.56(-0.20%) · ASML 1,333.57(+0.77%) · CRWV 45.23(-5.65%, 혼합 쉘프) · SNDK 90.83(-11.35%) · SPCX 128.20(-2.89%) · ANT 115.68(-8.19%)",
                "엔비디아: 12/4 16:45 ET Form 12b-25 제출(10/25 종료 분기), 원 기한 12/4 → 연장 기한 12/9, 추가 연장 없음. ICFR 중요 취약점 4개(톤 앳 더 톱·관계 미신고·재무보고 전달 실패·핫라인 미에스컬레이션). 대만 본사 고객 매출 303억 달러/전체 1,158억 달러(26%). 대만 통제품목 출하 재검토. 로이터: SEC 회계 문제 검토(소식통 2명). 젠슨 황 12/10 하원 정보위 비공개 출석. 밴스 부통령 '수출통제 강화 필요', 블랜치 법무장관 '좋은 기업 시민'·수사 진행",
                "테슬라: 12/7 8-K(Item 8.01, 한 문단) 합병 협상 종료·특별위원회 해산·에버코어 계약 종료. CNBC 프리미엄 10~30% 논의. J.P.모건 목표가 430→380달러, 제프리스 중립 하향 475→375달러, CFRA 보유 하향. 선행 PER 193.9배(로이터), 4분기 영업이익률 3.5%. 로이터 인터뷰 13명 중 12명 재개 가능",
                "메타: 12/7 무스 EU 출시(18세 이상, iOS·Android·muse.ai·왓츠앱), 무료+유료 구독, 여행·메일·일정·구매·환불 대행, 결제 전 승인. 무스 참 299달러 지난주 판매 시작. 모건스탠리 비중확대·목표가 720달러 유지, 바클레이즈 880달러(지난주). 쇼피파이 +3.78%(Shop Pay 연동)",
                "비트코인: 토 저점 40,810.66(Coinbase, 2024년 1월 이후 최저) → 일 고점 48,736.65(12/7 09:00 UTC) → 11:00 UTC 47,581 → 12/8 08:2x 47,793(+3.55%/24h, CoinGecko). 이더 1,455.54(+1.51%). 주간 -22.6%, 9주 연속 하락(2022년과 동률). ETF 금요일 -5.357억(IBIT -5.284억), 주간 -18억(2025년 2월 이후 최대). 롱 청산 68.6억 vs 숏 23.7억. 선물 OI 코인 -2.9%·달러 +2.9%, 펀딩 마이너스. RSI 14 아래",
                "일정: 12/8 FOMC 1일차·룰루레몬·오토존·시놉시스 / 12/9 NVDA 10-Q 기한·브로드콤 FQ4·어도비 / 12/10 04:00 FOMC 결과·점도표·워시 회견(4.00~4.25%, 25bp 반영 약 95%) / 12/10 22:30 11월 CPI(중앙값 -0.1% m/m·3.7% y/y·근원 +0.2%·2.9%) / 12/11 임시예산 종료·나스닥100 명단 / 12/15 ANT 락업 3억300만 주 / 12/21 ANT 지수 편입",
                "12/6 21:00 ET부터 미 5개 거래소 23시간·주 5일 거래 시작(12/7 첫 정규일). 12/4 11월 고용보고서는 예상보다 부진",
            ],
            "tips": "이 글은 공개된 시장 데이터와 보도를 정리한 정보 기록이며 특정 종목의 매매를 권하지 않습니다. 지수·종목 가격은 2026년 12월 7일(미국 동부시간) 정규장 종가로 CNBC 시세에서 확인했고, 매크로·원자재·환율은 12월 7일 18시(ET) 전후 조회값입니다. 비트코인은 코인베이스·코인게코 기준 12월 8일 08시 20분(한국시간) 값이며 24시간 거래라 시점에 따라 달라집니다. 엔비디아 10-Q 기한(12월 9일)은 SEC Rule 12b-25 계산이고, SEC 조사 보도는 로이터가 소식통을 인용한 내용으로 공식 확인된 사실이 아닙니다. FOMC·CPI 수치는 시장 반영 확률과 기관 전망이며 결과가 아닙니다. 일정은 발표 기관 안내에 따라 변경될 수 있습니다.",
        },
        "en": {
            "title": "Nvidia -5.7%, Tesla -10.4%: chips were sold and platforms were bought (Dec 7 close)",
            "summary": "New York sold AI chips and bought AI platforms on Monday, December 7. The S&P 500 closed at 7,222.54 (-1.02%), the Nasdaq at 23,826.04 (-1.49%) and the Dow at 50,420.61 (-0.67%), while the Philadelphia Semiconductor Index fell 3.96% to 8,991.85, breaking 9,000. Meta rose 3.98% and Microsoft 1.90% anyway. Nvidia fell 5.72% to $130.87 for a second day after filing a late notice instead of its 10-Q, with December 9 as the extended deadline. Tesla dropped 10.36% to $368.12 on a one-paragraph 8-K ending merger talks with SpaceX. Meta gained on Muse's EU launch, CoreWeave fell 5.65% on a mixed shelf and Micron lost 6.73% after a Bernstein downgrade. Bitcoin traded near $47,900 (+3.55% in 24 hours), up 19% from Saturday's low but down 22.6% on the week and lower for a ninth straight week.",
            "description": EN,
            "tasteReview": [
                "12/7 close: S&P 500 7,222.54 (-74.53, -1.02%, intraday 7,200.67-7,265.63), Nasdaq 23,826.04 (-360.74, -1.49%, more than 13% below the October peak), Dow 50,420.61 (-340.18, -0.67%), Russell 2000 2,725.26 (-47.65, -1.72%), SOX 8,991.85 (-370.64, -3.96%), VIX 23.26 (+1.59, +7.34%, 21.33-24.71), Nasdaq-100 -1.64% (Schwab Network)",
                "Macro (12/7): 10-year 5.004% (Friday 5.022%), DXY 104.605 (-0.25%), gold $3,809.90 (+0.66%), silver $45.575 (+1.14%), copper $5.5695 (+0.41%), WTI $81.20 (-0.48%), natural gas $3.502, USD/KRW 1,312.42",
                "Sectors (SPDR ETFs): only XLC +1.74%; XLK -2.23%, XLI -2.19%, XLY -2.18%, XLB -1.65%, XLE -0.67%, XLU -0.56%, XLRE -0.38%, XLF -0.35%, XLP -0.18%, XLV -0.02%; SMH -3.96%, IGV -2.14%",
                "Stocks: NVDA $130.87 (-5.72%, 325.8M shares versus a 198.5M three-month average, session low more than 45% below the October high, over $2 trillion of value), TSLA $368.12 (-10.36%), META $650.60 (+3.98%, high $659.18), MSFT $458.57 (+1.90%), AAPL $349.46 (+1.04%), GOOGL $287.75 (+0.90%), AMZN $255.26 (+0.29%)",
                "Decliners: MU $678.12 (-6.73%, Bernstein downgrade on memory pricing), AMD $428.69 (-4.98%), TSM $340.80 (-4.91%), AVGO $310.22 (-2.19%), ORCL $94.80 (-2.79%), PLTR $177.56 (-0.20%), ASML $1,333.57 (+0.77%), CRWV $45.23 (-5.65%, mixed shelf), SNDK $90.83 (-11.35%), SPCX $128.20 (-2.89%), ANT $115.68 (-8.19%)",
                "Nvidia: Form 12b-25 filed 12/4 at 16:45 ET for the quarter ended 10/25; original deadline 12/4, extended to 12/9 with no further extension. Four ICFR material weaknesses (tone at the top, undisclosed relationships, information not reaching financial reporting, hotline outcomes not escalated). Taiwan-headquartered customer revenue $30.3 billion of $115.8 billion (26%). Review of controlled product shipments in Taiwan. Reuters: the SEC is examining accounting issues (two sources). Jensen Huang before the House Intelligence Committee in a closed session on 12/10. VP Vance said the testimony pointed to stronger export controls; AG Blanche called Nvidia a good corporate citizen and confirmed an ongoing investigation",
                "Tesla: 12/7 8-K (Item 8.01, one paragraph) ending merger talks, dissolving the special committee and terminating Evercore. CNBC reported a discussed 10-30% premium. J.P. Morgan cut its target to $380 from $430, Jefferies to neutral and $375 from $475, CFRA to hold. Forward P/E about 193.9 times (Reuters), operating margin 3.5% over four quarters. Twelve of 13 investors and analysts Reuters spoke to left the door open",
                "Meta: Muse launched in the EU on 12/7 (18+, iOS, Android, muse.ai, WhatsApp), free with paid plans, booking travel, email, calendars, purchases and refunds with approval before payment. The $299 Muse Charm went on sale last week. Morgan Stanley kept Overweight and a $720 target; Barclays at $880 last week. Shopify +3.78% on Shop Pay integration",
                "Bitcoin: Saturday low $40,810.66 (Coinbase, lowest since January 2024), Monday high $48,736.65 at 09:00 UTC, $47,581 at 11:00 UTC, $47,793 at 08:2x KST on 12/8 (+3.55% in 24 hours, CoinGecko). Ether $1,455.54 (+1.51%). Down 22.6% on the week, nine straight weekly losses matching 2022. ETFs -$535.7 million Friday (IBIT -$528.4 million), -$1.8 billion on the week, the largest since February 2025. Long liquidations $6.86 billion versus $2.37 billion of shorts. Futures open interest -2.9% in coin terms and +2.9% in dollars; funding negative; RSI below 14",
                "Calendar: 12/8 FOMC day one, Lululemon, AutoZone, Synopsys; 12/9 Nvidia's 10-Q deadline, Broadcom FQ4, Adobe; 12/10 04:00 KST FOMC decision, dot plot, Warsh press conference (4.00-4.25%, a 25bp hike about 95% priced); 12/10 22:30 KST November CPI (median -0.1% m/m, 3.7% y/y, core +0.2% and 2.9%); 12/11 funding deadline and the Nasdaq-100 list; 12/15 Anthropic's 303 million share lockup; 12/21 Anthropic joins the index",
                "23-hour trading began at 21:00 ET on 12/6 across five exchanges, with 12/7 the first full regular day. Friday's November jobs report was weaker than expected",
            ],
            "tips": "This article summarizes public market data and reporting and is not investment advice. Index and stock prices are December 7, 2026 regular-session closes from CNBC quotes; macro, commodity and FX values were read around 18:00 ET on December 7. Bitcoin values are from Coinbase and CoinGecko at 08:20 KST on December 8 and differ by time because it trades 24 hours. Nvidia's December 9 deadline is calculated under SEC Rule 12b-25, and the SEC inquiry is a Reuters report based on sources, not a confirmed fact. FOMC and CPI figures are market-implied probabilities and institutional forecasts, not outcomes. Schedules can change.",
        },
        "ja": {
            "title": "エヌビディア -5.7%・テスラ -10.4% — 半導体は売られ、プラットフォームは買われた（12/7終値）",
            "summary": "12月7日のニューヨークはAI半導体を売り、AIプラットフォームを買う一日だった。S&P500は7,222.54（-1.02%）、ナスダックは23,826.04（-1.49%）、ダウは50,420.61（-0.67%）。フィラデルフィア半導体指数は3.96%安の8,991.85で9,000を割ったが、メタは+3.98%、マイクロソフトは+1.90%だった。エヌビディアは10-Qの代わりに遅延通知を出した後、2日連続で5.72%安の130.87ドル。期限は12月9日に延長されている。テスラはスペースXとの合併協議終了を伝える8-K一枚で10.36%安の368.12ドル。メタはMuseのEU公開で上昇、コアウィーブは混合発行の申請で5.65%安、マイクロンはバーンスタインの格下げで6.73%安。ビットコインは4万7,900ドル前後（24時間+3.55%）で、土曜の安値から19%戻したが週間では22.6%安、9週連続下落だ。",
            "description": JA,
            "tasteReview": [
                "12/7終値: S&P500 7,222.54（-74.53、-1.02%、日中7,200.67〜7,265.63）、ナスダック 23,826.04（-360.74、-1.49%、10月高値から13%以上安）、ダウ 50,420.61（-340.18、-0.67%）、ラッセル2000 2,725.26（-47.65、-1.72%）、SOX 8,991.85（-370.64、-3.96%）、VIX 23.26（+1.59、+7.34%、21.33〜24.71）、ナスダック100 -1.64%（Schwab Network）",
                "マクロ（12/7）: 米10年債5.004%（金曜5.022%）、ドル指数104.605（-0.25%）、金3,809.90ドル（+0.66%）、銀45.575ドル（+1.14%）、銅5.5695ドル（+0.41%）、WTI 81.20ドル（-0.48%）、天然ガス3.502、ドル・ウォン1,312.42",
                "セクター（SPDR ETF）: 上昇はXLC +1.74%のみ。XLK -2.23%、XLI -2.19%、XLY -2.18%、XLB -1.65%、XLE -0.67%、XLU -0.56%、XLRE -0.38%、XLF -0.35%、XLP -0.18%、XLV -0.02%、SMH -3.96%、IGV -2.14%",
                "個別株: NVDA 130.87ドル（-5.72%、出来高3億2,580万株＝3カ月平均比+64%、日中安値は10月高値から45%超・2兆ドル以上）、TSLA 368.12ドル（-10.36%）、META 650.60ドル（+3.98%、高値659.18）、MSFT 458.57ドル（+1.90%）、AAPL 349.46ドル（+1.04%）、GOOGL 287.75ドル（+0.90%）、AMZN 255.26ドル（+0.29%）",
                "下落: MU 678.12ドル（-6.73%、バーンスタイン格下げ・メモリ価格弱含み）、AMD 428.69ドル（-4.98%）、TSM 340.80ドル（-4.91%）、AVGO 310.22ドル（-2.19%）、ORCL 94.80ドル（-2.79%）、PLTR 177.56ドル（-0.20%）、ASML 1,333.57ドル（+0.77%）、CRWV 45.23ドル（-5.65%、混合シェルフ）、SNDK 90.83ドル（-11.35%）、SPCX 128.20ドル（-2.89%）、ANT 115.68ドル（-8.19%）",
                "エヌビディア: 12/4 16:45 ETにForm 12b-25提出（10/25終了四半期）、本来12/4→延長12/9、追加延長なし。ICFRの重大欠陥4件（トーン・アット・ザ・トップ、関係の未申告、財務報告への伝達不全、ホットラインの未エスカレーション）。台湾本社の顧客売上303億ドル/総額1,158億ドル（26%）。台湾の規制品目出荷を再検討。ロイターはSECが会計問題を調査と報道（関係者2人）。フアンCEOは12/10に下院情報委員会へ非公開出席。バンス副大統領は輸出管理強化に言及、ブランチ司法長官は「良き企業市民」と擁護し調査継続を認めた",
                "テスラ: 12/7の8-K（Item 8.01、1段落）で合併協議終了・特別委員会解散・エバコア契約終了。CNBCは10〜30%のプレミアム協議を報道。JPモルガンは430→380ドル、ジェフリーズは中立へ格下げし475→375ドル、CFRAは保有へ。予想PER約193.9倍（ロイター）、直近4四半期の営業利益率3.5%。ロイターの取材13人中12人が再開の余地を残した",
                "メタ: 12/7にMuseをEUで公開（18歳以上、iOS・Android・muse.ai・WhatsApp）、無料＋有料プラン、旅行・メール・予定・買い物・返金交渉を代行し支払い前に承認。299ドルのMuse Charmは先週発売。モルガン・スタンレーはオーバーウェイトと720ドルを維持、バークレイズは先週880ドル。ショッピファイは+3.78%（Shop Pay連携）",
                "ビットコイン: 土曜安値40,810.66ドル（Coinbase、2024年1月以来の安値）→月曜高値48,736.65ドル（12/7 09:00 UTC）→11:00 UTC 47,581→12/8 08:2x 47,793ドル（24時間+3.55%、CoinGecko）。イーサ1,455.54ドル（+1.51%）。週間-22.6%、9週連続下落（2022年と同記録）。ETFは金曜-5.357億ドル（IBIT -5.284億）、週間-18億ドル（2025年2月以来最大）。ロング清算68.6億ドル対ショート23.7億ドル。先物OIはコイン建て-2.9%、ドル建て+2.9%。資金調達率マイナス。RSIは14未満",
                "日程: 12/8 FOMC初日・ルルレモン・オートゾーン・シノプシス / 12/9 NVDA 10-Q期限・ブロードコム第4四半期・アドビ / 12/10 04:00 FOMC結果・ドットプロット・ウォーシュ会見（4.00〜4.25%、25bpを約95%織り込み）/ 12/10 22:30 11月CPI（中央値-0.1% m/m・3.7% y/y・コア+0.2%・2.9%）/ 12/11 暫定予算期限・ナスダック100リスト / 12/15 ANTロックアップ3億300万株 / 12/21 ANT指数採用",
                "12/6 21:00 ETから米5取引所が23時間・週5日の取引を開始（12/7が最初の通常日）。12/4の11月雇用統計は予想より弱かった",
            ],
            "tips": "本記事は公開された市場データと報道を整理した情報記録で、個別銘柄の売買を推奨するものではありません。指数・株価は2026年12月7日（米東部時間）の通常取引終値（CNBC）、マクロ・商品・為替は12月7日18時（ET）前後の値です。ビットコインはCoinbase・CoinGeckoの12月8日08時20分（韓国時間）の値で、24時間取引のため時点により異なります。エヌビディアの12月9日期限はSEC Rule 12b-25に基づく計算で、SEC調査はロイターが関係者を引用した報道であり公式確認ではありません。FOMC・CPIは市場の織り込みと機関予想で結果ではありません。日程は変更されることがあります。",
        },
        "zh": {
            "title": "英伟达-5.7%、特斯拉-10.4% — 芯片被卖，平台被买（12/7收盘）",
            "summary": "12月7日纽约卖出AI芯片、买入AI平台。标普500收于7,222.54（-1.02%）、纳指23,826.04（-1.49%）、道指50,420.61（-0.67%），费城半导体指数跌3.96%至8,991.85，跌破9,000；而Meta涨3.98%、微软涨1.90%。英伟达在提交延迟通知后连续第二天下跌5.72%至130.87美元，延长期限为12月9日。特斯拉因一份宣布与SpaceX合并谈判结束的一段式8-K下跌10.36%至368.12美元。Meta因Muse在欧盟上线上涨，CoreWeave因混合发行申请跌5.65%，美光因伯恩斯坦下调跌6.73%。比特币在4.79万美元附近（24小时+3.55%），较周六低点反弹19%，但一周下跌22.6%，连续第九周下跌。",
            "description": ZH,
            "tasteReview": [
                "12/7收盘：标普500 7,222.54（-74.53、-1.02%，盘中7,200.67—7,265.63）、纳指23,826.04（-360.74、-1.49%，较10月高点低逾13%）、道指50,420.61（-340.18、-0.67%）、罗素2000 2,725.26（-47.65、-1.72%）、SOX 8,991.85（-370.64、-3.96%）、VIX 23.26（+1.59、+7.34%、21.33—24.71）、纳斯达克100 -1.64%（Schwab Network）",
                "宏观（12/7）：10年期美债5.004%（周五5.022%）、美元指数104.605（-0.25%）、黄金3,809.90美元（+0.66%）、白银45.575美元（+1.14%）、铜5.5695美元（+0.41%）、WTI 81.20美元（-0.48%）、天然气3.502、美元兑韩元1,312.42",
                "板块（SPDR ETF）：仅XLC上涨1.74%；XLK -2.23%、XLI -2.19%、XLY -2.18%、XLB -1.65%、XLE -0.67%、XLU -0.56%、XLRE -0.38%、XLF -0.35%、XLP -0.18%、XLV -0.02%、SMH -3.96%、IGV -2.14%",
                "个股：NVDA 130.87美元（-5.72%，成交3.258亿股，为三个月均值的+64%，盘中低点较10月高点低逾45%、逾2万亿美元）、TSLA 368.12美元（-10.36%）、META 650.60美元（+3.98%，高点659.18）、MSFT 458.57美元（+1.90%）、AAPL 349.46美元（+1.04%）、GOOGL 287.75美元（+0.90%）、AMZN 255.26美元（+0.29%）",
                "下跌：MU 678.12美元（-6.73%，伯恩斯坦下调、内存价格走弱）、AMD 428.69美元（-4.98%）、TSM 340.80美元（-4.91%）、AVGO 310.22美元（-2.19%）、ORCL 94.80美元（-2.79%）、PLTR 177.56美元（-0.20%）、ASML 1,333.57美元（+0.77%）、CRWV 45.23美元（-5.65%，混合发行）、SNDK 90.83美元（-11.35%）、SPCX 128.20美元（-2.89%）、ANT 115.68美元（-8.19%）",
                "英伟达：12/4 16:45 ET提交Form 12b-25（截至10/25季度），原期限12/4→延至12/9，无进一步延期。四项ICFR重大缺陷（高层基调、关系未申报、财务报告信息传递失败、举报热线未上报）。台湾总部客户营收303亿美元/总计1,158亿美元（26%）。重新评估台湾受控产品出货。路透：SEC正在审查会计问题（两名消息人士）。黄仁勋12/10出席众议院情报委员会闭门会议。副总统万斯称证词指向加强出口管制，司法部长布兰奇称其为“良好企业公民”并承认调查继续",
                "特斯拉：12/7 8-K（Item 8.01，一段）宣布合并谈判结束、特别委员会解散、Evercore合约终止。CNBC称讨论过10—30%的溢价。摩根大通目标价430→380美元，杰富瑞下调至中性并475→375美元，CFRA下调至持有。远期市盈率约193.9倍（路透），过去四季营业利润率3.5%。路透采访的13人中12人保留重启可能",
                "Meta：12/7在欧盟上线Muse（18岁以上，iOS、Android、muse.ai、WhatsApp），免费加付费订阅，可订票、发邮件、管理日程、购物和协商退款，付款前需批准。299美元的Muse Charm上周开售。摩根士丹利维持增持与720美元目标价，巴克莱上周为880美元。Shopify因Shop Pay接入涨3.78%",
                "比特币：周六低点40,810.66美元（Coinbase，2024年1月以来最低）→周一高点48,736.65美元（12/7 09:00 UTC）→11:00 UTC 47,581→12/8 08:2x 47,793美元（24小时+3.55%，CoinGecko）。以太坊1,455.54美元（+1.51%）。一周-22.6%，连续九周下跌（与2022年并列）。ETF周五-5.357亿美元（IBIT -5.284亿）、一周-18亿美元（2025年2月以来最大）。多头清算68.6亿对空头23.7亿美元。期货未平仓按币-2.9%、按美元+2.9%。资金费率转负。RSI低于14",
                "日程：12/8 FOMC第一天、Lululemon、AutoZone、新思科技 / 12/9 NVDA 10-Q期限、博通第四财季、Adobe / 12/10 04:00 FOMC结果、点阵图、沃什记者会（4.00—4.25%，25个基点已反映约95%）/ 12/10 22:30 11月CPI（中位数-0.1% m/m、3.7% y/y、核心+0.2%、2.9%）/ 12/11 临时预算到期、纳斯达克100名单 / 12/15 ANT解禁3.03亿股 / 12/21 ANT纳入指数",
                "12/6 21:00 ET起美国五家交易所开始每周五天、每天23小时交易（12/7为首个完整常规日）。12/4公布的11月就业报告弱于预期",
            ],
            "tips": "本文整理公开市场数据与报道，不构成任何个股买卖建议。指数与股价为2026年12月7日（美东时间）常规交易收盘（CNBC），宏观、商品与汇率为12月7日18时（ET）前后数据。比特币为Coinbase与CoinGecko在12月8日08:20（首尔时间）的数据，24小时交易，数值随时点变化。英伟达12月9日期限按SEC Rule 12b-25计算；SEC调查为路透援引消息人士的报道，并非已确认事实。FOMC与CPI为市场反映概率与机构预测，不是结果。日程可能变更。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
