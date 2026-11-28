#!/usr/bin/env python3
"""트랙1 — 2026-11-29(일) 추수감사절·블프 주간 미국 증시 결산 & 12월 첫째 주 전망 (4개국어).

실측 근거 (2026-11-29 08:20~08:35 KST 수집)
 - 11/27(금) 종가: 다우 50,774.94(+591.99, +1.18%), S&P 500 7,297.49(+114.71, +1.60%),
   나스닥 24,129.50(+543.70, +2.31%), 러셀2000 2,750.30(+46.24, +1.71%),
   나스닥100 26,726.39(+2.61%) — CNBC·Reuters·CappNotes(11/27)
 - 주간: S&P +5.6%(2025-04 이후 최대), 나스닥 +6.68%, 다우 +5.46%(2022-10 이후 최대)
   11월(11/30 하루 남김): S&P -3.7%, 나스닥 -5.1%, 10/6 사상최고 7,818.93 대비 -6.67%
 - 반도체: 필반도체 9,186.71(+4.69%), SNDK 85.36(+15.96%), MU 646.95(+7.60%, 시총 +517억 달러),
   MRVL +7.34%, AMD 424.54(+4.56%), AVGO +3.82%, NVDA 150.49(+0.80%)
 - 앤트로픽(ANT): 공모가 83달러(11/18, 9.8억 주·813억 달러) → 11/19 시초 111.50·종가 97.17 →
   11/24 81.91 → 11/25 장중 73.85·종가 82.79 → 11/27 91.88(+10.98%), 주간 +3.3%
 - MSCI(11/19 공지): MSCI Global Standard 대형주 편입, 11/30 종가 기준 리밸런싱·12/1 효력,
   FIF 0.13, 지수 반영 시총 약 958억 달러(97.17달러 기준), 발행주식 75억8,366만 주
   Russell US 12/14, FTSE Global 12/21, IPO 보호예수 약 2.99억 주 12/16 해제 — EBC 리서치(11/24)
 - 일정: 11/30 시카고 PMI(예상 54.6), 12/1 ISM 제조업 55.0(전 55.5)·JOLTS 746만,
   12/2 ADP 8만, 12/3 ISM 서비스 54.5, 12/4 비농업 9만·실업률 4.1%, 12/8~9 FOMC(결정 12/9 14:00 ET),
   12/10 11월 CPI — BLS·Kiplinger·Helious 캘린더
 - 매크로: 10월 PCE 3.8%·근원 3.3%, 3Q GDP 4.3%, 10Y 4.91%·2Y 4.63%, 금 3,628달러(+2.6%),
   은 43.23달러(+7.9%), 브렌트 주간 +약 2% — CME FedWatch 12월 25bp 인상 확률 99.4%(11/26)
 - 비트코인: 59,402달러(11/29 08:30 KST, 24h -0.62%), ETH 1,647.01(-0.64%), SOL 70.62(-1.08%),
   XRP 0.9390(-0.70%), 공포탐욕 10, 11/28 범위 58,906~60,164·주간 -1.23% — CoinGecko·Yahoo·Alternative.me
 - 이미지: 실측 데이터 카드 6장(1200×1600), AI 생성 0장
"""
from brand_bf_common import publish

SLUG = "thanksgiving-week-wrap-2026-11-28-anthropic-msci-december-first-week"
C = "/images/products/mk-1129-cover.jpg"
G1 = "/images/products/mk-1129-week.jpg"
G2 = "/images/products/mk-1129-chips.jpg"
G3 = "/images/products/mk-1129-ant.jpg"
G4 = "/images/products/mk-1129-week2.jpg"
G5 = "/images/products/mk-1129-btc.jpg"

KO = """추수감사절과 블랙프라이데이가 끼어 있던 한 주였다. 휴장 전 사흘 동안 AI·반도체주가 무너지고, 반나절 장에서 다시 사들인 한 주. 결과만 보면 좋다. S&P 500은 한 주에 5.6% 올라 2025년 4월 이후 가장 좋은 주를 보냈고, 다우는 5.46% 올라 2022년 10월 이후 최대 상승률을 남겼다. 그런데 이 반등은 한 달을 구하지는 못했다. 11월 마지막 거래일을 하루 남긴 시점에서 S&P 500은 이번 달 3.7% 내렸고 나스닥은 5.1% 빠졌다.

1. 마감 숫자
11월 27일(금) 미국 증시는 반나절 장을 쓰고 오후 1시(ET)에 문을 닫았다. 다우존스 산업평균은 591.99포인트(1.18%) 오른 50,774.94, S&P 500은 114.71포인트(1.60%) 오른 7,297.49, 나스닥 종합은 543.70포인트(2.31%) 오른 24,129.50에 마감했다. 러셀 2000은 46.24포인트(1.71%) 오른 2,750.30, 나스닥100은 2.61% 올랐다.
거래량은 109억 7,000만 주였다. 공포지수(VIX)는 25.13으로 내려 한 주 동안 30% 빠졌다. 한 주 전 금요일 35.89까지 올랐던 지수다. 11월 30일(월) 정규장이 돌아오고, 그날이 11월의 마지막 거래일이다.

2. 한 주는 최고, 한 달은 최악
주간 성적은 S&P 500 5.6%, 나스닥 6.68%, 다우 5.46%다. S&P는 2025년 4월 이후, 나스닥과 다우는 이번 가을 변동성 장에서 가장 좋은 한 주였다. 반대로 11월 전체는 S&P 500 -3.7%, 나스닥 -5.1%다.
S&P 500은 10월 6일 사상 최고치(7,818.93)보다 6.67% 낮은 자리에 있다. 조정 기준인 10%에는 못 미쳤지만 11월 한 달 지수가 한 주에 5~7%씩 움직인 달이었다.
이 흐름을 만든 것은 세 가지다. AI 설비투자 자금을 빚으로 조달하는 비용이 뛰었고, 10월 개인소비지출(PCE) 물가가 3.8%로 예상을 웃돌면서 12월 금리 인상이 기정사실로 굳었고, 중간선거 이후 AI 규제 강화 우려가 커졌다.

3. 반등을 끌어올린 것은 메모리였다
금요일 상승의 중심에는 이번 달 가장 많이 밀렸던 종목들이 있었다. 필라델피아 반도체지수는 4.69% 오른 9,186.71에 마감했다. 샌디스크는 15.96% 오른 85.36달러로 S&P 500 상승률 1위였고, 마이크론은 7.60% 오른 646.95달러로 하루에 시가총액 517억 달러를 되찾았다. 마벨은 7.34%, AMD는 4.56% 오른 424.54달러, 브로드컴은 3.82% 올랐다.
엔비디아는 장중 약세를 이어가다 막판에 0.80% 상승으로 마감한 150.49달러였다. 대형주 중에서는 테슬라가 5.22% 오른 400.00달러, 아마존이 4.0% 오른 254.12달러였다.
매수 이유는 실적이 아니라 가격이었다. 해리스파이낸셜의 제이미 콕스는 "시장이 너무 과매도돼 반등이 불가피했다"고 말했다. 모건스탠리 인베스트먼트 매니지먼트의 앤드루 슬리먼은 빠른 자금이 기술주에서 레버리지를 줄인 만큼 다음 주까지 추격 매수가 이어질 수 있다고 봤다. 반대로 AI 설비투자와 부채 조달을 걱정하는 쪽은 이번 반등을 되돌림으로 읽는다.

4. 앤트로픽, 12월 1일 지수에 들어간다
이번 주 개별 종목에서 가장 화제였던 것은 앤트로픽(나스닥: ANT)이다. 11월 18일 공모가를 주당 83달러로 확정해 9억 8,000만 주, 813억 달러를 조달한 사상 최대 IPO다. 19일 나스닥에서 111.50달러에 시초가를 형성해 첫날을 97.17달러에 마감했다.
이후 흔들렸다. 24일에는 81.91달러로 공모가 아래에서 끝났고, 25일 장중 73.85달러까지 밀렸다. 주관사가 초과배정(그린슈즈) 옵션을 너무 일찍 소진해 하락을 방어하지 못했다는 지적이 나왔다. 금요일 AI주가 반등하면서 10.98% 오른 91.88달러로 마감했고, 주간으로는 3.3% 올랐다. 다만 첫날 시초가 111.50달러와 첫 종가 97.17달러는 아직 넘지 못했다.
일정이 하나 더 남아 있다. MSCI는 11월 19일 공지에서 앤트로픽을 MSCI 글로벌 스탠다드 지수의 대형주 구간에 편입한다고 밝혔다. 리밸런싱은 11월 30일 종가 기준으로 이뤄지고 효력은 12월 1일에 발생한다. 외국인 편입비율(FIF)은 0.13, 지수에 반영되는 시가총액은 97.17달러 기준 약 958억 달러다. 이어 러셀 US 지수 12월 14일, FTSE 글로벌 지수 12월 21일 편입이 예정돼 있고, 12월 16일에는 IPO 보호예수 약 2억 9,900만 주가 풀린다.
지수 편입은 수급 이벤트다. 지수를 따라가는 펀드는 편입일에 맞춰 기계적으로 사야 하고, 반대로 보호예수 해제는 물량 부담이다. 12월 앤트로픽 주가가 이 두 힘 사이에서 움직일 가능성이 크다.

5. 12월 첫째 주, 9일이 관문이다
다음 주 일정은 빽빽하다. 11월 30일(월)에는 시카고 PMI가 나오고 11월이 끝난다. 12월 1일(화)에는 ISM 제조업지수(예상 55.0, 전월 55.5)와 JOLTS 구인건수(746만 건 예상), 2일에는 ADP 민간고용(8만 명 예상), 3일에는 ISM 서비스업지수(54.5 예상), 4일에는 11월 고용보고서(비농업 9만 명, 실업률 4.1% 예상)가 나온다.
최대 관문은 12월 8~9일 연방공개시장위원회(FOMC)다. 금리 결정은 한국 시간 12월 10일 새벽 3시(미 동부 9일 오후 2시)에 발표된다. CME 페드워치의 12월 25bp 인상 확률은 11월 26일 기준 99.4%다. 인상이 이뤄지면 기준금리는 4.00~4.25%가 된다. 12월 10일에는 11월 소비자물가지수(CPI)까지 기다린다.
실적 쪽에서는 12월 9일 브로드컴, 17일 마이크론이 AI 설비투자 사이클에 대한 답을 준다. 시장이 던지는 질문은 하나로 모인다. 금리를 올리는 국면에서 AI 지출은 계속 늘어날 수 있는가.

6. 매크로는 여전히 무겁다
금리는 부담이다. 미국 10년물 국채 금리는 4.91%, 2년물은 4.63%다. 10월 PCE 물가는 3.8%, 근원은 3.3%로 예상을 웃돌았고, 3분기 국내총생산(GDP) 성장률은 4.3%로 잠정치보다 높았다. 물가가 안 잡히는데 경기가 좋으면, 중앙은행이 금리를 내릴 명분은 없다.
원자재는 반대로 움직였다. 금 선물은 2.6% 오른 온스당 3,628달러, 은은 7.9% 오른 43.23달러였다. 브렌트유는 이란계 후티의 사우디 에너지시설 공격으로 이번 주 2%가량 올랐고, 금요일 장중에는 2% 넘게 빠졌다.
한국도 같은 방향이다. 한국은행은 11월 26일 기준금리를 3.00%에서 3.25%로 올렸고, 코스피는 그날 4,711.21에 마감했다. 11월 30일 한국장은 미국 지수의 주간 상승을 얼마나 반영할지가 첫 관심사다.

7. 주말 비트코인은 5만 9천 달러
비트코인은 한국 시간 11월 29일 오전 8시 30분 기준 59,402달러에 거래됐다. 24시간 동안 0.62% 내렸고, 주간으로는 1.23% 빠졌다. 11월 28일 하루 범위는 58,906~60,164달러였다.
이더리움은 1,647.01달러(-0.64%), 솔라나는 70.62달러(-1.08%), 리플은 0.9390달러(-0.70%)다. 공포·탐욕 지수는 10으로 '극단적 공포' 구간이다. 11월 수익률은 약 -20%, 미국 현물 비트코인 ETF에서는 11월 25일까지 53억 9,000만 달러가 빠져나갔다.
주식이 반등한 주에 비트코인은 반등하지 못했다. 금리 인상 기대가 굳어진 국면에서 위험자산 안에서도 자금이 갈렸다는 뜻이다. 58,525달러의 일봉 종가가 지켜지는지가 다음 변수로 꼽힌다.

8. 다음 주에 볼 것
11월 30일은 정규장이 돌아오는 날이자 11월의 마지막 거래일이다. 월말 리밸런싱과 MSCI 리뷰 물량이 겹치면서 지수보다 종목 장세가 될 가능성이 있다. 앤트로픽 편입이 대표적이다.
그 다음은 12월 9일 FOMC다. 금리를 올리면 성장주 밸류에이션은 다시 압박을 받는다. 그런데 시장은 이미 99% 확률로 인상을 반영하고 있다. 관건은 결정 자체가 아니라, 내년 인상 경로를 어떻게 말하느냐다.
주말 반등은 답이 아니라 되돌림이었다. 11월에 5~7%씩 움직인 지수가 12월 첫 주에 같은 변동성을 반복할지, 아니면 방향을 잡을지는 9일 이후에 드러난다.

한 줄 정리
추수감사절 주간 미국 증시는 S&P 500 5.6%, 나스닥 6.68%, 다우 5.46% 올라 2022년 이후 최고의 한 주를 보냈지만, 11월 전체로는 S&P 500 -3.7%, 나스닥 -5.1%다. 반등은 메모리 반도체가 이끌었고, 앤트로픽은 12월 1일 MSCI 편입을 앞두고 91.88달러로 공모가를 웃돌았다. 12월 첫째 주의 관문은 9일 FOMC와 4일 고용보고서다."""

EN = """It was a week split by Thanksgiving and Black Friday. Three sessions of selling in AI and chip stocks, then a half-day session where investors bought them back. The scoreboard looks good: the S&P 500 rose 5.6% for its best week since April 2025, and the Dow gained 5.46% for its best since October 2022. The bounce did not save the month. With one session left, the S&P 500 is down 3.7% in November and the Nasdaq 5.1%.

1. The closing numbers
U.S. markets closed early at 1 p.m. ET on Friday, 27 November. The Dow finished at 50,774.94, up 591.99 points (1.18%), the S&P 500 at 7,297.49, up 114.71 points (1.60%), and the Nasdaq Composite at 24,129.50, up 543.70 points (2.31%). The Russell 2000 added 46.24 points (1.71%) to 2,750.30 and the Nasdaq-100 rose 2.61%.
Volume was 10.97 billion shares. The VIX fell to 25.13, down 30% on the week from 35.89 the previous Friday. Regular trading returns on Monday, 30 November, the last session of the month.

2. Best week, worst month
For the week the S&P 500 gained 5.6%, the Nasdaq 6.68% and the Dow 5.46%. For November the S&P 500 is down 3.7% and the Nasdaq 5.1%.
The S&P 500 sits 6.67% below its record close of 7,818.93 on 6 October. That is short of the 10% often called a correction, but the index moved 5-7% in a single week during November.
Three forces drove it: the rising cost of funding AI capital spending with debt, an October PCE inflation reading of 3.8% that locked in a December rate hike, and worries about tighter AI regulation after the midterms.

3. Memory chips led the bounce
The Philadelphia Semiconductor Index rose 4.69% to 9,186.71. Sandisk jumped 15.96% to $85.36, the best performer in the S&P 500. Micron gained 7.60% to $646.95, adding $51.7 billion of market value in a day. Marvell rose 7.34%, AMD 4.56% to $424.54 and Broadcom 3.82%.
Nvidia traded weak all session and still closed 0.80% higher at $150.49. Among megacaps, Tesla rose 5.22% to $400.00 and Amazon 4.0% to $254.12.
The buying was about price, not results. "The market is so oversold that a bounce was inevitable," said Jamie Cox of Harris Financial Group. Andrew Slimmon of Morgan Stanley Investment Management said fast money had deleveraged out of tech and could chase back in. Bears read the move as a retracement inside the AI cost story.

4. Anthropic joins the index on 1 December
The week's most watched single name was Anthropic (Nasdaq: ANT). It priced at $83 a share on 18 November, selling 980 million shares to raise $81.3 billion, the largest IPO on record. It opened at $111.50 on the 19th and closed its first day at $97.17.
Then it wobbled: $81.91 on the 24th, below the offer price, and as low as $73.85 on the 25th before closing at $82.79. Investors blamed bankers for exhausting the greenshoe too early. Friday brought a reversal, with the stock up 10.98% at $91.88, 3.3% higher on the week, still below its $111.50 open and $97.17 first close.
One more date matters. MSCI said on 19 November that it will add Anthropic to the large-cap segment of the MSCI Global Standard Indexes, implemented at the close of 30 November and effective 1 December. The foreign inclusion factor is 0.13, putting its index market capitalisation at about $95.8 billion at $97.17. Russell US follows on 14 December and FTSE Global on 21 December, and about 299 million IPO shares come off lock-up on 16 December.
Index inclusion is a flow event: tracker funds must buy on the effective date, while the lock-up expiry adds supply. December trading in ANT will sit between those two forces.

5. The first week of December: 9 December is the gate
The calendar is dense. Monday 30 November brings the Chicago PMI and the end of the month. Tuesday 1 December has ISM manufacturing (55.0 expected, 55.5 prior) and JOLTS openings (7.46 million expected). Wednesday brings ADP private payrolls (80,000 expected), Thursday ISM services (54.5 expected) and Friday the November jobs report (90,000 expected, unemployment 4.1%).
The main gate is the FOMC on 8-9 December, with the decision at 2 p.m. ET on the 9th, which is 3 a.m. KST on the 10th. CME FedWatch put the probability of a 25 basis point hike at 99.4% as of 26 November, which would take the funds rate to 4.00-4.25%. November CPI follows on 10 December.
On earnings, Broadcom reports on 9 December and Micron on the 17th, both answering the AI capital spending question. The market is asking one thing: can AI spending keep rising while rates go up.

6. Macro stays heavy
Treasuries remain the pressure point at 4.91% on the 10-year and 4.63% on the two-year. October PCE inflation was 3.8% with a 3.3% core, and third-quarter GDP growth was revised up to 4.3%. Inflation is not contained while growth is strong, which leaves little reason to cut.
Commodities moved the other way. Gold futures rose 2.6% to $3,628 an ounce and silver 7.9% to $43.23. Brent gained about 2% on the week after Houthi attacks on Saudi energy infrastructure and fell more than 2% during Friday's session.
Korea is on the same path: the Bank of Korea raised its policy rate to 3.25% on 26 November and the KOSPI closed at 4,711.21 that day. On Monday, Korean traders will ask how much of the U.S. weekly rally to price in.

7. Bitcoin spent the weekend below $60,000
Bitcoin traded at $59,402 at 08:30 KST on 29 November, down 0.62% in 24 hours and 1.23% on the week, with a 28 November range of $58,906 to $60,164.
Ether was $1,647.01 (-0.64%), Solana $70.62 (-1.08%) and XRP $0.9390 (-0.70%). The Fear and Greed Index reads 10, extreme fear. Bitcoin is down about 20% in November and U.S. spot ETFs had seen $5.39 billion of outflows through 25 November.
Stocks rallied this week; bitcoin did not. With a rate hike priced in, money is being sorted inside risk assets too. The daily close at $58,525 is the level traders are watching.

8. What to watch
Monday 30 November brings regular hours and month-end rebalancing alongside the MSCI review, which favours single stocks over indexes. Anthropic's inclusion is the clearest example.
Then comes the FOMC on 9 December. A hike presses growth valuations again, but markets already price a 99% chance. What matters is not the decision but the path described for next year.
The weekend bounce was a retracement, not an answer. Whether the 5-7% weekly swings of November repeat in December will be visible after the 9th.

One line
U.S. stocks gained 5.6% on the S&P 500, 6.68% on the Nasdaq and 5.46% on the Dow for their best week since 2022, while November still shows the S&P 500 down 3.7% and the Nasdaq down 5.1%. Memory chips led the bounce and Anthropic closed at $91.88, above its IPO price, ahead of its MSCI inclusion on 1 December. The first week of December turns on the 4th's jobs report and the 9th's FOMC."""

JA = """感謝祭とブラックフライデーに挟まれた一週間だった。休場前の三日間でAI・半導体株が売られ、半日取引で買い戻された。結果だけを見れば良い。S&P500は週間5.6%高で2025年4月以来の上昇率、ダウは5.46%高で2022年10月以来の上昇率となった。ただしこの反発は月を救わなかった。11月最後の取引日を一日残して、S&P500は11月に3.7%安、ナスダックは5.1%安である。

1. 終値
11月27日（金）の米国株は東部時間13時の半日取引で終了した。ダウは591.99ポイント（1.18%）高の50,774.94、S&P500は114.71ポイント（1.60%）高の7,297.49、ナスダック総合は543.70ポイント（2.31%）高の24,129.50。ラッセル2000は46.24ポイント（1.71%）高の2,750.30、ナスダック100は2.61%高だった。
出来高は109億7,000万株。VIXは25.13へ下落し、週間で30%下がった。前週金曜は35.89だった。30日（月）に通常取引が戻り、その日が11月最後の取引日となる。

2. 週は最高、月は最悪
週間ではS&P500が5.6%、ナスダックが6.68%、ダウが5.46%上昇した。一方11月はS&P500が3.7%安、ナスダックが5.1%安。
S&P500は10月6日の最高値7,818.93を6.67%下回る。調整局面と呼ばれる10%には届かないが、11月は週に5〜7%動く月だった。
背景は三つ。AI設備投資を負債で調達するコストの上昇、10月PCEが3.8%と予想を上回り12月利上げが固まったこと、中間選挙後のAI規制強化懸念だ。

3. 反発を牽引したのはメモリー
フィラデルフィア半導体指数は4.69%高の9,186.71。サンディスクは15.96%高の85.36ドルでS&P500の上昇率首位、マイクロンは7.60%高の646.95ドルで時価総額を一日で517億ドル戻した。マーベル7.34%、AMD 4.56%高の424.54ドル、ブロードコム3.82%高。
エヌビディアは終日軟調だったが終盤に0.80%高の150.49ドルで引けた。テスラ5.22%高の400.00ドル、アマゾン4.0%高の254.12ドル。
買いの理由は業績ではなく価格だった。ハリス・ファイナンシャルのジェイミー・コックスは「売られすぎで反発は不可避だった」と述べた。

4. アンソロピック、12月1日に指数へ
今週最も注目されたのはアンソロピック（NASDAQ: ANT）。11月18日に公開価格83ドルで9億8,000万株を売り出し813億ドルを調達、史上最大のIPOとなった。19日は111.50ドルで寄り付き、初日は97.17ドルで引けた。
その後は不安定だった。24日は公開価格を下回る81.91ドル、25日は一時73.85ドルまで下落し82.79ドルで引けた。金曜日にAI株が反発し10.98%高の91.88ドル、週間では3.3%高となった。ただ初値111.50ドルと初日終値97.17ドルはまだ超えていない。
MSCIは11月19日、アンソロピックをMSCIグローバル・スタンダード指数の大型株に採用すると発表した。11月30日終値でリバランスし、12月1日に発効する。外国籍投資家の組み入れ比率（FIF）は0.13、指数上の時価総額は97.17ドル基準で約958億ドル。続いてラッセルUSが12月14日、FTSEグローバルが12月21日、12月16日にはIPOのロックアップ約2億9,900万株が解除される。
指数採用は資金フローのイベントだ。追随ファンドは発効日に買う必要があり、ロックアップ解除は需給の重しになる。

5. 12月第一週、9日が関門
11月30日はシカゴPMIと月末。12月1日はISM製造業（予想55.0、前回55.5）とJOLTS（746万件予想）、2日はADP（8万人予想）、3日はISMサービス（54.5予想）、4日は11月雇用統計（非農業9万人、失業率4.1%予想）。
最大の関門は12月8〜9日のFOMCで、決定は韓国時間10日午前3時（米東部9日午後2時）。CMEフェドウォッチの12月25bp利上げ確率は11月26日時点で99.4%、実施なら政策金利は4.00〜4.25%となる。12月10日には11月CPIが続く。
決算では12月9日のブロードコム、17日のマイクロンがAI設備投資の答えを出す。

6. マクロは重いまま
10年債利回り4.91%、2年債4.63%。10月PCEは3.8%（コア3.3%）、7〜9月期GDPは4.3%へ上方修正。物価が収まらず景気が強い状況で利下げの理由はない。
商品は逆方向。金先物は2.6%高の3,628ドル、銀は7.9%高の43.23ドル。ブレントはフーシー派のサウジ攻撃で週間約2%上昇し、金曜は2%超下落した。
韓国も同じ方向で、韓国銀行は11月26日に政策金利を3.25%へ引き上げ、コスピは4,711.21で引けた。

7. 週末のビットコインは5万9,000ドル台
ビットコインは11月29日08:30 KST時点で59,402ドル。24時間で0.62%安、週間1.23%安。28日の値幅は58,906〜60,164ドル。
イーサリアム1,647.01ドル（-0.64%）、ソラナ70.62ドル（-1.08%）、リップル0.9390ドル（-0.70%）。恐怖・強欲指数は10で「極度の恐怖」。11月は約20%安、米国現物ETFからは11月25日までに53億9,000万ドルが流出した。
株が反発した週にビットコインは反発しなかった。利上げ織り込みの中で、リスク資産内でも資金が選別されている。58,525ドルの日足終値が次の分岐点とされる。

8. 来週見るもの
30日は通常取引の再開と月末。リバランスとMSCIレビューが重なり、指数より個別株が動きやすい。アンソロピックの採用が代表例だ。
次は12月9日のFOMC。利上げはグロース株のバリュエーションを再び押すが、市場はすでに99%を織り込む。焦点は決定ではなく来年の経路だ。
週末の反発は答えではなく戻りだった。11月に5〜7%動いた指数が12月第一週に同じ変動を繰り返すかは9日以降に見えてくる。

一言まとめ
感謝祭週の米国株はS&P500 5.6%、ナスダック6.68%、ダウ5.46%高で2022年以来の上昇となったが、11月はS&P500 3.7%安、ナスダック5.1%安。反発はメモリーが主導し、アンソロピックは12月1日のMSCI採用を前に91.88ドルで公開価格を上回った。12月第一週の関門は4日の雇用統計と9日のFOMCだ。"""

ZH = """这一周围绕感恩节和黑色星期五展开。假期前三个交易日AI与半导体股被抛售，半日交易中又被买回。从结果看不错：标普500一周上涨5.6%，为2025年4月以来最佳；道指上涨5.46%，为2022年10月以来最佳。但反弹没能救回整月。11月只剩一个交易日，标普500本月下跌3.7%，纳指下跌5.1%。

1. 收盘数字
11月27日（周五）美股于美东时间13点提前收盘。道指涨591.99点（1.18%）报50,774.94，标普500涨114.71点（1.60%）报7,297.49，纳指涨543.70点（2.31%）报24,129.50。罗素2000涨46.24点（1.71%）报2,750.30，纳指100涨2.61%。
成交量为109.7亿股。VIX跌至25.13，一周下跌30%，前一周周五为35.89。11月30日（周一）恢复常规交易，也是11月最后一个交易日。

2. 一周最佳，一月最差
周线上标普500涨5.6%、纳指涨6.68%、道指涨5.46%。但11月标普500下跌3.7%、纳指下跌5.1%。
标普500较10月6日历史高点7,818.93低6.67%，未达到通常所说的10%调整，但11月单周波动达5%至7%。
三个原因：以债务为AI资本开支融资的成本上升；10月PCE通胀3.8%高于预期，使12月加息几乎确定；中期选举后对AI监管加强的担忧。

3. 领涨的是存储芯片
费城半导体指数涨4.69%报9,186.71。闪迪涨15.96%报85.36美元，为标普500涨幅第一；美光涨7.60%报646.95美元，一日市值增加517亿美元。迈威尔涨7.34%，AMD涨4.56%报424.54美元，博通涨3.82%。
英伟达全天偏弱，尾盘收涨0.80%报150.49美元。特斯拉涨5.22%报400.00美元，亚马逊涨4.0%报254.12美元。

4. Anthropic于12月1日纳入指数
本周最受关注的个股是Anthropic（纳斯达克：ANT）。11月18日以每股83美元定价，发行9.8亿股募资813亿美元，为史上最大IPO。19日开盘111.50美元，首日收于97.17美元。
随后走弱：24日收于81.91美元跌破发行价，25日盘中低至73.85美元，收于82.79美元。周五AI股反弹，该股涨10.98%报91.88美元，一周涨3.3%，但仍低于首日开盘111.50美元和首日收盘97.17美元。
MSCI于11月19日宣布将其纳入MSCI全球标准指数大盘股，以11月30日收盘价再平衡，12月1日生效。外资纳入因子（FIF）为0.13，按97.17美元计算的指数市值约958亿美元。随后罗素美国指数于12月14日、富时全球指数于12月21日纳入，12月16日另有约2.99亿股IPO锁定期解禁。
指数纳入是资金流事件：跟踪基金必须在生效日买入，而解禁增加供给。

5. 12月第一周，9日是关口
11月30日有芝加哥PMI和月末；12月1日ISM制造业（预期55.0，前值55.5）与JOLTS（预期746万）；2日ADP（预期8万）；3日ISM服务业（预期54.5）；4日11月非农（预期9万，失业率4.1%）。
最大关口是12月8至9日FOMC，决议于韩国时间10日凌晨3点（美东9日14点）公布。CME联邦基金利率期货显示12月加息25个基点概率为99.4%（11月26日），实施后利率为4.00%至4.25%。12月10日还有11月CPI。
财报方面，12月9日博通、17日美光将回答AI资本开支的问题。

6. 宏观仍然沉重
10年期美债收益率4.91%，2年期4.63%。10月PCE为3.8%（核心3.3%），三季度GDP上修至4.3%。通胀未降而增长强劲，降息缺乏理由。
商品反向：黄金期货涨2.6%至3,628美元，白银涨7.9%至43.23美元。布伦特一周涨约2%，周五盘中跌超2%。
韩国同步收紧：韩国银行11月26日将基准利率上调至3.25%，KOSPI当日收于4,711.21。

7. 周末比特币在5.9万美元
比特币11月29日08:30 KST报59,402美元，24小时跌0.62%，一周跌1.23%，28日区间58,906至60,164美元。
以太坊1,647.01美元（-0.64%）、索拉纳70.62美元（-1.08%）、瑞波0.9390美元（-0.70%）。恐慌与贪婪指数为10，处于极度恐慌。11月下跌约20%，美国现货ETF截至11月25日流出53.9亿美元。
股票反弹的这周比特币没有反弹。在加息预期固化的情况下，风险资产内部也在分化。日线收盘58,525美元是下一个观察点。

8. 下周关注
11月30日恢复常规交易并结束11月，月末再平衡与MSCI调整叠加，个股比指数更活跃。随后是12月9日FOMC，市场已计入99%的加息概率，关键在于明年的路径表述。
周末的反弹不是答案，而是回补。11月每周5%至7%的波动是否在12月第一周重现，9日之后才会显现。

一句话总结
感恩节周标普500涨5.6%、纳指涨6.68%、道指涨5.46%，为2022年以来最佳一周，但11月标普500仍跌3.7%、纳指跌5.1%。存储芯片领涨，Anthropic在12月1日纳入MSCI前收于91.88美元、高于发行价。12月第一周的关键是4日就业报告与9日FOMC。"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "report",
    "store": "K-Trend Market",
    "priceKrw": 0,
    "releaseDate": "2026-11-29",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5],
    "affiliateUrl": "https://stock.naver.com/",
    "affiliatePlatform": "Coupang",
    "i18n": {
        "ko": {
            "title": "주간 +5.6%의 반등, 그래도 11월은 -3.7%… 12월 1일 앤트로픽 MSCI 편입과 9일 FOMC",
            "summary": "추수감사절·블프 주간 미국 증시는 S&P 500 +5.6%·나스닥 +6.68%·다우 +5.46%로 2022년 이후 최고의 한 주를 보냈지만 11월 전체로는 S&P -3.7%, 나스닥 -5.1%다. 11/27 종가(다우 50,774.94, S&P 7,297.49, 나스닥 24,129.50)와 반도체 반등(SNDK +15.96%, MU +7.60%), 12/1 앤트로픽 MSCI 편입(FIF 0.13·약 958억 달러), 12월 첫째 주 일정(12/4 고용보고서·12/9 FOMC, 금리 인상 확률 99.4%), 주말 비트코인 59,402달러를 정리했습니다.",
            "description": KO,
            "tasteReview": [
                "11/27 종가: 다우 50,774.94(+1.18%) · S&P 500 7,297.49(+1.60%) · 나스닥 24,129.50(+2.31%) · 러셀2000 2,750.30(+1.71%) · 나스닥100 +2.61%",
                "주간: S&P +5.6%(2025-04 이후 최대) · 나스닥 +6.68% · 다우 +5.46%(2022-10 이후 최대) / 11월: S&P -3.7%, 나스닥 -5.1%, 사상최고 대비 -6.67%",
                "반도체: 필반도체 9,186.71(+4.69%) · SNDK 85.36(+15.96%) · MU 646.95(+7.60%) · MRVL +7.34% · NVDA 150.49(+0.80%)",
                "앤트로픽(ANT): 11/27 91.88(+10.98%) → 11/30 종가 기준 MSCI 대형주 편입·12/1 발효(FIF 0.13, 지수 시총 약 958억 달러). 러셀 12/14, FTSE 12/21, 보호예수 12/16",
                "12월 첫째 주: 12/1 ISM 제조업 55.0 예상 · 12/4 비농업 9만·실업률 4.1% · 12/9 FOMC(25bp 인상 확률 99.4%) · 12/10 CPI",
                "비트코인 59,402달러(11/29 08:30 KST, 24h -0.62%, 주간 -1.23%), 공포탐욕 10 · 11월 약 -20%",
            ],
            "tips": "본 글은 공개된 시세·보도·공시를 정리한 정보 기록이며 특정 종목의 매수·매도를 권유하지 않습니다. 지수는 2026년 11월 27일 정규장(반일장) 종가, 가상자산은 11월 29일 08:30 KST 조회값입니다. 일정·예상치는 각 기관 발표 기준이며 변경될 수 있습니다.",
        },
        "en": {
            "title": "A 5.6% Week That Still Left November Down 3.7%: Anthropic Joins MSCI on 1 December, FOMC on the 9th",
            "summary": "U.S. stocks posted their best week since 2022 with the S&P 500 up 5.6%, the Nasdaq 6.68% and the Dow 5.46%, yet November still shows the S&P 500 down 3.7% and the Nasdaq down 5.1%. This wrap covers the 27 November close (Dow 50,774.94, S&P 7,297.49, Nasdaq 24,129.50), the memory-led bounce (SNDK +15.96%, MU +7.60%), Anthropic's MSCI inclusion on 1 December (FIF 0.13, about $95.8 billion), the first week of December calendar (jobs report on the 4th, FOMC on the 9th at a 99.4% hike probability) and bitcoin at $59,402.",
            "description": EN,
            "tasteReview": [
                "27 November close: Dow 50,774.94 (+1.18%), S&P 500 7,297.49 (+1.60%), Nasdaq 24,129.50 (+2.31%), Russell 2000 2,750.30 (+1.71%), Nasdaq-100 +2.61%",
                "Week: S&P +5.6% (best since April 2025), Nasdaq +6.68%, Dow +5.46% (best since October 2022). November: S&P -3.7%, Nasdaq -5.1%, 6.67% below the record",
                "Chips: SOX 9,186.71 (+4.69%), SNDK $85.36 (+15.96%), MU $646.95 (+7.60%), MRVL +7.34%, NVDA $150.49 (+0.80%)",
                "Anthropic (ANT): $91.88 on 27 November (+10.98%), MSCI large-cap inclusion at the 30 November close effective 1 December (FIF 0.13, about $95.8 billion). Russell 14 December, FTSE 21 December, lock-up 16 December",
                "First week of December: ISM manufacturing 55.0 expected on 1 December, payrolls 90,000 and 4.1% unemployment on the 4th, FOMC on the 9th at a 99.4% hike probability, CPI on the 10th",
                "Bitcoin $59,402 at 08:30 KST on 29 November (-0.62% in 24h, -1.23% on the week), Fear and Greed 10, roughly -20% in November",
            ],
            "tips": "This is a summary of public market data, reporting and filings, not investment advice. Index levels are regular-session closes on 27 November 2026 and crypto prices were read at 08:30 KST on 29 November 2026. Calendar dates and forecasts are as published by each agency and can change.",
        },
        "ja": {
            "title": "週間+5.6%でも11月は-3.7% — アンソロピックは12月1日にMSCI採用、FOMCは9日",
            "summary": "感謝祭・ブラックフライデー週の米国株はS&P500が5.6%、ナスダックが6.68%、ダウが5.46%上昇し2022年以来の上昇となったが、11月はS&P500が3.7%安、ナスダックが5.1%安。11月27日終値（ダウ50,774.94、S&P500 7,297.49、ナスダック24,129.50）、半導体主導の反発（SNDK +15.96%、MU +7.60%）、アンソロピックの12月1日MSCI採用（FIF 0.13、約958億ドル）、12月第一週の日程（4日雇用統計、9日FOMC・利上げ確率99.4%）、週末のビットコイン59,402ドルを整理した。",
            "description": JA,
            "tasteReview": [
                "11月27日終値: ダウ50,774.94（+1.18%）、S&P500 7,297.49（+1.60%）、ナスダック24,129.50（+2.31%）、ラッセル2000 2,750.30（+1.71%）、ナスダック100 +2.61%",
                "週間: S&P500 +5.6%（2025年4月以来最大）、ナスダック+6.68%、ダウ+5.46%（2022年10月以来最大）。11月: S&P500 -3.7%、ナスダック-5.1%、最高値比-6.67%",
                "半導体: SOX 9,186.71（+4.69%）、SNDK 85.36ドル（+15.96%）、MU 646.95ドル（+7.60%）、MRVL +7.34%、NVDA 150.49ドル（+0.80%）",
                "アンソロピック（ANT）: 11月27日91.88ドル（+10.98%）、11月30日終値基準でMSCI大型株採用・12月1日発効（FIF 0.13、指数時価総額約958億ドル）。ラッセル12月14日、FTSE 12月21日、ロックアップ12月16日",
                "12月第一週: 12月1日ISM製造業55.0予想、12月4日非農業9万人・失業率4.1%、12月9日FOMC（25bp利上げ確率99.4%）、12月10日CPI",
                "ビットコイン59,402ドル（11月29日08:30 KST、24時間-0.62%、週間-1.23%）、恐怖指数10、11月約-20%",
            ],
            "tips": "本記事は公開された相場データ・報道・開示を整理した情報記録であり、個別銘柄の売買を推奨するものではありません。指数は2026年11月27日の通常取引（半日）終値、暗号資産は11月29日08:30 KSTの取得値です。日程と予想は各機関の発表に基づき変更されることがあります。",
        },
        "zh": {
            "title": "单周涨5.6%但11月仍跌3.7%——Anthropic 12月1日纳入MSCI，FOMC在9日",
            "summary": "感恩节与黑色星期五当周，标普500涨5.6%、纳指涨6.68%、道指涨5.46%，为2022年以来最佳一周，但11月标普500仍跌3.7%、纳指跌5.1%。本文整理11月27日收盘（道指50,774.94、标普500 7,297.49、纳指24,129.50）、存储芯片领涨（SNDK +15.96%、MU +7.60%）、Anthropic 12月1日纳入MSCI（FIF 0.13、约958亿美元）、12月第一周日程（4日就业报告、9日FOMC，加息概率99.4%）以及周末比特币59,402美元。",
            "description": ZH,
            "tasteReview": [
                "11月27日收盘：道指50,774.94（+1.18%）、标普500 7,297.49（+1.60%）、纳指24,129.50（+2.31%）、罗素2000 2,750.30（+1.71%）、纳指100 +2.61%",
                "本周：标普+5.6%（2025年4月以来最佳）、纳指+6.68%、道指+5.46%（2022年10月以来最佳）。11月：标普-3.7%、纳指-5.1%，较历史高点低6.67%",
                "半导体：费半9,186.71（+4.69%）、闪迪85.36美元（+15.96%）、美光646.95美元（+7.60%）、迈威尔+7.34%、英伟达150.49美元（+0.80%）",
                "Anthropic（ANT）：11月27日91.88美元（+10.98%），以11月30日收盘纳入MSCI大盘股、12月1日生效（FIF 0.13、指数市值约958亿美元）。罗素12月14日、富时12月21日、锁定期12月16日解禁",
                "12月第一周：12月1日ISM制造业预期55.0、12月4日非农9万与失业率4.1%、12月9日FOMC（加息25个基点概率99.4%）、12月10日CPI",
                "比特币59,402美元（11月29日08:30 KST，24小时-0.62%，本周-1.23%），恐慌指数10，11月约-20%",
            ],
            "tips": "本文整理公开行情、报道与披露资料，不构成任何个股买卖建议。指数为2026年11月27日常规交易（半天）收盘价，加密资产为11月29日08:30 KST查询值。日程与预期来自各机构公布，可能调整。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
