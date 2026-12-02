#!/usr/bin/env python3
"""트랙1 — 2026-12-03(목) 12월 2일 미국 증시 마감 & 화제 AI주 리포트 (4개국어).

실측 근거 (2026-12-03 08:2x~09:0x KST 확인)
 - Yahoo Finance 12/2 종가: S&P500 7,401.26(-2.94, -0.04%, 전일 7,404.20), 나스닥 24,689.01(-111.04, -0.45%),
   다우 51,257.32(+321.99, +0.63%), 필반도체 9,626.80(-256.39, -2.59%), 러셀2000 2,781.24(+15.18, +0.55%)
 - CNBC 12/2: 다우 7거래일 연속 상승, 2025년 5월 이후 최장. NVDA 151.72(-3.00%), GOOGL 291.63(-2.78%),
   MU 719.51(-1.65%), SNDK -4.05%, QCOM -2.33%, INTC -3%, ORCL -2%대, AMGN +2.60%, MCD +2.49%, IBM +2.48%,
   UNH +2.47%, V +1.92%
 - Reuters Trading Day 12/2: 11개 섹터 중 7개 상승·4개 하락, 커뮤니케이션 서비스 -1.5%, 헬스케어 +1.7%.
   달러 5일 연속 상승, 달러/엔 161엔 위 개입 경계, 커브 전반 +2~4bp, 유가 +0.7%, 금 +1.5%
 - TreasuryBonds 12/2: 10년 5.08%, 30년-10년 35bp, 10년-2년 21bp, WTI 87.04달러(+0.9%), 금 3,679.10달러(+1.5%),
   DXY 104.85(2025년 3월 이후 최고), USD/JPY 160.84. ADP 11월 76,000명(10월 67,000으로 하향)
 - Morningstar/Dow Jones 12/2: Comex 금 12월물 3,651.90달러(+1.43%)
 - Sharecast 12/2: ADP 76,000(예상 80,000), 서비스 73,000·교육보건 40,000·여가 18,000·금융 13,000·재화 3,000.
   모기지 신청 -3.6%, 30년 고정 7.28%. 머시 -15.38%, ARE -8.65%, 포드 -6.90%
 - CNBC 12/2: 엔비디아 젠슨 황 12/1 하원 외교위·중국특위 11시간 비공개 질의, 믹스 의원 "칩 유출 인정" 주장,
   매스트 위원장 "의도적 무지", 루비오 "엔비디아 전면 협조", 12/3 상원 은행위 공개 증언.
   스노우플레이크 3Q 매출 17억4,000만 달러(예상 5% 상회)·애저 수십억 달러 약정·CFO 교체, 시간외 +7%.
   세일즈포스 4Q 가이던스 매출 121.4억~122.9억 달러(예상 123.4억), EPS 3.39~3.41달러(예상 3.55), 시간외 -10%.
   C3.ai -19%(3Q 매출 가이던스 4,700만~5,700만 달러 vs 예상 5,700만)
 - 이미지: 데이터 카드 6장(1200×1600, 로컬 PIL), AI 생성 0장.
"""
from brand_bf_common import publish

SLUG = "us-close-december-2-2026-dow-seventh-straight-nvidia-washington-ai-software-split-2026-12-03"
C = "/images/products/mk-1203-cover.jpg"
G1 = "/images/products/mk-1203-nvidia.jpg"
G2 = "/images/products/mk-1203-rates.jpg"
G3 = "/images/products/mk-1203-ai.jpg"
G4 = "/images/products/mk-1203-breadth.jpg"
G5 = "/images/products/mk-1203-week.jpg"

KO = """12월 2일 뉴욕은 한 방향으로 움직이지 않았다. 다우 산업지수는 51,257.32로 0.63%(321.99포인트) 올랐고, S&P 500은 7,401.26으로 0.04% 내렸다. 나스닥 종합은 24,689.01로 0.45% 빠졌다. 같은 날, 같은 시장에서 지수 세 개가 서로 다른 말을 했다.

다우만 웃은 이유는 어렵지 않다. 돈이 기술주에서 나와 다른 곳으로 갔기 때문이다. 헬스케어와 금융, 유틸리티, 산업재가 올랐고 커뮤니케이션 서비스와 반도체가 밀렸다. S&P 500 11개 섹터 가운데 7개가 상승하고 4개가 하락했다. 지수는 보합이었지만 그 안에서는 큰 이동이 있었다.

1. 다우, 7거래일 연속 상승
다우가 이날까지 7거래일 연속 올랐다. 2025년 5월 이후 가장 긴 연속 상승이다. 지수 상승을 이끈 종목은 암젠(2.60%), 맥도날드(2.49%), IBM(2.48%), 유나이티드헬스(2.47%), 버라이즌(2.18%), 시스코(2.16%), 비자(1.92%)였다. 소비재·금융·헬스케어처럼 금리와 AI 투자 사이클에서 한 발 떨어진 회사들이다.

반대로 S&P 500은 이날 4거래일 연속 상승을 하루 차이로 놓쳤다. 지수가 사상최고에서 내려오기 시작한 약 두 달 전 이후 첫 4일 연속 상승이 걸린 자리였다. 0.04%는 그 문턱에 미치지 못한 숫자다.

2. 엔비디아 -3%, 워싱턴이 다시 재료가 됐다
엔비디아는 151.72달러로 3.00% 내렸다. 시간외에서는 150.42달러로 0.86% 더 밀렸다. 10월 6일 사상최고 종가와 비교하면 여전히 35%가량 낮은 가격이다.

이날 하락의 출발점은 실적이 아니라 정치였다. 젠슨 황 최고경영자는 12월 1일 하원 외교위원회와 중국공산당 특별위원회의 비공개 면담에 11시간 넘게 응했다. 하원 외교위 간사 그레고리 믹스 의원은 그가 "일부 엔비디아 칩이 중국으로 유출됐다는 데 이제 동의한다"고 증언했다고 밝혔다. 외교위원장 브라이언 매스트는 기자들에게 국가안보와 칩의 접점에 "의도적 무지"가 있다고 말했다.

로이터는 중국의 텐센트·알리바바·바이트댄스가 미국의 규제 이후 엔비디아 예산을 자국 칩으로 돌리고 있다고 보도했다. 마코 루비오 국무장관은 엔비디아가 칩 유출 조사에 전면 협조하겠다고 밝혔다고 전해졌다. 남은 일정은 12월 3일 상원 은행위원회 공개 증언이다.

3. AI 소프트웨어에서도 사고 파는 곳이 갈렸다
장 마감 후에는 AI 소프트웨어 기업들의 성적표가 쏟아졌고, 반응은 정반대로 갈렸다.

스노우플레이크는 시간외에서 7.05% 올라 319.80달러를 기록했다. 정규장 종가는 298.75달러로 0.32% 내린 상태였다. 3분기 매출은 17억4,000만 달러로 시장 예상을 5% 넘게 웃돌았고, 마이크로소프트와의 애저 지출 약정을 수십억 달러 규모로 늘렸다. 연간 매출 전망도 상향했다. 조정 주당순이익은 예상을 밑돌았지만, 시장은 매출과 계약을 봤다.

세일즈포스는 시간외에서 10.84% 빠져 171.52달러가 됐다. 정규장에서는 192.37달러로 1.09% 내렸다. 3분기 매출 116억3,000만 달러(전년비 13% 증가)와 조정 주당순이익 4.14달러는 모두 예상을 넘었다. 문제는 다음 분기였다. 4분기 가이던스로 매출 121억4,000만~122억9,000만 달러, 주당순이익 3.39~3.41달러를 제시했는데 시장 예상은 각각 123억4,000만 달러와 3.55달러였다. 환율 요인만 5,000만 달러 부담이라고 회사는 설명했다.

C3.ai는 19% 급락했다. 3분기 매출 가이던스를 4,700만~5,700만 달러로 제시해 시장 예상 5,700만 달러에 못 미쳤다. 2분기 조정 매출총이익률도 45.1%로 예상 46.4%를 밑돌았다.

같은 날, 같은 'AI 소프트웨어' 안에서 데이터 인프라는 사고 애플리케이션은 팔렸다. 지금 시장이 묻는 것은 AI를 쓰느냐가 아니라 AI로 얼마를 버느냐다.

4. 금리 5.08%, 달러는 19개월 최고
주식이 갈린 날 채권은 한 방향이었다. 10년물 국채금리는 5.08%로 3bp 올랐다. 2년물과의 격차는 21bp 안팎으로 좁아졌고 30년물은 10년물보다 35bp 높은 수준을 유지했다. 커브 전반이 2~4bp씩 올랐다.

재료는 고용이었다. ADP가 집계한 11월 민간고용은 7만6,000명으로 예상(7만5,000~8만 명)에 살짝 못 미쳤고, 10월 수치는 8만6,000명에서 6만7,000명으로 내려갔다. 서비스업이 7만3,000명을 채웠고 교육·보건이 4만 명, 여가·외식이 1만8,000명, 금융이 1만3,000명이었다. 재화 생산은 3,000명에 그쳤다.

그런데도 금리는 올랐다. 물가가 3.8%에서 내려오지 않는 한 연준이 멈출 이유가 약하다는 해석이 우세했기 때문이다. 모기지 신청은 3.6% 줄었고 30년 고정금리는 7.28%로 세 주 만에 가장 낮았다.

달러지수는 104.85로 0.1% 오르며 2025년 3월 이후 가장 높은 수준에 섰다. 5거래일 연속 상승이다. 달러/엔은 160.84엔으로 161엔 선을 넘나들며 일본 당국의 개입 경계감을 다시 키웠다.

국제유가는 서부텍사스산 원유가 배럴당 87.04달러로 0.9% 올랐다. 장중에는 88달러를 넘었다. 금은 12월물 기준 온스당 3,651.90달러로 1.43% 올랐고, 구리는 1.6% 상승했다. 변동성지수(VIX)는 18.38로 4.6% 내렸다. 비트코인은 5만9,000달러 선까지 밀렸고, 공포·탐욕지수는 12(극단적 공포)였다.

5. 섹터 교체인가, 경기 둔화인가
이날 약한 쪽은 소비와 부동산이었다. 머시는 15.38% 빠지며 2020년 이후 최악의 하루를 보냈다. 알렉산드리아 리얼에스테이트(-8.65%), 포드(-6.90%), 제너럴모터스(-4.39%)도 동반 하락했다. 반면 헬스케어는 1.7% 올랐고, 금융과 유틸리티도 상승했다.

기술주 안에서도 마이크론(-1.65%), 샌디스크(-4.05%), 퀄컴(-2.33%), 인텔(-3%)처럼 메모리·반도체가 약했고, 알파벳은 2.78% 내렸다. 반대로 아마존은 보합, 애플은 0.07% 내리는 데 그쳤고 테슬라는 0.04% 올랐다.

지수는 거의 움직이지 않았지만 그 아래에서는 돈이 옮겨 다녔다. 문제는 이 이동이 '기술주 차익실현'에서 끝나느냐, '경기 둔화'로 번지느냐다. 아직은 전자 쪽에 가깝다. 다만 소비재 종목의 낙폭이 커지면 이야기가 달라진다.

6. 12월 3~10일
12월 3일: ISM 서비스업지수(예상 54.6), 10월 내구재 주문, 젠슨 황의 상원 은행위원회 공개 증언.
12월 4일: 11월 비농업 고용보고서. 시장 예상은 8만8,000~9만 명, 실업률 4.1% 유지, 시간당 평균임금 상승률 3.0%다. 10월 16만5,000명에서 크게 낮아지는 숫자다.
12월 9일: FOMC. 11월 27일 CME 페더워치 기준 25bp 인상 확률은 99%대다.
12월 10일: 11월 소비자물가지수. 결정 다음 날이라 12월 금리는 못 바꾸지만 1월 기대는 흔든다.
12월 11일: 러셀 지수 12월 편입 결정(12월 14일 반영).

한 줄 정리
12월 2일 미국 증시는 다우 51,257.32(+0.63%)로 7거래일 연속 상승, S&P 500 7,401.26(-0.04%), 나스닥 24,689.01(-0.45%)로 갈렸다. 엔비디아는 워싱턴 리스크로 3.00% 내린 151.72달러, 필라델피아 반도체지수는 2.59% 하락했다. 장 마감 후에는 스노우플레이크가 시간외 7.05% 오르고 세일즈포스가 10.84% 빠지며 AI 소프트웨어 안에서도 온도차를 보였다. 10년물 금리는 5.08%, 달러지수는 104.85로 2025년 3월 이후 최고, 금은 3,651.90달러로 1.43% 올랐다. 12월 3일 황의 상원 증언과 12월 4일 고용보고서가 이번 주 방향을 가른다."""

EN = """New York did not move in one direction on 2 December. The Dow Jones Industrial Average rose 0.63%, or 321.99 points, to 51,257.32. The S&P 500 slipped 0.04% to 7,401.26 and the Nasdaq Composite fell 0.45% to 24,689.01. Three indexes, one session, three different messages.

The reason the Dow stood alone is not complicated. Money left technology and went elsewhere. Healthcare, financials, utilities and industrials rose; communication services and semiconductors fell. Seven of the S&P 500's eleven sectors advanced and four declined. The index barely moved; underneath it, a great deal did.

1. The Dow's seventh straight gain
The Dow has now risen for seven consecutive sessions, its longest run since May 2025. The stocks that carried it were Amgen (+2.60%), McDonald's (+2.49%), IBM (+2.48%), UnitedHealth (+2.47%), Verizon (+2.18%), Cisco (+2.16%) and Visa (+1.92%) — consumer, financial and healthcare names that sit a step away from the rate and AI capex cycle.

The S&P 500, by contrast, missed a fourth straight gain by a hair. That would have been its first four-day run since it began falling from its record almost two months ago. It finished 0.04% short.

2. Nvidia falls 3% as Washington becomes the story again
Nvidia fell 3.00% to 151.72 dollars and gave up another 0.86% after hours to 150.42. It remains roughly 35% below its record close of 6 October.

The trigger was politics, not earnings. Chief executive Jensen Huang spent more than 11 hours in closed-door sessions with the House Foreign Affairs Committee and the House Select Committee on China on 1 December. Representative Gregory Meeks, the ranking Democrat on Foreign Affairs, said Huang testified that he now agrees some Nvidia chips were diverted to China. Chairman Brian Mast told reporters there is "willful blindness" at the intersection of national security and the company's chips.

Reuters reported that Tencent, Alibaba and ByteDance are shifting Nvidia budgets to domestic chips after US restrictions. Secretary of State Marco Rubio said Nvidia has told the government it will cooperate fully with any diversion investigation. Huang testifies publicly before the Senate Banking Committee on 3 December.

3. Inside AI software, buyers and sellers split
After the close the AI software earnings arrived, and the market answered in opposite directions.

Snowflake rose 7.05% after hours to 319.80 dollars, having closed the regular session at 298.75, down 0.32%. Third-quarter revenue of 1.74 billion dollars beat consensus by more than 5%, the company expanded its Microsoft partnership with a multi-billion-dollar Azure commitment and raised its full-year product revenue outlook. Adjusted earnings per share missed, but the market looked at revenue and contracts.

Salesforce fell 10.84% after hours to 171.52 dollars, after closing at 192.37, down 1.09%. Third-quarter revenue of 11.63 billion dollars, up 13% year over year, and adjusted earnings of 4.14 dollars a share both beat estimates. The problem was guidance: fourth-quarter revenue of 12.14 to 12.29 billion dollars and earnings of 3.39 to 3.41 dollars against consensus of 12.34 billion and 3.55 dollars, with a 50 million dollar foreign-exchange headwind.

C3.ai dropped 19% after guiding third-quarter revenue to 47 to 57 million dollars against a 57 million dollar consensus, and reporting a second-quarter adjusted gross margin of 45.1% versus 46.4% expected.

Within the same category on the same day, data infrastructure was bought and applications were sold. The question the market is asking is no longer whether a company uses AI, but how much money it makes from it.

4. Yields at 5.08%, the dollar at a 19-month high
Bonds moved in one direction while stocks split. The 10-year Treasury yield rose 3 basis points to 5.08%, narrowing its gap to the two-year to about 21 basis points, with the 30-year about 35 basis points above the 10-year. Yields rose 2 to 4 basis points across the curve.

The data was employment. ADP's November private payrolls came in at 76,000, slightly below forecasts of 75,000 to 80,000, and October was revised down to 67,000 from 86,000. Services added 73,000, with education and health up 40,000, leisure and hospitality 18,000 and financial activities 13,000; goods producers added just 3,000.

Yields rose anyway, on the view that with inflation at 3.8% the Fed has little reason to stop. Mortgage applications fell 3.6% and the 30-year fixed rate eased to 7.28%, its lowest in three weeks.

The dollar index rose 0.1% to 104.85, its highest since March 2025 and a fifth straight gain. The dollar traded at 160.84 yen, hovering above 161 at times and keeping intervention watch alive in Tokyo.

West Texas Intermediate rose 0.9% to 87.04 dollars a barrel after trading above 88. Gold for December delivery settled 1.43% higher at 3,651.90 dollars an ounce and copper gained 1.6%. The VIX fell 4.6% to 18.38. Bitcoin slid to around 59,000 dollars with the fear-and-greed index at 12, extreme fear.

5. Rotation or slowdown?
The weak side of the tape was consumer and real estate. Macy's fell 15.38%, its worst day since 2020, alongside Alexandria Real Estate (-8.65%), Ford (-6.90%) and General Motors (-4.39%). Healthcare rose 1.7%, and financials and utilities also gained.

Inside technology the losses were concentrated in memory and semiconductors: Micron (-1.65%), Sandisk (-4.05%), Qualcomm (-2.33%) and Intel (-3%), with Alphabet down 2.78%. Amazon was flat, Apple lost 0.07% and Tesla gained 0.04%.

The index hardly moved, but money moved underneath it. The question is whether this ends as profit-taking in technology or turns into a growth scare. For now it looks more like the former, though a deepening slide in consumer names would change that.

6. 3 to 10 December
3 December: ISM services (54.6 expected), October durable goods and Huang's public Senate Banking testimony.
4 December: November payrolls, with consensus at 88,000 to 90,000, unemployment steady at 4.1% and average hourly earnings at 3.0%, down sharply from October's 165,000.
9 December: the FOMC, with a quarter-point increase around 99% priced on 27 November CME data.
10 December: November CPI, the day after the decision — too late for December, early enough for January.
11 December: FTSE Russell's December index decision, effective 14 December.

One line
US stocks split on 2 December: the Dow rose 0.63% to 51,257.32 for a seventh straight gain, the S&P 500 slipped 0.04% to 7,401.26 and the Nasdaq fell 0.45% to 24,689.01. Nvidia lost 3.00% to 151.72 dollars on Washington risk and the Philadelphia Semiconductor Index fell 2.59%. After the bell Snowflake rose 7.05% and Salesforce fell 10.84%, splitting AI software too. The 10-year yield reached 5.08%, the dollar index 104.85, its highest since March 2025, and gold settled at 3,651.90 dollars, up 1.43%. Huang's Senate testimony on 3 December and payrolls on 4 December decide the week."""

JA = """12月2日のニューヨークは一方向には動かなかった。ダウ工業株30種は51,257.32へ0.63%(321.99ポイント)高、S&P500は7,401.26へ0.04%安、ナスダック総合は24,689.01へ0.45%安。同じ日、同じ市場で3つの指数が別のことを言った。

ダウだけが上がった理由は単純だ。資金がテクノロジーから抜けて別の場所へ向かった。ヘルスケア、金融、公益、資本財が上昇し、コミュニケーションサービスと半導体が下げた。S&P500の11セクターのうち7つが上昇、4つが下落。指数はほぼ動かなかったが、中身では大きな移動があった。

1. ダウ、7営業日連続高
ダウはこの日で7営業日連続の上昇。2025年5月以来最も長い連騰だ。牽引したのはアムジェン(+2.60%)、マクドナルド(+2.49%)、IBM(+2.48%)、ユナイテッドヘルス(+2.47%)、ベライゾン(+2.18%)、シスコ(+2.16%)、ビザ(+1.92%)。金利とAI投資のサイクルから一歩離れた顔ぶれだ。

一方のS&P500は4営業日連続高をわずかに逃した。史上最高値から下げ始めてから約2か月、初の4日続伸がかかっていた。0.04%はその扉に届かなかった。

2. エヌビディア3%安、ワシントンが再び材料に
エヌビディアは151.72ドルへ3.00%安。時間外でも150.42ドルへ0.86%下げた。10月6日の最高値終値と比べれば依然として約35%低い。

きっかけは決算ではなく政治だった。ジェンセン・フアンCEOは12月1日、下院外交委員会と中国共産党特別委員会の非公開会合に11時間以上臨んだ。下院外交委員会の筆頭理事グレゴリー・ミークス議員は、同氏が「一部のエヌビディア製チップが中国に流出したことに今は同意する」と証言したと明らかにした。ブライアン・マスト委員長は国家安全保障とチップの接点に「意図的な無知」があると記者団に語った。

ロイターは、テンセント、アリババ、バイトダンスが米国の規制後、エヌビディア向け予算を自国製チップへ移していると報じた。ルビオ国務長官は、エヌビディアが流出調査に全面的に協力すると政府に伝えたと述べた。残る日程は12月3日の上院銀行委員会での公開証言だ。

3. AIソフトウェアでも買う場所と売る場所が分かれた
引け後にはAIソフトウェア各社の決算が並び、反応は正反対に分かれた。

スノーフレークは時間外で7.05%高の319.80ドル。通常取引の終値は298.75ドルで0.32%安だった。7-9月期売上高は17億4,000万ドルで市場予想を5%以上上回り、マイクロソフトとのAzure支出契約を数十億ドル規模に拡大した。年間売上見通しも上方修正した。調整EPSは予想を下回ったが、市場は売上と契約を見た。

セールスフォースは時間外で10.84%安の171.52ドル。通常取引は192.37ドルで1.09%安だった。7-9月期売上高116億3,000万ドル(前年比13%増)、調整EPS 4.14ドルはともに予想超え。問題は次期だ。10-12月期の売上高を121億4,000万〜122億9,000万ドル、EPSを3.39〜3.41ドルとし、市場予想の123億4,000万ドル、3.55ドルを下回った。為替だけで5,000万ドルの逆風という。

C3.aiは19%急落。7-9月期の売上高見通しを4,700万〜5,700万ドルとし、市場予想5,700万ドルに届かなかった。4-6月期の調整売上総利益率も45.1%で予想46.4%を下回った。

同じ日、同じ「AIソフトウェア」の中でデータ基盤は買われ、アプリケーションは売られた。市場が問うのはAIを使うかどうかではなく、AIでどれだけ稼ぐかだ。

4. 金利5.08%、ドルは19か月ぶり高値
株式が分かれた日、債券は一方向だった。10年債利回りは3bp上昇して5.08%。2年債との差は約21bpに縮み、30年債は10年債を約35bp上回る。カーブ全体で2〜4bp上昇した。

材料は雇用だ。ADPの11月民間雇用は7万6,000人で予想(7万5,000〜8万人)をわずかに下回り、10月は8万6,000人から6万7,000人へ下方改定された。サービスが7万3,000人を稼ぎ、教育・医療が4万人、レジャー・外食が1万8,000人、金融が1万3,000人。財生産は3,000人にとどまった。

それでも金利は上がった。物価が3.8%から下がらない限りFRBが止まる理由は弱い、という見方が勝ったためだ。住宅ローン申請は3.6%減り、30年固定金利は7.28%と3週間ぶり低水準になった。

ドル指数は0.1%高の104.85。2025年3月以来の高値で5営業日連続の上昇だ。ドル/円は160.84円、161円前後で推移し、日本の介入警戒を再び強めた。

WTI原油は1バレル87.04ドルへ0.9%上昇。時間外に88ドルを超える場面もあった。金は12月限で1トロイオンス3,651.90ドルへ1.43%高、銅は1.6%高。VIXは4.6%低下の18.38。ビットコインは5万9,000ドル台へ下落し、恐怖・強欲指数は12(極度の恐怖)だった。

5. セクター交替か、景気減速か
この日の弱い側は消費と不動産だった。メイシーズは15.38%安で2020年以来最悪の1日。アレクサンドリア・リアルエステート(-8.65%)、フォード(-6.90%)、GM(-4.39%)も下げた。一方ヘルスケアは1.7%高、金融と公益も上昇した。

テクノロジー内でもマイクロン(-1.65%)、サンディスク(-4.05%)、クアルコム(-2.33%)、インテル(-3%)とメモリ・半導体が弱く、アルファベットは2.78%安。アマゾンは横ばい、アップルは0.07%安、テスラは0.04%高だった。

指数はほとんど動かなかったが、その下で資金は移動した。この移動が「テクノロジーの利益確定」で終わるのか、「景気減速」に広がるのか。今は前者に近い。ただ消費関連の下げが深くなれば話は変わる。

6. 12月3日〜10日
12月3日: ISM非製造業(予想54.6)、10月耐久財受注、フアン氏の上院銀行委員会公開証言。
12月4日: 11月雇用統計。市場予想は8万8,000〜9万人、失業率4.1%維持、平均時給3.0%。10月の16万5,000人から大きく減る数字だ。
12月9日: FOMC。11月27日時点のCMEフェドウォッチで25bp利上げ確率は99%台。
12月10日: 11月CPI。決定翌日で12月は変えられないが、1月の期待は動かす。
12月11日: ラッセル指数の12月採用決定(12月14日反映)。

一言まとめ
12月2日の米国株はダウ51,257.32(+0.63%)で7営業日続伸、S&P500 7,401.26(-0.04%)、ナスダック24,689.01(-0.45%)と分かれた。エヌビディアはワシントン警戒で3.00%安の151.72ドル、SOX指数は2.59%安。引け後はスノーフレークが時間外7.05%高、セールスフォースが10.84%安となり、AIソフトウェア内でも温度差が出た。10年債は5.08%、ドル指数は104.85で2025年3月以来の高値、金は3,651.90ドルへ1.43%高。12月3日のフアン氏証言と12月4日の雇用統計が今週の方向を決める。"""

ZH = """12月2日的纽约没有朝一个方向走。道指涨0.63%（321.99点）至51,257.32，标普500跌0.04%至7,401.26，纳指跌0.45%至24,689.01。同一个交易日，三个指数给出了三种答案。

道指独自上涨的理由并不复杂：资金从科技股流出，去了别处。医疗保健、金融、公用事业和工业上涨，通信服务与半导体下跌。标普500十一个板块中七个上涨、四个下跌。指数几乎没动，内部却发生了大挪移。

1. 道指七连涨
道指已连续七个交易日上涨，为2025年5月以来最长。领涨的是安进（+2.60%）、麦当劳（+2.49%）、IBM（+2.48%）、联合健康（+2.47%）、威瑞森（+2.18%）、思科（+2.16%）、Visa（+1.92%）——消费、金融和医疗这类与利率和AI资本开支周期隔开一步的公司。

标普500则差一点错过四连涨。那将是它从近两个月前开始自历史高点回落以来的首次四连涨，最终以0.04%之差落空。

2. 英伟达跌3%，华盛顿再度成为题材
英伟达跌3.00%至151.72美元，盘后再跌0.86%至150.42美元，仍比10月6日的历史最高收盘低约35%。

当天的起点不是业绩，而是政治。黄仁勋12月1日在众议院外交委员会与中共问题特别委员会的非公开会议上接受了超过11小时的问询。外交委员会民主党首席议员格雷戈里·米克斯称，黄仁勋作证时表示"现在同意部分英伟达芯片被转运至中国"。主席布莱恩·马斯特对记者称，在国家安全与芯片的交汇处存在"刻意视而不见"。

路透报道，腾讯、阿里巴巴和字节跳动在美国限制后正把英伟达预算转向国产芯片。国务卿鲁比奥表示，英伟达已告知政府将全面配合任何芯片外流调查。下一个日程是12月3日参议院银行委员会的公开作证。

3. 同样是AI软件，买卖分家
收盘后AI软件公司的财报集中出炉，市场反应截然相反。

Snowflake盘后涨7.05%至319.80美元，正股收于298.75美元、跌0.32%。第三财季营收17.4亿美元，超出预期5%以上；与微软的Azure支出承诺扩大到数十亿美元规模，并上调全年营收指引。调整后每股收益不及预期，但市场看的是营收与合同。

Salesforce盘后跌10.84%至171.52美元，正股收于192.37美元、跌1.09%。第三财季营收116.3亿美元（同比增13%）、调整后每股收益4.14美元均超预期。问题在指引：第四财季营收121.4亿至122.9亿美元、每股收益3.39至3.41美元，市场预期为123.4亿美元和3.55美元，另有5,000万美元汇率逆风。

C3.ai暴跌19%。公司将第三财季营收指引定为4,700万至5,700万美元，低于市场预期的5,700万美元；第二财季调整后毛利率45.1%，也低于预期的46.4%。

同一天、同一个"AI软件"里，数据基础设施被买入，应用软件被卖出。市场问的不再是用不用AI，而是靠AI赚多少钱。

4. 收益率5.08%，美元创19个月新高
股票分化的同一天，债市只有一个方向。10年期美债收益率升3个基点至5.08%，与2年期利差收窄至约21个基点，30年期比10年期高约35个基点。曲线整体上行2至4个基点。

材料是就业。ADP公布的11月民间就业增加7.6万人，略低于7.5万至8万的预期，10月由8.6万下修至6.7万。服务业贡献7.3万，其中教育医疗4万、休闲餐饮1.8万、金融1.3万，商品生产仅3,000。

收益率仍然上行，因为通胀停留在3.8%，市场认为美联储缺少停下的理由。抵押贷款申请下降3.6%，30年固定利率降至7.28%，为三周最低。

美元指数涨0.1%至104.85，为2025年3月以来最高，连续第五个交易日上涨。美元兑日元报160.84，在161附近徘徊，再度引发日本干预的警惕。

WTI原油涨0.9%至每桶87.04美元，盘中一度突破88美元。12月交割的黄金结算价涨1.43%至每盎司3,651.90美元，铜涨1.6%。VIX跌4.6%至18.38。比特币跌至5.9万美元附近，恐惧与贪婪指数为12（极度恐惧）。

5. 板块轮动还是景气放缓
当天最弱的是消费与房地产。梅西百货跌15.38%，为2020年以来最差单日；亚历山德里亚房地产（-8.65%）、福特（-6.90%）、通用汽车（-4.39%）同步下跌。医疗保健涨1.7%，金融与公用事业也上涨。

科技内部，美光（-1.65%）、闪迪（-4.05%）、高通（-2.33%）、英特尔（-3%）等存储与半导体走弱，Alphabet跌2.78%。亚马逊持平，苹果跌0.07%，特斯拉涨0.04%。

指数几乎没动，但资金在下面换了位置。问题在于这轮移动是"科技股获利了结"还是"景气放缓"的开端。目前更接近前者，但消费类跌幅若继续扩大，故事就会改写。

6. 12月3日至10日
12月3日：ISM非制造业（预期54.6）、10月耐用品订单、黄仁勋在参议院银行委员会公开作证。
12月4日：11月非农就业，市场预期8.8万至9万，失业率维持4.1%，平均时薪增3.0%，较10月的16.5万明显放缓。
12月9日：FOMC，11月27日CME数据显示加息25个基点概率在99%左右。
12月10日：11月CPI，公布于决议次日，改不了12月，能动摇1月。
12月11日：富时罗素12月指数决定，12月14日生效。

一句话总结
12月2日美股分化：道指涨0.63%至51,257.32，七连涨；标普500跌0.04%至7,401.26，纳指跌0.45%至24,689.01。英伟达因华盛顿风险跌3.00%至151.72美元，费半跌2.59%。盘后Snowflake涨7.05%、Salesforce跌10.84%，AI软件同样分化。10年期收益率5.08%，美元指数104.85为2025年3月以来最高，黄金结算价3,651.90美元、涨1.43%。12月3日黄仁勋作证与12月4日就业报告决定本周方向。"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "report",
    "store": "K-Trend Market",
    "priceKrw": 0,
    "releaseDate": "2026-12-03",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5],
    "affiliateUrl": "https://stock.naver.com/",
    "affiliatePlatform": "Coupang",
    "i18n": {
        "ko": {
            "title": "다우만 7거래일 연속 상승 — 엔비디아 -3%, S&P500 보합·나스닥 -0.45%, 10년물 5.08%",
            "summary": "12월 2일 미국 증시는 다우 51,257.32(+0.63%)로 7거래일 연속 상승(2025년 5월 이후 최장), S&P 500 7,401.26(-0.04%), 나스닥 24,689.01(-0.45%)로 갈렸다. 엔비디아는 12/1 하원 11시간 질의 여파로 151.72달러(-3.00%), 필라델피아 반도체지수는 9,626.80(-2.59%)이었다. 장 마감 후 스노우플레이크는 매출·애저 계약 상향으로 시간외 +7.05%, 세일즈포스는 4분기 가이던스 미달로 -10.84%, C3.ai는 -19%였다. 10년물 금리는 5.08%(+3bp), 달러지수는 104.85로 2025년 3월 이후 최고, WTI는 87.04달러(+0.9%), 금은 3,651.90달러(+1.43%)였다. 12월 3일 황 상원 증언과 12월 4일 고용보고서가 남았다.",
            "description": KO,
            "tasteReview": [
                "12/2 종가: 다우 51,257.32(+321.99, +0.63%, 7거래일 연속·2025년 5월 이후 최장) · S&P500 7,401.26(-2.94, -0.04%) · 나스닥 24,689.01(-111.04, -0.45%) · 필반도체 9,626.80(-256.39, -2.59%) · 러셀2000 2,781.24(+15.18, +0.55%)",
                "섹터: 11개 중 7개 상승·4개 하락. 헬스케어 +1.7%, 커뮤니케이션 서비스 -1.5%. 다우 상승 상위 암젠 +2.60%·맥도날드 +2.49%·IBM +2.48%·유나이티드헬스 +2.47%·버라이즌 +2.18%·시스코 +2.16%·비자 +1.92%",
                "엔비디아(NVDA): 151.72(-3.00%), 시간외 150.42(-0.86%), 10/6 최고 종가 대비 약 35% 아래. 12/1 하원 외교위·중국특위 11시간 비공개 질의, 믹스 의원 '칩 유출 인정' 주장, 매스트 위원장 '의도적 무지', 루비오 '전면 협조', 12/3 상원 공개 증언",
                "AI 소프트웨어(장 마감 후): 스노우플레이크 정규장 298.75(-0.32%) → 시간외 319.80(+7.05%), 3분기 매출 17억4,000만 달러(예상 5%↑)·애저 수십억 달러 약정·CFO 교체. 세일즈포스 정규장 192.37(-1.09%) → 시간외 171.52(-10.84%), 3분기 매출 116억3,000만 달러(+13%)·EPS 4.14달러 예상 초과, 4분기 가이던스 매출 121.4억~122.9억(예상 123.4억)·EPS 3.39~3.41(예상 3.55). C3.ai -19%(3분기 매출 가이던스 4,700만~5,700만 vs 예상 5,700만, 2분기 총이익률 45.1% vs 46.4%)",
                "금리·환율: 10년물 5.08%(+3bp), 10-2년 스프레드 약 21bp, 30년물은 10년물보다 약 35bp 위. 달러지수 104.85(+0.1%, 2025년 3월 이후 최고·5거래일 연속), 달러/엔 160.84",
                "원자재·변동성: WTI 87.04달러(+0.9%, 장중 88달러 돌파), Comex 금 12월물 3,651.90달러(+1.43%), 구리 +1.6%, VIX 18.38(-4.6%), 비트코인 약 5만9,000달러·공포탐욕 12",
                "지표: ADP 11월 민간고용 +7만6,000(예상 7만5,000~8만, 10월 8만6,000→6만7,000 하향). 서비스 +7만3,000(교육·보건 4만·여가 1만8,000·금융 1만3,000), 재화 +3,000. 모기지 신청 -3.6%, 30년 고정 7.28%",
                "약한 쪽: 머시 -15.38%(2020년 이후 최악), 알렉산드리아 리얼에스테이트 -8.65%, 포드 -6.90%, GM -4.39%, 알파벳 -2.78%, 마이크론 -1.65%, 샌디스크 -4.05%, 퀄컴 -2.33%, 인텔 -3%",
                "일정: 12/3 ISM 서비스(54.6)·내구재·황 상원 증언, 12/4 11월 비농업(8만8,000~9만)·실업률 4.1%·평균시급 3.0%, 12/9 FOMC(25bp 확률 99%대), 12/10 CPI, 12/11 러셀 결정(12/14 반영)",
            ],
            "tips": "본 글은 공개된 시세·보도·지표를 정리한 정보 기록이며 특정 종목의 매수·매도를 권유하지 않습니다. 지수·종목 가격은 2026년 12월 2일 정규장 종가(Yahoo Finance), 시간외 가격은 12월 2일 저녁(ET) 기준으로 변동 중 값입니다. 금리는 12월 2일 결제가, 금은 12월물 Comex 결제가, 유가·달러·환율은 12월 2일 뉴욕장 기준입니다. ADP를 비롯한 지표와 일정·예상치는 각 기관 발표 기준이며 변경될 수 있습니다.",
        },
        "en": {
            "title": "The Dow's Seventh Straight Gain — Nvidia Down 3%, S&P 500 Flat, Nasdaq -0.45%, 10-Year at 5.08%",
            "summary": "US stocks split on 2 December: the Dow rose 0.63% to 51,257.32 for a seventh straight session, its longest run since May 2025, while the S&P 500 slipped 0.04% to 7,401.26 and the Nasdaq fell 0.45% to 24,689.01. Nvidia lost 3.00% to 151.72 dollars after more than 11 hours of House questioning, and the Philadelphia Semiconductor Index fell 2.59% to 9,626.80. After the bell Snowflake rose 7.05% on revenue and a larger Azure commitment, Salesforce fell 10.84% on soft fourth-quarter guidance and C3.ai dropped 19%. The 10-year yield was 5.08% (+3bp), the dollar index 104.85, its highest since March 2025, WTI 87.04 dollars (+0.9%) and gold 3,651.90 (+1.43%). Huang's Senate testimony on 3 December and payrolls on 4 December come next.",
            "description": EN,
            "tasteReview": [
                "2 December close: Dow 51,257.32 (+321.99, +0.63%, seventh straight gain and longest since May 2025), S&P 500 7,401.26 (-2.94, -0.04%), Nasdaq 24,689.01 (-111.04, -0.45%), SOX 9,626.80 (-256.39, -2.59%), Russell 2000 2,781.24 (+15.18, +0.55%)",
                "Sectors: seven of eleven up, four down. Healthcare +1.7%, communication services -1.5%. Dow leaders Amgen +2.60%, McDonald's +2.49%, IBM +2.48%, UnitedHealth +2.47%, Verizon +2.18%, Cisco +2.16%, Visa +1.92%",
                "Nvidia: 151.72 (-3.00%), after hours 150.42 (-0.86%), about 35% below its 6 October record close. More than 11 hours of closed-door House questioning on 1 December, Meeks saying Huang admitted diversion, Mast citing 'willful blindness', Rubio saying Nvidia will cooperate fully, public Senate testimony on 3 December",
                "AI software after the bell: Snowflake closed 298.75 (-0.32%) and rose to 319.80 (+7.05%) on third-quarter revenue of 1.74 billion dollars, a multi-billion-dollar Azure commitment and a CFO change. Salesforce closed 192.37 (-1.09%) and fell to 171.52 (-10.84%) despite 11.63 billion dollars of revenue (+13%) and 4.14 dollars of adjusted EPS, guiding fourth-quarter revenue to 12.14-12.29 billion against 12.34 billion expected and EPS to 3.39-3.41 against 3.55. C3.ai fell 19% on a 47-57 million dollar revenue guide versus 57 million expected and a 45.1% gross margin versus 46.4%",
                "Rates and FX: 10-year 5.08% (+3bp), 10s-2s about 21bp, 30-year about 35bp above the 10-year. Dollar index 104.85 (+0.1%), highest since March 2025 and a fifth straight gain; dollar/yen 160.84",
                "Commodities and volatility: WTI 87.04 dollars (+0.9%, above 88 intraday), December Comex gold 3,651.90 (+1.43%), copper +1.6%, VIX 18.38 (-4.6%), bitcoin around 59,000 dollars with fear and greed at 12",
                "Data: ADP November private payrolls +76,000 against 75,000-80,000 expected, October revised to 67,000 from 86,000. Services +73,000 (education and health 40,000, leisure 18,000, financial 13,000), goods +3,000. Mortgage applications -3.6%, 30-year fixed 7.28%",
                "Weak side: Macy's -15.38%, worst since 2020; Alexandria Real Estate -8.65%, Ford -6.90%, GM -4.39%, Alphabet -2.78%, Micron -1.65%, Sandisk -4.05%, Qualcomm -2.33%, Intel -3%",
                "Calendar: 3 December ISM services (54.6), durable goods and Huang's Senate testimony; 4 December November payrolls (88,000-90,000) with 4.1% unemployment and 3.0% earnings; 9 December FOMC (a quarter-point move around 99% priced); 10 December CPI; 11 December Russell decision effective 14 December",
            ],
            "tips": "This is a summary of public market data, reporting and indicators, not investment advice. Index and stock prices are regular-session closes on 2 December 2026 from Yahoo Finance; after-hours prices were taken on the evening of 2 December ET and are still moving. Yields are settlement values for 2 December, gold is the December Comex settlement, and oil, the dollar and currencies are New York levels on 2 December. ADP and other indicators, calendar dates and consensus forecasts are as published and can change.",
        },
        "ja": {
            "title": "ダウだけ7営業日続伸 — エヌビディア3%安、S&P500は横ばい・ナスダック0.45%安、10年債5.08%",
            "summary": "12月2日の米国株はダウ51,257.32(+0.63%)で7営業日続伸(2025年5月以来最長)、S&P500 7,401.26(-0.04%)、ナスダック24,689.01(-0.45%)と分かれた。エヌビディアは下院での11時間超の質疑の余波で151.72ドル(-3.00%)、SOX指数は9,626.80(-2.59%)。引け後はスノーフレークが売上とAzure契約の拡大で時間外+7.05%、セールスフォースは10-12月期ガイダンス未達で-10.84%、C3.aiは-19%。10年債は5.08%(+3bp)、ドル指数は104.85で2025年3月以来の高値、WTIは87.04ドル(+0.9%)、金は3,651.90ドル(+1.43%)。12月3日のフアン氏上院証言と12月4日の雇用統計が残る。",
            "description": JA,
            "tasteReview": [
                "12月2日終値: ダウ51,257.32(+321.99、+0.63%、7営業日続伸・2025年5月以来最長)、S&P500 7,401.26(-2.94、-0.04%)、ナスダック24,689.01(-111.04、-0.45%)、SOX 9,626.80(-256.39、-2.59%)、ラッセル2000 2,781.24(+15.18、+0.55%)",
                "セクター: 11中7上昇・4下落。ヘルスケア+1.7%、コミュニケーションサービス-1.5%。ダウ上昇上位はアムジェン+2.60%、マクドナルド+2.49%、IBM+2.48%、ユナイテッドヘルス+2.47%、ベライゾン+2.18%、シスコ+2.16%、ビザ+1.92%",
                "エヌビディア: 151.72(-3.00%)、時間外150.42(-0.86%)、10/6最高値終値比約35%下。12/1に下院外交委・中国特別委で11時間超の非公開質疑、ミークス議員が「流出を認めた」と発言、マスト委員長「意図的な無知」、ルビオ国務長官「全面協力」、12/3に上院公開証言",
                "AIソフトウェア(引け後): スノーフレークは通常取引298.75(-0.32%)→時間外319.80(+7.05%)、7-9月期売上17億4,000万ドル(予想5%超)、Azure数十億ドル契約、CFO交代。セールスフォースは192.37(-1.09%)→171.52(-10.84%)、売上116億3,000万ドル(+13%)・EPS4.14ドルは予想超だが10-12月期売上121.4億〜122.9億(予想123.4億)・EPS3.39〜3.41(予想3.55)。C3.aiは-19%(売上見通し4,700万〜5,700万 vs 予想5,700万、粗利率45.1% vs 46.4%)",
                "金利・為替: 10年債5.08%(+3bp)、10年-2年は約21bp、30年債は10年債より約35bp上。ドル指数104.85(+0.1%、2025年3月以来の高値・5営業日連続)、ドル/円160.84",
                "商品・ボラティリティ: WTI 87.04ドル(+0.9%、時間外に88ドル超)、COMEX金12月限3,651.90ドル(+1.43%)、銅+1.6%、VIX 18.38(-4.6%)、ビットコイン約5万9,000ドル・恐怖強欲指数12",
                "指標: ADP11月民間雇用+7万6,000(予想7万5,000〜8万、10月は8万6,000→6万7,000へ下方改定)。サービス+7万3,000(教育医療4万、レジャー1万8,000、金融1万3,000)、財+3,000。住宅ローン申請-3.6%、30年固定7.28%",
                "弱い側: メイシーズ-15.38%(2020年以来最悪)、アレクサンドリア-8.65%、フォード-6.90%、GM-4.39%、アルファベット-2.78%、マイクロン-1.65%、サンディスク-4.05%、クアルコム-2.33%、インテル-3%",
                "日程: 12/3 ISM非製造業(54.6)・耐久財・フアン氏上院証言、12/4 11月雇用統計(8万8,000〜9万)・失業率4.1%・時給3.0%、12/9 FOMC(25bp確率99%台)、12/10 CPI、12/11 ラッセル決定(12/14反映)",
            ],
            "tips": "本記事は公開された相場データ・報道・指標を整理した情報記録であり、個別銘柄の売買を推奨するものではありません。指数・株価は2026年12月2日通常取引の終値(Yahoo Finance)、時間外は12月2日夕方(ET)時点の変動中の値です。金利は12月2日の決済値、金は12月限COMEX決済値、原油・ドル・為替は12月2日のニューヨーク市場の水準です。ADPなどの指標、日程と予想は各機関の発表に基づき変更されることがあります。",
        },
        "zh": {
            "title": "道指独自七连涨 — 英伟达跌3%，标普500持平、纳指跌0.45%，10年期收益率5.08%",
            "summary": "12月2日美股分化：道指涨0.63%至51,257.32，连续七个交易日上涨，为2025年5月以来最长；标普500跌0.04%至7,401.26，纳指跌0.45%至24,689.01。英伟达在众议院超过11小时问询后跌3.00%至151.72美元，费城半导体指数跌2.59%至9,626.80。盘后Snowflake因营收与Azure合同扩大涨7.05%，Salesforce因第四财季指引不佳跌10.84%，C3.ai跌19%。10年期美债收益率5.08%（+3个基点），美元指数104.85，为2025年3月以来最高，WTI 87.04美元（+0.9%），黄金3,651.90美元（+1.43%）。12月3日黄仁勋参议院作证与12月4日非农数据是接下来的关键。",
            "description": ZH,
            "tasteReview": [
                "12月2日收盘：道指51,257.32（+321.99，+0.63%，七连涨、2025年5月以来最长）、标普500 7,401.26（-2.94，-0.04%）、纳指24,689.01（-111.04，-0.45%）、费半9,626.80（-256.39，-2.59%）、罗素2000 2,781.24（+15.18，+0.55%）",
                "板块：11个中7涨4跌。医疗保健+1.7%，通信服务-1.5%。道指领涨：安进+2.60%、麦当劳+2.49%、IBM+2.48%、联合健康+2.47%、威瑞森+2.18%、思科+2.16%、Visa+1.92%",
                "英伟达：151.72（-3.00%），盘后150.42（-0.86%），较10月6日历史最高收盘低约35%。12月1日在众议院外交委员会与中共问题特别委员会接受逾11小时闭门问询，米克斯称其承认芯片被转运，马斯特称存在'刻意视而不见'，鲁比奥称将全面配合，12月3日参议院公开作证",
                "AI软件（盘后）：Snowflake正股298.75（-0.32%）后盘后319.80（+7.05%），第三财季营收17.4亿美元（超预期5%以上）、Azure数十亿美元承诺、CFO更换。Salesforce 192.37（-1.09%）后盘后171.52（-10.84%），营收116.3亿美元（+13%）、调整EPS 4.14美元超预期，但第四财季指引营收121.4亿至122.9亿（预期123.4亿）、EPS 3.39至3.41（预期3.55）。C3.ai跌19%（营收指引4,700万至5,700万，预期5,700万；毛利率45.1%，预期46.4%）",
                "利率与汇率：10年期5.08%（+3个基点），10年-2年利差约21个基点，30年期比10年期高约35个基点。美元指数104.85（+0.1%，2025年3月以来最高、五连涨），美元/日元160.84",
                "商品与波动率：WTI 87.04美元（+0.9%，盘中突破88），COMEX 12月黄金3,651.90美元（+1.43%），铜+1.6%，VIX 18.38（-4.6%），比特币约5.9万美元、恐惧与贪婪指数12",
                "数据：ADP 11月民间就业+7.6万（预期7.5万至8万，10月由8.6万下修至6.7万）。服务业+7.3万（教育医疗4万、休闲1.8万、金融1.3万），商品生产+3,000。抵押贷款申请-3.6%，30年固定7.28%",
                "弱势：梅西百货-15.38%（2020年以来最差）、亚历山德里亚-8.65%、福特-6.90%、通用汽车-4.39%、Alphabet-2.78%、美光-1.65%、闪迪-4.05%、高通-2.33%、英特尔-3%",
                "日程：12月3日ISM非制造业（54.6）、耐用品、黄仁勋参议院作证；12月4日11月非农（8.8万至9万）、失业率4.1%、时薪3.0%；12月9日FOMC（加息25个基点概率99%左右）；12月10日CPI；12月11日罗素决定（12月14日生效）",
            ],
            "tips": "本文为公开行情、报道与指标的整理记录，不构成任何个股买卖建议。指数与股价为2026年12月2日常规交易收盘（Yahoo Finance），盘后价格为12月2日美东晚间时点的变动值。利率为12月2日结算值，黄金为12月COMEX结算价，原油、美元与汇率为12月2日纽约市场水平。ADP等指标、日程与预期以各机构发布为准，可能变动。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
