#!/usr/bin/env python3
"""트랙1 — 2026-12-04(금) 12월 3일 미국 증시 마감 & 빅테크·화제 AI주 리포트 (4개국어).

실측 근거 (2026-12-04 08:2x~08:4x KST 확인)
 - Yahoo Finance 12/3 종가: S&P500 7,405.98(+4.72, +0.06%, 전일 7,401.26, 장중 7,345.47~7,421.78),
   나스닥 24,773.02(+84.01, +0.34%, 24,506.62~24,865.43), 다우 51,156.87(-100.45, -0.20%, 50,736.04~51,245.97),
   NVDA 150.57(-0.76%, 시가 146.12·장중 146.10~152.33·시간외 149.87), ANT 121.04(+8.28%, 115.50~123.18),
   MU 761.10(+5.78%), VIX 18.46(+0.44%), DXY 105.05(+0.21%, 52주 105.10), 금 2월물 3,753.80(-0.45%)
 - Reuters 12/3: SOX +3.9%, AMD·MU +5%대, AAPL -1.2%, META -2.9%, MSFT -2%, PANW·CRWD·ZS +13%대,
   Strategy -15%대, 코인베이스 -10% 근접, 세일즈포스 -5%, 앤트로픽 최대 +10%, 바이오젠 +19%,
   실업수당 57년 최저, ISM 서비스 확장, 연준 12월 25bp 인상 91%·1월 추가 70%+, S&P 선행 PER 약 17배,
   거래량 206억 주(20일 평균 201억), 상승·하락 1.1:1, S&P 신고가 15·신저가 3, 나스닥 79·148
 - CNBC 12/3: ISM 55.8(예상 54.7)·고용 48.9·신규주문 61.9·물가 68.5, PANW 461.91(+14.17%),
   CRWD 271.62(+13.53%), FFIV 391.90(+18.14%), FTNT 164.58(+11.32%), OKTA 244.99(52주 최고·+15%),
   HACK +10%, IBM +6%, IONQ +19%, Quantinuum +25%, MSTR 70.96(-15.49%), CRM 183.14(-4.80%),
   SNOW 283.64(-5.06%), BIIB 308.25(+18.71%), HRL 19.51(-11.60%), 연준 인상 확률 91%·기준금리 3.75~4.00%
 - TrendyVest 12/3: 신규 실업수당 181,000(-10,000), 4주 평균 194,000, 계속수급 173만(+44,000)
 - Reuters/Livemint/Motley Fool 12/3: ANT 장중 123.20 사상 최고, 시총 약 1.63조 달러, IPO 83달러(11/19),
   나스닥100 편입 발표 12/11 장 마감 후·적용 12/18 예상, 12/15 락업 3억300만 주 만료,
   컴퓨팅·인프라 약정 9,009억 달러(12개월 내 707억), 9개월 영업비용 345억 달러
 - 이미지: 데이터 카드 7장(1200×1600, 로컬 PIL), AI 생성 0장.
"""
from brand_bf_common import publish

SLUG = "us-close-december-3-2026-cybersecurity-quantum-rally-nvidia-senate-anthropic-record-2026-12-04"
P = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object/public/post-images/"
C = P + "mk-1204-cover.jpg"
G1 = P + "mk-1204-nvidia.jpg"
G2 = P + "mk-1204-cyber.jpg"
G3 = P + "mk-1204-ant.jpg"
G4 = P + "mk-1204-chips.jpg"
G5 = P + "mk-1204-macro.jpg"
G6 = P + "mk-1204-week.jpg"

KO = """12월 3일 뉴욕은 지수 세 개가 서로 다른 말을 한 날이었다. S&P 500은 7,405.98로 0.06%(4.72포인트) 올랐고, 나스닥 종합은 24,773.02로 0.34%(84.01포인트) 상승했다. 다우 산업지수는 51,156.87로 0.20%(100.45포인트) 내리며 7거래일 연속 상승을 마감했다.

지수만 보면 잠잠한 하루다. 그런데 그 아래에서는 두 자릿수 등락이 쏟아졌다. 사이버보안 종목이 13~18% 뛰었고, 비트코인이 12% 빠지며 2년 최저로 내려갔다. 같은 'AI'라는 단어가 어떤 종목에는 매수 재료, 어떤 종목에는 매도 재료로 작동한 날이다.

1. 다우는 7일 만에 멈췄고, 나스닥은 사이버보안으로 올랐다
다우가 이날 7거래일 연속 상승을 끝냈다. 전날까지 2025년 5월 이후 가장 긴 연속 상승을 이어갔지만, 이날은 50,736까지 밀렸다가 51,245까지 반등한 뒤 51,156.87로 마감했다.

나스닥이 플러스로 마감한 배경은 사이버보안과 양자 컴퓨팅이다. S&P 500의 등락비는 1.1대 1로 상승 쪽이 근소하게 많았지만, 나스닥 안에서는 신고가 79개와 신저가 148개가 동시에 나왔다. 오른 종목과 내린 종목의 격차가 그만큼 컸다는 뜻이다.

거래량은 206억 주로 최근 20거래일 평균(201억 주)을 웃돌았다. S&P 500의 선행 주가수익비율(PER)은 약 17배로 2023년 이후 가장 낮은 수준까지 내려와 있다. 지수가 사상최고에서 5% 안팎 내려온 자리에서, 밸류에이션 부담은 상당 부분 걷힌 상태다.

2. 엔비디아 -0.76%, 3시간 심문이 남긴 것
엔비디아는 150.57달러로 0.76% 내렸다. 장 초반 146.10달러까지 밀렸다가 152.33달러까지 반등했고, 시간외에서는 149.87달러로 0.46% 더 빠졌다. 하루 변동 폭이 4%를 넘었다.

이날 젠슨 황 최고경영자는 상원 은행위원회에 나와 3시간 동안 공개 증언을 했다. 팀 스콧 위원장은 개회사 도중 그의 발언을 자르고 중국에 최첨단 칩을 파는 것이 "거대한(colossal) 실수"라고 말했다. 존 케네디 의원은 "당신이 그렇게 순진하다고 우리가 믿기를 바라는 겁니까"라며 "엘비스가 아직 살아 있다고 생각하십니까"라고 물었다.

황은 메가스피드 경영진 앨리스 황과의 관계가 2024년 하반기부터 2026년 초까지 이어졌다고 처음으로 시점을 밝혔다. 그녀에게 휴대전화와 컴퓨터에 대한 무감독 접근권을 줬다는 의혹은 부인하면서도 "더 조심했어야 했다"고 말했다. 칩 밀수에 대해서는 "우리 칩이 들어간 컴퓨터가 밀수되고 있다고 본다"며 복잡한 공급망을 원인으로 지목했다.

회사가 내놓은 대응책은 세 가지다. 수출 통제를 넘어서는 범위의 최고 컴플라이언스 책임자 직제를 새로 만들고, 미국 정보기관 출신으로 구성된 글로벌 정보·국가안보 팀을 신설하며, 두 조직이 황에게 직접 보고하도록 했다.

정치는 끝나지 않았다. 위원회는 하워드 럿닉 상무장관이 12월 17일 증언에 나오지 않으면 소환권을 행사하기로 의결했고, 황을 복귀시킨 이사회에도 소환을 예고했다. 민주당이 1월에 상원 다수를 가져가면 조사는 오히려 넓어진다.

3. 사이버보안 +14%, 양자 +25% — 경고가 만든 재평가
이날 가장 강한 상승은 보안 종목에서 나왔다. 팔로알토네트웍스가 461.91달러로 14.17%, 크라우드스트라이크가 271.62달러로 13.53%, F5가 391.90달러로 18.14% 올랐다. 포티넷 11.32%, 옥타는 15% 오르며 52주 최고 244.99달러를 새로 썼다. 클라우드플레어와 지스케일러도 13%대였고, 사이버보안 ETF(HACK)는 10% 올랐다.

출발점은 12월 2일 NSA·CISA·국가사이버국장실(ONCD)의 공동 성명이다. 이들은 "프런티어 AI 모델이 가장 복잡하고 이전에 풀리지 않았던 수학 문제를 풀어낼 능력을 보였다"며 기업들이 양자내성암호(post-quantum cryptography)로 즉시 전환하라고 권고했다. 다만 "즉각적이고 광범위한 위협은 아니다"라고 선을 그었다.

배경에는 앤트로픽의 12월 1일 발표가 있다. 미공개 Claude 모델이 양자내성암호 표준 두 개를 기존 방법보다 빠르게 공격하는 이론적 알고리즘을 찾았다는 내용이다. 앤트로픽은 "오늘날 보안 시스템에 실질적 영향은 없다"고 밝혔지만, 시장은 이 문장보다 앞 문장을 읽었다. 12월 3일에는 앤트로픽과 애플, 구글 등 8개 기술기업이 NSA 권고에 공개 지지를 보냈다.

양자 컴퓨팅 쪽도 같이 뛰었다. IBM이 6% 오르며 양자 사업의 수혜주로 재평가됐고, 아이온큐는 19%, 콴티넘은 25% 올랐다. 암호가 뚫릴 수 있다는 뉴스가 역설적으로 '보안에 더 쓰게 만드는' 뉴스가 된 셈이다.

4. 앤트로픽 121.04달러, 상장 후 최고가 경신
앤트로픽은 8.28% 올라 121.04달러로 마감했다. 장중 123.18달러까지 올라 상장 첫날 기록한 115.10달러를 넘어섰고, 52주 최고가를 새로 썼다. 상장가 83달러 대비로는 46% 높은 가격이다. 11월 25일 저점 73.85달러에서는 67% 올라왔다.

시가총액은 약 1.62조~1.63조 달러 수준으로, 상장 이후 처음으로 첫날 고점 때의 가치를 넘었다. 상승 재료는 두 갈래다. 하나는 지수 편입이다. 블룸버그가 인용한 JP모건 전략가들에 따르면 나스닥100 편입 발표는 12월 11일 장 마감 후, 적용은 12월 18일로 예상된다. 편입되면 QQQ 같은 ETF가 기계적으로 주식을 사야 한다.

다른 하나는 보안 스토리다. 앤트로픽은 상장 청약서에서 사이버보안을 "가장 중요한 단기 기회 중 하나"로 적었다. 자사 모델이 암호의 약점을 찾아낸 주체라는 사실이, 보안 제품을 파는 회사로서는 가장 값싼 마케팅이 된다.

반대 재료도 분명하다. 12월 15일 3억300만 주 규모의 락업이 풀린다. 상장 첫날 이미 3억1,500만 주가 풀렸던 전례가 있고, 이후 12개월에 걸쳐 여러 차례 더 풀린다. 회사는 9개월 동안 영업비용 345억 달러를 썼고 그 절반 이상이 컴퓨팅 비용이었다. 향후 컴퓨팅·인프라 약정은 9,009억 달러로, 12개월 안에 707억 달러가 만기다. 9월 말 현금은 1,318억 달러였다. 매출은 3분기 169억6,000만 달러, 최근 12개월 352억8,000만 달러다.

증권가 목표주가 평균은 131.09달러다. 이날 종가 기준으로 8% 남짓의 상승 여력이 남아 있다는 계산이다. 다만 12월 15일 락업과 12월 11일 지수 편입 발표가 같은 주에 겹친다는 점은 변동성 요인이다.

5. 엔비디아가 빠진 자리를 메모리가 채웠다
반도체는 엔비디아 없이도 올랐다. 필라델피아 반도체지수(SOX)가 3.9% 상승했고, 반도체 ETF(SMH)는 3.02% 올랐다. 마이크론이 761.10달러로 5.78%, 샌디스크가 101.12달러로 12.27% 뛰었다. AMD는 490.43달러로 7.14%, 마벨과 인텔은 4%대 상승했다.

마이크론은 올해 들어 166.67% 올랐다. 최근 12개월 기준으로는 225%다. 52주 최고가 1,255달러에서 39% 내려온 자리에서 다시 반등한 것이다. 시장의 논리는 'AI 서버를 만들려면 HBM과 D램이 필요하고, 공급은 2027년까지 빡빡하다'는 쪽이다. 골드만삭스는 메모리 부족이 2027년까지 이어질 수 있다며 목표주가를 올렸고, 2028년에는 증설 물량이 부담이 될 수 있다고 짚었다. 마이크론 실적은 12월 17일이다.

같은 날 다른 기술주는 반대로 움직였다. 메타 -2.9%, 마이크로소프트 -2%, 애플 -1.17%, 아마존 -1%였다. 세일즈포스는 4.80% 내린 183.14달러, 스노우플레이크는 5.06% 내린 283.64달러로 마감했다. 세일즈포스는 3분기 매출 116억3,000만 달러(+13%)와 조정 EPS 4.14달러로 모두 예상을 넘겼지만, 4분기 가이던스(매출 121억4,000만~122억9,000만 달러, EPS 3.39~3.41달러)가 컨센서스를 밑돌았다. 계약잔고(cRPO) 증가율 전망도 9%로 시장 예상 11%에 못 미쳤다.

6. 금리 5.08%, 달러는 52주 최고
매크로는 주식보다 뜨거웠다. ISM 서비스업지수는 11월 55.8로 전월보다 1.3포인트 올라 시장 예상(54.7)을 넘었고, 2026년 2월 이후 가장 높았다. 세부 지표는 엇갈렸다. 신규주문이 6포인트 오른 61.9로 강했지만, 고용지수는 2.5포인트 내린 48.9로 위축 구간에 들어갔다. 물가지수는 4.5포인트 내린 68.5, 수주잔고는 7.5포인트 내린 50.5였다.

고용 쪽은 더 뜨거웠다. 신규 실업수당 청구는 18만1,000건으로 전주보다 1만 건 줄며 57년 만의 최저 수준을 기록했다. 4주 이동평균은 19만4,000건, 계속 수급자는 173만 명으로 4만4,000명 늘었다.

이 조합이면 연준이 멈출 이유가 없다. 10년물 국채금리는 5.08%에 머물렀고, 달러지수는 105.05로 0.21% 오르며 52주 최고(105.10)에 붙었다. 연방기금선물은 12월 9일 25bp 인상을 91% 확률로 반영하고 있고, 1월 추가 인상 확률도 70%를 넘는다. 현재 기준금리는 3.75~4.00%다.

금은 2월물 기준 온스당 3,753.80달러로 0.45% 내렸다. 달러가 오르면 금은 눌린다. 변동성지수(VIX)는 18.46으로 0.44% 올랐지만, 5거래일 기준으로는 22% 넘게 내려온 상태다.

7. 비트코인 -12%, 2년 최저
이날 가장 큰 낙폭은 암호화폐에서 나왔다. 비트코인은 장중 50,910달러까지 밀려 2024년 8월 이후 가장 낮은 수준을 기록했고, 52,000달러 선에서 마감했다. 코인메트릭스 기준 낙폭은 12%였다. 24시간 청산 규모는 20억 달러를 넘었고, 대부분 롱 포지션이었다.

암호화폐 기업도 함께 무너졌다. 마이크로스트래티지는 70.96달러로 15.49% 빠졌다. 회사가 비트코인을 사들인 평균 단가보다 30% 가까이 아래로 내려간 가격이다. 코인베이스는 10% 가까이 하락했고, 이더·솔라나·XRP도 동반 급락했다.

원인은 앞서 나온 암호 경고다. 비트코인과 이더리움은 타원곡선암호에 의존하는데, 양자내성암호로의 전환 압력이 커지면 '지금 쓰는 보안'의 수명이 짧아진다는 이야기가 된다. 다만 이날 공개된 내용 중 실제로 암호가 깨졌다는 증거는 없다. 시장이 먼저 팔고 나중에 확인하는 쪽을 택한 것이다.

8. 12월 4~17일, 네 개의 관문
12월 4일: 11월 고용보고서(8시 30분 ET)와 미시간대 소비자심리 예비치(10시 ET). 고용이 강하면 금리 인상 우려가 커지고, 약하면 경기 둔화 우려가 커진다.
12월 9일: 연방공개시장위원회(FOMC). 25bp 인상이 91% 반영돼 있다.
12월 11일: 나스닥100 편입 발표 예상(장 마감 후).
12월 15일: 앤트로픽 락업 3억300만 주 만료.
12월 17일: 마이크론 실적, 하워드 럿닉 상무장관 상원 증언.

한 줄로 정리하면 이렇다. 이날 시장이 산 것은 'AI 인프라는 계속 필요하다'는 확인이었고, 판 것은 암호와 애플리케이션 소프트웨어였다. 금리가 5%를 넘고 연준이 인상 사이클을 끝내지 않은 국면에서, 이 구분이 다음 주에도 유지되는지가 방향을 가른다.
"""

EN = """Three indexes, three different stories on December 3. The S&P 500 added 0.06% to 7,405.98 and the Nasdaq Composite rose 0.34% to 24,773.02. The Dow Jones Industrial Average fell 0.20% to 51,156.87, ending a seven-session winning streak.

At index level it looked quiet. Underneath, there were double-digit moves: cybersecurity stocks jumped 13-18% while bitcoin fell 12% to a two-year low. The same word, AI, worked as a buy signal for some names and a sell signal for others.

1. The Dow stopped at seven; the Nasdaq climbed on security
The Dow had run seven straight sessions, its longest streak since May 2025. On Thursday it fell to 50,736 intraday, recovered to 51,245 and closed at 51,156.87.

Cybersecurity and quantum computing carried the Nasdaq. Advancers led decliners by 1.1 to 1 across the S&P 500, but the Nasdaq printed 79 new highs and 148 new lows in the same session. Volume was 20.6 billion shares against a 20-day average of 20.1 billion. The S&P 500 trades at about 17 times forward earnings, its lowest since 2023, and remains up 8% this year.

2. Nvidia -0.76%: what three hours of questioning left behind
Nvidia closed at 150.57, down 0.76%. It opened at 146.12, traded between 146.10 and 152.33, and slipped another 0.46% after hours to 149.87.

CEO Jensen Huang testified publicly for three hours before the Senate Banking Committee. Chairman Tim Scott cut him off mid-opening-statement and called selling top-end chips to China a "colossal" mistake. Senator John Kennedy asked whether senators were meant to believe he was "this naive," adding, "Do you think Elvis is still alive?"

Huang dated his relationship with Megaspeed executive Alice Huang to the second half of 2024 through early 2026. He denied giving her unsupervised access to his phone and computer but said, "I needed to be more careful." On smuggling, he said he believes computers containing Nvidia chips are being smuggled and blamed a "very complicated" supply chain.

The company's response: a new chief compliance officer role extending beyond export controls, a global intelligence and national security team staffed with US intelligence veterans, both reporting directly to Huang. The committee voted to authorize a subpoena for Commerce Secretary Howard Lutnick if he does not appear on December 17, and signaled subpoenas for the board that reinstated Huang.

3. Cybersecurity +14%, quantum +25%: a warning repriced a sector
Palo Alto Networks rose 14.17% to 461.91, CrowdStrike 13.53% to 271.62, F5 18.14% to 391.90, Fortinet 11.32% to 164.58. Okta jumped 15% to a 52-week high of 244.99, Cloudflare and Zscaler gained about 13%, and the cybersecurity ETF (HACK) added 10%.

The trigger was a December 2 joint statement from the NSA, CISA and the Office of the National Cyber Director: frontier AI models have demonstrated the ability to solve "the most complex and previously unsolved" math problems, and organizations should accelerate migration to post-quantum cryptography. The agencies added that the advances "do not present an immediate and widespread threat."

Behind it is Anthropic's December 1 disclosure that an unreleased Claude model found a theoretical way to attack two post-quantum standards faster than known methods, while stating the results have no practical consequences for today's systems. On December 3, Anthropic, Apple, Google and five other technology companies publicly backed the NSA guidance.

Quantum names ran with it: IBM +6%, IonQ +19%, Quantinuum +25%. News that encryption might break became news that security budgets must grow.

4. Anthropic at 121.04, a record above its debut
Anthropic rose 8.28% to 121.04 after trading as high as 123.18, above the 115.10 intraday high of its November 19 debut and a new 52-week high. That is 46% above the $83 IPO price and 67% above the November 25 low of 73.85. Market value is roughly $1.62-1.63 trillion, above the level reached on its first day.

Two forces are at work. Bloomberg-reported JPMorgan strategists expect a Nasdaq-100 inclusion announcement after the close on December 11, effective December 18, which would force index ETFs such as QQQ to buy. The second is the security narrative: Anthropic's IPO filing called cybersecurity "one of our most important near-term opportunities."

The other side is supply. On December 15, a lock-up covering up to 303 million shares expires, after 315 million became tradable on day one, with more staggered expirations over 12 months. The company spent $34.5 billion on operating expenses in the first nine months of 2026, more than half of it on computing, and carries $900.9 billion in computing and infrastructure commitments, $70.7 billion of it due within 12 months. It held $131.8 billion in cash and short-term investments on September 30. Third-quarter revenue was $16.96 billion; trailing 12-month revenue is $35.28 billion. The average analyst target is 131.09.

5. Chips filled the hole Nvidia left
The PHLX Semiconductor Index rose 3.9% and the semiconductor ETF (SMH) gained 3.02% without Nvidia. Micron rose 5.78% to 761.10, SanDisk 12.27% to 101.12, AMD 7.14% to 490.43; Marvell and Intel each added about 4%.

Micron is up 166.67% this year and 225% over 12 months, rebounding from 39% below its 52-week high of 1,255. The argument is memory: AI servers need HBM and DRAM, and supply stays tight into 2027. Goldman Sachs raised its target on that view while flagging 2028 capacity as a risk. Micron reports on December 17.

Other technology names moved the other way: Meta -2.9%, Microsoft -2%, Apple -1.17%, Amazon -1%. Salesforce fell 4.80% to 183.14 and Snowflake 5.06% to 283.64. Salesforce beat on revenue ($11.63 billion, +13%) and adjusted EPS ($4.14) but guided fiscal fourth-quarter revenue to $12.14-12.29 billion and EPS to $3.39-3.41, below consensus, with cRPO growth of 9% against roughly 11% expected.

6. Yields at 5.08%, the dollar at a 52-week high
Macro ran hotter than equities. The ISM services index rose to 55.8 in November from 54.7 expected, the strongest since February 2026. New orders climbed 6 points to 61.9, but the employment index fell 2.5 points to 48.9, back in contraction. Prices fell 4.5 points to 68.5 and backlogs dropped 7.5 points to 50.5.

Initial jobless claims fell 10,000 to 181,000, the lowest in more than 57 years; the four-week average was 194,000 and continuing claims rose 44,000 to 1.73 million.

That combination gives the Fed no reason to stop. The 10-year yield held at 5.08% and the dollar index rose 0.21% to 105.05, near its 52-week high of 105.10. Fed funds futures price a 91% chance of a quarter-point hike on December 9 and more than 70% odds of another in January, with the target range at 3.75-4.00%.

Gold for February settled at $3,753.80 an ounce, down 0.45%. The VIX rose 0.44% to 18.46 but is down more than 22% over five sessions.

7. Bitcoin -12%, lowest in two years
Crypto took the biggest hit. Bitcoin fell as low as $50,910, its weakest since August 2024, and traded near $52,000 with a 12% drop on Coin Metrics. More than $2 billion of positions were liquidated in 24 hours, mostly longs.

Crypto equities followed: Strategy fell 15.49% to 70.96, nearly 30% below its average purchase price for bitcoin, and Coinbase lost almost 10%. Ether, Solana and XRP fell with them.

The cause was the encryption warning. Bitcoin and Ethereum rely on elliptic-curve cryptography, and a push toward post-quantum standards shortens the assumed life of today's security. No evidence emerged on Thursday that any encryption had actually been broken. The market sold first and asked later.

8. Four gates from December 4 to 17
December 4: November payrolls at 8:30 a.m. ET and the University of Michigan sentiment preliminary at 10 a.m. Strong data raises hike odds; weak data raises slowdown worries.
December 9: FOMC, with a quarter-point hike 91% priced.
December 11: expected Nasdaq-100 inclusion announcement after the close.
December 15: Anthropic's 303 million-share lock-up expires.
December 17: Micron earnings and Lutnick's Senate testimony.

In one line: the market bought confirmation that AI infrastructure spending continues and sold encryption and application software. With yields above 5% and the Fed still hiking, whether that split holds next week decides the direction.
"""

JA = """12月3日のニューヨークは、3つの指数がそれぞれ違うことを語った一日だった。S&P500は0.06%高の7,405.98、ナスダック総合は0.34%高の24,773.02。ダウ工業株30種は0.20%安の51,156.87で、7営業日連続の上昇を終えた。

指数だけを見れば静かな一日だ。しかし中身では2桁の変動が相次いだ。サイバーセキュリティ株が13〜18%上昇し、ビットコインは12%下落して2年ぶりの安値をつけた。同じ「AI」という言葉が、ある銘柄には買い材料、ある銘柄には売り材料として働いた。

1. ダウは7日で止まり、ナスダックはセキュリティで上昇
ダウは前日まで2025年5月以来最長の7営業日続伸を続けたが、この日は50,736まで下げ、51,245まで戻して51,156.87で引けた。

ナスダックを支えたのはサイバーセキュリティと量子コンピューティングだ。S&P500の騰落比率は1.1対1と上昇がわずかに上回ったが、ナスダックでは新高値79銘柄と新安値148銘柄が同じ日に出た。出来高は206億株で20日平均(201億株)を上回った。S&P500の予想PERは約17倍と2023年以来の低さで、年初来では8%高だ。

2. エヌビディア0.76%安、3時間の質疑が残したもの
エヌビディアは150.57ドルで0.76%安。寄り付き146.12ドル、安値146.10ドルから152.33ドルまで戻し、時間外でさらに0.46%下落して149.87ドルとなった。

ジェンセン・フアンCEOは上院銀行委員会で3時間の公開証言に臨んだ。ティム・スコット委員長は冒頭発言を遮り、中国への最先端チップ販売を「巨大な(colossal)過ち」と呼んだ。ジョン・ケネディ議員は「あなたがそれほど純真だと信じろと?」「エルビスはまだ生きていると思うか」と迫った。

フアン氏はメガスピード幹部のアリス・フアン氏との関係が2024年後半から2026年初まで続いたと初めて時期を明らかにした。携帯とパソコンへの無監視アクセスを与えたという疑惑は否定しつつ、「もっと注意すべきだった」と述べた。チップ密輸については「我々のチップを積んだコンピューターが密輸されていると考える」とし、複雑なサプライチェーンを原因に挙げた。

同社は輸出管理を超える範囲の最高コンプライアンス責任者を新設し、米情報機関出身者によるグローバル情報・国家安全保障チームを立ち上げ、両者がフアン氏に直接報告する体制をとる。委員会はハワード・ラトニック商務長官が12月17日に出なければ召喚状を出すと決議し、フアン氏を復帰させた取締役会にも召喚を予告した。

3. サイバーセキュリティ14%高、量子25%高 — 警告が生んだ再評価
パロアルトネットワークスが14.17%高の461.91ドル、クラウドストライクが13.53%高の271.62ドル、F5が18.14%高の391.90ドル、フォーティネットが11.32%高の164.58ドル。オクタは15%高で52週高値244.99ドルをつけ、クラウドフレアとジースケーラーも13%台、サイバーセキュリティETF(HACK)は10%上昇した。

きっかけは12月2日のNSA・CISA・国家サイバー局(ONCD)の共同声明だ。フロンティアAIモデルが「最も複雑でこれまで解けなかった数学の問題」を解く能力を示したとして、企業にポスト量子暗号への移行を急ぐよう促した。同時に「差し迫った広範な脅威ではない」とも明記した。

背景にはアンソロピックの12月1日の発表がある。未公開のClaudeモデルが、ポスト量子暗号の2つの標準を既知の手法より速く攻撃する理論的アルゴリズムを見つけたという。同社は「現在のセキュリティに実用的な影響はない」としたが、市場は前の文を読んだ。12月3日にはアンソロピック、アップル、グーグルなど8社がNSAの指針に公開支持を表明した。

量子関連も連れ高した。IBMが6%高、アイオニックが19%高、クアンティニュアムが25%高。暗号が破られうるというニュースが、逆説的に「セキュリティ支出を増やす」ニュースになった。

4. アンソロピック121.04ドル、上場後の最高値を更新
アンソロピックは8.28%高の121.04ドルで引けた。日中123.18ドルまで上がり、11月19日の上場初日に記録した115.10ドルを超えて52週高値を更新した。公開価格83ドル比46%高、11月25日の安値73.85ドルからは67%高い。時価総額は約1.62〜1.63兆ドルで、初日の高値時を上回った。

材料は2つ。ブルームバーグが引用したJPモルガンの戦略家によれば、ナスダック100への採用発表は12月11日の引け後、反映は12月18日が想定される。採用されればQQQなどのETFが機械的に買う。もう一つはセキュリティの物語だ。上場申請書でサイバーセキュリティを「最も重要な短期機会の一つ」と位置づけた会社にとって、自社モデルが暗号の弱点を見つけた主体であることは最も安い広告になる。

反対材料もある。12月15日に最大3億300万株のロックアップが解除される。初日に3億1,500万株が市場に出ており、今後12か月にわたり段階的に解除される。2026年の9か月間で営業費用345億ドルを計上し、その半分以上がコンピューティング費用。コンピューティングとインフラの契約は9,009億ドルで、12か月以内に707億ドルが到来する。9月末の現金は1,318億ドル。7-9月期売上は169億6,000万ドル、直近12か月は352億8,000万ドル。アナリストの平均目標株価は131.09ドルだ。

5. エヌビディアの抜けた穴をメモリーが埋めた
フィラデルフィア半導体指数(SOX)は3.9%高、半導体ETF(SMH)は3.02%高。エヌビディアなしでも上がった。マイクロンが5.78%高の761.10ドル、サンディスクが12.27%高の101.12ドル、AMDが7.14%高の490.43ドル、マーベルとインテルは4%台高。

マイクロンは年初来166.67%高、12か月で225%高。52週高値1,255ドルから39%下げた位置からの反発だ。論拠はメモリー需給で、AIサーバーにはHBMとDRAMが必要で供給は2027年まで逼迫するという見方。ゴールドマン・サックスは目標株価を引き上げ、2028年の増産をリスクとして挙げた。決算は12月17日。

半面、他のテック株は逆行した。メタ2.9%安、マイクロソフト2%安、アップル1.17%安、アマゾン1%安。セールスフォースは4.80%安の183.14ドル、スノーフレークは5.06%安の283.64ドル。セールスフォースは売上116億3,000万ドル(+13%)と調整EPS4.14ドルで予想を上回ったが、10-12月期の売上見通し121億4,000万〜122億9,000万ドル、EPS3.39〜3.41ドルがコンセンサスを下回った。

6. 金利5.08%、ドルは52週高値
マクロは株より熱かった。ISM非製造業指数は11月55.8と予想54.7を上回り、2026年2月以来の高水準。新規受注は6ポイント上昇の61.9、雇用指数は2.5ポイント低下の48.9で縮小圏に入った。価格指数は68.5、受注残は50.5。

新規失業保険申請は1万件減の18万1,000件で57年ぶりの低さ。4週平均は19万4,000件、継続受給は173万人に4万4,000人増えた。

10年債利回りは5.08%で推移し、ドル指数は0.21%高の105.05と52週高値105.10に迫った。FF先物は12月9日の25bp利上げを91%織り込み、1月の追加利上げも70%超。政策金利は3.75〜4.00%だ。金は2月限3,753.80ドルで0.45%安、VIXは18.46で0.44%高だが5営業日では22%超下落している。

7. ビットコイン12%安、2年ぶり安値
最大の下落は暗号資産だった。ビットコインは一時50,910ドルまで下げ2024年8月以来の安値をつけ、5万2,000ドル前後で推移。コインメトリクス基準で12%安。24時間の清算は20億ドル超で大半がロングだった。ストラテジーは15.49%安の70.96ドル、コインベースは10%近い下落。イーサやソラナ、XRPも急落した。

原因は暗号警告だ。ビットコインとイーサは楕円曲線暗号に依存しており、ポスト量子への移行圧力は「今のセキュリティ」の寿命を短くする話になる。ただし12月3日に暗号が実際に破られた証拠は出ていない。市場が先に売り、確認は後回しにした。

8. 12月4日〜17日、4つの関門
12月4日: 11月雇用統計(8時30分ET)とミシガン大学消費者態度指数速報(10時ET)。
12月9日: FOMC。25bp利上げが91%織り込み。
12月11日: ナスダック100採用発表(引け後)が予想される。
12月15日: アンソロピックの3億300万株ロックアップ解除。
12月17日: マイクロン決算、ラトニック商務長官の上院証言。

一言でいえば、この日市場が買ったのは「AIインフラは今後も必要」という確認で、売ったのは暗号とアプリケーションソフトだ。金利5%超、利上げが続く局面で、この区別が来週も続くかが方向を決める。
"""

ZH = """12月3日纽约，三大指数各说各话。标普500涨0.06%至7,405.98，纳指涨0.34%至24,773.02。道指跌0.20%至51,156.87，结束七连涨。

只看指数是平静的一天，但盘面内部两位数波动频出：网络安全股涨13%至18%，比特币跌12%创两年新低。同一个“AI”，对一些股票是买入理由，对另一些是卖出理由。

1. 道指止步七连涨，纳指靠网络安全收高
道指此前连涨七个交易日，为2025年5月以来最长。当日盘中一度跌至50,736，反弹至51,245后收于51,156.87。

支撑纳指的是网络安全与量子计算。标普500上涨与下跌家数比为1.1比1，但纳斯达克同日出现79只新高与148只新低，分化明显。成交206亿股，高于20日均值201亿股。标普500预期市盈率约17倍，为2023年以来最低，年内仍涨8%。

2. 英伟达跌0.76%，三小时质询留下了什么
英伟达收于150.57美元，跌0.76%。开盘146.12，盘中146.10至152.33，盘后再跌0.46%至149.87。

黄仁勋出席参议院银行委员会公开作证三小时。主席蒂姆·斯科特打断其开场陈述，称向中国出售顶级芯片是“巨大的错误”。参议员肯尼迪追问“你希望我们相信你如此天真吗”，并揶揄“你觉得猫王还活着吗”。

黄仁勋首次说明与Megaspeed高管Alice Huang的关系始于2024年下半年、延续至2026年初。他否认给予对方无监督的手机与电脑访问权，但表示“我本应更谨慎”。关于芯片走私，他说相信装有英伟达芯片的电脑正被走私，并归因于“非常复杂”的供应链。

公司应对包括：新设职权超出出口管制的首席合规官，组建由美国情报界资深人士组成的全球情报与国家安全团队，二者直接向黄仁勋汇报。委员会通过决议，若商务部长卢特尼克12月17日不出席作证将发出传票，并示意可能传唤让黄仁勋复职的董事会。

3. 网络安全涨14%、量子涨25%——一份警告带来的重估
帕洛阿尔托网络涨14.17%至461.91美元，CrowdStrike涨13.53%至271.62美元，F5涨18.14%至391.90美元，飞塔涨11.32%至164.58美元。Okta涨15%创52周新高244.99美元，Cloudflare与Zscaler涨约13%，网络安全ETF（HACK）涨10%。

导火索是12月2日美国国家安全局、网络安全和基础设施安全局与国家网络主管办公室的联合声明：前沿AI模型已展示出解决“最复杂且此前未解”数学问题的能力，建议企业尽快迁移到抗量子密码。声明同时强调“并非迫在眉睫的广泛威胁”。

背景是Anthropic 12月1日的披露：一个未发布的Claude模型找到了比已知方法更快攻击两项抗量子密码标准的理论算法，但“对当今安全系统没有实际影响”。12月3日，Anthropic、苹果、谷歌等八家科技公司公开支持NSA的指引。

量子概念同步大涨：IBM涨6%，IonQ涨19%，Quantinuum涨25%。加密可能被攻破的消息，反而成了“安全支出必须增加”的消息。

4. Anthropic 121.04美元，刷新上市后新高
Anthropic涨8.28%收于121.04美元，盘中最高123.18美元，超过11月19日上市首日的115.10美元，创52周新高，较83美元发行价高46%，较11月25日低点73.85美元高67%。市值约1.62至1.63万亿美元，超过上市首日高点时的水平。

上涨有两个来源。其一是指数纳入：彭博援引摩根大通策略师称，纳指100纳入公告预计在12月11日收盘后发布、12月18日生效，届时QQQ等ETF将被动买入。其二是安全叙事：公司在招股书中把网络安全称为“最重要的近期机会之一”。

风险同样清楚。12月15日将有最多3.03亿股解禁，上市首日已有3.15亿股可交易，此后12个月内还有多批解禁。公司前九个月营业费用345亿美元，一半以上是算力；算力与基础设施承诺达9,009亿美元，其中707亿美元在12个月内到期。9月底现金1,318亿美元，第三财季营收169.6亿美元，近12个月营收352.8亿美元。分析师平均目标价131.09美元。

5. 英伟达让出的位置由存储填补
费城半导体指数涨3.9%，半导体ETF（SMH）涨3.02%。美光涨5.78%至761.10美元，闪迪涨12.27%至101.12美元，AMD涨7.14%至490.43美元，Marvell与英特尔涨约4%。

美光年内涨166.67%，近12个月涨225%，已从52周高点1,255美元回落39%后反弹。逻辑是存储：AI服务器需要HBM与DRAM，供应紧张延续至2027年。高盛上调目标价，同时提示2028年新增产能的风险。美光将于12月17日发布财报。

其他科技股反向而行：Meta跌2.9%，微软跌2%，苹果跌1.17%，亚马逊跌1%。Salesforce跌4.80%至183.14美元，Snowflake跌5.06%至283.64美元。Salesforce营收116.3亿美元（同比增13%）、调整后EPS 4.14美元均超预期，但第四财季指引营收121.4亿至122.9亿美元、EPS 3.39至3.41美元低于共识，cRPO增速指引9%也低于预期的约11%。

6. 收益率5.08%，美元创52周新高
宏观比股市更热。11月ISM非制造业指数55.8，高于预期的54.7，为2026年2月以来最高。新订单升6点至61.9，就业指数降2.5点至48.9重回收缩，价格指数降至68.5，未完成订单降至50.5。

首次申请失业救济减少1万至18.1万件，为57年多来最低；四周均值19.4万，持续申领增加4.4万至173万。

10年期美债收益率维持在5.08%，美元指数涨0.21%至105.05，逼近52周高点105.10。联邦基金期货显示12月9日加息25个基点概率91%，1月再加息概率超过70%，当前目标区间3.75%至4.00%。

2月黄金报3,753.80美元，跌0.45%。VIX涨0.44%至18.46，但五个交易日累计下跌逾22%。

7. 比特币跌12%，两年新低
跌幅最大的是加密资产。比特币盘中跌至50,910美元，为2024年8月以来最低，随后在5.2万美元附近交易，Coin Metrics口径跌12%。24小时清算超过20亿美元，多为多头。Strategy跌15.49%至70.96美元，已比其比特币平均买入成本低近30%；Coinbase跌近10%，以太坊、Solana与XRP同步重挫。

原因是加密警告。比特币与以太坊依赖椭圆曲线加密，向抗量子标准迁移的压力意味着“当下安全”的寿命缩短。不过当日并无加密被实际攻破的证据，市场选择先卖后问。

8. 12月4日至17日的四道关口
12月4日：11月非农（美东8:30）与密歇根大学消费者信心初值（10:00）。
12月9日：FOMC，加息25个基点已被计入91%。
12月11日：纳指100纳入公告预计在收盘后发布。
12月15日：Anthropic 3.03亿股解禁。
12月17日：美光财报与卢特尼克参议院作证。

一句话：市场买的是“AI基础设施仍需持续投入”的确认，卖的是加密与应用程序软件。在收益率突破5%、美联储仍在加息的背景下，这种分化下周能否延续，决定方向。
"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "report",
    "store": "K-Trend Market",
    "priceKrw": 0,
    "releaseDate": "2026-12-04",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5, G6],
    "affiliateUrl": "https://stock.naver.com/",
    "affiliatePlatform": "Coupang",
    "i18n": {
        "ko": {
            "title": "다우 7연속 상승 끝, 나스닥은 사이버보안으로 +0.34% — 엔비디아 -0.76%, 앤트로픽 사상 최고 121.04달러",
            "summary": "12월 3일 미국 증시는 S&P 500 7,405.98(+0.06%), 나스닥 24,773.02(+0.34%), 다우 51,156.87(-0.20%, 7거래일 연속 상승 마감)으로 갈렸다. 12/2 NSA·CISA 공동 경고와 앤트로픽의 양자내성암호 취약점 발표로 팔로알토 +14.17%, 크라우드스트라이크 +13.53%, F5 +18.14%가 급등했고 HACK ETF는 +10%였다. 엔비디아는 상원 은행위 3시간 공개 증언 후 -0.76%(150.57달러)로 버텼다. 앤트로픽은 +8.28%로 121.04달러, 장중 123.18달러로 상장 후 최고가를 경신했고 나스닥100 편입(12/11 발표·12/18 적용 예상)과 12/15 락업 3억300만 주가 남았다. 반도체는 SOX +3.9%, 마이크론 +5.78%였다. ISM 서비스 55.8, 신규 실업수당 181,000건(57년 최저), 10년물 5.08%, 달러지수 105.05(52주 최고), 비트코인 -12%(장중 50,910달러)였다.",
            "description": KO,
            "tasteReview": [
                "12/3 종가: S&P500 7,405.98(+4.72, +0.06%, 장중 7,345.47~7,421.78) · 나스닥 24,773.02(+84.01, +0.34%) · 다우 51,156.87(-100.45, -0.20%, 7거래일 연속 상승 마감) · SOX +3.9% · SMH +3.02% · VIX 18.46(+0.44%)",
                "수급: 거래량 206억 주(20일 평균 201억), 상승·하락 1.1:1, S&P 신고가 15·신저가 3, 나스닥 신고가 79·신저가 148, S&P 선행 PER 약 17배(2023년 이후 최저)·YTD +8%",
                "엔비디아(NVDA): 150.57(-0.76%, 시가 146.12·장중 146.10~152.33·시간외 149.87 -0.46%). 상원 은행위 3시간 공개 증언, 스콧 위원장 '거대한 실수', 케네디 '순진하다고 믿으라고', 앨리스 황과 2024년 하반기~2026년 초, '더 조심했어야', 칩 밀수 인정·복잡한 공급망 지목, 최고 컴플라이언스 책임자·글로벌 정보 국가안보팀 신설",
                "정치 일정: 럿닉 상무장관 12/17 증언 불참 시 소환권 의결, 이사회 소환 예고, 민주당 1월 상원 다수 확보",
                "사이버보안·양자: NSA·CISA·ONCD 12/2 공동 성명(양자내성암호 전환 권고, '즉각적 위협 아님'), 앤트로픽 12/1 미공개 Claude의 양자내성 표준 공격 이론 발표, 12/3 앤트로픽·애플·구글 등 8개사 지지. PANW 461.91(+14.17%), CRWD 271.62(+13.53%), FFIV 391.90(+18.14%), FTNT 164.58(+11.32%), OKTA 244.99(52주 최고·+15%), HACK +10%, IBM +6%, IONQ +19%, Quantinuum +25%",
                "앤트로픽(ANT): 121.04(+8.28%, 장중 123.18 사상 최고, 52주 73.85~123.18), 시총 약 1.62조~1.63조 달러, IPO 83달러(11/19), 저점 73.85(11/25) 대비 +67%, 3분기 매출 169.6억 달러·TTM 352.8억 달러, 9개월 영업비용 345억 달러(절반 이상 컴퓨팅), 컴퓨팅·인프라 약정 9,009억 달러(12개월 내 707억), 9월 말 현금 1,318억 달러, 평균 목표가 131.09달러",
                "앤트로픽 이벤트: 나스닥100 편입 발표 12/11 장 마감 후·적용 12/18 예상(블룸버그·JP모건), 12/15 락업 3억300만 주 만료(상장 첫날 3억1,500만 주 해제)",
                "반도체: MU 761.10(+5.78%, YTD +166.67%, 52주 221.69~1,255.00, PER 10.24, 12/17 실적), SNDK 101.12(+12.27%), AMD 490.43(+7.14%), MRVL·INTC +4%대",
                "약세: META -2.9%, MSFT -2%, AAPL 346.85(-1.17%), AMZN -1%, BAC -2%, JPM -1%, CRM 183.14(-4.80%, 4분기 가이던스 매출 121.4억~122.9억·EPS 3.39~3.41 vs 예상 3.55, cRPO +9% vs 예상 11%), SNOW 283.64(-5.06%), MSTR 70.96(-15.49%), HRL 19.51(-11.60%), DXCM -15.92%, BIIB 308.25(+18.71%, 루푸스 신약 3상 성공)",
                "매크로: ISM 서비스 55.8(예상 54.7, +1.3p, 2026년 2월 이후 최고)·고용 48.9(-2.5p)·신규주문 61.9(+6p)·물가 68.5(-4.5p)·수주잔고 50.5(-7.5p), 신규 실업수당 181,000(-10,000, 57년 최저)·4주 평균 194,000·계속수급 173만(+44,000)",
                "금리·환율·원자재: 10년물 5.08%, 달러지수 105.05(+0.21%, 52주 최고 105.10), 금 2월물 3,753.80(-0.45%), 연준 12/9 25bp 인상 확률 91%·1월 추가 70%+·기준금리 3.75~4.00%",
                "크립토: 비트코인 장중 50,910달러(2024년 8월 이후 최저)·코인메트릭스 -12%·24시간 청산 20억 달러 초과, 코인베이스 -10% 근접, 이더·솔라나·XRP 급락",
                "일정: 12/4 11월 고용보고서·미시간대 소비자심리, 12/9 FOMC, 12/11 나스닥100 발표 예상, 12/15 앤트로픽 락업, 12/17 마이크론 실적·럿닉 증언",
            ],
            "tips": "본 글은 공개된 시세·보도·지표를 정리한 정보 기록이며 특정 종목의 매수·매도를 권유하지 않습니다. 지수·종목 가격은 2026년 12월 3일 정규장 종가(Yahoo Finance), 시간외 가격은 12월 3일 저녁(ET) 기준으로 변동 중 값입니다. 등락률은 정규장 종가 기준이며 보도에 따라 소수점 차이가 있을 수 있습니다. 비트코인 가격은 거래소·집계기관에 따라 차이가 있어 코인메트릭스와 Yahoo Finance 값을 구분해 적었습니다. 앤트로픽 시가총액·주식수는 매체별 산정 방식이 달라 범위로 표기했습니다. 나스닥100 편입·락업 일정은 보도와 상장 청약서 기준으로, 확정 전 일정입니다. 지표와 예상치는 각 기관 발표 기준이며 변경될 수 있습니다.",
        },
        "en": {
            "title": "Dow's seven-day run ends while Nasdaq gains 0.34% on cybersecurity — Nvidia -0.76%, Anthropic hits a record $121.04",
            "summary": "US stocks split on December 3: S&P 500 7,405.98 (+0.06%), Nasdaq 24,773.02 (+0.34%), Dow 51,156.87 (-0.20%, ending a seven-session streak). A December 2 joint warning from the NSA and CISA plus Anthropic's post-quantum cryptography finding sent Palo Alto Networks up 14.17%, CrowdStrike up 13.53% and F5 up 18.14%, with the HACK ETF up 10%. Nvidia slipped 0.76% to 150.57 after three hours of public Senate testimony. Anthropic rose 8.28% to 121.04, trading as high as 123.18 for a post-IPO record, with Nasdaq-100 inclusion expected to be announced December 11 and a 303 million-share lockup expiring December 15. The PHLX chip index added 3.9% and Micron 5.78%. ISM services came in at 55.8, jobless claims at 181,000 (a 57-year low), the 10-year at 5.08%, the dollar index at 105.05 (a 52-week high) and bitcoin fell 12% to as low as $50,910.",
            "description": EN,
            "tasteReview": [
                "December 3 close: S&P 500 7,405.98 (+4.72, +0.06%, range 7,345.47-7,421.78), Nasdaq 24,773.02 (+84.01, +0.34%), Dow 51,156.87 (-100.45, -0.20%, ending a seven-session run), SOX +3.9%, SMH +3.02%, VIX 18.46 (+0.44%)",
                "Breadth: 20.6 billion shares traded against a 20-day average of 20.1 billion; advancers led 1.1 to 1; S&P 15 new highs and 3 new lows; Nasdaq 79 new highs and 148 new lows; S&P forward P/E about 17x, lowest since 2023; up 8% year to date",
                "Nvidia: 150.57 (-0.76%, open 146.12, range 146.10-152.33, after hours 149.87, -0.46%). Three-hour Senate Banking hearing; Chairman Scott called China chip sales a 'colossal' mistake; Senator Kennedy asked whether he was 'this naive'; relationship with Alice Huang from H2 2024 to early 2026; 'I needed to be more careful'; acknowledged smuggling and blamed a complex supply chain; new chief compliance officer and global intelligence national security team",
                "Political calendar: panel authorized a subpoena for Commerce Secretary Lutnick if he skips December 17 testimony; subpoenas signaled for the board; Democrats take the Senate majority in January",
                "Cyber and quantum: NSA, CISA and ONCD joint statement on December 2 urging post-quantum migration while calling it no immediate threat; Anthropic's December 1 disclosure that an unreleased Claude model found a theoretical attack on two post-quantum standards; eight tech companies including Anthropic, Apple and Google endorsed the guidance on December 3. PANW 461.91 (+14.17%), CRWD 271.62 (+13.53%), FFIV 391.90 (+18.14%), FTNT 164.58 (+11.32%), OKTA 244.99 (52-week high, +15%), HACK +10%, IBM +6%, IONQ +19%, Quantinuum +25%",
                "Anthropic (ANT): 121.04 (+8.28%, intraday record 123.18, 52-week range 73.85-123.18), market value about $1.62-1.63 trillion, IPO at $83 on November 19, up 67% from the November 25 low of 73.85, third-quarter revenue $16.96 billion and trailing 12-month revenue $35.28 billion, nine-month operating expenses $34.5 billion (more than half compute), $900.9 billion of compute and infrastructure commitments with $70.7 billion due within 12 months, $131.8 billion of cash at September 30, average target 131.09",
                "Anthropic catalysts: Nasdaq-100 inclusion announcement expected after the close on December 11 and effective December 18 (Bloomberg, JPMorgan); a lockup of up to 303 million shares expires December 15 after 315 million became tradable on day one",
                "Chips: MU 761.10 (+5.78%, up 166.67% this year, 52-week range 221.69-1,255.00, P/E 10.24, reports December 17), SNDK 101.12 (+12.27%), AMD 490.43 (+7.14%), MRVL and INTC up about 4%",
                "Decliners: META -2.9%, MSFT -2%, AAPL 346.85 (-1.17%), AMZN -1%, BAC -2%, JPM -1%, CRM 183.14 (-4.80%, fourth-quarter revenue guide $12.14-12.29 billion and EPS $3.39-3.41 against $3.55 expected, cRPO +9% versus 11% expected), SNOW 283.64 (-5.06%), MSTR 70.96 (-15.49%), HRL 19.51 (-11.60%), DXCM -15.92%, BIIB 308.25 (+18.71% on positive phase 3 lupus results)",
                "Macro: ISM services 55.8 versus 54.7 expected (+1.3 points, highest since February 2026), employment 48.9 (-2.5), new orders 61.9 (+6), prices 68.5 (-4.5), backlogs 50.5 (-7.5); initial claims 181,000 (-10,000, a 57-year low), four-week average 194,000, continuing claims 1.73 million (+44,000)",
                "Rates, FX, commodities: 10-year 5.08%, dollar index 105.05 (+0.21%, 52-week high 105.10), February gold $3,753.80 (-0.45%), a 91% chance of a quarter-point Fed hike on December 9 and more than 70% for January, target range 3.75-4.00%",
                "Crypto: bitcoin traded as low as $50,910, its weakest since August 2024, down 12% on Coin Metrics with more than $2 billion liquidated in 24 hours; Coinbase fell almost 10%; ether, Solana and XRP dropped",
                "Calendar: December 4 payrolls and University of Michigan sentiment, December 9 FOMC, December 11 expected Nasdaq-100 announcement, December 15 Anthropic lockup, December 17 Micron earnings and Lutnick testimony",
            ],
            "tips": "This article is an information record of public prices, reports and economic data and is not a recommendation to buy or sell any security. Index and stock prices are December 3, 2026 regular-session closes from Yahoo Finance; after-hours prices are moving values from the evening of December 3 ET. Percentage moves use regular-session closes and can differ slightly between outlets. Bitcoin prices differ by exchange and aggregator, so Coin Metrics and Yahoo Finance figures are labeled separately. Anthropic's market value and share count vary by methodology and are given as a range. Nasdaq-100 and lockup dates come from reporting and the IPO prospectus and are not final. Economic data and forecasts follow each releasing institution and may change.",
        },
        "ja": {
            "title": "ダウ7日続伸が終了、ナスダックはサイバーセキュリティで0.34%高 — エヌビディア0.76%安、アンソロピックは上場後最高値121.04ドル",
            "summary": "12月3日の米国株はS&P500 7,405.98(+0.06%)、ナスダック24,773.02(+0.34%)、ダウ51,156.87(-0.20%、7営業日続伸を終了)と分かれた。12月2日のNSA・CISA共同警告とアンソロピックのポスト量子暗号に関する発表で、パロアルトネットワークス+14.17%、クラウドストライク+13.53%、F5+18.14%が急騰し、HACK ETFは+10%。エヌビディアは上院銀行委員会での3時間の公開証言を経て0.76%安の150.57ドル。アンソロピックは8.28%高の121.04ドル、日中123.18ドルで上場後最高値を更新し、ナスダック100採用(12月11日発表・12月18日反映が想定)と12月15日の3億300万株ロックアップ解除が残る。SOX指数は3.9%高、マイクロンは5.78%高。ISM非製造業55.8、新規失業保険申請18万1,000件(57年ぶり低水準)、10年債5.08%、ドル指数105.05(52週高値)、ビットコインは12%安で一時50,910ドルだった。",
            "description": JA,
            "tasteReview": [
                "12月3日終値: S&P500 7,405.98(+4.72、+0.06%、日中7,345.47〜7,421.78)、ナスダック24,773.02(+84.01、+0.34%)、ダウ51,156.87(-100.45、-0.20%、7営業日続伸終了)、SOX +3.9%、SMH +3.02%、VIX 18.46(+0.44%)",
                "需給: 出来高206億株(20日平均201億)、騰落比率1.1対1、S&P新高値15・新安値3、ナスダック新高値79・新安値148、S&P予想PER約17倍(2023年以来最低)、年初来+8%",
                "エヌビディア: 150.57(-0.76%、寄り付き146.12、日中146.10〜152.33、時間外149.87/-0.46%)。上院銀行委員会で3時間の公開証言、スコット委員長は「巨大な過ち」、ケネディ議員は「それほど純真だと信じろと」、アリス・フアン氏との関係は2024年後半〜2026年初、「もっと注意すべきだった」、密輸を認め複雑なサプライチェーンを指摘、最高コンプライアンス責任者とグローバル情報・国家安全保障チームを新設",
                "政治日程: ラトニック商務長官が12/17に出なければ召喚状を出すと決議、取締役会への召喚も予告、民主党が1月に上院多数派へ",
                "サイバー・量子: NSA・CISA・ONCDが12/2共同声明(ポスト量子暗号への移行を促し「差し迫った脅威ではない」と明記)、アンソロピックが12/1に未公開Claudeがポスト量子標準を攻撃する理論的手法を発見と発表、12/3にアンソロピック・アップル・グーグルなど8社が支持。PANW 461.91(+14.17%)、CRWD 271.62(+13.53%)、FFIV 391.90(+18.14%)、FTNT 164.58(+11.32%)、OKTA 244.99(52週高値・+15%)、HACK +10%、IBM +6%、IONQ +19%、Quantinuum +25%",
                "アンソロピック(ANT): 121.04(+8.28%、日中123.18で上場後最高値、52週73.85〜123.18)、時価総額約1.62〜1.63兆ドル、公開価格83ドル(11/19)、11/25安値73.85から+67%、7-9月期売上169.6億ドル・直近12か月352.8億ドル、9か月営業費用345億ドル(半分以上がコンピューティング)、計算・インフラ契約9,009億ドル(12か月以内707億)、9月末現金1,318億ドル、平均目標株価131.09ドル",
                "アンソロピックの材料: ナスダック100採用発表は12/11引け後・反映12/18が想定(ブルームバーグ・JPモルガン)、12/15に最大3億300万株のロックアップ解除(初日に3億1,500万株が解除済み)",
                "半導体: MU 761.10(+5.78%、年初来+166.67%、52週221.69〜1,255.00、PER10.24、12/17決算)、SNDK 101.12(+12.27%)、AMD 490.43(+7.14%)、MRVL・INTCは4%台高",
                "下落: META -2.9%、MSFT -2%、AAPL 346.85(-1.17%)、AMZN -1%、BAC -2%、JPM -1%、CRM 183.14(-4.80%、10-12月期売上121.4億〜122.9億ドル・EPS3.39〜3.41で予想3.55を下回る、cRPO +9%は予想11%未満)、SNOW 283.64(-5.06%)、MSTR 70.96(-15.49%)、HRL 19.51(-11.60%)、DXCM -15.92%、BIIB 308.25(+18.71%、ループス新薬の第3相成功)",
                "マクロ: ISM非製造業55.8(予想54.7、+1.3p、2026年2月以来最高)、雇用48.9(-2.5p)、新規受注61.9(+6p)、価格68.5(-4.5p)、受注残50.5(-7.5p)、新規失業保険申請18万1,000件(-1万件、57年ぶり低水準)、4週平均19万4,000件、継続受給173万人(+4万4,000人)",
                "金利・為替・商品: 10年債5.08%、ドル指数105.05(+0.21%、52週高値105.10)、金2月限3,753.80ドル(-0.45%)、12/9の25bp利上げ確率91%・1月追加70%超・政策金利3.75〜4.00%",
                "暗号資産: ビットコインは日中50,910ドル(2024年8月以来の安値)、コインメトリクス基準12%安、24時間の清算20億ドル超、コインベースは10%近い下落、イーサ・ソラナ・XRPも急落",
                "日程: 12/4 11月雇用統計・ミシガン大消費者態度、12/9 FOMC、12/11 ナスダック100発表が想定、12/15 アンソロピックのロックアップ、12/17 マイクロン決算・ラトニック証言",
            ],
            "tips": "本記事は公開された相場データ・報道・指標を整理した情報記録であり、個別銘柄の売買を推奨するものではありません。指数・株価は2026年12月3日通常取引の終値(Yahoo Finance)、時間外は12月3日夕方(ET)時点の変動中の値です。騰落率は通常取引の終値基準で、媒体により小数点が異なる場合があります。ビットコイン価格は取引所・集計機関で差があるためコインメトリクスとYahoo Financeを区別して記載しました。アンソロピックの時価総額・株式数は算出方法が異なるため幅で示しています。ナスダック100採用とロックアップの日程は報道と上場申請書に基づく未確定の予定です。指標と予想は各機関の発表に基づき変更されることがあります。",
        },
        "zh": {
            "title": "道指七连涨终结、纳指靠网络安全涨0.34% — 英伟达跌0.76%，Anthropic创上市后新高121.04美元",
            "summary": "12月3日美股分化：标普500 7,405.98（+0.06%）、纳指24,773.02（+0.34%）、道指51,156.87（-0.20%，结束七连涨）。12月2日NSA与CISA联合警告及Anthropic关于抗量子密码的发现，推动帕洛阿尔托网络涨14.17%、CrowdStrike涨13.53%、F5涨18.14%，HACK ETF涨10%。英伟达在参议院银行委员会三小时公开作证后跌0.76%至150.57美元。Anthropic涨8.28%至121.04美元，盘中123.18美元创上市后新高，后续看点是12月11日纳指100纳入公告（12月18日生效预期）与12月15日3.03亿股解禁。费城半导体指数涨3.9%，美光涨5.78%。ISM非制造业55.8、首次申请失业救济18.1万件（57年新低）、10年期收益率5.08%、美元指数105.05（52周新高）、比特币跌12%至盘中50,910美元。",
            "description": ZH,
            "tasteReview": [
                "12月3日收盘：标普500 7,405.98（+4.72，+0.06%，盘中7,345.47至7,421.78）、纳指24,773.02（+84.01，+0.34%）、道指51,156.87（-100.45，-0.20%，七连涨终结）、费半+3.9%、SMH +3.02%、VIX 18.46（+0.44%）",
                "市场宽度：成交206亿股（20日均值201亿），涨跌家数1.1比1，标普新高15只、新低3只，纳指新高79只、新低148只，标普预期市盈率约17倍（2023年以来最低），年内涨8%",
                "英伟达：150.57（-0.76%，开盘146.12，盘中146.10至152.33，盘后149.87，-0.46%）。参议院银行委员会三小时公开作证，斯科特主席称对华出售顶级芯片是“巨大错误”，肯尼迪参议员问“你希望我们相信你如此天真”，与Alice Huang的关系自2024年下半年至2026年初，“我本应更谨慎”，承认芯片走私并归因复杂供应链，新设首席合规官与全球情报国家安全团队",
                "政治日程：若商务部长卢特尼克12月17日不出席作证，委员会已授权发出传票；并示意可能传唤董事会；民主党将于1月取得参议院多数",
                "网络安全与量子：NSA、CISA与ONCD于12月2日联合声明，建议加快迁移抗量子密码，同时称并非迫在眉睫威胁；Anthropic 12月1日披露未发布Claude发现攻击两项抗量子标准的理论方法；12月3日Anthropic、苹果、谷歌等八家公司公开支持。PANW 461.91（+14.17%）、CRWD 271.62（+13.53%）、FFIV 391.90（+18.14%）、FTNT 164.58（+11.32%）、OKTA 244.99（52周新高，+15%）、HACK +10%、IBM +6%、IONQ +19%、Quantinuum +25%",
                "Anthropic（ANT）：121.04（+8.28%，盘中123.18创上市后新高，52周区间73.85至123.18），市值约1.62至1.63万亿美元，11月19日以83美元上市，较11月25日低点73.85美元高67%，第三财季营收169.6亿美元、近12个月352.8亿美元，九个月营业费用345亿美元（一半以上为算力），算力与基础设施承诺9,009亿美元（12个月内到期707亿），9月底现金1,318亿美元，平均目标价131.09美元",
                "Anthropic 关键事件：纳指100纳入公告预计12月11日收盘后发布、12月18日生效（彭博、摩根大通）；12月15日最多3.03亿股解禁（上市首日已有3.15亿股解禁）",
                "半导体：MU 761.10（+5.78%，年内+166.67%，52周221.69至1,255.00，市盈率10.24，12月17日财报）、SNDK 101.12（+12.27%）、AMD 490.43（+7.14%）、MRVL与INTC涨约4%",
                "下跌：META -2.9%、MSFT -2%、AAPL 346.85（-1.17%）、AMZN -1%、BAC -2%、JPM -1%、CRM 183.14（-4.80%，第四财季营收指引121.4亿至122.9亿美元、EPS 3.39至3.41低于预期3.55，cRPO +9%低于预期11%）、SNOW 283.64（-5.06%）、MSTR 70.96（-15.49%）、HRL 19.51（-11.60%）、DXCM -15.92%、BIIB 308.25（+18.71%，狼疮新药三期成功）",
                "宏观：ISM非制造业55.8（预期54.7，升1.3点，2026年2月以来最高）、就业48.9（-2.5）、新订单61.9（+6）、价格68.5（-4.5）、未完成订单50.5（-7.5）；首次申请失业救济18.1万（-1万，57年新低）、四周均值19.4万、持续申领173万（+4.4万）",
                "利率、汇率与商品：10年期5.08%，美元指数105.05（+0.21%，52周新高105.10），2月黄金3,753.80美元（-0.45%），12月9日加息25个基点概率91%、1月再加息超70%，目标区间3.75%至4.00%",
                "加密资产：比特币盘中低见50,910美元（2024年8月以来最低），Coin Metrics口径跌12%，24小时清算逾20亿美元；Coinbase跌近10%，以太坊、Solana与XRP同步下挫",
                "日程：12月4日11月非农与密歇根大学消费者信心、12月9日FOMC、12月11日纳指100公告预期、12月15日Anthropic解禁、12月17日美光财报与卢特尼克作证",
            ],
            "tips": "本文为公开行情、报道与经济数据的整理记录，不构成任何个股买卖建议。指数与股价为2026年12月3日常规交易收盘（Yahoo Finance），盘后价格为12月3日美东晚间时点的变动值。涨跌幅按常规交易收盘计算，不同媒体可能有小数差异。比特币价格因交易所与聚合机构而异，文中分别标注Coin Metrics与Yahoo Finance数值。Anthropic市值与股本因计算方法不同以区间表述。纳指100纳入与解禁日程来自报道与招股书，尚未最终确定。经济数据与预期以各发布机构为准，可能变动。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
