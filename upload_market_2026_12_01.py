#!/usr/bin/env python3
"""트랙1 — 2026-12-01(화) 11월 30일 미국 증시 마감 & 빅테크·화제 AI주 리포트 (4개국어).

실측 근거 (2026-12-01 08:2x KST)
 - 11/30 종가: S&P500 7,344.73(+0.65%, +47.24), 나스닥 24,479.21(+1.45%, +349.71),
   다우 50,823.73(+0.10%, +48.79), 필반도체 9,438.71(+2.74%), 러셀2000 2,751.26(+0.04%) — Yahoo Finance
 - 11월 월간(10/30→11/30): S&P500 7,580.07→7,344.73(-3.1%), 나스닥 25,437.00→24,479.21(-3.8%),
   다우 51,770.31→50,823.73(-1.8%), 필반도체 10,688.80→9,438.71(-11.7%). CNBC "11월 S&P -3.1%, 나스닥 -3.8%, 다우 -1.8%"
 - 11/30 개별: GOOGL 295.16(+7.35%), MU 690.46(+6.73%), STX +10.58%, WDC +10.11%, CRWV +8.63%,
   SNDK 89.83(+5.24%), NVDA 152.55(+1.37%), TSLA 413.73(+3.43%), ANT 106.45(+15.86%), MSFT -1.15%, AAPL -1.27%
 - 폭: S&P 500 11개 섹터 중 5개 상승·6개 하락(필수소비재 -1.58%, 부동산 -0.97%), 통신서비스 +4%,
   하락/상승 1.6:1, 거래량 223억 주(20일 평균 199억), 나이키 -3% — Reuters
 - 알파벳: 제프리스 매수·목표가 400달러, 제미나이 4 네온(11/18 출시) 하루 사용량 기록, 52주 최저 262.73달러,
   머스크 "구글, 스페이스X에 추가 컴퓨팅 임대 관심"(기존 계약 월 9억2,000만 달러·엔비디아 GPU 약 11만 장, 2029년 6월까지) — Investing.com, StreetInsider, TipRanks
 - 테슬라·스페이스X: WSJ 11/29 보도(연내~2027년 초 합병 근접), 11/30 양사 3%대 상승 — CNBC·Reuters
 - 앤트로픽: 11/30 종가 106.45달러(+15.86%, 거래량 3억3,550만 주), 11/19 상장 첫날 97.17, 11/24 81.91(공모가 83 아래),
   11/25 장중 73.85, 11/27 91.88. MSCI 11/30 종가 편입·12/1 효력. 러셀 12/11 결정·12/14 반영, 나스닥100 12/21 거론,
   12/15 보호예수 최대 3억300만 주 — Reuters·MSCI 공지
 - 지표: 시카고 PMI 57.4(전월 55.3, 예상 54.2/55), 달러지수 +0.4% 19개월 최고, 10년물 4.92%, 금 -0.7%(3개월 연속 하락),
   구리 15년 최악의 달, 유가 월간 -18~20% — Reuters, Advisor Perspectives
 - 12월 첫 주: 12/1 ISM 제조업 55.2 예상·JOLTS 749만·마벨 실적(장후), 12/2 ADP 7만7,500, 12/3 ISM 서비스 54.6·황 상원 은행위,
   12/4 비농업 약 9만·실업률 4.1%, 12/9 FOMC(25bp 인상 99.2%, 11/27 CME), 12/10 CPI
 - 이미지: 데이터 카드 6장(1200×1600, 로컬 PIL), AI 생성 0장.
"""
from brand_bf_common import publish

SLUG = "us-close-november-30-ai-rally-anthropic-msci-december-first-ten-days-2026-12-01"
C = "/images/products/mk-1201-cover.jpg"
G1 = "/images/products/mk-1201-month.jpg"
G2 = "/images/products/mk-1201-leaders.jpg"
G3 = "/images/products/mk-1201-ant.jpg"
G4 = "/images/products/mk-1201-breadth.jpg"
G5 = "/images/products/mk-1201-week.jpg"

KO = """11월의 마지막 거래일이 끝났다. 세 지수는 같이 올랐지만, 그 안을 열어 보면 절반은 내렸다. 11월 30일(현지시간) 뉴욕증시에서 S&P 500은 7,344.73으로 0.65%, 나스닥 종합은 24,479.21로 1.45% 올랐고 다우는 50,823.73으로 0.10% 상승에 그쳤다. 반도체가 강했다. 필라델피아 반도체지수는 2.74% 올라 9,438.71을 기록했고, 러셀2000은 0.04% 오르는 데 그쳤다.

숫자 하나가 이날을 설명한다. S&P 500 편입 종목 가운데 내린 종목이 오른 종목보다 1.6배 많았다. 지수는 소수 대형 기술주가 끌어올렸고, 나머지는 팔렸다.

1. 11월은 조정의 달이었다
한 달을 통째로 보면 방향이 다르다. 10월 30일 종가와 비교해 S&P 500은 7,580.07에서 7,344.73으로 3.1% 내렸다. 나스닥은 25,437.00에서 24,479.21로 3.8%, 다우는 51,770.31에서 50,823.73으로 1.8% 빠졌다. 낙폭을 만든 건 반도체다. 필라델피아 반도체지수는 10,688.80에서 9,438.71로 11.7% 하락해 지수 하락폭의 세 배가 넘었다.
세 지수 모두 장중 사상최고 대비 10% 넘게 밀리는 조정 구간을 지났다. S&P 500의 최고점은 10월 6일 7,818.93이고, 11월 30일 종가는 그보다 6.1% 아래다. 11월 한 달은 10월까지 AI·반도체에 실렸던 자금이 빠져나가고, 그 자리를 다시 채우는 과정이었다.

2. 알파벳이 7%를 만들었다
11월 30일 상승률 1위는 알파벳이 아니었다. 씨게이트 10.58%, 웨스턴디지털 10.11%, 코어위브 8.63%가 앞섰다. 그런데 지수 기여도로 보면 알파벳이다. 알파벳은 295.16달러로 7.35% 올랐다.
재료는 세 가지가 겹쳤다. 제프리스가 제미나이 4 네온을 근거로 매수 의견과 목표가 400달러를 유지했다. 구글 딥마인드 최고경영자 코레이 카부쿠올루는 인터뷰에서 모델 출시 속도가 빨라진 이유로 재귀적 자기개선을 들었고, 네온이 자사 코딩 도구와 제미나이 앱에서 일일 사용 기록을 세우고 있다고 했다. 여기에 일론 머스크가 주말 사이 구글이 스페이스X에 추가 컴퓨팅을 임대하는 데 관심을 보였다고 밝혔다. 기존 계약만 해도 구글이 2029년 6월까지 엔비디아 GPU 약 11만 장에 월 9억2,000만 달러를 내는 조건이다.
알파벳은 52주 최저가 262.73달러에서 출발해 이날 295.16달러까지 왔다. 반도체 대신 플랫폼으로 AI 매수세가 옮겨간 하루로 읽힌다.

3. 저장장치는 10%씩 올랐다
메모리·저장장치가 이날 가장 셌다. 씨게이트 10.58%, 웨스턴디지털 10.11%, 코어위브 8.63%에 마이크론 6.73%(690.46달러), 샌디스크 5.24%(89.83달러)가 붙었다. 마이크론은 11월 한 달에 26% 넘게 빠졌던 종목이다. 낙폭이 컸던 쪽으로 되돌림이 먼저 들어왔다.
엔비디아는 152.55달러로 1.37% 올랐다. 장중 등락이 컸다. 이번 주 워싱턴에서 열리는 개발자 행사(GTC DC)를 시작으로, 젠슨 황 최고경영자는 12월 1일 의원들과 비공개 면담을 하고 12월 3일 상원 은행위원회에 나가 증언할 예정이다. AI 칩의 대중 수출과 최고경영자 관련 의혹이 질문거리다.
반대로 마이크로소프트는 1.15%, 애플은 1.27% 내렸다. 같은 기술주 안에서도 갈렸다.

4. 앤트로픽, MSCI 편입일에 15.86%
이날 개별 종목 중 가장 눈에 띈 건 앤트로픽이다. 106.45달러로 15.86% 급등했고 거래량은 3억3,550만 주였다.
11월 30일 종가가 MSCI 글로벌 스탠다드 대형주 지수 편입 기준가였다. 효력은 12월 1일부터다. 지수를 추종하는 패시브 펀드는 그 종가에 맞춰 사야 한다.
주가는 한 달 새 롤러코스터를 탔다. 11월 19일 상장 첫날 97.17달러로 마감했고, 11월 24일 81.91달러로 공모가 83달러 아래로 내려갔다. 11월 25일 장중 73.85달러까지 밀렸다가 11월 27일 91.88달러로 반등했고, 편입일인 11월 30일 106.45달러를 찍었다. 공모가 대비 28% 높은 수준이다.
다음 일정이 남아 있다. 러셀 미국지수는 12월 11일 종가 기준으로 편입을 결정하고 12월 14일 반영한다. 나스닥100은 12월 21일 편입이 거론되지만 나스닥은 공지하지 않았다. 반대로 12월 15일에는 상장 전 주주 물량 최대 3억300만 주의 보호예수가 풀린다. 지금 가격을 지탱하는 건 지수 편입 수요이고, 12월 중순 이후는 그 수요가 사라진 뒤의 가격이다.

5. 테슬라와 스페이스X, 합병 관측
테슬라는 413.73달러로 3.43% 올랐다. 스페이스X도 3%대 상승했다. 11월 29일 월스트리트저널이 두 회사가 연내 또는 2027년 초 완료를 목표로 합병에 근접했다고 보도한 게 직접 재료다. 전액 주식 교환이 거론된다.
양쪽 모두 비상장·상장 구조가 복잡하고 규제 승인도 남아 있어 확정된 사안은 아니다. 다만 시장은 이번 주 들어 이 뉴스를 가격에 넣기 시작했다.

6. 지표는 뜨거웠고, 달러는 19개월 최고
11월 30일 발표된 시카고 PMI는 57.4로 전월 55.3과 예상치 54.2를 모두 웃돌았다. 제조업 경기가 석 달 연속 확장이라는 뜻이다. 달러지수는 0.4% 올라 19개월 만의 최고치를 기록했다. 금리 인상 기대가 살아 있다는 신호다.
채권은 2년물 금리가 4bp 오르고 30년물이 2bp 내리며 커브가 가팔라졌다. 10년물은 4.92%다. 금은 0.7% 내리며 3개월 연속 하락했고, 구리는 15년 만에 가장 나쁜 달을 보냈다. 국제유가는 이날 혼조였지만 한 달로는 18~20% 빠졌다.

7. 12월 첫 10일
12월 1일: 미국 ISM 제조업(예상 55.2, 전월 55.5), JOLTS 구인건수(예상 749만 건), 마벨 실적(장 마감 후). 같은 날 워싱턴 GTC DC에서 엔비디아 행사가 시작된다.
12월 2일: ADP 민간고용(예상 7만7,500명).
12월 3일: ISM 서비스업(예상 54.6), 젠슨 황 상원 은행위원회 증언.
12월 4일: 11월 비농업 고용보고서. 시장 예상은 9만 명 안팎이고 실업률은 4.1% 유지 전망이다.
12월 9일: FOMC. 25bp 인상 확률은 11월 27일 CME 페더워치 기준 99.2%다. 인상되면 정책금리는 4.00~4.25%가 된다.
12월 10일: 11월 소비자물가지수. 연준 결정 다음 날 나오기 때문에 12월 금리를 바꾸지는 못한다.

한 줄 정리
11월 30일 미국 증시는 S&P 500 7,344.73(+0.65%)·나스닥 24,479.21(+1.45%)·다우 50,823.73(+0.10%)로 11월을 마감했지만, 한 달로는 -3.1%·-3.8%·-1.8%였다. 반등의 중심은 알파벳(+7.35%)과 저장장치였고, 앤트로픽은 MSCI 편입일 106.45달러(+15.86%)를 찍었다. 12월 4일 고용보고서와 12월 9일 FOMC(25bp 인상 확률 99.2%)가 이번 달 방향을 가른다."""

EN = """The last trading day of November is done. The three indexes rose together, but open them up and more than half the market fell. On 30 November the S&P 500 added 0.65% to 7,344.73, the Nasdaq Composite jumped 1.45% to 24,479.21 and the Dow managed 0.10% to 50,823.73. Chips led: the Philadelphia Semiconductor Index rose 2.74% to 9,438.71 while the Russell 2000 gained just 0.04%.

One number explains the day. Within the S&P 500, decliners outnumbered advancers by 1.6 to one. A handful of mega-cap technology names lifted the index; the rest was sold.

1. November was a correction month
Across the month the direction reverses. Against the 30 October close, the S&P 500 fell 3.1% from 7,580.07 to 7,344.73, the Nasdaq 3.8% from 25,437.00 to 24,479.21 and the Dow 1.8% from 51,770.31 to 50,823.73. Semiconductors did the damage: the SOX index dropped 11.7% from 10,688.80 to 9,438.71, more than three times the index decline.
All three benchmarks spent November more than 10% below their records at some point, the definition of a correction. The S&P 500 peaked at 7,818.93 on 6 October and closed 30 November 6.1% below it.

2. Alphabet made the 7% day
Alphabet was not the day's biggest gainer. Seagate rose 10.58%, Western Digital 10.11% and CoreWeave 8.63%. But by index weight, Alphabet is the story: 295.16 dollars, up 7.35%.
Three catalysts stacked. Jefferies kept a Buy rating and a 400 dollar target on the strength of Gemini 4 Neon. Google DeepMind chief executive Koray Kavukcuoglu said in an interview that faster model releases come from recursive self-improvement, and that Neon is setting daily usage records in Google's coding tool and app. On top of that, Elon Musk said over the weekend that Google has expressed interest in renting additional computing from SpaceX, on top of a contract that already has Google paying 920 million dollars a month for roughly 110,000 Nvidia GPUs through June 2029.
Alphabet has come from a 52-week low of 262.73 dollars to 295.16. Read it as AI money rotating from chips into platforms.

3. Storage rose 10% at a time
Memory and storage were the strongest group. Seagate 10.58%, Western Digital 10.11%, CoreWeave 8.63%, Micron 6.73% to 690.46 dollars and Sandisk 5.24% to 89.83. Micron had lost more than 26% in November, and the rebound came first to the names that fell hardest.
Nvidia added 1.37% to 152.55 in a choppy session. Its developer conference opens in Washington this week; chief executive Jensen Huang meets lawmakers privately on 1 December and testifies before the Senate Banking Committee on 3 December, with China export controls and questions about his conduct on the table.
Microsoft fell 1.15% and Apple 1.27%. Even inside technology the day split.

4. Anthropic gained 15.86% on its MSCI day
The single name that mattered most was Anthropic: 106.45 dollars, up 15.86%, on volume of 335.5 million shares.
The 30 November close was the reference price for its addition to the MSCI Global Standard large-cap indexes, effective 1 December. Passive funds that track those indexes had to buy into that close.
The month was a round trip. Anthropic closed its first session on 19 November at 97.17 dollars, slipped below its 83 dollar offer price to 81.91 on 24 November and touched 73.85 intraday on 25 November, then rebounded to 91.88 on 27 November before the 106.45 print. That is 28% above the offer price.
More dates follow. FTSE Russell decides on the Russell US indexes at the 11 December close, effective 14 December. The Nasdaq-100 addition is talked about for 21 December but Nasdaq has not announced it. On 15 December up to 303 million locked-up shares become eligible for sale. Index demand supports the price now; the price after mid-December will be set without it.

5. Tesla and SpaceX merger talk
Tesla rose 3.43% to 413.73 and SpaceX gained more than 3% after the Wall Street Journal reported on 29 November that the two companies were nearing an all-stock merger that could close before year-end or in early 2027.
Nothing is confirmed: the structures are complicated and approvals remain. But the market began pricing the report this week.

6. Hot data, a 19-month dollar high
The Chicago PMI came in at 57.4 for November against 55.3 prior and 54.2 expected, a third straight month of expansion. The dollar index rose 0.4% to its highest in 19 months, a sign that expectations for a rate increase remain alive. The two-year Treasury yield rose 4 basis points while the 30-year fell 2, steepening the curve; the 10-year sits at 4.92%. Gold fell 0.7% for a third monthly decline and copper had its worst month in 15 years. Oil was mixed on the day but down 18% to 20% for November.

7. The first ten days of December
1 December: ISM manufacturing (55.2 expected, 55.5 prior), JOLTS openings (7.49 million expected) and Marvell earnings after the close. Nvidia's GTC DC opens in Washington.
2 December: ADP private payrolls, 77,500 expected.
3 December: ISM services (54.6 expected) and Huang before the Senate Banking Committee.
4 December: November payrolls, consensus near 90,000 with unemployment steady at 4.1%.
9 December: the FOMC. CME FedWatch showed a 99.2% probability of a quarter-point hike as of 27 November, which would take the target range to 4.00% to 4.25%.
10 December: November CPI, the morning after the decision, too late to change December.

One line
US stocks closed November with the S&P 500 at 7,344.73 (+0.65%), the Nasdaq at 24,479.21 (+1.45%) and the Dow at 50,823.73 (+0.10%), but the month ran -3.1%, -3.8% and -1.8%. Alphabet (+7.35%) and storage led the bounce, and Anthropic printed 106.45 dollars (+15.86%) on its MSCI inclusion day. Payrolls on 4 December and the FOMC on 9 December, with a quarter-point hike 99.2% priced, decide the rest of the month."""

JA = """11月最後の取引日が終わった。3指数はそろって上昇したが、中を開けると過半数が下落している。11月30日のニューヨーク市場でS&P500は7,344.73へ0.65%高、ナスダック総合は24,479.21へ1.45%高、ダウは50,823.73へ0.10%高だった。半導体が強く、フィラデルフィア半導体指数は2.74%高の9,438.71。ラッセル2000は0.04%高にとどまった。

ひとつの数字がこの日を説明する。S&P500の構成銘柄では、下落銘柄が上昇銘柄の1.6倍だった。指数を押し上げたのは少数の大型テックで、残りは売られた。

1. 11月は調整の月だった
ひと月通しでは向きが逆になる。10月30日終値と比べ、S&P500は7,580.07から7,344.73へ3.1%安、ナスダックは25,437.00から24,479.21へ3.8%安、ダウは51,770.31から50,823.73へ1.8%安。下げを作ったのは半導体だ。フィラデルフィア半導体指数は10,688.80から9,438.71へ11.7%下落し、指数の下落率の3倍を超えた。
3指数はいずれも高値から10%以上下の調整圏を通過した。S&P500の最高値は10月6日の7,818.93で、11月30日終値はそこから6.1%下にある。

2. アルファベットが7%を作った
この日の上昇率首位はアルファベットではない。シーゲート10.58%、ウエスタンデジタル10.11%、コアウィーブ8.63%が上にいる。それでも指数への寄与はアルファベットだ。295.16ドルへ7.35%高。
材料は3つ重なった。ジェフリーズがジェミニ4ネオンを根拠に買い判断と目標株価400ドルを維持。グーグル・ディープマインドのコレイ・カブクオールCEOはインタビューで、モデル公開の加速は再帰的自己改善によるものだと述べ、ネオンが自社のコーディングツールとアプリで日次利用記録を更新していると話した。さらにイーロン・マスク氏が週末、グーグルがスペースXから追加の計算資源を借りることに興味を示したと明かした。既存契約だけでもグーグルは2029年6月までエヌビディアGPU約11万基に月9億2,000万ドルを支払う。
アルファベットは52週安値262.73ドルから295.16ドルまで戻した。AIの買いが半導体からプラットフォームへ移った一日と読める。

3. ストレージは10%ずつ上昇
メモリ・ストレージが最も強かった。シーゲート10.58%、ウエスタンデジタル10.11%、コアウィーブ8.63%に、マイクロン6.73%(690.46ドル)、サンディスク5.24%(89.83ドル)。マイクロンは11月に26%超下落した銘柄で、下げの大きい側に戻りが入った。
エヌビディアは152.55ドルへ1.37%高。今週ワシントンで始まる開発者会議(GTC DC)に続き、ジェンセン・フアンCEOは12月1日に議員と非公開で会い、12月3日に上院銀行委員会で証言する。対中輸出とCEOをめぐる疑惑が問われる。
逆にマイクロソフトは1.15%安、アップルは1.27%安。同じテック内でも分かれた。

4. アンソロピック、MSCI採用日に15.86%
この日最も目を引いたのはアンソロピックだ。106.45ドルへ15.86%急騰し、出来高は3億3,550万株だった。
11月30日終値がMSCIグローバル・スタンダード大型株指数への採用基準価格で、発効は12月1日。指数連動のパッシブ資金はその終値に合わせて買う必要がある。
11月19日の上場初日は97.17ドルで引け、11月24日には公開価格83ドルを下回る81.91ドル、11月25日には一時73.85ドルまで下げた。11月27日に91.88ドルへ戻し、採用日の11月30日に106.45ドル。公開価格より28%高い。
日程は続く。FTSEラッセルは12月11日終値基準でラッセル米国指数への採用を決め、12月14日に反映する。ナスダック100は12月21日採用が取り沙汰されるが未告知。逆に12月15日には上場前株主の最大3億300万株のロックアップが解除される。今の株価を支えるのは指数需要で、12月中旬以降はそれが消えた後の価格になる。

5. テスラとスペースXの合併観測
テスラは413.73ドルへ3.43%高、スペースXも3%超上昇した。11月29日にウォール・ストリート・ジャーナルが、両社が年内または2027年初の完了を目指す合併に近づいていると報じたのが直接の材料だ。株式交換方式が取り沙汰される。構造も規制も残っており確定ではないが、市場は今週から織り込み始めた。

6. 指標は強く、ドルは19か月ぶり高値
11月30日のシカゴPMIは57.4で、前月55.3と予想54.2を上回り3か月連続の拡大。ドル指数は0.4%上昇し19か月ぶりの高値をつけた。利上げ観測が生きているという合図だ。2年債利回りは4bp上昇、30年債は2bp低下してカーブはスティープ化し、10年債は4.92%。金は0.7%安で3か月連続下落、銅は15年で最悪の月。原油はこの日はまちまちだが月間で18〜20%下落した。

7. 12月最初の10日
12月1日：米ISM製造業(予想55.2、前月55.5)、JOLTS求人(749万件)、マーベル決算(引け後)。同日、ワシントンでエヌビディアのGTC DCが開幕。
12月2日：ADP民間雇用(7万7,500人)。
12月3日：ISM非製造業(54.6)、フアン氏の上院銀行委員会証言。
12月4日：11月雇用統計。市場予想は9万人前後、失業率4.1%維持の見込み。
12月9日：FOMC。25bp利上げ確率は11月27日時点のCMEフェドウォッチで99.2%。実施なら政策金利は4.00〜4.25%になる。
12月10日：11月CPI。決定の翌朝で、12月の金利は変えられない。

一言まとめ
11月30日の米国株はS&P500 7,344.73(+0.65%)、ナスダック24,479.21(+1.45%)、ダウ50,823.73(+0.10%)で11月を終えたが、月間では3.1%安・3.8%安・1.8%安。反発の中心はアルファベット(+7.35%)とストレージで、アンソロピックはMSCI採用日に106.45ドル(+15.86%)をつけた。12月4日の雇用統計と12月9日のFOMC(利上げ確率99.2%)が今月の方向を決める。"""

ZH = """11月最后一个交易日收官。三大指数同涨，但打开内部，过半股票下跌。11月30日纽约市场标普500涨0.65%至7,344.73，纳指涨1.45%至24,479.21，道指仅涨0.10%至50,823.73。半导体走强，费城半导体指数涨2.74%至9,438.71，罗素2000仅涨0.04%。

一个数字说明当天：标普500成分股中，下跌家数是上涨家数的1.6倍。指数由少数超大型科技股拉起，其余被卖出。

1. 11月是调整之月
整月看方向相反。与10月30日收盘相比，标普500从7,580.07跌至7,344.73，跌3.1%；纳指从25,437.00跌至24,479.21，跌3.8%；道指从51,770.31跌至50,823.73，跌1.8%。跌幅来自半导体：费半从10,688.80跌至9,438.71，跌11.7%，超过指数跌幅的三倍。
三大指数月内均进入较历史高点回落逾10%的调整区间。标普500最高点为10月6日的7,818.93，11月30日收盘较其低6.1%。

2. 字母表一天做出7%
当天涨幅第一不是字母表。希捷涨10.58%，西部数据涨10.11%，CoreWeave涨8.63%。但按权重看，字母表是主角：295.16美元，涨7.35%。
三个催化剂叠加。杰富瑞以Gemini 4 Neon为由维持买入评级与400美元目标价；谷歌DeepMind首席执行官科雷·卡武克乔格鲁在采访中表示，模型发布加快源于递归自我改进，Neon在自家编程工具与应用中刷新日使用记录；此外，马斯克周末透露，谷歌有意在现有合同之外向SpaceX租用更多算力。现有合同已约定谷歌到2029年6月为约11万块英伟达GPU每月支付9.2亿美元。
字母表从52周低点262.73美元回到295.16美元。可视为AI资金从芯片转向平台的一天。

3. 存储涨了10%
内存与存储最强：希捷10.58%、西部数据10.11%、CoreWeave8.63%，美光涨6.73%至690.46美元，闪迪涨5.24%至89.83美元。美光11月曾跌逾26%，反弹先来到跌得最狠的一边。
英伟达涨1.37%至152.55美元，盘中震荡。本周在华盛顿开幕的开发者大会之后，黄仁勋将于12月1日与议员闭门会面，12月3日在参议院银行委员会作证，对华出口与个人相关质疑都在议题内。
相反，微软跌1.15%，苹果跌1.27%。科技板块内部同样分化。

4. Anthropic在纳入MSCI当日涨15.86%
最受关注的是Anthropic：106.45美元，涨15.86%，成交3.355亿股。
11月30日收盘为其纳入MSCI全球标准大型股指数的基准价，12月1日生效。跟踪指数的被动资金必须在收盘买入。
11月19日上市首日收97.17美元，11月24日跌破83美元发行价至81.91美元，11月25日盘中最低73.85美元，11月27日回升至91.88美元，纳入日11月30日收106.45美元，较发行价高28%。
后续日程仍多：富时罗素12月11日收盘决定、12月14日纳入罗素美国指数；纳斯达克100或于12月21日纳入但尚未公布；相反12月15日最多3.03亿股解禁。当前价格由指数需求支撑，12月中旬之后将是没有这部分需求的定价。

5. 特斯拉与SpaceX合并传闻
特斯拉涨3.43%至413.73美元，SpaceX亦涨逾3%。直接原因是《华尔街日报》11月29日报道两家公司接近以全股票方式合并，目标在年内或2027年初完成。结构复杂、审批未定，并非既成事实，但市场本周已开始定价。

6. 数据强劲，美元创19个月新高
11月30日芝加哥PMI为57.4，高于前值55.3与预期54.2，连续三个月扩张。美元指数涨0.4%，创19个月新高，说明加息预期仍在。两年期美债收益率升4个基点、30年期降2个基点，曲线走陡，10年期报4.92%。黄金跌0.7%，连续三个月下跌；铜创15年来最差单月；油价当日涨跌互现，月内跌18%至20%。

7. 12月最初十天
12月1日：美国ISM制造业（预期55.2，前值55.5）、JOLTS职位空缺（749万）、迈威尔财报（盘后）。同日英伟达GTC DC在华盛顿开幕。
12月2日：ADP民间就业（预期7.75万人）。
12月3日：ISM非制造业（54.6）、黄仁勋在参议院银行委员会作证。
12月4日：11月非农就业，市场预期约9万人，失业率维持4.1%。
12月9日：FOMC。11月27日CME数据显示加息25个基点概率99.2%，落地后政策利率为4.00%至4.25%。
12月10日：11月CPI，公布于决议次日，改变不了12月。

一句话总结
11月30日美股以标普500 7,344.73（+0.65%）、纳指24,479.21（+1.45%）、道指50,823.73（+0.10%）收官，但全月分别跌3.1%、3.8%、1.8%。反弹核心是字母表（+7.35%）与存储，Anthropic在MSCI纳入日收106.45美元（+15.86%）。12月4日就业报告与12月9日FOMC（加息概率99.2%）决定本月方向。"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "report",
    "store": "K-Trend Market",
    "priceKrw": 0,
    "releaseDate": "2026-12-01",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5],
    "affiliateUrl": "https://stock.naver.com/",
    "affiliatePlatform": "Coupang",
    "i18n": {
        "ko": {
            "title": "11월 마감, S&P500 7,344.73(+0.65%)… 앤트로픽 MSCI 편입일에 15.86% 폭등",
            "summary": "11월 30일 미국 증시는 S&P500 7,344.73(+0.65%)·나스닥 24,479.21(+1.45%)·다우 50,823.73(+0.10%)로 마감했다. 다만 11월 한 달은 -3.1%·-3.8%·-1.8%였고 필반도체는 -11.7%였다. 알파벳이 제미나이 4 네온·제프리스 목표가 400달러·스페이스X 추가 컴퓨팅 관심으로 +7.35%(295.16달러), 저장장치는 씨게이트 +10.58%·WDC +10.11%·마이크론 +6.73%였다. 앤트로픽은 MSCI 편입 기준일 종가 106.45달러(+15.86%)를 찍었다. 지수는 올랐지만 S&P500 하락 종목이 상승의 1.6배였고, 12월 4일 고용과 12월 9일 FOMC(25bp 인상 99.2%)가 남았다.",
            "description": KO,
            "tasteReview": [
                "11/30 종가: S&P500 7,344.73(+0.65%) · 나스닥 24,479.21(+1.45%) · 다우 50,823.73(+0.10%) · 필반도체 9,438.71(+2.74%) · 러셀2000 2,751.26(+0.04%)",
                "11월 월간(10/30→11/30): S&P500 -3.1% · 나스닥 -3.8% · 다우 -1.8% · 필반도체 -11.7%. 사상최고 7,818.93(10/6) 대비 -6.1%",
                "11/30 주도주: 씨게이트 +10.58% · 웨스턴디지털 +10.11% · 코어위브 +8.63% · 알파벳 295.16달러(+7.35%) · 마이크론 690.46(+6.73%) · 샌디스크 89.83(+5.24%) · 엔비디아 152.55(+1.37%) · 테슬라 413.73(+3.43%) · MSFT -1.15% · AAPL -1.27%",
                "지수 내부: S&P500 하락/상승 1.6:1, 11개 섹터 중 6개 하락(필수소비재 -1.58%·부동산 -0.97%), 통신서비스 +4%, 거래량 223억 주(20일 평균 199억)",
                "앤트로픽(ANT): 11/30 106.45달러(+15.86%, 거래량 3억3,550만 주). MSCI 편입 기준일 종가·12/1 효력. 11/19 97.17 → 11/24 81.91(공모가 83 아래) → 11/25 장중 73.85 → 11/27 91.88 → 11/30 106.45. 러셀 12/14 반영, 나스닥100 12/21 거론, 12/15 보호예수 최대 3억300만 주",
                "알파벳 재료: 제프리스 매수·목표가 400달러, 제미나이 4 네온 일일 사용 기록, 머스크 '구글, 스페이스X 추가 컴퓨팅 관심'(기존 월 9억2,000만 달러·GPU 약 11만 장, 2029년 6월까지). 52주 최저 262.73달러",
                "지표·일정: 시카고 PMI 57.4(전월 55.3·예상 54.2), 달러지수 19개월 최고, 10년물 4.92%. 12/1 ISM 제조업 55.2·JOLTS 749만·마벨 실적, 12/4 비농업 약 9만·실업률 4.1%, 12/9 FOMC(25bp 인상 99.2%, 11/27 CME), 12/10 CPI",
            ],
            "tips": "본 글은 공개된 시세·보도·지표를 정리한 정보 기록이며 특정 종목의 매수·매도를 권유하지 않습니다. 지수·종목 가격은 2026년 11월 30일 정규장 종가(Yahoo Finance), 월간 등락은 10월 30일 종가 대비 종가 계산값입니다. 섹터·거래량·지수 폭은 Reuters·CNBC 11월 30일 보도, 일정과 예상치는 각 기관 발표 기준이며 변경될 수 있습니다.",
        },
        "en": {
            "title": "November Ends With the S&P 500 at 7,344.73 (+0.65%) as Anthropic Jumps 15.86% on MSCI Day",
            "summary": "US stocks closed 30 November with the S&P 500 at 7,344.73 (+0.65%), the Nasdaq at 24,479.21 (+1.45%) and the Dow at 50,823.73 (+0.10%), yet November ran -3.1%, -3.8% and -1.8% with the SOX index down 11.7%. Alphabet gained 7.35% to 295.16 on Gemini 4 Neon, Jefferies' 400 dollar target and Musk's comment that Google wants more computing from SpaceX; storage led with Seagate +10.58%, Western Digital +10.11% and Micron +6.73%. Anthropic printed 106.45 dollars (+15.86%) on its MSCI reference close. Decliners outnumbered advancers 1.6 to one inside the S&P 500, and payrolls on 4 December plus the 9 December FOMC, with a hike 99.2% priced, are next.",
            "description": EN,
            "tasteReview": [
                "30 November close: S&P 500 7,344.73 (+0.65%), Nasdaq 24,479.21 (+1.45%), Dow 50,823.73 (+0.10%), SOX 9,438.71 (+2.74%), Russell 2000 2,751.26 (+0.04%)",
                "November (30 October to 30 November): S&P 500 -3.1%, Nasdaq -3.8%, Dow -1.8%, SOX -11.7%; 6.1% below the 7,818.93 record of 6 October",
                "30 November leaders: Seagate +10.58%, Western Digital +10.11%, CoreWeave +8.63%, Alphabet 295.16 (+7.35%), Micron 690.46 (+6.73%), Sandisk 89.83 (+5.24%), Nvidia 152.55 (+1.37%), Tesla 413.73 (+3.43%), Microsoft -1.15%, Apple -1.27%",
                "Inside the index: decliners 1.6 to one, six of eleven sectors down (staples -1.58%, real estate -0.97%), communication services +4%, volume 22.3 billion shares against a 19.9 billion average",
                "Anthropic (ANT): 106.45 dollars on 30 November (+15.86%, 335.5 million shares), the MSCI inclusion reference close effective 1 December. Path: 97.17 on 19 November, 81.91 on 24 November below the 83 dollar offer, 73.85 intraday on 25 November, 91.88 on 27 November, 106.45 on 30 November. Russell effective 14 December, Nasdaq-100 talked about for 21 December, up to 303 million shares unlocking on 15 December",
                "Alphabet catalysts: Jefferies Buy with a 400 dollar target, Gemini 4 Neon daily usage records, Musk saying Google wants more computing from SpaceX on top of 920 million dollars a month for about 110,000 GPUs through June 2029; 52-week low 262.73",
                "Data and calendar: Chicago PMI 57.4 (55.3 prior, 54.2 expected), dollar index at a 19-month high, 10-year at 4.92%. 1 December ISM 55.2, JOLTS 7.49 million, Marvell earnings; 4 December payrolls near 90,000 with 4.1% unemployment; 9 December FOMC (99.2% hike, CME on 27 November); 10 December CPI",
            ],
            "tips": "This is a summary of public market data, reporting and indicators, not investment advice. Index and stock prices are regular-session closes on 30 November 2026 from Yahoo Finance; monthly moves compare the 30 October and 30 November closes. Sector, volume and breadth figures are from Reuters and CNBC reporting on 30 November. Calendar dates and consensus forecasts are as published and can change.",
        },
        "ja": {
            "title": "11月最終日、S&P500は7,344.73(+0.65%) — アンソロピックはMSCI採用日に15.86%急騰",
            "summary": "11月30日の米国株はS&P500 7,344.73(+0.65%)、ナスダック24,479.21(+1.45%)、ダウ50,823.73(+0.10%)で引けたが、11月の月間は3.1%安・3.8%安・1.8%安、SOX指数は11.7%安だった。アルファベットがジェミニ4ネオン、ジェフリーズの目標株価400ドル、スペースXからの追加計算資源への関心で7.35%高の295.16ドル。ストレージはシーゲート10.58%、ウエスタンデジタル10.11%、マイクロン6.73%。アンソロピックはMSCI採用基準終値106.45ドル(+15.86%)。S&P500内では下落銘柄が上昇の1.6倍で、12月4日の雇用統計と12月9日のFOMC(利上げ確率99.2%)が残る。",
            "description": JA,
            "tasteReview": [
                "11月30日終値: S&P500 7,344.73(+0.65%)、ナスダック24,479.21(+1.45%)、ダウ50,823.73(+0.10%)、SOX 9,438.71(+2.74%)、ラッセル2000 2,751.26(+0.04%)",
                "11月(10/30→11/30): S&P500 -3.1%、ナスダック-3.8%、ダウ-1.8%、SOX -11.7%。最高値7,818.93(10/6)比-6.1%",
                "11月30日の上昇: シーゲート+10.58%、ウエスタンデジタル+10.11%、コアウィーブ+8.63%、アルファベット295.16(+7.35%)、マイクロン690.46(+6.73%)、サンディスク89.83(+5.24%)、エヌビディア152.55(+1.37%)、テスラ413.73(+3.43%)、MSFT -1.15%、AAPL -1.27%",
                "指数内部: 下落/上昇1.6倍、11セクター中6セクター下落(生活必需品-1.58%、不動産-0.97%)、通信サービス+4%、出来高223億株(20日平均199億株)",
                "アンソロピック(ANT): 11月30日106.45ドル(+15.86%、出来高3億3,550万株)、MSCI採用基準終値で12月1日発効。11/19 97.17→11/24 81.91(公開価格83ドル割れ)→11/25 73.85→11/27 91.88→11/30 106.45。ラッセル12/14反映、ナスダック100は12/21観測、12/15に最大3億300万株のロックアップ解除",
                "アルファベットの材料: ジェフリーズ買い・目標400ドル、ジェミニ4ネオンの日次利用記録、マスク氏「グーグルがスペースXの追加計算資源に関心」(既存は月9億2,000万ドル・GPU約11万基・2029年6月まで)。52週安値262.73ドル",
                "指標・日程: シカゴPMI 57.4(前月55.3・予想54.2)、ドル指数19か月ぶり高値、10年債4.92%。12/1 ISM製造業55.2・JOLTS749万・マーベル決算、12/4 非農業約9万人・失業率4.1%、12/9 FOMC(99.2%)、12/10 CPI",
            ],
            "tips": "本記事は公開された相場データ・報道・指標を整理した情報記録であり、個別銘柄の売買を推奨するものではありません。指数・株価は2026年11月30日通常取引の終値(Yahoo Finance)、月間騰落は10月30日終値比の計算値です。セクター・出来高・騰落銘柄数は11月30日のReuters・CNBC報道、日程と予想は各機関の発表に基づき変更されることがあります。",
        },
        "zh": {
            "title": "11月收官：标普500报7,344.73（+0.65%），Anthropic在MSCI纳入日暴涨15.86%",
            "summary": "11月30日美股标普500收7,344.73（+0.65%）、纳指24,479.21（+1.45%）、道指50,823.73（+0.10%），但11月全月分别跌3.1%、3.8%、1.8%，费半跌11.7%。字母表因Gemini 4 Neon、杰富瑞400美元目标价与马斯克称谷歌有意向SpaceX租用更多算力而涨7.35%至295.16美元；存储走强，希捷+10.58%、西部数据+10.11%、美光+6.73%。Anthropic在MSCI纳入基准收盘报106.45美元（+15.86%）。标普500内部下跌家数为上涨的1.6倍，接下来是12月4日就业报告与12月9日FOMC（加息概率99.2%）。",
            "description": ZH,
            "tasteReview": [
                "11月30日收盘：标普500 7,344.73（+0.65%）、纳指24,479.21（+1.45%）、道指50,823.73（+0.10%）、费半9,438.71（+2.74%）、罗素2000 2,751.26（+0.04%）",
                "11月（10/30至11/30）：标普500 -3.1%、纳指-3.8%、道指-1.8%、费半-11.7%；较10月6日高点7,818.93低6.1%",
                "11月30日涨幅：希捷+10.58%、西部数据+10.11%、CoreWeave+8.63%、字母表295.16（+7.35%）、美光690.46（+6.73%）、闪迪89.83（+5.24%）、英伟达152.55（+1.37%）、特斯拉413.73（+3.43%）、微软-1.15%、苹果-1.27%",
                "指数内部：下跌与上涨家数比1.6:1，11个板块中6个下跌（必需消费-1.58%、房地产-0.97%），通信服务+4%，成交223亿股（20日均值199亿股）",
                "Anthropic（ANT）：11月30日106.45美元（+15.86%，成交3.355亿股），为MSCI纳入基准收盘，12月1日生效。路径：11/19 97.17→11/24 81.91（跌破83美元发行价）→11/25盘中73.85→11/27 91.88→11/30 106.45。罗素12/14生效，纳指100或12/21，12/15最多3.03亿股解禁",
                "字母表催化剂：杰富瑞买入与400美元目标价、Gemini 4 Neon日使用记录、马斯克称谷歌有意向SpaceX追加算力（现有合同每月9.2亿美元、约11万块GPU至2029年6月）；52周低点262.73美元",
                "数据与日程：芝加哥PMI 57.4（前值55.3、预期54.2）、美元指数创19个月新高、10年期4.92%。12/1 ISM制造业55.2、JOLTS 749万、迈威尔财报；12/4非农约9万、失业率4.1%；12/9 FOMC（99.2%）；12/10 CPI",
            ],
            "tips": "本文为公开行情、报道与指标的整理记录，不构成任何个股买卖建议。指数与股价为2026年11月30日常规交易收盘（Yahoo Finance），月度涨跌按10月30日与11月30日收盘计算。板块、成交与涨跌家数来自11月30日路透与CNBC报道；日程与预期以各机构发布为准，可能变动。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
