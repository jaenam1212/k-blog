#!/usr/bin/env python3
"""트랙1 — 2026-12-09(수) 12/8 미장 마감: 소프트웨어·사이버보안 반등, 반도체 5일째 약세, FOMC D-1 (4개국어).

실측 근거 (2026-12-09 08:1x~08:4x KST, 12/8 16:00 ET 종가)
 - S&P 500 7,257.08 (+34.54, +0.48%) · 나스닥 종합 24,026.10 (+200.07, +0.84%)
   다우 50,738.80 (+318.19, +0.63%, 3일 연속 하락 마감) · 러셀2000 2,716.49 (-8.77, -0.32%)
   SOX 8,933.82 (-58.02, -0.65%, 3거래일 연속 하락) · 나스닥100 26,691.38 (+237.19, +0.90%)
   VIX 21.73 (-1.53, -6.58%)
 - 폭: S&P 500 하락 279 / 상승 202 · 다우 20 상승·10 하락 · S&P 장중 7,205.03~7,269.51
   S&P 500 사상 최고 7,818.93(10/6) 대비 -7.19%
 - 종목: MSFT +3.99%(지수 기여 +15.8p) · IBM +6.76% · CSCO +5.76% · SAIL +11% · OKTA +10%
   CRWD +6% · PANW +5% · BUG ETF +5~6% · AMZN +1.63% · META +1.54% · AAPL +1.31%
   SPCX +5.40% · ANT 116.80 (+0.97%) · AVGO +0.59% · SK하이닉스 ADR 127.72 (+2.45%)
   NVDA 129.86 (-0.77%, 5거래일 연속) · AMD -2.27% · MU 664.10 (-1.91%) · GOOGL -1.11%
   TSM -0.93% · TSLA 364.70 (-0.93%) · SNDK -1.35%
 - 매크로: 10년물 5.00% · 2년물 4.83%(+3bp) · DXY 104.73(+0.06%) · USD/JPY 160.78 · 원·달러 1,319.00(+4.60)
   WTI 82.28(+0.69) · 브렌트 90.7 · 금 3,783.90(-0.02%) · 3분기 생산성 +4.9% · 단위노동비용 -2%
   노동소득분배율 52.7%(1947년 이후 최저) · NFIB 95.2(2년 최저)
 - 크립토: BTC 47,400 안팎(-0.2~-0.6%, 46,205~48,100) · ETH 1,431(-1.6%) · 공포탐욕 3~7
   30일 IV 140 상회 · BTC 현물 ETF 12/7 +$2.139억(12/2 이후 첫 순유입) · ETH ETF -$3,360만(15거래일 연속)
   장기보유자 평균단가 약 $48,000 · 주말 저점 $41,000 아래(약 3년 최저)
 - 이미지: 데이터 카드 8장(1200×1600, 로컬 PIL), AI 생성 0장.
"""
from brand_bf_common import publish

SLUG = "us-close-2026-12-08-software-cyber-rally-fed-day-nvidia-10q-deadline-broadcom-bitcoin-quantum-fear"
P = "https://jmuqmvxubuwhoocuknnt.supabase.co/storage/v1/object/public/post-images/"
C = P + "mk-1209-cover.jpg"
G1 = P + "mk-1209-board.jpg"
G2 = P + "mk-1209-breadth.jpg"
G3 = P + "mk-1209-nvidia.jpg"
G4 = P + "mk-1209-software.jpg"
G5 = P + "mk-1209-macro.jpg"
G6 = P + "mk-1209-btc.jpg"
G7 = P + "mk-1209-week.jpg"

KO = """12월 8일 화요일 뉴욕 시장은 사흘 만에 세 지수가 같이 올랐다. S&P 500은 0.48% 오른 7,257.08, 나스닥 종합은 0.84% 오른 24,026.10, 다우는 0.63% 오른 50,738.80으로 마감했다. 다우는 3거래일 연속 하락을 끊었고, 나스닥은 24,000선을 다시 붙잡았다.

그런데 지수를 올린 것은 AI 칩이 아니었다. 마이크로소프트가 3.99%, IBM이 6.76%, 시스코가 5.76% 올랐고 사이버보안 관련주가 무더기로 뛰었다. 반대로 엔비디아는 0.77% 더 빠지며 5거래일 연속 하락했고, 필라델피아 반도체지수는 0.65% 내린 8,933.82로 사흘째 내렸다. 같은 '기술주' 안에서 자리가 옮겨간 하루다.

1. 마감 숫자
- S&P 500 7,257.08 (+34.54, +0.48%) · 장중 7,205.03~7,269.51
- 나스닥 종합 24,026.10 (+200.07, +0.84%) · 나스닥100 26,691.38 (+237.19, +0.90%)
- 다우 50,738.80 (+318.19, +0.63%) · 러셀2000 2,716.49 (-8.77, -0.32%)
- 필라델피아 반도체지수(SOX) 8,933.82 (-58.02, -0.65%) — 12월 3일 10,000선 위에서 사흘 만에 8,900선
- VIX 21.73 (-1.53, -6.58%)

S&P 500은 지난 10월 6일 사상 최고 7,818.93에서 아직 7.2% 낮은 자리다. 반등의 폭도 넓지 않았다. 지수 안에서 오른 종목은 202개, 내린 종목은 279개다. 지수가 오른 것은 소수 대형주가 많이 올랐기 때문이고, 절반이 넘는 종목은 여전히 팔렸다는 뜻이다. 다우 30개 종목도 20개 상승, 10개 하락이었다.

2. 소프트웨어가 반도체를 대신한 이유
이날 상승은 세 갈래에서 나왔다. 첫째는 소프트웨어 대형주다. 마이크로소프트가 3.99% 오르며 S&P 500 지수에만 15.8포인트를 더했다. IBM +6.76%, 시스코 +5.76%가 뒤를 받쳤다. 둘째는 사이버보안이다. 세일포인트가 영업이익 전망을 올리자 11% 뛰었고, 옥타 +10%, 크라우드스트라이크 +6%, 팔로알토 +5%가 동반 상승했다. 사이버보안 ETF(BUG)는 5~6% 올랐다. 셋째는 스페이스X(+5.40%)다.

왜 하필 소프트웨어였나. 두 가지로 설명된다. 우선 금리다. 10년물이 5% 위에 붙어 있는 국면에서 할인율 부담은 미래 이익이 먼 회사에 더 크게 온다. 그런데 소프트웨어는 이미 구독으로 돈을 받고 있고, AI 투자가 매출로 확인되는 속도가 칩보다 빠르다. AI 인프라에 돈을 쓴 기업이 다음 분기에 원가를 줄이는 방법은 결국 소프트웨어 라이선스와 자동화다.

두 번째는 정책이다. 마이크로소프트는 12월 8일 의회에 "정부가 위험한 AI 모델의 공개를 막을 권한을 가져야 하고, 프론티어급 컴퓨팅을 쓰려는 고객에게는 은행 수준의 신원 확인을 요구해야 한다"는 제안을 냈다. 규제가 강해지면 대형 플랫폼의 진입장벽은 높아지고, 규제 준수 비용을 감당할 수 있는 회사에 유리해진다. 시장이 이 문장을 산 것이다.

웨일스프라이어의 올리버 퍼셰는 CNBC에 이렇게 말했다. "전체 심리는 그대로다. AI 트레이드의 가까운 미래를 걱정하는 것. 다만 미국 경제의 펀더멘털과 기업 이익 전망은 여전히 꽤 강하다." 지수가 오늘 오른 이유를 한 문장으로 줄이면 '공포가 줄었다'가 아니라 '공포의 대상이 바뀌었다'다.

3. 엔비디아: 다섯 번째 하락, 오늘 밤이 마지막 기한
엔비디아는 0.77% 내린 129.86달러로 마감했다. 5거래일 연속 하락이고, 한 달 동안 31.5% 빠졌다. 10월 고점과 비교하면 거의 반토막이다. 이날 하락 폭은 작았지만 재료는 오히려 늘었다.

첫째, 미국 법무부가 엔비디아 GPU를 실은 서버를 중국으로 우회 반입한 혐의로 피고 3명을 기소했다. 이 사건의 첫 형사 기소다. 문제의 중심에는 싱가포르 기업 메가스피드가 있다. 뉴욕타임스는 12월 8일 메가스피드 임원 여러 명이 중국 국가안전부(MSS)와 접촉한 정황이 있다고 보도했다. 미국 정보당국은 메가스피드가 중국 이익의 전면 조직인지 살피고 있고, 아직 증거는 찾지 못했다고 알려졌다.

둘째, 서류다. 엔비디아는 12월 4일 분기보고서(10-Q) 대신 지연 사유서를 냈고, 5일 연장된 기한이 12월 9일 17시 30분(한국시간 12월 10일 오전 7시 30분)이다. 추가 연장은 없다. Semafor는 이사회 일부가 회계·내부통제 문제를 정리할 시간을 더 갖자고 신중한 입장이라고 전했고, 로이터는 이를 확인하지 못했다고 밝혔다. 회사 재무팀은 수요일 제출을 목표로 작업 중이라는 보도가 나왔다.

셋째, 목표가다. 시티그룹은 엔비디아 목표주가를 240달러에서 190달러로 내렸다. 근거는 지배구조, 재무 공시 지연, 수출 규제 가능성이다. 반면 개인 투자자는 이 하락을 사고 있다. 로빈후드의 최고투자책임자는 "현물과 콜옵션 양쪽에서 최소 일주일째 매수세가 이어졌다"고 말했다.

정리하면 이렇다. 오늘 밤 서류가 나오면 불확실성의 가장 큰 조각이 빠진다. 나오지 않으면 등록서류 사용 제한, 자사주 매입(1,500억 달러 승인) 실행, 지수·기관 요건 문제로 번진다. 주가가 반등하려면 실적 전망보다 먼저 '서류가 있다'는 사실이 필요하다.

4. 테슬라와 스페이스X: 한쪽은 5%, 한쪽은 -1%
테슬라는 0.93% 내린 364.70달러로 마감했다. 전날 10.36% 급락에 이어 이틀째다. 스페이스X는 반대로 5.40% 올랐다.

이유는 희석이다. 합병이 사라지면서 스페이스X 주주는 자기 지분을 희석할 일이 없어졌다. 월가의 반응도 그쪽으로 갈렸다. 울프리서치는 스페이스X에 '아웃퍼폼'과 목표가 210달러(전날 종가 대비 64% 상승 여력)를 유지했고, 미즈호는 "교환비율과 희석 우려가 사라져 독립 투자 논리가 단순해졌다"고 평가했다. 반면 테슬라는 로봇과 자율주행에 얹혀 있던 밸류에이션을 혼자 증명해야 한다. 선행 주가수익비율 193.9배, 지난 네 분기 영업이익률 3.5%가 남은 숫자다.

5. 오늘의 AI 관련주 셋
(1) 마이크로소프트 +3.99%. 위에서 말한 AI 안전 제안이 재료다. 정부의 모델 차단 권한, 프론티어 컴퓨팅 고객 신원 확인, 위험 모델 공개 전 심사 같은 내용이다. 규제가 '나를 옥죄는 것'이 아니라 '경쟁자를 막는 것'이 될 수 있다는 해석이 나온다.

(2) 세일포인트 +11%. 아이덴티티 보안 기업이 영업이익 전망을 상향했다. AI 에이전트가 사내 시스템에 접속하는 시대에 '누가 무엇에 접근했는가'를 기록하는 수요가 늘었다는 이야기다. 같은 이유로 옥타(+10%), 크라우드스트라이크(+6%), 팔로알토(+5%)가 함께 올랐다.

(3) 앤트로픽(ANT) +0.97%, 116.80달러. 회사는 12월 8일 암호학 관련 안전장치를 강화하고 사용 정책을 개정했다고 밝혔다. 자사 최상위 모델의 수학 능력이 빠르게 올라가면서, 그 능력이 널리 쓰이는 암호를 깨는 쪽으로 쓰이지 않게 하겠다는 설명이다. 앤트로픽은 12월 15일 1차 락업 3억300만 주가 풀리고, 12월 21일 나스닥100에 편입된다.

6. 매크로: 금리를 올린다고 하는데 시장은 조용했다
연방준비제도는 12월 8일 이틀 일정의 회의를 시작했다. 결과는 12월 9일 오후 2시(한국시간 12월 10일 오전 4시)에 나온다. 금리선물 시장은 25bp 인상, 즉 3.75~4.00%에서 4.00~4.25%로 올리는 것을 약 95% 확률로 반영하고 있다. 시장이 보는 것은 인상 여부가 아니라 점도표와 케빈 워시 의장의 회견이다.

이날 나온 지표는 엇갈렸다. 3분기 비농업 생산성은 4.9% 올라 2020년 이후 가장 빠른 증가율을 기록했고, 단위노동비용은 2% 줄었다. 노동소득분배율은 52.7%로 1947년 통계 시작 이후 가장 낮다. 반대로 NFIB 소기업 낙관지수는 95.2로 2년 최저였다. 기업은 생산성을 올려 원가를 눌렀지만, 작은 사업장은 금리와 인건비를 견디기 어렵다는 뜻이다.

시장 가격은 이렇게 움직였다. 10년물 5.00% 보합, 2년물 4.83%(+3bp), 달러지수 104.73(+0.06%), 원·달러 1,319.00원(+4.60원), 달러·엔 160.78엔. WTI는 82.28달러(+0.69)로 사흘 하락을 멈췄고, 금은 3,783.90달러(-0.02%)로 보합이었다. 금리를 올린다고 하는데 달러와 금이 거의 움직이지 않았다는 건, 시장이 이미 인상을 가격에 넣어뒀다는 뜻이다.

7. 비트코인: 가격보다 수급이 문제다
비트코인은 12월 8일 4만7,400달러 안팎에서 거래됐다. 24시간 변동은 -0.2~-0.6% 수준이고, 장중 범위는 4만6,205달러에서 4만8,100달러였다. 이더는 1.6% 내린 1,431달러다. 공포탐욕지수는 3으로 '극단적 공포' 구간에 머물렀고, 30일 내재변동성은 140을 넘었다. 지난 주말 4만1,000달러 아래까지 밀렸던 약 3년 최저점에서 반등한 자리다.

공포의 원인은 실적이 아니라 암호학이다. AI가 타원곡선 암호를 흔들 수 있다는 이야기가 퍼지며 레버리지가 청산됐고, 미국 국가안보국(NSA)과 주요 기술기업이 포스트퀀텀 암호로 더 빨리 옮기라고 권고했다. 샘 알트만은 "즉각적인 위기는 아니다"라고 선을 그었고, 일론 머스크는 키 길이를 늘리면 해결된다는 입장을 냈다.

수급은 아직 반대다. 12월 7일 미국 현물 비트코인 ETF에 2억1,390만 달러가 들어왔다. 12월 2일 이후 첫 순유입이다. 반면 이더 현물 ETF는 3,360만 달러가 빠지며 15거래일 연속 유출을 이어갔다. 비트코인은 장기보유자 평균 매입단가(약 4만8,000달러) 아래에 있고, 5개월 이상 보유된 코인이 거래소 입금에서 차지하는 비중은 9.6%로 2016년 이후 최고다. 제프리스는 "AI·양자 공포가 오히려 현물 거래량을 늘리고 있다"며 거래소·브로커 수익에는 긍정적이라고 봤다. 가격과 사업이 따로 움직인다는 뜻이다.

제도 쪽 움직임도 있었다. 블랙록, 코인베이스, 스트래티지, 피델리티 디지털, ARK 등 9개사가 비트코인 개발자들의 포스트퀀텀 제안을 지원·검증하는 협의체를 만들었다. 개발자들은 해시 기반 서명(SHRINCS)과 더 큰 타원곡선(P-521)을 조합한 설계를 공개했고, 개선제안 초안은 2027년 1월 말까지 나온다. 같은 날 미국 증권거래위원회(SEC)는 토큰화 증권과 스테이블코인을 다루는 브로커-딜러 규칙 개정안을 제안했다.

8. 오늘 밤과 내일 새벽에 다 몰려 있다
- 12월 10일 04:00 (한국): FOMC 결과, 점도표, 워시 의장 회견
- 12월 10일 06:15 (한국): 브로드콤 4분기 실적. AI 반도체 매출 가이드는 약 217억 달러로 전년 대비 236% 증가가 예상된다. 전체 매출 가이드는 약 348억 달러다. 컨퍼런스콜은 07:00.
- 12월 10일 07:30 (한국): 엔비디아 10-Q 연장 기한(17:30 ET)
- 12월 10일 22:30 (한국): 미국 11월 소비자물가지수
- 12월 10일: 젠슨 황, 하원 정보위원회 비공개 출석
- 12월 11일: 미 정부 임시예산 종료, 나스닥100 명단 발표
- 12월 17일: 마이크론 실적 · 12월 21일: 앤트로픽 나스닥100 편입

9. 정리
화요일의 상승은 'AI가 살아났다'는 신호가 아니다. 돈이 AI 안에서 '만드는 회사'에서 '파는 회사'로, 그중에서도 이미 현금을 만들고 있는 소프트웨어·보안으로 좁혀 들어간 하루다. 지수는 올랐지만 절반이 넘는 종목은 내렸다는 사실이 그 성격을 말해준다.

오늘 밤 세 가지 답이 나온다. 금리(점도표), 서류(엔비디아), 실적(브로드콤). 세 개가 같은 방향이면 좁은 반등이 추세로 바뀔 수 있고, 하나라도 어긋나면 반도체는 다시 시험대에 오른다. 한국 시장은 오늘 아침 반도체 대형주와 소프트웨어·보안 쪽 온도차를 먼저 보여줄 가능성이 크다.
"""

EN = """New York closed higher on Tuesday, December 8, with all three indexes up for the first time in three sessions. The S&P 500 rose 0.48% to 7,257.08, the Nasdaq Composite gained 0.84% to 24,026.10 and the Dow added 0.63% to 50,738.80, ending a three-day losing streak. The Nasdaq reclaimed 24,000.

The buying, though, was not in AI chips. Microsoft rose 3.99%, IBM 6.76% and Cisco 5.76%, and cybersecurity names jumped. Nvidia fell another 0.77% for a fifth straight down day, and the Philadelphia Semiconductor Index slipped 0.65% to 8,933.82, its third consecutive decline. The money moved inside technology rather than into it.

1. The close
- S&P 500 7,257.08 (+34.54, +0.48%), intraday 7,205.03-7,269.51
- Nasdaq Composite 24,026.10 (+200.07, +0.84%); Nasdaq-100 26,691.38 (+237.19, +0.90%)
- Dow 50,738.80 (+318.19, +0.63%); Russell 2000 2,716.49 (-8.77, -0.32%)
- Philadelphia Semiconductor Index (SOX) 8,933.82 (-58.02, -0.65%), down from above 10,000 on December 3 to 8,900 in three sessions
- VIX 21.73 (-1.53, -6.58%)

The S&P 500 is still 7.2% below its October 6 record of 7,818.93, and the rally was narrow. Within the index 279 stocks fell and 202 rose. A handful of large caps lifted the average while most of the market was still being sold. The Dow's 30 members split 20 up and 10 down.

2. Why software instead of chips
The gains came from three places. First, large software: Microsoft added 15.8 points to the S&P 500 by itself with a 3.99% gain, followed by IBM and Cisco. Second, cybersecurity: SailPoint rose 11% after raising its operating income outlook, Okta added 10%, CrowdStrike 6% and Palo Alto Networks 5%, and the cybersecurity ETF (BUG) gained 5% to 6%. Third, SpaceX, up 5.40%.

Two things explain the preference. Rates come first. With the 10-year yield pinned at 5%, the discount-rate burden falls hardest on profits that arrive far in the future, while software already bills by subscription and converts AI spending into revenue faster than hardware does. The companies that paid for AI infrastructure now need software licences and automation to show lower costs next quarter.

Policy comes second. On December 8 Microsoft told Congress that regulators should be able to block the release of dangerous AI models and that customers seeking frontier-scale computing should face bank-style identity checks. Tighter rules raise barriers for large platforms and favour companies that can absorb compliance costs. The market bought that sentence.

Oliver Pursche of Wealthspire Advisors put the mood to CNBC this way: "The overall sentiment remains the same, which is worried about the future, meaning the short-term future of the AI trade." He added that the fundamentals of the US economy and the corporate earnings outlook "continue to be reasonably strong." Tuesday was less about fear disappearing than about fear changing target.

3. Nvidia: fifth down day, and the filing is due tonight
Nvidia closed at $129.86, down 0.77%, its fifth consecutive decline and a 31.5% loss over a month. The stock is roughly half its October high. The day's move was small, but the news was not.

First, the Department of Justice unsealed an indictment charging three defendants with conspiring to divert servers containing Nvidia GPUs to China, the first known prosecution of its kind. At the centre is Megaspeed, a Singapore-based company. The New York Times reported on December 8 that several Megaspeed executives had contacts with China's Ministry of State Security. US intelligence analysts are examining whether the company was a front for Chinese interests and have not found evidence of it.

Second, the paperwork. Nvidia filed a late-filing notice on December 4 instead of its quarterly report, and the five-day extension runs out at 5:30 p.m. ET on December 9, 7:30 a.m. in Seoul on December 10. There is no further extension. Semafor reported that some board members would rather take more time to resolve the accounting and internal-control questions; Reuters said it could not verify the report. Nvidia's finance team still aims to file on Wednesday, according to the same reporting.

Third, the analysts. Citigroup cut its Nvidia target to $190 from $240, citing governance, delayed disclosure and possible export restrictions. Retail investors, meanwhile, keep buying the dip: Robinhood's chief investment officer said the buying has run for at least a week in both shares and call options.

The practical read: a filing tonight removes the largest single piece of uncertainty. No filing pulls in restrictions on using registration statements, the execution of the $150 billion buyback authorisation and index and institutional requirements. Before the stock can recover, the market needs the document more than it needs guidance.

4. Tesla and SpaceX: minus 1% and plus 5%
Tesla fell 0.93% to $364.70 after Monday's 10.36% drop, while SpaceX gained 5.40%. The reason is dilution: with the merger gone, SpaceX shareholders no longer face having their stake thinned by an acquisition. Wall Street split accordingly. Wolfe Research kept an outperform rating and a $210 target on SpaceX, 64% above Monday's close, and Mizuho said the standalone thesis is simpler without exchange-ratio and dilution questions. Tesla, by contrast, must now justify a valuation built on robots and autonomy alone. It trades at about 193.9 times forward earnings with a 3.5% operating margin over the past four quarters.

5. Three AI stocks in the news
(1) Microsoft +3.99%. The AI safety proposal is the catalyst: authority for regulators to block models, identity checks for frontier compute customers, review before release. The read on the Street is that regulation may act as a moat rather than a leash.

(2) SailPoint +11%. The identity-security company raised its operating income outlook. As AI agents log into corporate systems, demand grows for records of who reached what. Okta (+10%), CrowdStrike (+6%) and Palo Alto Networks (+5%) rose for the same reason.

(3) Anthropic (ANT) +0.97% to $116.80. The company said on December 8 that it strengthened cryptographic safeguards and revised its usage policy, citing the rapidly improving mathematical ability of its most advanced models. Anthropic's first lockup tranche of 303 million shares expires on December 15, and the stock joins the Nasdaq-100 on December 21.

6. Macro: a hike is coming, and the market shrugged
The Federal Reserve began its two-day meeting on December 8. The decision lands at 2 p.m. ET on December 9, 4 a.m. in Seoul on December 10. Futures price roughly a 95% chance of a quarter-point increase to 4.00%-4.25% from 3.75%-4.00%. What matters is the dot plot and Chair Kevin Warsh's press conference, not the hike itself.

Tuesday's data was mixed. Third-quarter nonfarm productivity rose 4.9%, the fastest since 2020, and unit labor costs fell 2%. Labour's share of output dropped to 52.7%, the lowest in records going back to 1947. Against that, the NFIB small business optimism index fell to 95.2, a two-year low. Large firms are offsetting costs with productivity; small ones are struggling with rates and wages.

Markets barely moved on the news. The 10-year yield held at 5.00%, the 2-year rose about 3 basis points to 4.83%, the dollar index added 0.06% to 104.73, the won weakened to 1,319.00 per dollar and the dollar traded at 160.78 yen. WTI ended a three-day slide at $82.28 and gold was flat at $3,783.90. A hike everyone expects is a hike already in the price.

7. Bitcoin: the problem is flows, not price
Bitcoin traded near $47,400 on December 8, down 0.2% to 0.6% over 24 hours within a $46,205-$48,100 range, while ether fell 1.6% to $1,431. The Crypto Fear and Greed Index sat at 3, extreme fear, and 30-day implied volatility topped 140. The coin has bounced from a weekend low below $41,000, its weakest level in about three years.

The scare was about cryptography, not earnings. Talk that AI could weaken elliptic-curve encryption triggered liquidations, and the NSA and major technology companies urged faster migration to post-quantum cryptography. Sam Altman said there is no immediate crisis; Elon Musk argued longer keys solve the problem.

Flows still point the other way. US spot bitcoin ETFs took in $213.9 million on December 7, the first net inflow since December 2. Spot ether ETFs lost $33.6 million for a 15th straight session of outflows. Bitcoin trades below the roughly $48,000 average cost of long-term holders, and coins held more than five months made up a record 9.6% of exchange deposits in the 30 days to December 7, the highest since at least 2016. Jefferies argues the AI and quantum scare is lifting spot trading volumes, which helps exchanges and brokers even as the price falls.

Institutionally, nine firms including BlackRock, Coinbase, Strategy, Fidelity Digital Assets and ARK formed a group to fund and test bitcoin developers' post-quantum proposals. The developers published a design pairing a hash-based signature scheme, SHRINCS, with a larger elliptic curve, P-521; draft improvement proposals are due by the end of January 2027. The same day, the SEC proposed broker-dealer rule changes covering tokenized securities and stablecoins.

8. Everything lands tonight and tomorrow morning
- December 10, 4 a.m. Seoul: Fed decision, dot plot, Warsh press conference
- 6:15 a.m.: Broadcom fourth-quarter results. AI semiconductor revenue guidance is about $21.7 billion, up 236% year over year, against total revenue guidance of roughly $34.8 billion. Call at 7 a.m.
- 7:30 a.m.: Nvidia's extended 10-Q deadline (5:30 p.m. ET)
- 10:30 p.m.: US November CPI
- December 10: Jensen Huang appears before the House Intelligence Committee in a closed session
- December 11: US government funding deadline; Nasdaq-100 roster announcement
- December 17: Micron results; December 21: Anthropic joins the Nasdaq-100

9. The short version
Tuesday was not a signal that AI is back. It was a day when money inside AI narrowed from the companies that build it to the ones that sell it, and specifically to software and security that already generate cash. More than half of the S&P 500 fell while the index rose; that is the character of the day.

Three answers arrive overnight: rates, the filing and Broadcom. If they align, a narrow bounce can become a trend. If any one breaks, chips go back on trial. In Seoul this morning, expect the first split to show up between large semiconductor names and software and security.
"""

JA = """12月8日火曜日のニューヨーク市場は、3営業日ぶりに3指数がそろって上昇した。S&P500は0.48%高の7,257.08、ナスダック総合は0.84%高の24,026.10、ダウは0.63%高の50,738.80で引けた。ダウは3日続落を止め、ナスダックは24,000台を奪い返した。

ただし指数を押し上げたのはAI半導体ではなかった。マイクロソフトが3.99%、IBMが6.76%、シスコが5.76%上昇し、サイバーセキュリティ銘柄が一斉に買われた。逆にエヌビディアは0.77%下落して5営業日続落、フィラデルフィア半導体指数は0.65%安の8,933.82と3日続落した。同じ「テクノロジー」の中で資金の居場所が移った一日だ。

1. 終値
- S&P500 7,257.08（+34.54、+0.48%）、日中7,205.03〜7,269.51
- ナスダック総合 24,026.10（+200.07、+0.84%）、ナスダック100 26,691.38（+237.19、+0.90%）
- ダウ 50,738.80（+318.19、+0.63%）、ラッセル2000 2,716.49（-8.77、-0.32%）
- フィラデルフィア半導体指数（SOX）8,933.82（-58.02、-0.65%）。12月3日の10,000台から3営業日で8,900台へ
- VIX 21.73（-1.53、-6.58%）

S&P500は10月6日の最高値7,818.93をまだ7.2%下回る。上昇の幅も広くなかった。指数内で上昇は202銘柄、下落は279銘柄。指数が上がったのは一部の大型株が大きく上げたからで、半分以上の銘柄は売られ続けたということだ。ダウ30銘柄も20上昇・10下落だった。

2. なぜ半導体ではなくソフトウェアか
買いは3方向から入った。第一に大型ソフトウェア。マイクロソフトは3.99%高でS&P500に15.8ポイントを一人で寄与し、IBMとシスコが続いた。第二にサイバーセキュリティ。セールポイントが営業利益見通しを引き上げて11%高、オクタ10%高、クラウドストライク6%高、パロアルト5%高、サイバーETF（BUG）は5〜6%上昇した。第三にスペースX（+5.40%）だ。

理由は二つある。まず金利。10年債が5%に貼り付く局面では、割引率の負担は遠い将来の利益に重くのしかかる。一方ソフトウェアはすでにサブスクリプションで課金し、AI投資が売上に変わる速度が半導体より速い。AIインフラに金を使った企業が次の四半期にコストを下げる手段は、結局ソフトウェアのライセンスと自動化だからだ。

次に政策。マイクロソフトは12月8日、危険なAIモデルの公開を規制当局が差し止める権限を持つこと、フロンティア級の計算資源を求める顧客には銀行並みの本人確認を求めることを議会に提案した。規制が強まれば大手プラットフォームの参入障壁は上がり、コンプライアンス費用を負担できる企業が有利になる。市場はこの一文を買った。

ウェルススパイアのオリバー・パーシェ氏はCNBCにこう述べた。「全体のセンチメントは変わらない。AIトレードの近い将来を心配しているということだ」。そのうえで米経済のファンダメンタルズと企業利益の見通しは「依然としてかなり強い」と付け加えた。恐怖が消えたのではなく、恐怖の対象が変わった一日である。

3. エヌビディア：5日続落、今夜が期限
エヌビディアは0.77%安の129.86ドルで引けた。5営業日続落で、1か月で31.5%下落。10月高値からはほぼ半値になった。この日の値動きは小さかったが、材料は増えた。

第一に、米司法省がエヌビディアのGPUを積んだサーバーを中国へ迂回輸出したとして被告3人を起訴した。この種の事案で初の刑事起訴となる。中心にあるのはシンガポール企業メガスピードだ。ニューヨーク・タイムズは12月8日、メガスピードの幹部複数が中国国家安全部（MSS）と接触していたと報じた。米情報当局は同社が中国の利益のための前面組織かどうかを調べており、証拠は見つかっていないとされる。

第二に書類。エヌビディアは12月4日、四半期報告書（10-Q）の代わりに遅延届を提出し、5日間の延長期限が12月9日17時30分（韓国時間12月10日午前7時30分）に切れる。追加延長はない。Semaforは取締役会の一部が会計と内部統制の問題を整理する時間を取るべきだと慎重な立場だと伝え、ロイターは確認できていないとしている。財務チームは水曜提出を目指しているという報道も出た。

第三に目標株価。シティグループは目標を240ドルから190ドルへ引き下げた。根拠はガバナンス、開示の遅れ、輸出規制の可能性だ。一方で個人投資家は下落を買っている。ロビンフッドの最高投資責任者は「現物とコールオプションの両方で少なくとも1週間買いが続いている」と語った。

まとめるとこうだ。今夜書類が出れば不確実性の最大の断片が消える。出なければ登録書類の使用制限、1,500億ドルの自社株買いの実行、指数・機関投資家の要件に波及する。株が戻るには業績見通しより先に「書類がある」という事実が必要だ。

4. テスラとスペースX：-1%と+5%
テスラは0.93%安の364.70ドル。前日の10.36%急落に続く2日目の下落だ。スペースXは逆に5.40%高。理由は希薄化で、合併が消えてスペースX株主は買収で持ち分を薄められる心配がなくなった。ウルフ・リサーチはアウトパフォームと目標210ドル（前日終値比64%上昇余地）を維持し、みずほは交換比率と希薄化の懸念が消えて単独の投資論理が単純になったと評価した。テスラはロボットと自動運転に載せた評価を単独で証明しなければならない。予想PER約193.9倍、直近4四半期の営業利益率3.5%が残った数字だ。

5. 今日のAI関連株3つ
(1) マイクロソフト +3.99%。AI安全の提案が材料だ。規制当局によるモデル差し止め、フロンティア計算の顧客確認、公開前審査。規制が「自分を縛るもの」ではなく「競合を止めるもの」になり得るという解釈が出ている。

(2) セールポイント +11%。アイデンティティセキュリティ企業が営業利益見通しを上方修正した。AIエージェントが社内システムに接続する時代に「誰が何に触れたか」を記録する需要が増えた。同じ理由でオクタ（+10%）、クラウドストライク（+6%）、パロアルト（+5%）が上がった。

(3) アンソロピック（ANT）+0.97%、116.80ドル。12月8日、暗号技術に関する安全策を強化し利用ポリシーを改定すると発表した。最上位モデルの数学能力が急速に上がるなか、その能力が広く使われる暗号を破る方向に使われないようにするという説明だ。12月15日に最初のロックアップ3億300万株が解除され、12月21日にナスダック100に採用される。

6. マクロ：利上げは決まっている、市場は動かない
連邦準備制度（FRB）は12月8日、2日間の会合を始めた。結果は12月9日午後2時（韓国時間12月10日午前4時）。金利先物は0.25%ポイントの利上げ、3.75〜4.00%から4.00〜4.25%への引き上げを約95%の確率で織り込む。焦点は利上げの有無ではなく、ドットチャートとケビン・ウォーシュ議長の会見だ。

この日の指標はまちまちだった。第3四半期の非農業部門生産性は4.9%上昇と2020年以来の伸び、単位労働コストは2%減。労働分配率は52.7%で1947年の統計開始以降で最低。一方NFIB中小企業楽観指数は95.2と2年ぶり低水準だった。大企業は生産性でコストを吸収し、小規模事業者は金利と人件費に苦しんでいる。

市場はこう動いた。10年債5.00%で横ばい、2年債4.83%（+3bp）、ドル指数104.73（+0.06%）、ウォンは1ドル1,319.00ウォン、ドル円160.78円。WTIは82.28ドルで3日続落を止め、金は3,783.90ドルで横ばい。利上げが決まっているのにドルも金も動かないのは、すでに価格に入っているからだ。

7. ビットコイン：価格より需給
ビットコインは12月8日、4万7,400ドル前後で取引された。24時間で0.2〜0.6%安、日中は4万6,205〜4万8,100ドルの範囲。イーサは1.6%安の1,431ドル。恐怖と貪欲指数は3で「極度の恐怖」、30日インプライドボラティリティは140を超えた。週末に約3年ぶり安値となる4万1,000ドル割れから戻した水準だ。

恐怖の原因は業績ではなく暗号理論だ。AIが楕円曲線暗号を揺るがし得るという話が広がってレバレッジが清算され、NSAと主要テック企業がポスト量子暗号への移行を促した。サム・アルトマンは「差し迫った危機ではない」と線を引き、イーロン・マスクは鍵長を増やせば解決すると述べた。

需給はまだ逆方向だ。12月7日、米国の現物ビットコインETFに2億1,390万ドルが流入した。12月2日以来の純流入である。一方イーサの現物ETFは3,360万ドルの流出で15営業日連続の流出となった。ビットコインは長期保有者の平均取得単価（約4万8,000ドル）を下回り、5か月以上保有されたコインの取引所入金比率は9.6%と2016年以来の高さだ。ジェフリーズはAI・量子の恐怖が逆に現物取引量を増やしており、取引所やブローカーにはプラスだと見る。価格と事業は別に動く。

制度面の動きもあった。ブラックロック、コインベース、ストラテジー、フィデリティ・デジタル、ARKなど9社が、ビットコイン開発者のポスト量子提案を支援・検証する協議体をつくった。開発陣はハッシュベース署名（SHRINCS）とより大きな楕円曲線（P-521）を組み合わせた設計を公開し、改善提案の草案は2027年1月末までに出る。同日、米証券取引委員会（SEC）はトークン化証券とステーブルコインを扱うブローカー・ディーラーの規則改正案を提示した。

8. 今夜から明朝に集中
- 12月10日4時（韓国）：FOMC結果、ドットチャート、ウォーシュ議長会見
- 同6時15分：ブロードコム第4四半期決算。AI半導体売上のガイダンスは約217億ドル（前年比236%増）、全体は約348億ドル。電話会議は7時
- 同7時30分：エヌビディア10-Q延長期限（17時30分ET）
- 同22時30分：米11月消費者物価指数
- 12月10日：ジェンセン・フアン氏が下院情報委員会に非公開で出席
- 12月11日：米政府暫定予算の期限、ナスダック100の銘柄発表
- 12月17日：マイクロン決算、12月21日：アンソロピックのナスダック100採用

9. まとめ
火曜日の上昇は「AIが戻った」という合図ではない。AIの中で資金が「作る企業」から「売る企業」へ、とくにすでに現金を生むソフトウェアとセキュリティへ狭まった一日だ。指数が上がるなか半分以上の銘柄が下がったことが、その性格を語っている。

今夜、三つの答えが出る。金利、書類、決算。三つが同じ方向なら細い反発はトレンドに変わり得る。一つでも外れれば半導体は再び試される。ソウルの今朝は、半導体大型株とソフトウェア・セキュリティの温度差が先に見えるはずだ。
"""

ZH = """12月8日周二，纽约三大指数三周来首次同步收涨。标普500涨0.48%至7,257.08，纳指涨0.84%至24,026.10，道指涨0.63%至50,738.80，结束三连跌，纳指重回24,000点上方。

不过，拉抬指数的不是AI芯片。微软涨3.99%、IBM涨6.76%、思科涨5.76%，网络安全股集体大涨。相反，英伟达再跌0.77%，连续五个交易日下跌；费城半导体指数跌0.65%至8,933.82，连续第三个交易日走低。这是资金在“科技”内部换位的一天。

1. 收盘数字
- 标普500 7,257.08（+34.54，+0.48%），盘中7,205.03—7,269.51
- 纳指 24,026.10（+200.07，+0.84%），纳斯达克100 26,691.38（+237.19，+0.90%）
- 道指 50,738.80（+318.19，+0.63%），罗素2000 2,716.49（-8.77，-0.32%）
- 费城半导体指数（SOX）8,933.82（-58.02，-0.65%），从12月3日的10,000点上方三个交易日跌至8,900点
- VIX 21.73（-1.53，-6.58%）

标普500仍比10月6日的历史高点7,818.93低7.2%，反弹的宽度也不大：指数内上涨202只、下跌279只。少数大型股把指数拉高，超过一半的个股仍在被抛售。道指30只成分股也是20涨10跌。

2. 为什么买软件而不是芯片
买盘来自三个方向。第一是大型软件公司：微软涨3.99%，单只就为标普500贡献15.8点，IBM和思科跟随。第二是网络安全：SailPoint上调营业利润指引后涨11%，Okta涨10%、CrowdStrike涨6%、Palo Alto涨5%，网络安全ETF（BUG）上涨5%至6%。第三是SpaceX，涨5.40%。

原因有两个。首先是利率。10年期美债收益率钉在5%时，贴现率对远期利润的压制最重；而软件已经按订阅收费，AI投入转化为收入的速度快于硬件。为AI基础设施付钱的企业，下个季度要压低成本，最终仍要靠软件授权和自动化。

其次是政策。12月8日微软向国会提出：监管机构应有权阻止危险AI模型发布，寻求前沿算力的客户应接受银行级别的身份核验。监管趋严会抬高大型平台的进入门槛，有利于能承担合规成本的公司。市场买的就是这句话。

Wealthspire的Oliver Pursche对CNBC说：“整体情绪没有变，还是在担心AI交易的近期前景。”但他同时认为，美国经济的基本面和盈利展望“依然相当强劲”。周二的上涨不是恐惧消失了，而是恐惧的对象换了。

3. 英伟达：第五个下跌日，文件今晚到期
英伟达收于129.86美元，跌0.77%，连续五个交易日下跌，一个月累计下跌31.5%，较10月高点接近腰斩。当天跌幅不大，但消息面反而更多。

第一，美国司法部解封起诉书，指控三名被告合谋将装载英伟达GPU的服务器转运至中国，这是此类案件的首例刑事起诉。核心是新加坡公司Megaspeed。《纽约时报》12月8日报道，该公司多名高管与中国国家安全部有接触。美国情报部门正在调查该公司是否为中方利益的前台，目前未发现证据。

第二，文件。英伟达12月4日提交延迟申报通知，替代季报（10-Q），五日延长期限到12月9日17:30（韩国时间12月10日07:30），没有进一步延期。Semafor报道称，部分董事希望多留时间处理会计与内控问题，路透表示无法核实。另有报道称财务团队仍以周三提交为目标。

第三，目标价。花旗将目标价从240美元下调至190美元，理由是治理、披露延迟与出口管制的可能。与此同时，散户在买入：Robinhood首席投资官称，现货与看涨期权两边的买盘已持续至少一周。

可以这样读：今晚提交，最大的不确定因素就消失；不提交，则牵涉注册文件使用限制、1,500亿美元回购的执行以及指数与机构要求。股价要反弹，市场需要的第一件事是“文件在”，而不是指引。

4. 特斯拉与SpaceX：-1%与+5%
特斯拉跌0.93%至364.70美元，继周一10.36%暴跌后连续第二天下跌；SpaceX则涨5.40%。原因是摊薄：合并取消后，SpaceX股东不再担心被收购摊薄。华尔街也这样分化：Wolfe Research维持SpaceX“跑赢大盘”和210美元目标价（较周一收盘有64%空间），瑞穗认为交换比例与摊薄疑虑消失后，独立投资逻辑更简单。特斯拉则要独自证明建立在机器人与自动驾驶上的估值。其远期市盈率约193.9倍，过去四个季度营业利润率3.5%。

5. 今天的三只AI相关股
(1) 微软 +3.99%。催化剂是AI安全提案：监管机构阻止模型发布的权力、前沿算力客户的实名核验、发布前审查。市场解读为，监管可能成为护城河而非枷锁。

(2) SailPoint +11%。这家身份安全公司上调营业利润指引。AI代理接入企业系统后，“谁访问了什么”的记录需求上升。Okta（+10%）、CrowdStrike（+6%）、Palo Alto（+5%）同因上涨。

(3) Anthropic（ANT）+0.97%，116.80美元。公司12月8日表示加强密码学相关安全措施并修订使用政策，理由是顶级模型的数学能力快速提升。首轮3.03亿股锁定期于12月15日到期，12月21日纳入纳斯达克100。

6. 宏观：加息已成定局，市场没动
美联储12月8日开始为期两天的会议，结果于12月9日14:00（韩国时间12月10日04:00）公布。利率期货反映约95%概率加息25个基点，从3.75—4.00%升至4.00—4.25%。市场看的不是加不加，而是点阵图与沃什主席的记者会。

当天数据好坏参半。第三季度非农生产率增长4.9%，为2020年以来最快，单位劳动力成本下降2%，劳动收入份额降至52.7%，为1947年有统计以来最低。另一方面，NFIB小企业乐观指数降至95.2，为两年低点。大企业靠生产率消化成本，小企业则在利率与人工成本中挣扎。

市场价格这样走：10年期5.00%持平，2年期4.83%（+3bp），美元指数104.73（+0.06%），韩元1,319.00，美元兑日元160.78，WTI 82.28美元结束三连跌，黄金3,783.90美元基本持平。加息已成事实，美元与黄金却几乎不动，说明价格里早已包含。

7. 比特币：问题在供需，不在价格
12月8日比特币在47,400美元附近，24小时跌0.2%至0.6%，日内区间46,205至48,100美元；以太坊跌1.6%至1,431美元。恐惧与贪婪指数为3，处于“极度恐惧”，30日隐含波动率超过140。此前周末一度跌破41,000美元，创近三年低点后反弹。

恐慌来自密码学而非业绩。关于AI可能动摇椭圆曲线加密的说法扩散，杠杆被清算，美国国家安全局与主要科技公司建议加快向后量子密码迁移。Sam Altman称并非迫在眉睫的危机，马斯克认为加长密钥即可解决。

资金面仍相反。12月7日美国现货比特币ETF净流入2.139亿美元，为12月2日以来首次净流入；现货以太坊ETF则流出3,360万美元，连续15个交易日净流出。比特币低于长期持有者约48,000美元的平均成本，持有超过五个月的币在交易所入金中的占比达9.6%，为2016年以来最高。Jefferies认为AI与量子恐慌反而提升了现货交易量，对交易所与券商有利。

制度层面也有动作：贝莱德、Coinbase、Strategy、富达数字资产、ARK等九家公司成立联盟，资助并测试比特币开发者的后量子方案。开发者公布了哈希签名（SHRINCS）与更大椭圆曲线（P-521）结合的设计，改进提案草案将于2027年1月底前出炉。同日，美国证监会提出涉及代币化证券与稳定币的经纪商规则修订案。

8. 今晚到明晨全部集中
- 韩国时间12月10日04:00：美联储决议、点阵图、沃什记者会
- 06:15：博通第四季度财报，AI半导体收入指引约217亿美元（同比增长236%），总收入指引约348亿美元，电话会议07:00
- 07:30：英伟达10-Q延长期限（美东17:30）
- 22:30：美国11月CPI
- 12月10日：黄仁勋出席众议院情报委员会闭门会议
- 12月11日：美国政府临时预算到期、纳斯达克100名单公布
- 12月17日：美光财报；12月21日：Anthropic纳入纳斯达克100

9. 一句话总结
周二的上涨不是“AI回来了”的信号，而是AI内部资金从“造AI的公司”收窄到“卖AI的公司”，尤其是已经在产生现金的软件与安全。指数上涨而超过一半个股下跌，正说明这一点。

今晚有三个答案：利率、文件、财报。三者同向，窄幅反弹可能变成趋势；任何一个出问题，半导体将再次接受检验。首尔今晨，半导体大型股与软件、安全板块的温差会先显现出来。
"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "report",
    "store": "K-Trend Market",
    "priceKrw": 0,
    "releaseDate": "2026-12-09",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5, G6, G7],
    "affiliateUrl": "https://stock.naver.com/",
    "affiliatePlatform": "Coupang",
    "i18n": {
        "ko": {
            "title": "반도체는 닷새 팔리고 소프트웨어는 하루에 4% 올랐다 — 12월 8일 뉴욕 마감",
            "summary": "12월 8일 미국 증시는 S&P 500 7,257.08(+0.48%), 나스닥 24,026.10(+0.84%), 다우 50,738.80(+0.63%)으로 3거래일 만에 동반 상승했다. 다만 오른 종목은 202개, 내린 종목은 279개다. 지수를 끌어올린 것은 마이크로소프트(+3.99%), IBM(+6.76%), 시스코(+5.76%)와 사이버보안(세일포인트 +11%, 옥타 +10%)이었고, 엔비디아는 0.77% 더 빠지며 5거래일 연속 하락, 필라델피아 반도체지수는 0.65% 내렸다. 12월 9일 오후 2시(한국시간 10일 04:00) FOMC, 같은 날 17시 30분 엔비디아 10-Q 연장 기한, 장 마감 후 브로드콤 실적이 겹친다. 비트코인은 4만7,400달러, 공포탐욕지수 3.",
            "description": KO,
            "tasteReview": [
                "12/8 종가: S&P 500 7,257.08(+34.54, +0.48%) · 나스닥 24,026.10(+200.07, +0.84%) · 다우 50,738.80(+318.19, +0.63%) · 러셀2000 2,716.49(-8.77, -0.32%) · SOX 8,933.82(-58.02, -0.65%) · 나스닥100 26,691.38(+237.19, +0.90%) · VIX 21.73(-1.53, -6.58%)",
                "폭: S&P 500 상승 202 / 하락 279 · 다우 20 상승 10 하락 · 장중 7,205.03~7,269.51 · 사상 최고 7,818.93(10/6) 대비 -7.19%",
                "종목: MSFT +3.99%(지수 기여 15.8p) · IBM +6.76% · CSCO +5.76% · SAIL +11%(영업이익 전망 상향) · OKTA +10% · CRWD +6% · PANW +5% · BUG ETF +5~6% · AMZN +1.63% · META +1.54% · AAPL +1.31% · SPCX +5.40% · ANT 116.80(+0.97%) · AVGO +0.59% · SK하이닉스 ADR 127.72(+2.45%)",
                "하락: NVDA 129.86(-0.77%, 5거래일 연속, 한 달 -31.5%) · AMD -2.27% · MU 664.10(-1.91%) · GOOGL -1.11% · TSM -0.93% · TSLA 364.70(-0.93%) · SNDK -1.35%",
                "엔비디아: 법무부 GPU 서버 대중국 우회 반입 혐의로 피고 3명 기소(첫 형사 기소) · NYT 12/8 메가스피드 임원 다수 중국 국가안전부 접촉 보도 · Semafor 12/7 이사회 일부 추가 지연 선호(로이터 미확인) · 시티그룹 목표가 $240→$190 · 10-Q 연장 기한 12/9 17:30 ET(한국 12/10 07:30)",
                "매크로: FOMC 12/9 14:00 ET 결과, 25bp 인상(4.00~4.25%) 확률 약 95% · 3분기 생산성 +4.9%(2020년 이후 최고) · 단위노동비용 -2% · 노동소득분배율 52.7%(1947년 이후 최저) · NFIB 95.2(2년 최저) · 10년물 5.00% · 2년물 4.83% · DXY 104.73 · 원·달러 1,319.00 · WTI 82.28 · 금 3,783.90",
                "크립토: BTC 47,400 안팎(-0.2~-0.6%, 46,205~48,100) · ETH 1,431(-1.6%) · 공포탐욕 3 · 30일 IV 140 상회 · BTC 현물 ETF 12/7 +$2.139억(12/2 이후 첫 순유입) · ETH ETF -$3,360만(15거래일 연속) · 장기보유자 평균단가 약 $48,000 · 블랙록 등 9개사 포스트퀀텀 협의체",
                "일정: 12/10 04:00 FOMC · 06:15 브로드콤(AI 반도체 가이드 $217억, +236% YoY) · 07:30 엔비디아 10-Q · 22:30 미 CPI · 12/10 젠슨 황 하원 정보위 · 12/11 임시예산·나스닥100 명단 · 12/17 마이크론 · 12/21 앤트로픽 편입",
                "이미지: 데이터 카드 8장(1200×1600, 로컬 PIL, 수치·일정 직접 입력). AI 생성 0장, 실물 사진 0장(지수·가격 자료)",
            ],
            "tips": "수치는 2026년 12월 8일(현지) 정규장 종가와 12월 9일 오전(한국시간) 확인된 공개 보도를 기준으로 합니다. 일부 지표(VIX, 러셀2000, 10년물)는 매체별로 소수점 차이가 있어 대표값을 사용했습니다. FOMC 결과와 엔비디아 서류, 브로드콤 실적은 이 글 발행 시점에 아직 나오지 않았으며, 기대와 일정만 정리했습니다. 투자 권유가 아닌 정보 제공 목적의 글입니다.",
        },
        "en": {
            "title": "Chips fell for a fifth day while software rose 4% — the December 8 New York close",
            "summary": "US stocks rose on December 8 for the first time in three sessions: the S&P 500 gained 0.48% to 7,257.08, the Nasdaq 0.84% to 24,026.10 and the Dow 0.63% to 50,738.80. Breadth was poor, with 279 S&P 500 stocks down and 202 up. The gainers were Microsoft (+3.99%), IBM (+6.76%), Cisco (+5.76%) and cybersecurity names (SailPoint +11%, Okta +10%), while Nvidia fell another 0.77% for a fifth straight loss and the Philadelphia Semiconductor Index slipped 0.65%. All three catalysts land tonight: the Fed decision at 2 p.m. ET, Nvidia's extended 10-Q deadline at 5:30 p.m. ET and Broadcom's results after the close. Bitcoin traded near $47,400 with the Fear and Greed Index at 3.",
            "description": EN,
            "tasteReview": [
                "December 8 close: S&P 500 7,257.08 (+34.54, +0.48%); Nasdaq Composite 24,026.10 (+200.07, +0.84%); Dow 50,738.80 (+318.19, +0.63%); Russell 2000 2,716.49 (-8.77, -0.32%); SOX 8,933.82 (-58.02, -0.65%); Nasdaq-100 26,691.38 (+237.19, +0.90%); VIX 21.73 (-1.53, -6.58%)",
                "Breadth: 202 S&P 500 advancers against 279 decliners; Dow 20 up and 10 down; intraday range 7,205.03-7,269.51; 7.19% below the October 6 record of 7,818.93",
                "Movers up: MSFT +3.99% (15.8 index points), IBM +6.76%, CSCO +5.76%, SAIL +11% on a raised operating income outlook, OKTA +10%, CRWD +6%, PANW +5%, BUG ETF +5% to 6%, AMZN +1.63%, META +1.54%, AAPL +1.31%, SPCX +5.40%, ANT $116.80 (+0.97%), AVGO +0.59%, SK hynix ADR $127.72 (+2.45%)",
                "Movers down: NVDA $129.86 (-0.77%, fifth straight decline, -31.5% in a month), AMD -2.27%, MU $664.10 (-1.91%), GOOGL -1.11%, TSM -0.93%, TSLA $364.70 (-0.93%), SNDK -1.35%",
                "Nvidia: DOJ unsealed an indictment charging three defendants with diverting GPU servers to China, the first such prosecution; NYT reported on 12/8 that several Megaspeed executives had contact with China's MSS; Semafor reported on 12/7 that some directors prefer more time (Reuters could not verify); Citigroup cut its target to $190 from $240; the extended 10-Q deadline is 5:30 p.m. ET on 12/9",
                "Macro: FOMC decision 2 p.m. ET on 12/9 with a 25bp hike to 4.00-4.25% about 95% priced; Q3 productivity +4.9%, the fastest since 2020; unit labor costs -2%; labour share 52.7%, the lowest since 1947; NFIB 95.2, a two-year low; 10-year 5.00%, 2-year 4.83%, DXY 104.73, USD/KRW 1,319.00, WTI $82.28, gold $3,783.90",
                "Crypto: BTC near $47,400 (-0.2% to -0.6%, range $46,205-$48,100); ETH $1,431 (-1.6%); Fear and Greed 3; 30-day implied volatility above 140; spot bitcoin ETFs +$213.9M on 12/7, the first inflow since 12/2; spot ether ETFs -$33.6M for a 15th straight outflow; long-term holder cost basis about $48,000; nine firms including BlackRock formed a post-quantum funding group",
                "Calendar: 12/10 04:00 KST FOMC; 06:15 Broadcom (AI semiconductor guidance about $21.7B, +236% year over year); 07:30 Nvidia 10-Q; 22:30 US CPI; 12/10 Huang before House Intelligence; 12/11 funding deadline and Nasdaq-100 roster; 12/17 Micron; 12/21 Anthropic joins the Nasdaq-100",
                "Images: eight data cards (1200x1600) drawn locally with PIL; zero AI-generated images and zero product photos, since this is index and price data",
            ],
            "tips": "Figures are the December 8, 2026 regular-session closes and reporting published on the morning of December 9 in Seoul. Some readings (VIX, Russell 2000, the 10-year) differ slightly between outlets, so representative values are used. The Fed decision, Nvidia's filing and Broadcom's results had not been released when this was published; only expectations and the schedule are described. This is information, not investment advice.",
        },
        "ja": {
            "title": "半導体は5日続落、ソフトウェアは1日で4%高 — 12月8日ニューヨーク引け",
            "summary": "12月8日の米国株は3営業日ぶりに3指数がそろって上昇し、S&P500は0.48%高の7,257.08、ナスダックは0.84%高の24,026.10、ダウは0.63%高の50,738.80となった。ただし指数内の上昇は202銘柄、下落は279銘柄と幅は狭い。買われたのはマイクロソフト（+3.99%）、IBM（+6.76%）、シスコ（+5.76%）とサイバーセキュリティ（セールポイント+11%、オクタ+10%）で、エヌビディアは0.77%安と5営業日続落、フィラデルフィア半導体指数は0.65%安だった。今夜はFOMC（ET14時）、エヌビディアの10-Q延長期限（ET17時30分）、ブロードコム決算が重なる。ビットコインは4万7,400ドル前後、恐怖と貪欲指数は3。",
            "description": JA,
            "tasteReview": [
                "12/8終値: S&P500 7,257.08（+34.54、+0.48%）、ナスダック 24,026.10（+200.07、+0.84%）、ダウ 50,738.80（+318.19、+0.63%）、ラッセル2000 2,716.49（-8.77、-0.32%）、SOX 8,933.82（-58.02、-0.65%）、ナスダック100 26,691.38（+237.19、+0.90%）、VIX 21.73（-1.53、-6.58%）",
                "騰落: S&P500上昇202・下落279、ダウ20上昇10下落、日中7,205.03〜7,269.51、10月6日の最高値7,818.93比-7.19%",
                "上昇: MSFT +3.99%（指数寄与15.8pt）、IBM +6.76%、CSCO +5.76%、SAIL +11%（営業利益見通し引き上げ）、OKTA +10%、CRWD +6%、PANW +5%、BUG ETF +5〜6%、AMZN +1.63%、META +1.54%、AAPL +1.31%、SPCX +5.40%、ANT 116.80ドル（+0.97%）、AVGO +0.59%、SKハイニックスADR 127.72ドル（+2.45%）",
                "下落: NVDA 129.86ドル（-0.77%、5営業日続落、1か月-31.5%）、AMD -2.27%、MU 664.10ドル（-1.91%）、GOOGL -1.11%、TSM -0.93%、TSLA 364.70ドル（-0.93%）、SNDK -1.35%",
                "エヌビディア: 司法省がGPU搭載サーバーの中国迂回輸出で被告3人を起訴（初の刑事起訴）、NYTが12/8にメガスピード幹部と中国国家安全部の接触を報道、Semaforは12/7に取締役の一部が追加延期を望むと報道（ロイター未確認）、シティが目標を240→190ドルへ、10-Q延長期限は12/9 17:30 ET",
                "マクロ: FOMCは12/9 14:00 ET、0.25%利上げ（4.00〜4.25%）を約95%織り込み、Q3生産性+4.9%（2020年以来最高）、単位労働コスト-2%、労働分配率52.7%（1947年以来最低）、NFIB 95.2（2年ぶり低水準）、10年債5.00%、2年債4.83%、DXY 104.73、ウォン1,319.00、WTI 82.28ドル、金3,783.90ドル",
                "暗号資産: BTC 4万7,400ドル前後（-0.2〜-0.6%、4万6,205〜4万8,100ドル）、ETH 1,431ドル（-1.6%）、恐怖と貪欲3、30日IVは140超、現物BTC ETFは12/7に+2億1,390万ドル（12/2以来の純流入）、現物ETH ETFは-3,360万ドルで15営業日連続流出、長期保有者の平均取得単価は約4万8,000ドル、ブラックロックなど9社がポスト量子の支援団体を設立",
                "日程: 12/10 04:00 FOMC、06:15 ブロードコム（AI半導体ガイダンス約217億ドル、前年比+236%）、07:30 エヌビディア10-Q、22:30 米CPI、12/10 フアン氏が下院情報委、12/11 暫定予算・ナスダック100銘柄、12/17 マイクロン、12/21 アンソロピック採用",
                "画像: データカード8枚（1200×1600、ローカルPILで数値と日程を直接描画）。AI生成0枚、商品写真0枚（指数・価格資料のため）",
            ],
            "tips": "数値は2026年12月8日（現地）の通常取引終値と、12月9日朝（韓国時間）までに確認できた公開報道に基づきます。VIX、ラッセル2000、10年債などは媒体により小数の差があるため代表値を用いました。FOMC結果、エヌビディアの提出書類、ブロードコム決算は公開時点で未発表であり、日程と見通しのみを整理しています。投資勧誘ではなく情報提供が目的です。",
        },
        "zh": {
            "title": "芯片连跌五日，软件一天涨4% — 12月8日纽约收盘",
            "summary": "12月8日美股三周来首次三大指数同步收涨：标普500涨0.48%至7,257.08，纳指涨0.84%至24,026.10，道指涨0.63%至50,738.80。但涨跌面很窄，标普500内上涨202只、下跌279只。领涨的是微软（+3.99%）、IBM（+6.76%）、思科（+5.76%）与网络安全股（SailPoint +11%、Okta +10%），英伟达再跌0.77%连续五日下跌，费城半导体指数跌0.65%。今晚三件事集中：美联储决议（美东14:00）、英伟达10-Q延期截止（美东17:30）、博通财报。比特币约47,400美元，恐惧与贪婪指数为3。",
            "description": ZH,
            "tasteReview": [
                "12/8收盘：标普500 7,257.08（+34.54，+0.48%）；纳指 24,026.10（+200.07，+0.84%）；道指 50,738.80（+318.19，+0.63%）；罗素2000 2,716.49（-8.77，-0.32%）；SOX 8,933.82（-58.02，-0.65%）；纳斯达克100 26,691.38（+237.19，+0.90%）；VIX 21.73（-1.53，-6.58%）",
                "涨跌面：标普500上涨202只、下跌279只；道指20涨10跌；盘中7,205.03—7,269.51；较10月6日历史高点7,818.93低7.19%",
                "上涨：MSFT +3.99%（贡献指数15.8点）、IBM +6.76%、CSCO +5.76%、SAIL +11%（上调营业利润指引）、OKTA +10%、CRWD +6%、PANW +5%、BUG ETF +5%至6%、AMZN +1.63%、META +1.54%、AAPL +1.31%、SPCX +5.40%、ANT 116.80美元（+0.97%）、AVGO +0.59%、SK海力士ADR 127.72美元（+2.45%）",
                "下跌：NVDA 129.86美元（-0.77%，连续五个交易日，一个月-31.5%）、AMD -2.27%、MU 664.10美元（-1.91%）、GOOGL -1.11%、TSM -0.93%、TSLA 364.70美元（-0.93%）、SNDK -1.35%",
                "英伟达：司法部起诉三名被告将GPU服务器转运中国，为此类首例刑事起诉；《纽约时报》12/8报道Megaspeed多名高管与中国国安部有接触；Semafor 12/7报道部分董事倾向再延期（路透未能核实）；花旗将目标价从240美元下调至190美元；10-Q延期截止12/9 17:30 ET",
                "宏观：FOMC于12/9 14:00 ET公布，加息25个基点至4.00—4.25%概率约95%；三季度生产率+4.9%（2020年以来最快）；单位劳动力成本-2%；劳动收入份额52.7%（1947年以来最低）；NFIB 95.2（两年低点）；10年期5.00%、2年期4.83%、美元指数104.73、韩元1,319.00、WTI 82.28美元、黄金3,783.90美元",
                "加密：BTC约47,400美元（-0.2%至-0.6%，区间46,205—48,100）；ETH 1,431美元（-1.6%）；恐惧与贪婪3；30日隐含波动率超140；现货比特币ETF 12/7净流入2.139亿美元（12/2以来首次）；现货以太坊ETF流出3,360万美元，连续15个交易日；长期持有者平均成本约48,000美元；贝莱德等九家公司成立后量子资助联盟",
                "日程：12/10 04:00 FOMC；06:15 博通（AI半导体指引约217亿美元，同比+236%）；07:30 英伟达10-Q；22:30 美国CPI；12/10 黄仁勋出席众议院情报委员会；12/11 临时预算与纳斯达克100名单；12/17 美光；12/21 Anthropic纳入纳斯达克100",
                "图片：8张数据卡（1200×1600，本地PIL直接绘制数据与日程）。零AI生成图，零产品照片（指数与价格资料）",
            ],
            "tips": "数据基于2026年12月8日（当地）常规交易收盘及截至12月9日上午（韩国时间）确认的公开报道。VIX、罗素2000、10年期收益率等各媒体小数略有差异，采用代表性数值。美联储决议、英伟达申报文件与博通财报在本文发布时尚未公布，仅整理预期与日程。本文为信息提供，不构成投资建议。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
