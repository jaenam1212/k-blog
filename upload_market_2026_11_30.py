#!/usr/bin/env python3
"""트랙1 — 2026-11-30(월) 11월 마지막 날 미국 선물·OPEC+·12월 첫 주 리포트 (4개국어).

실측 근거 (2026-11-30 08:15~08:25 KST)
 - 미국 선물(11/30 08:00 KST 개장): S&P500 7,312.75(+4.50, +0.06%, 전일 결제 7,308.25),
   나스닥100 26,810.75(+45.75, +0.17%), 다우 50,817(-4.00, -0.01%), 러셀2000 2,750.60(-3.80, -0.14%)
   — Yahoo Finance 선물 시세. CNBC(11/29 18:13 ET)도 나스닥100 선물 +0.3%, S&P +0.1%, 다우 보합으로 보도.
 - 11/27 종가: 다우 50,774.94(+591.99, +1.18%), S&P 500 7,297.49(+114.71, +1.60%),
   나스닥 24,129.50(+543.70, +2.31%). 주간 S&P +5.6%(2025-04 이후 최대), 나스닥 +6.68%,
   다우 +5.46%(2022-10 이후 최대). 사상최고 7,818.93(10/6) 대비 -6.67%.
 - 11월(10/30 종가 대비 11/27 종가): S&P -3.73%(7,580.07→7,297.49), 나스닥 -5.14%(25,437.00→24,129.50),
   다우 -1.92%(51,770.31→50,774.94), 필반도체 -14.05%(10,688.80→9,186.71),
   NVDA -26.46%(204.64→150.49), MU -26.88%(884.74→646.95), SNDK -40.66%(143.86→85.36).
 - OPEC+ 42차 각료회의(11/29 화상): 2027년 쿼터 미정, 생산능력 검토 2027년 3월까지 연장,
   쿼터 결정은 43차 회의(2027-06-06) 또는 조기. 이라크가 자국 생산능력 490만 b/d 평가에 반발.
   알제리 "현행 목표 2027년 1분기까지 유지". 노바크 "호르무즈로 못 나오는 물량 약 400만 b/d(세계 수요 4%)".
   유가(11/30 08:20 KST): 브렌트 90.53(-0.34%), WTI 83.16(+0.10%). 주간 브렌트 +약 3%, WTI -0.9%.
 - 앤트로픽(ANT): 11/27 91.88(+10.98%, 84.51~93.39, 거래량 약 1억 4,370만 주). 공모가 83달러(11/18).
   MSCI: 11/30 종가 편입·12/1 효력, 7,583,665,959주, FIF 0.13(MSCI 11/19 공지).
   러셀 미국지수 12/11 종가 편입·12/14 효력, 나스닥100 12/21 거론(블룸버그, 나스닥 미공지),
   12/15 보호예수 최대 3억 300만 주. 시총 약 1.7조 달러. 하나증권: 2027 EV/S 10.7배, 상승여력 20~47%.
 - 12월 첫 주(ET): 12/1 ISM 제조업 55.2 예상(전 55.5)·JOLTS 749만, 12/1 14:00 GTC DC 기조연설,
   12/2 ADP 7만 7,500 예상, 12/3 ISM 서비스 54.6·젠슨 황 상원 증언, 12/4 비농업 9만·실업률 4.1%,
   12/9 FOMC(25bp 인상 확률 99.2%, 11/27 CME), 12/10 11월 CPI.
 - 비트코인 59,185달러(08:20 KST, 24h -0.37%), ETH 1,632.69, SOL 70.17, XRP 0.9266, 공포탐욕 11.
 - 이미지: 데이터 카드 6장(1200×1600, 로컬 PIL), AI 생성 0장.
"""
from brand_bf_common import publish

SLUG = "november-final-day-futures-opec-plus-anthropic-msci-december-first-week-2026-11-30"
C = "/images/products/mk-1130-cover.jpg"
G1 = "/images/products/mk-1130-month.jpg"
G2 = "/images/products/mk-1130-opec.jpg"
G3 = "/images/products/mk-1130-ant.jpg"
G4 = "/images/products/mk-1130-week.jpg"
G5 = "/images/products/mk-1130-btc.jpg"

KO = """11월의 마지막 거래일 아침이다. 미국 선물은 11월 30일 오전 8시(한국시간) 개장해서 20분쯤 지난 시점에 거의 움직이지 않았다. S&P 500 선물은 7,312.75로 전일 결제가보다 0.06%, 나스닥100 선물은 26,810.75로 0.17% 올랐고, 다우 선물은 50,817로 보합, 러셀2000 선물은 2,750.60으로 0.14% 내렸다.

숫자만 보면 조용하다. 그런데 이번 주는 조용하지 않다. 오늘 밤에 11월이 끝나고, 내일부터 ISM 제조업과 엔비디아 GTC, 4일 고용보고서, 9일 FOMC가 줄줄이 붙어 있다. 지난주 반등이 진짜였는지가 이번 주에 갈린다.

1. 선물이 말하는 것
선물 시장은 주말 사이 나온 뉴스를 이미 반영한다. 11월 29일(일) 저녁 뉴욕 시간 기준으로 S&P 500 선물 +0.1%, 나스닥100 선물 +0.3%, 다우 선물 보합이었고, 한국시간 30일 아침에도 같은 방향이다.
지난주가 얼마나 셌는지부터 보자. S&P 500은 한 주에 5.6% 올라 2025년 4월 이후 가장 좋은 주를 보냈고, 나스닥은 6.68%, 다우는 5.46% 올라 2022년 10월 이후 최대 상승률이었다. 다만 그 직전 주에 S&P 500이 8.6%, 나스닥이 10.0% 빠졌던 걸 감안하면, 지난주는 되돌림에 가깝다.

2. 11월은 AI가 지운 달
10월 30일 종가와 11월 27일 종가를 비교하면 이렇다. S&P 500은 7,580.07에서 7,297.49로 3.73% 내렸다. 나스닥은 25,437.00에서 24,129.50으로 5.14% 빠졌다. 다우는 51,770.31에서 50,774.94로 1.92% 하락에 그쳤다. 지수 간 격차가 3배 가까이 난 이유는 반도체다. 필라델피아 반도체지수는 10,688.80에서 9,186.71로 14.05% 빠졌다.
개별 종목은 더 심하다. 엔비디아는 10월 말 204.64달러에서 150.49달러로 26.46% 내렸고, 마이크론은 884.74달러에서 646.95달러로 26.88%, 샌디스크는 143.86달러에서 85.36달러로 40.66% 빠졌다. 10월 6일 사상최고 7,818.93까지 갔던 S&P 500은 11월 27일 기준으로 고점 대비 6.67% 아래에 있다.

3. OPEC+는 결론을 6월로 미뤘다
11월 29일(일) OPEC+는 화상 각료회의를 열었지만 2027년 생산 목표를 정하지 못했다. 회의 뒤 공식 성명에는 내년에 적용될 쿼터 숫자가 아예 빠졌다. 그동안 지켜온 관행과 다르다.
막힌 지점은 생산능력 평가다. 산유국들의 실제 생산능력을 처음으로 검토한 결과, 이라크가 자국 능력을 하루 490만 배럴로 평가한 데 반발했다. 이라크는 쿼터가 오르지 않으면 그룹을 떠날 수 있다고 경고해 왔다. 카자흐스탄도 평가가 낮다고 이견을 냈다. 결국 검토는 2027년 3월까지 이어지고, 생산 목표 결정은 2027년 6월 6일 43차 회의로 넘어갔다. 시장 상황이 허락하면 그보다 앞당겨 열 수 있다는 단서가 붙었다.
알제리는 회의 직후 현행 감산 목표가 2027년 1분기까지 유지된다고 밝혔다. OPEC+는 2030년까지의 협력 헌장 일정도 승인했다.
공급 쪽 변수는 여전히 전쟁이다. 러시아 노바크 부총리는 호르무즈 해협을 지나는 원유와 석유제품 하루 약 400만 배럴이 아직 시장에 도달하지 못하고 있다고 말했다. 세계 수요의 4% 수준이다. 그는 해상 운송과 보험료가 상품 가치의 3분의 1을 넘는 수준으로 치솟아 있다고도 했다.
가격은 이렇게 움직였다. 브렌트유는 11월 30일 아침 배럴당 90.53달러로 0.34% 내렸고, 서부텍사스산(WTI)은 83.16달러로 0.10% 올랐다. 한 주로는 브렌트가 약 3% 올랐고 WTI는 0.9% 내렸다. 유가는 올해 전쟁과 공급 차질로 100달러를 넘었다가, 최근 걸프 지역 수출이 늘고 2027년 공급 과잉 전망이 힘을 받으면서 밀렸다.

4. 오늘 종가에 앤트로픽이 MSCI에 들어간다
이번 주 첫 번째 이벤트는 오늘 밤이다. MSCI는 앤트로픽 A주를 MSCI 글로벌 스탠다드 대형주 지수에 11월 30일 종가 기준으로 편입하고, 12월 1일부터 효력이 발생한다. 지수를 추종하는 패시브 펀드는 오늘 종가 동시호가에서 사야 한다.
규모를 보면 이렇다. 대상 주식수는 75억 8,366만 주, 외국인 편입 비율(FIF)은 0.13이다. 상장 주식의 13%만 지수에 반영된다는 뜻이다. 지수 내 비중은 크지 않지만, 편입일 종가에 매수 물량이 몰리는 건 매번 있는 일이다.
주가는 이미 움직였다. 앤트로픽은 11월 27일 91.88달러로 10.98% 올랐다. 11월 19일 상장 첫날 97.17달러로 마감한 뒤 11월 24일 81.91달러로 공모가(83달러) 아래로 내려갔고, 11월 25일 장중 73.85달러까지 밀렸다가 11월 27일 반등으로 공모가 위를 되찾았다. 11월 27일 하루 거래량은 약 1억 4,370만 주였다.
이어지는 일정도 있다. 러셀 미국지수는 12월 11일 종가 기준으로 편입을 결정하고 12월 14일부터 반영한다. 나스닥100은 12월 21일 편입이 거론되지만 나스닥은 아직 공지하지 않았다. 반대로 12월 15일에는 상장 전 주주들의 보호예수 최대 3억 300만 주가 풀린다. 수급에 부담이 되는 날이다.
증권가 시각도 갈린다. 하나증권 김재임 애널리스트는 2027년 예상 매출 대비 기업가치(EV/Sales)가 10.7배로 주요 소프트웨어 기업 평균 16배, 중간값 13배보다 낮다며 20~47%의 상승 여력을 제시했다. 1~3분기 매출총이익률 85.5%, 조정 영업이익률은 2분기 19%·3분기 15%였다. 반대로 컴퓨팅 투자 약속 9,000억 달러와 보호예수 해제는 부담 요인으로 남는다.

5. 화제 AI주 세 개
첫째, 앤트로픽이다. 위에서 본 것처럼 오늘 종가 MSCI 편입이 남았고, 12월 15일 보호예수가 다음 변수다.
둘째, 메모리·저장장치다. 11월 27일 샌디스크가 15.96% 오르며 S&P 500 상승률 1위를 차지했고, 마이크론 7.60%, 마벨 7.34%, 웨스턴디지털 7.22%, 시게이트 7.90%, 루멘텀 7.98%가 동반 상승했다. 키오시아가 엔비디아 GB200 NVL72 랙에 NVMe SSD 144개를 붙여 약 1.1페타바이트의 플래시를 확보하는 시연을 공개한 게 직접적인 재료였다. 샌디스크는 6월 고점 대비 75% 빠진 상태에서 상대강도지수(RSI)가 27까지 내려갔고, 후행 주가수익비율(PER)은 4.7배 수준이었다. 다만 트렌드포스는 일반 D램 계약가 상승률이 2027년 하반기 정체되고 2028년 하락할 수 있다고 경고했고, BNP파리바는 11월 24일 마이크론 투자의견을 낮췄다. 마이크론 실적은 12월 17일에 나온다.
셋째, 엔비디아다. 11월 23일 젠슨 황이 최고경영자로 복귀한 날 주가가 31.5% 뛰었지만, 이후 밀려 11월 27일 150.49달러, 한 달로는 26.46% 하락이다. 12월 1일(현지시간) 워싱턴 GTC DC 기조연설이 예정돼 있고, 같은 주 의회가 황에게 중국 반도체 수출 통제와 관련해 질문할 예정이다. 회계 처리에 대한 미국 증권거래위원회(SEC) 조사와 캘리포니아 법무부 조사도 진행 중이다.

6. 12월 첫 주 캘린더
12월 1일: ISM 제조업 지수(예상 55.2, 전월 55.5), JOLTS 구인건수(예상 749만 건). 같은 날 오후 2시(ET) 엔비디아 GTC DC 기조연설.
12월 2일: ADP 민간고용(예상 7만 7,500명).
12월 3일: ISM 서비스업 지수(예상 54.6), 젠슨 황 상원 은행위원회 증언.
12월 4일: 11월 비농업 고용보고서. 시장 예상은 9만 명 안팎(FactSet 8만 7,500명, 댄스케 8만 5,000명, 바클레이스 10만 명)이고 실업률은 4.1%로 유지될 전망이다. 시간당 평균임금은 전월 대비 0.3% 오를 것으로 본다. 10월 고용이 16만 5,000명으로 강했던 만큼 이번 숫자는 눈에 띄게 낮아진다.
12월 8~9일: FOMC. 결정은 12월 9일 오후 2시(ET), 한국시간 12월 10일 새벽 4시다. CME 페드워치 기준 25bp 인상 확률은 99.2%로 사실상 확정이다. 인상되면 정책금리는 4.00~4.25%가 된다.
12월 10일: 11월 소비자물가지수(CPI). 연준 결정 다음 날 나오기 때문에 12월 금리를 바꾸지는 못하고, 내년 1월 확률만 흔든다.
배경 숫자는 이렇다. 10월 개인소비지출(PCE) 물가는 3.8%, 근원 3.3%로 예상을 웃돌았고, 3분기 국내총생산(GDP)은 4.3% 성장으로 잠정치보다 높았다. 그래서 시장은 9월 인상, 10월 동결 뒤 12월 다시 인상하는 경로를 그리고 있다.

7. 비트코인과 원자재
비트코인은 11월 30일 아침 59,185달러로 24시간 전보다 0.37% 내렸다. 11월 28일 하루 범위는 58,906~60,164달러였다. 이더리움 1,632.69달러(-0.89%), 솔라나 70.17달러(-0.64%), 리플 0.9266달러(-1.34%)도 약세다. 공포탐욕지수는 11로 '극단적 공포' 구간이다. 11월 한 달로는 약 20% 빠졌다. 같은 기간 미국 증시가 반등한 것과 정반대 방향이다.

한 줄 정리
미국 선물은 11월 마지막 날 아침 보합이다(S&P500 7,312.75 +0.06%). 11월은 AI·반도체가 지수를 끌어내려 S&P 500 -3.73%, 필반도체 -14.05%였다. OPEC+는 29일 회의에서 2027년 쿼터를 정하지 못하고 6월로 미뤘고, 브렌트는 90.53달러다. 오늘 밤 앤트로픽(91.88달러)이 MSCI에 편입되고, 이번 주는 12월 4일 고용보고서와 12월 9일 FOMC(25bp 인상 확률 99.2%)로 간다."""

EN = """It is the morning of the last trading day of November. U.S. futures opened at 08:00 KST on 30 November and barely moved in the first twenty minutes. S&P 500 futures sit at 7,312.75, up 0.06% from the previous settlement; Nasdaq-100 futures are at 26,810.75, up 0.17%; Dow futures are at 50,817, flat; Russell 2000 futures are at 2,750.60, down 0.14%.

On the numbers alone it looks quiet. This week is not. November ends tonight, and from tomorrow the calendar carries ISM manufacturing, Nvidia's GTC, Friday's jobs report and the FOMC on 9 December. Whether last week's bounce was real gets tested here.

1. What the futures say
Futures already carry the weekend's news. At Sunday evening in New York, S&P 500 futures were up 0.1%, Nasdaq-100 futures 0.3% and Dow futures flat, and Monday morning in Seoul points the same way.
Start with how strong last week was. The S&P 500 gained 5.6%, its best week since April 2025; the Nasdaq rose 6.68% and the Dow 5.46%, its best since October 2022. Put against the week before, when the S&P 500 fell 8.6% and the Nasdaq 10.0%, last week looks like a retracement.

2. November was the month AI erased
Compare the 30 October close with 27 November. The S&P 500 fell from 7,580.07 to 7,297.49, down 3.73%. The Nasdaq went from 25,437.00 to 24,129.50, down 5.14%. The Dow slipped just 1.92%, from 51,770.31 to 50,774.94. Semiconductors explain the threefold gap: the Philadelphia Semiconductor Index fell from 10,688.80 to 9,186.71, down 14.05%.
Single names went further. Nvidia fell 26.46%, from 204.64 to 150.49 dollars; Micron 26.88%, from 884.74 to 646.95; Sandisk 40.66%, from 143.86 to 85.36. The S&P 500 touched a record 7,818.93 on 6 October and closed 27 November 6.67% below it.

3. OPEC+ pushed its decision to June
OPEC+ met by videoconference on Sunday 29 November and failed to set 2027 production targets. The statement after the meeting omitted the quota numbers that would apply next year, a departure from its earlier practice.
The blockage is the production capacity review. In its first ever assessment of members' capacity, Iraq rejected being rated at 4.9 million barrels a day and has warned it may leave the group if its quota is not raised; Kazakhstan also disputed the findings. The review now runs to the end of March 2027, and the quota decision moves to the 43rd ministerial meeting on 6 June 2027, or earlier if market conditions allow. Algeria said current targets stay in place through the first quarter of 2027.
Supply remains at war. Russia's deputy prime minister Alexander Novak said about 4 million barrels a day of crude and products, roughly 4% of world demand, still are not reaching the market through the Strait of Hormuz, and that shipping and insurance costs exceed a third of the commodity's value.
Prices: Brent was 90.53 dollars a barrel on Monday morning, down 0.34%, and WTI 83.16, up 0.10%. For the week Brent gained about 3% and WTI lost 0.9%. Crude ran above 100 dollars this year on the war and supply disruption, then eased as Gulf exports rose and forecasts of a 2027 surplus gained ground.

4. Anthropic joins MSCI at tonight's close
The week's first event is tonight. MSCI adds Anthropic's Class A shares to its Global Standard large-cap indexes as of the 30 November close, effective 1 December. Passive funds that track the indexes must buy in that closing auction.
The parameters: 7,583,665,959 shares and a foreign inclusion factor of 0.13, meaning about 13% of the listed shares count. The index weight is small, but the closing-auction demand is a regular feature of inclusion days.
The stock has already moved. Anthropic closed at 91.88 dollars on 27 November, up 10.98%, after debuting at 97.17 on 19 November, falling below its 83 dollar offer price to 81.91 on 24 November and touching 73.85 intraday on 25 November. Volume on Friday was about 143 million shares.
More dates follow. FTSE Russell decides on the Russell US indexes at the 11 December close, effective 14 December. The Nasdaq-100 is expected to add the stock on 21 December, though Nasdaq has not announced it. On 15 December, up to 303 million locked-up shares become eligible for sale, which is the supply event to watch.
Analysts disagree. Hana Securities' Kim Jaeim puts 2027 enterprise value to sales at 10.7 times, below the 16 times average and 13 times median of major software companies, and sees 20% to 47% upside. Gross margin for the first three quarters of 2026 was 85.5%, with adjusted operating margins of 19% in the second quarter and 15% in the third. Against that sit roughly 900 billion dollars of computing commitments and the December lock-up release.

5. Three AI stocks in the spotlight
First, Anthropic, with tonight's MSCI inclusion and the 15 December lock-up.
Second, memory and storage. On 27 November Sandisk rose 15.96%, the best performer in the S&P 500, with Micron up 7.60%, Marvell 7.34%, Western Digital 7.22%, Seagate 7.90% and Lumentum 7.98%. The catalyst was Kioxia demonstrating 144 NVMe SSDs expanding an Nvidia GB200 NVL72 rack to about 1.1 petabytes of flash. Sandisk was down 75% from its June peak with an RSI near 27 and a trailing P/E around 4.7 times. The warnings are real too: TrendForce says conventional DRAM contract price increases may flatten in the second half of 2027 and fall in 2028, and BNP Paribas cut Micron on 24 November. Micron reports on 17 December.
Third, Nvidia. Shares jumped 31.5% on 23 November when Jensen Huang was reinstated as CEO, then slid back to 150.49 dollars on 27 November, down 26.46% for the month. He is due to deliver the GTC DC keynote in Washington on 1 December, and Congress will question him the same week on export controls. An SEC probe into accounting and a California Department of Justice investigation are both open.

6. The first week of December
1 December: ISM manufacturing (55.2 expected, 55.5 prior) and JOLTS openings (7.49 million expected). Nvidia's GTC DC keynote at 2 p.m. ET.
2 December: ADP private payrolls, 77,500 expected.
3 December: ISM services (54.6 expected) and Huang before the Senate Banking Committee.
4 December: November payrolls. Consensus sits near 90,000 (FactSet 87,500, Danske 85,000, Barclays 100,000) with unemployment steady at 4.1% and average hourly earnings up 0.3% on the month. October's 165,000 makes this a sharp step down.
8 to 9 December: the FOMC. The decision lands at 2 p.m. ET on the 9th. CME FedWatch shows a 99.2% chance of a quarter-point hike, which would take the target range to 4.00% to 4.25%.
10 December: November CPI. It arrives the morning after the decision, so it cannot change December but can move January pricing.
The backdrop: October PCE inflation ran at 3.8% headline and 3.3% core, above forecast, and third quarter GDP grew 4.3%, stronger than first estimated. The market's path is a September hike, an October hold and another hike in December.

7. Bitcoin and commodities
Bitcoin was 59,185 dollars on Monday morning, down 0.37% in 24 hours, after a 28 November range of 58,906 to 60,164. Ether was 1,632.69 (-0.89%), Solana 70.17 (-0.64%) and XRP 0.9266 (-1.34%). The Fear and Greed Index reads 11, extreme fear. Bitcoin is down roughly 20% in November, the opposite direction from the equity rebound.

One line
U.S. futures are flat on the last morning of November (S&P 500 futures 7,312.75, +0.06%). AI and semiconductors dragged November to -3.73% on the S&P 500 and -14.05% on the SOX index. OPEC+ left 2027 quotas to June and Brent sits at 90.53 dollars. Anthropic (91.88) joins MSCI tonight, and the week runs to the 4 December jobs report and the 9 December FOMC, where a quarter-point hike is 99.2% priced."""

JA = """11月最後の取引日の朝だ。米国先物は11月30日午前8時（韓国時間）に開場し、20分ほど経った時点でほとんど動かなかった。S&P500先物は7,312.75で前日清算値比0.06%高、ナスダック100先物は26,810.75で0.17%高、ダウ先物は50,817で横ばい、ラッセル2000先物は2,750.60で0.14%安だった。

数字だけ見れば静かだ。しかし今週は静かではない。今夜で11月が終わり、明日からISM製造業、エヌビディアGTC、4日の雇用統計、9日のFOMCが続く。先週の反発が本物だったかが今週試される。

1. 先物が示すもの
先物は週末のニュースをすでに織り込んでいる。11月29日（日）夜のニューヨーク時間でS&P500先物+0.1%、ナスダック100先物+0.3%、ダウ先物は横ばい。韓国時間30日朝も同じ方向だ。
先週の強さから確認する。S&P500は週間5.6%高で2025年4月以来の上昇、ナスダック6.68%高、ダウ5.46%高で2022年10月以来の上げ幅だった。ただし前の週にS&P500が8.6%、ナスダックが10.0%下落していたことを踏まえると、先週は戻りに近い。

2. 11月はAIが消した月
10月30日終値と11月27日終値を比べる。S&P500は7,580.07から7,297.49へ3.73%安。ナスダックは25,437.00から24,129.50へ5.14%安。ダウは51,770.31から50,774.94へ1.92%安にとどまった。指数間の差が3倍近く開いた理由は半導体だ。フィラデルフィア半導体指数は10,688.80から9,186.71へ14.05%下落した。
個別はさらに大きい。エヌビディアは204.64ドルから150.49ドルへ26.46%安、マイクロンは884.74ドルから646.95ドルへ26.88%安、サンディスクは143.86ドルから85.36ドルへ40.66%安。10月6日に最高値7,818.93を付けたS&P500は11月27日時点で高値から6.67%下にある。

3. OPEC+は結論を6月に先送り
OPEC+は11月29日（日）にビデオ会議の閣僚会合を開いたが、2027年の生産目標を決められなかった。会合後の声明には来年適用される割当数字が入っていない。従来の慣行と違う。
詰まったのは生産能力の評価だ。加盟国の能力を初めて検証した結果、イラクが自国を日量490万バレルと評価されたことに反発した。イラクは割当が上がらなければ脱退もあり得ると警告してきた。カザフスタンも評価が低いと異議を唱えた。検証は2027年3月まで続き、生産目標の決定は2027年6月6日の第43回会合に移った。市場次第で前倒しできるとの条件付きだ。
アルジェリアは現行の減産目標が2027年第1四半期まで維持されると述べた。OPEC+は2030年までの協力憲章の日程も承認した。
供給の変数は依然として戦争だ。ロシアのノバク副首相はホルムズ海峡を通る原油と石油製品の日量約400万バレル（世界需要の4%）がまだ市場に届いていないと語った。海上輸送と保険料が商品価値の3分の1を超える水準に跳ね上がっているとも述べた。
価格はこう動いた。ブレントは11月30日朝に1バレル90.53ドルで0.34%安、WTIは83.16ドルで0.10%高。週間ではブレントが約3%高、WTIが0.9%安だった。原油は今年、戦争と供給障害で100ドルを超え、その後は湾岸の輸出増と2027年の供給過剰観測で押された。

4. 今夜の終値でアンソロピックがMSCIに採用
今週最初のイベントは今夜だ。MSCIはアンソロピックのA株をMSCIグローバル・スタンダード大型株指数に11月30日終値基準で採用し、12月1日から発効する。指数連動のパッシブファンドは今夜の立会終値の板で買う必要がある。
規模はこうだ。対象株式数は75億8,366万株、外国人参入比率（FIF）は0.13。上場株の13%だけが指数に反映される。指数内の比率は小さいが、採用日の終値に買いが集まるのは毎回のことだ。
株価はすでに動いた。アンソロピックは11月27日に91.88ドルで10.98%高。11月19日の上場初日に97.17ドルで引け、11月24日に81.91ドルで公開価格83ドルを下回り、11月25日には一時73.85ドルまで下げた。11月27日の出来高は約1億4,370万株だった。
日程は続く。FTSEラッセルは12月11日終値基準でラッセル米国指数への採用を決め、12月14日から反映する。ナスダック100は12月21日採用が取り沙汰されるが、ナスダックはまだ告知していない。逆に12月15日には上場前株主のロックアップ最大3億300万株が解除される。需給の重しになる日だ。
証券各社の見方も割れる。ハナ証券のキム・ジェイム分析师は2027年予想売上に対する企業価値（EV/Sales）が10.7倍で、主要ソフトウェア企業の平均16倍、中央値13倍を下回るとし、20〜47%の上昇余地を示した。2026年1〜3四半期の売上総利益率は85.5%、調整営業利益率は第2四半期19%、第3四半期15%だった。一方でコンピューティング投資約9,000億ドルとロックアップ解除は負担として残る。

5. 話題のAI株3つ
第一にアンソロピック。今夜のMSCI採用が残り、12月15日のロックアップが次の変数だ。
第二にメモリ・ストレージ。11月27日にサンディスクが15.96%高でS&P500の上昇率首位となり、マイクロン7.60%、マーベル7.34%、ウエスタンデジタル7.22%、シーゲート7.90%、ルメンタム7.98%が続いた。キオクシアがエヌビディアGB200 NVL72ラックにNVMe SSD 144台を載せ約1.1ペタバイトのフラッシュを確保する実演を公開したのが直接の材料だった。サンディスクは6月高値から75%下落し、RSIは27、実績PERは4.7倍水準だった。ただしトレンドフォースは一般DRAMの契約価格上昇が2027年下期に頭打ちし2028年に下落し得ると警告し、BNPパリバは11月24日にマイクロンの投資判断を引き下げた。マイクロンの決算は12月17日だ。
第三にエヌビディア。11月23日にジェンセン・フアンがCEOに復帰した日に株価は31.5%上げたが、その後は押し戻され11月27日150.49ドル、月間26.46%安だ。12月1日（現地時間）にワシントンのGTC DC基調講演が予定され、同じ週に議会が中国向け輸出管理について質す。会計処理をめぐるSECの調査とカリフォルニア州司法省の調査も続いている。

6. 12月第一週のカレンダー
12月1日：ISM製造業（予想55.2、前月55.5）、JOLTS求人（予想749万件）。同日午後2時（ET）にエヌビディアGTC DC基調講演。
12月2日：ADP民間雇用（予想7万7,500人）。
12月3日：ISM非製造業（予想54.6）、フアン氏の上院銀行委員会証言。
12月4日：11月雇用統計。市場予想は9万人前後（FactSet 8万7,500人、ダンスケ8万5,000人、バークレイズ10万人）、失業率は4.1%維持の見込み。平均時給は前月比0.3%上昇予想。10月の16万5,000人から大きく減速する。
12月8〜9日：FOMC。決定は12月9日午後2時（ET）。CMEフェドウォッチの25bp利上げ確率は99.2%でほぼ確定。実施されれば政策金利は4.00〜4.25%になる。
12月10日：11月CPI。決定の翌朝に出るため12月の金利は変えられず、1月の織り込みを動かす。
背景はこうだ。10月PCEは総合3.8%、コア3.3%で予想を上回り、第3四半期GDPは4.3%成長で速報値より強かった。市場は9月利上げ、10月据え置き、12月再利上げの道筋を描いている。

7. ビットコインと商品
ビットコインは11月30日朝59,185ドルで24時間比0.37%安。11月28日の値幅は58,906〜60,164ドルだった。イーサ1,632.69ドル（-0.89%）、ソラナ70.17ドル（-0.64%）、リップル0.9266ドル（-1.34%）も弱い。恐怖貪欲指数は11で「極度の恐怖」。11月は約20%下落し、米国株の反発と正反対の方向だ。

一言まとめ
米国先物は11月最後の朝に横ばい（S&P500先物7,312.75、+0.06%）。11月はAIと半導体が指数を押し下げ、S&P500は3.73%安、SOX指数は14.05%安だった。OPEC+は29日の会合で2027年の割当を決められず6月へ先送りし、ブレントは90.53ドル。今夜アンソロピック（91.88ドル）がMSCIに採用され、今週は12月4日の雇用統計と12月9日のFOMC（25bp利上げ確率99.2%）へ向かう。"""

ZH = """这是11月最后一个交易日的早晨。美国期货于11月30日上午8时（韩国时间）开盘，二十分钟后几乎原地不动。标普500期货报7,312.75，较前结算价涨0.06%；纳指100期货26,810.75，涨0.17%；道指期货50,817，持平；罗素2000期货2,750.60，跌0.14%。

只看数字是安静的，但这一周并不安静。今晚11月收尾，明日起ISM制造业、英伟达GTC、4日就业报告、9日FOMC接连而来。上周的反弹是真是假，这一周见分晓。

1. 期货在说什么
期货已经包含周末的消息。11月29日（周日）纽约时间晚间，标普500期货涨0.1%，纳指100期货涨0.3%，道指期货持平；韩国时间30日早晨方向相同。
先看上周有多强。标普500一周涨5.6%，为2025年4月以来最佳；纳指涨6.68%；道指涨5.46%，为2022年10月以来最大周涨幅。但前一周标普500跌8.6%、纳指跌10.0%，因此上周更接近回补。

2. 11月是AI抹掉的一个月
比较10月30日收盘与11月27日收盘。标普500从7,580.07降至7,297.49，跌3.73%；纳指从25,437.00降至24,129.50，跌5.14%；道指从51,770.31降至50,774.94，仅跌1.92%。三大指数差距近三倍，原因是半导体：费城半导体指数从10,688.80降至9,186.71，跌14.05%。
个股更明显。英伟达从204.64美元跌至150.49美元，跌26.46%；美光从884.74美元跌至646.95美元，跌26.88%；闪迪从143.86美元跌至85.36美元，跌40.66%。标普500于10月6日创下7,818.93的历史新高，11月27日较该高点低6.67%。

3. OPEC+把结论推到明年6月
OPEC+于11月29日（周日）举行视频部长级会议，但未能确定2027年产量目标。会后声明中没有列出明年适用的配额数字，与此前惯例不同。
卡点在产能评估。首次对成员国产能进行审查后，伊拉克反对本国被评估为每日490万桶，并警告若配额不上调可能退出该组织；哈萨克斯坦也提出异议。审查延长至2027年3月底，产量目标决定推迟到2027年6月6日的第43次会议，若市场条件允许可提前。阿尔及利亚表示现行减产目标维持到2027年第一季度。
供应端仍是战争。俄罗斯副总理诺瓦克表示，经霍尔木兹海峡的原油与油品每日约400万桶（约占全球需求4%）仍未回到市场，海运与保险成本已超过商品价值的三分之一。
价格方面：11月30日早间布伦特报每桶90.53美元，跌0.34%；WTI报83.16美元，涨0.10%。一周看布伦特涨约3%，WTI跌0.9%。油价今年因战争与供应中断一度突破100美元，近期随海湾出口增加和2027年供应过剩预期而回落。

4. 今晚收盘，Anthropic纳入MSCI
本周第一个事件在今晚。MSCI将于11月30日收盘把Anthropic的A类股纳入MSCI全球标准大型股指数，12月1日生效。跟踪指数的被动基金必须在收盘集合竞价买入。
规模：纳入股数75亿8,366万股，外资纳入系数（FIF）为0.13，即仅13%的上市股份计入指数。指数权重不大，但纳入日收盘的买盘是常态。
股价已经动了。Anthropic 11月27日收91.88美元，涨10.98%；11月19日上市首日收97.17美元，11月24日跌至81.91美元、首次收于83美元发行价之下，11月25日盘中最低73.85美元。11月27日成交约1亿4,370万股。
后续日期还有。富时罗素将于12月11日收盘决定纳入罗素美国指数，12月14日生效。纳斯达克100预计12月21日纳入，但纳斯达克尚未公布。相反，12月15日将有最多3亿300万股解禁，是需要留意的供给事件。
机构看法分歧。韩亚证券分析师金在任（音）认为2027年企业价值对销售额为10.7倍，低于主要软件公司16倍均值与13倍中位数，给出20%至47%的上行空间。2026年前三季度毛利率85.5%，调整后营业利润率第二季度19%、第三季度15%。另一方面，约9,000亿美元的算力投资承诺与12月解禁仍是压力。

5. 三只话题AI股
第一，Anthropic。今晚MSCI纳入，12月15日解禁是下一个变量。
第二，存储。11月27日闪迪涨15.96%，为标普500涨幅第一；美光涨7.60%，迈威尔7.34%，西部数据7.22%，希捷7.90%，Lumentum 7.98%。直接催化剂是铠侠演示在英伟达GB200 NVL72机架中接入144块NVMe固态硬盘、扩展出约1.1PB闪存。闪迪较6月高点跌75%，相对强弱指数约27，滚动市盈率约4.7倍。警告也真实存在：TrendForce认为常规DRAM合约价涨幅可能在2027年下半年走平、2028年下滑；法国巴黎银行11月24日下调美光评级。美光将于12月17日公布财报。
第三，英伟达。11月23日黄仁勋复任CEO当日股价涨31.5%，此后回落至11月27日150.49美元，全月跌26.46%。12月1日（当地时间）他将在华盛顿GTC DC发表主题演讲，同周国会将就出口管制质询。美国证交会对其会计处理的调查与加州司法部的调查仍在进行。

6. 12月第一周日历
12月1日：ISM制造业（预期55.2，前值55.5）、JOLTS职位空缺（预期749万）。同日下午2时（ET）英伟达GTC DC主题演讲。
12月2日：ADP民间就业（预期7万7,500人）。
12月3日：ISM非制造业（预期54.6）、黄仁勋在参议院银行委员会作证。
12月4日：11月非农就业。市场预期约9万人（FactSet 8万7,500、丹斯克8万5,000、巴克莱10万），失业率维持4.1%，平均时薪环比涨0.3%。较10月的16万5,000明显放缓。
12月8至9日：FOMC。决议于12月9日下午2时（ET）公布。CME数据显示加息25个基点概率99.2%，几乎确定，政策利率将升至4.00%至4.25%。
12月10日：11月CPI。它在决议次日公布，改变不了12月，只会影响明年1月的定价。
背景数据：10月PCE通胀总体3.8%、核心3.3%，高于预期；第三季度GDP增长4.3%，强于初值。市场描绘的路径是9月加息、10月按兵不动、12月再加息。

7. 比特币与大宗商品
比特币11月30日早间报59,185美元，24小时跌0.37%，11月28日区间为58,906至60,164美元。以太坊1,632.69美元（-0.89%）、索拉纳70.17美元（-0.64%）、瑞波0.9266美元（-1.34%）同样走弱。恐惧贪婪指数为11，处于“极度恐惧”。11月全月跌约20%，与美股反弹方向相反。

一句话总结
美国期货在11月最后一个早晨走平（标普500期货7,312.75，+0.06%）。AI与半导体把11月标普500压到跌3.73%、费半跌14.05%。OPEC+ 29日会议未能定下2027年配额，推迟至明年6月，布伦特报90.53美元。今晚Anthropic（91.88美元）纳入MSCI，本周走向4日就业报告与9日FOMC（加息25个基点概率99.2%）。"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "report",
    "store": "K-Trend Market",
    "priceKrw": 0,
    "releaseDate": "2026-11-30",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5],
    "affiliateUrl": "https://stock.naver.com/",
    "affiliatePlatform": "Coupang",
    "i18n": {
        "ko": {
            "title": "11월 마지막 날 선물은 보합… 오늘 밤 앤트로픽 MSCI 편입, 다음은 12월 9일 FOMC",
            "summary": "11월 30일 08:00(KST) 개장한 미국 선물은 S&P500 7,312.75(+0.06%)·나스닥100 26,810.75(+0.17%)·다우 50,817(-0.01%)로 보합권이다. 11월은 AI·반도체가 끌어내려 S&P500 -3.73%, 필반도체 -14.05%, 엔비디아 -26.46%였다. OPEC+는 29일 회의에서 2027년 쿼터를 정하지 못하고 2027년 6월로 미뤘고(이라크 반발), 브렌트 90.53달러·WTI 83.16달러다. 오늘 종가에 앤트로픽(91.88달러)이 MSCI 대형주에 편입되고(FIF 0.13·75억8,366만 주), 12월 첫 주는 12/1 ISM·GTC DC, 12/4 고용보고서(9만 명), 12/9 FOMC(25bp 인상 확률 99.2%), 12/10 CPI로 이어진다.",
            "description": KO,
            "tasteReview": [
                "미국 선물(11/30 08:20 KST): S&P500 7,312.75(+0.06%) · 나스닥100 26,810.75(+0.17%) · 다우 50,817(-0.01%) · 러셀2000 2,750.60(-0.14%)",
                "11월(10/30→11/27): S&P500 -3.73% · 나스닥 -5.14% · 다우 -1.92% · 필반도체 -14.05% · NVDA -26.46% · MU -26.88% · SNDK -40.66%",
                "지난주: S&P500 +5.6%(2025-04 이후 최대) · 나스닥 +6.68% · 다우 +5.46%(2022-10 이후 최대) / 사상최고 7,818.93 대비 -6.67%",
                "OPEC+: 11/29 화상 각료회의, 2027년 쿼터 미정·생산능력 검토 2027년 3월까지·결정은 2027-06-06 회의. 이라크 반발(자국 능력 490만 b/d), 호르무즈 미복구 물량 약 400만 b/d. 브렌트 90.53달러·WTI 83.16달러, 주간 브렌트 +3%·WTI -0.9%",
                "앤트로픽: 11/27 91.88달러(+10.98%), 11/30 종가 MSCI 편입·12/1 효력(FIF 0.13, 75억8,366만 주). 러셀 12/14, 나스닥100 12/21 거론, 12/15 보호예수 최대 3억300만 주",
                "12월 첫 주: 12/1 ISM 제조업 55.2 예상·GTC DC 기조연설 · 12/4 비농업 9만·실업률 4.1% · 12/9 FOMC(99.2%) · 12/10 CPI",
                "비트코인 59,185달러(08:20 KST, -0.37%), 공포탐욕 11, 11월 약 -20%",
            ],
            "tips": "본 글은 공개된 시세·보도·공시를 정리한 정보 기록이며 특정 종목의 매수·매도를 권유하지 않습니다. 선물 가격은 2026년 11월 30일 08:20 KST Yahoo Finance 조회값(전일 결제가 대비), 지수는 11월 27일 정규장 종가, 가상자산은 같은 시각 CoinGecko 값입니다. 일정·예상치는 각 기관 발표 기준이며 변경될 수 있습니다.",
        },
        "en": {
            "title": "Futures Flat on November's Last Day: Anthropic Joins MSCI Tonight, FOMC on 9 December",
            "summary": "U.S. futures opened at 08:00 KST on 30 November and sat near flat: S&P 500 7,312.75 (+0.06%), Nasdaq-100 26,810.75 (+0.17%), Dow 50,817 (-0.01%). AI and semiconductors dragged November to -3.73% on the S&P 500, -14.05% on the SOX index and -26.46% on Nvidia. OPEC+ failed on Sunday to set 2027 quotas, pushing the decision to June with Iraq objecting; Brent is 90.53 dollars and WTI 83.16. Anthropic (91.88) joins MSCI at tonight's close (FIF 0.13, 7.58 billion shares), and the week runs through ISM and GTC DC on 1 December, payrolls near 90,000 on the 4th, the FOMC on the 9th at a 99.2% hike probability and CPI on the 10th.",
            "description": EN,
            "tasteReview": [
                "Futures at 08:20 KST on 30 November: S&P 500 7,312.75 (+0.06%), Nasdaq-100 26,810.75 (+0.17%), Dow 50,817 (-0.01%), Russell 2000 2,750.60 (-0.14%)",
                "November to 27 November: S&P 500 -3.73%, Nasdaq -5.14%, Dow -1.92%, SOX -14.05%, Nvidia -26.46%, Micron -26.88%, Sandisk -40.66%",
                "Last week: S&P 500 +5.6% (best since April 2025), Nasdaq +6.68%, Dow +5.46% (best since October 2022); 6.67% below the 7,818.93 record",
                "OPEC+: no 2027 quotas at the 29 November meeting, capacity review to March 2027, decision at the 6 June 2027 meeting. Iraq disputes its 4.9 million b/d rating; about 4 million b/d still missing through Hormuz. Brent 90.53, WTI 83.16; Brent +3% and WTI -0.9% on the week",
                "Anthropic: 91.88 on 27 November (+10.98%), MSCI inclusion at the 30 November close effective 1 December (FIF 0.13, 7,583,665,959 shares). Russell 14 December, Nasdaq-100 21 December expected, lock-up up to 303 million shares on 15 December",
                "First week of December: ISM manufacturing 55.2 expected and the GTC DC keynote on 1 December, payrolls near 90,000 and 4.1% unemployment on the 4th, FOMC on the 9th (99.2%), CPI on the 10th",
                "Bitcoin 59,185 dollars at 08:20 KST (-0.37%), Fear and Greed 11, roughly -20% in November",
            ],
            "tips": "This is a summary of public market data, reporting and filings, not investment advice. Futures were read from Yahoo Finance at 08:20 KST on 30 November 2026 against the prior settlement; index levels are regular-session closes on 27 November; crypto prices are CoinGecko values at the same time. Calendar dates and forecasts are as published and can change.",
        },
        "ja": {
            "title": "11月最後の日、先物は横ばい — 今夜アンソロピックがMSCI採用、次は12月9日FOMC",
            "summary": "11月30日08:00（KST）に開場した米国先物はS&P500 7,312.75（+0.06%）、ナスダック100 26,810.75（+0.17%）、ダウ50,817（-0.01%）とほぼ横ばい。11月はAIと半導体が押し下げ、S&P500は3.73%安、SOX指数は14.05%安、エヌビディアは26.46%安だった。OPEC+は29日の会合で2027年の割当を決められず、イラクの反発で6月へ先送り。ブレント90.53ドル、WTI 83.16ドル。今夜の終値でアンソロピック（91.88ドル）がMSCI大型株に採用され（FIF 0.13、75億8,366万株）、今週は12月1日のISMとGTC DC、4日の雇用統計（9万人前後）、9日のFOMC（利上げ確率99.2%）、10日のCPIへ続く。",
            "description": JA,
            "tasteReview": [
                "11月30日08:20 KSTの先物: S&P500 7,312.75（+0.06%）、ナスダック100 26,810.75（+0.17%）、ダウ50,817（-0.01%）、ラッセル2000 2,750.60（-0.14%）",
                "11月（10/30→11/27）: S&P500 -3.73%、ナスダック-5.14%、ダウ-1.92%、SOX -14.05%、エヌビディア-26.46%、マイクロン-26.88%、サンディスク-40.66%",
                "先週: S&P500 +5.6%（2025年4月以来最大）、ナスダック+6.68%、ダウ+5.46%（2022年10月以来最大）。最高値7,818.93比-6.67%",
                "OPEC+: 11月29日の会合で2027年割当を決められず、生産能力の検証は2027年3月まで、決定は2027年6月6日へ。イラクが自国490万b/dの評価に反発、ホルムズ経由で約400万b/dが未回復。ブレント90.53ドル、WTI 83.16ドル、週間ブレント+3%・WTI -0.9%",
                "アンソロピック: 11月27日91.88ドル（+10.98%）、11月30日終値でMSCI採用・12月1日発効（FIF 0.13、75億8,366万株）。ラッセル12月14日、ナスダック100は12月21日観測、12月15日に最大3億300万株のロックアップ解除",
                "12月第一週: 12月1日ISM製造業55.2予想・GTC DC基調講演、12月4日非農業9万人・失業率4.1%、12月9日FOMC（99.2%）、12月10日CPI",
                "ビットコイン59,185ドル（08:20 KST、-0.37%）、恐怖貪欲指数11、11月約-20%",
            ],
            "tips": "本記事は公開された相場データ・報道・開示を整理した情報記録であり、個別銘柄の売買を推奨するものではありません。先物は2026年11月30日08:20 KSTのYahoo Finance値（前日清算値比）、指数は11月27日通常取引の終値、暗号資産は同時刻のCoinGecko値です。日程と予想は各機関の発表に基づき変更されることがあります。",
        },
        "zh": {
            "title": "11月最后一天期货走平——今晚Anthropic纳入MSCI，下一步是12月9日FOMC",
            "summary": "美国期货于11月30日08:00（KST）开盘后基本走平：标普500 7,312.75（+0.06%）、纳指100 26,810.75（+0.17%）、道指50,817（-0.01%）。AI与半导体拖累11月，标普500跌3.73%、费半跌14.05%、英伟达跌26.46%。OPEC+ 29日会议因伊拉克反对未能定下2027年配额，推迟至明年6月；布伦特90.53美元、WTI 83.16美元。今晚收盘Anthropic（91.88美元）纳入MSCI大型股（FIF 0.13、75亿8,366万股），本周还有12月1日ISM与GTC DC、4日就业报告（约9万人）、9日FOMC（加息概率99.2%）与10日CPI。",
            "description": ZH,
            "tasteReview": [
                "11月30日08:20 KST期货：标普500 7,312.75（+0.06%）、纳指100 26,810.75（+0.17%）、道指50,817（-0.01%）、罗素2000 2,750.60（-0.14%）",
                "11月（10/30至11/27）：标普500 -3.73%、纳指-5.14%、道指-1.92%、费半-14.05%、英伟达-26.46%、美光-26.88%、闪迪-40.66%",
                "上周：标普500 +5.6%（2025年4月以来最佳）、纳指+6.68%、道指+5.46%（2022年10月以来最大）。较历史高点7,818.93低6.67%",
                "OPEC+：29日会议未定2027年配额，产能审查延至2027年3月，决定推迟到2027年6月6日。伊拉克反对本国490万桶/日评估；霍尔木兹仍有约400万桶/日未恢复。布伦特90.53、WTI 83.16，周内布伦特+3%、WTI -0.9%",
                "Anthropic：11月27日91.88美元（+10.98%），11月30日收盘纳入MSCI、12月1日生效（FIF 0.13、75亿8,366万股）。罗素12月14日、纳指100或于12月21日、12月15日最多3亿300万股解禁",
                "12月第一周：12月1日ISM制造业预期55.2与GTC DC演讲、4日非农约9万与失业率4.1%、9日FOMC（99.2%）、10日CPI",
                "比特币59,185美元（08:20 KST，-0.37%），恐惧贪婪指数11，11月约-20%",
            ],
            "tips": "本文为公开行情、报道与披露的整理记录，不构成任何个股买卖建议。期货为2026年11月30日08:20 KST的Yahoo Finance数值（相对前结算价），指数为11月27日常规交易收盘，加密资产为同一时刻CoinGecko数据。日程与预测以各机构发布为准，可能变动。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
