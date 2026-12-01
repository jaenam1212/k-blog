#!/usr/bin/env python3
"""트랙1 — 2026-12-02(수) 12월 1일 미국 증시 마감 & 빅테크·화제 AI주 리포트 (4개국어).

실측 근거 (2026-12-02 08:2x KST 확인)
 - 12/1 종가: S&P500 7,404.20(+59.47, +0.81%, 전일 7,344.73), 나스닥 24,800.05(+320.84, +1.31%),
   다우 50,935.33(+111.60, +0.22%, 6거래일 연속 상승), 필반도체 9,883.19(+444.48, +4.71%),
   러셀2000 2,766.06(+14.80, +0.54%) — Yahoo Finance
 - S&P 500 3거래일 연속 상승(할로윈 이후 처음), 나스닥은 2008년 이후 최악의 11월을 보낸 뒤 반등 — AP·Reuters
 - 반도체: 62개 종목 바스켓 시총 +5,500억 달러 이상(NVDA 약 1,000억, AVGO 850억+), AMD +8%(Waymo 자율주행 계약),
   MU +6~8%, PLTR +7%, META +2%, ANT +4%. NVDA는 10/6 사상최고 종가 대비 약 35% 아래 — Yahoo Finance·CNBC
 - 1997년이 마지막으로 12월 첫날 이만큼 강했다(당시 첫날 +5%, 연말까지 -14%). 6번의 강한 12월 출발 중 4번은
   첫날 종가를 연말에 밑돌았다 — Yahoo Finance 계산
 - 젠슨 황: 12/1 하원 외교위·중국공산당 특별위 비공개 면담. 앨리스 황(메가스피드)에게 민감정보를 주지 않았고
   스파이가 아니라고 진술, 혼외관계는 인정. 12/3 상원 은행위 공개 청문회 예정. 하원 외교위원장 브라이언 매스트
   "전방위 피해 평가" 요구·"중국에 엔비디아 칩 파는 CEO는 원치 않아". 트럼프 행정부가 엔비디아 지분 보유를
   검토했다는 보도(Semafor/Bloomberg) — Reuters·CNBC·Yahoo
 - 지표: JOLTS 10월 구인 774만(2024년 5월 이후 최고), ISM 제조업 11월 55.4, 건설지출 +1.7% — Reuters
 - 금리·환율·원자재: 10년물 5.06%(+13bp, 11월 중순 이후 첫 5%대), 2년물 +10bp, 달러지수 +0.4%(4일 연속),
   WTI 86.41달러(+4.87%), 금 3,603.50달러(-0.5%), VIX 19.26(-12.3%), 비트코인 약 6만 달러 — Reuters·CNBC
 - 섹터: 11개 중 6개 상승(산업재 +1.76%, IT +1.66%), 헬스케어 -1.4%, MSFT -2.41%, WMT -2%
 - 종목: MSFT 475.46(-2.41%), AAPL 351.19(-0.79%), ANT 110.76(+4.05%, 애프터아워 108.98), MRVL 153.67(+6.03%,
   애프터아워 144.79). MRVL 3분기 매출 31억5,500만 달러(+52%), 데이터센터 +75%, 4분기 가이던스 예상 상회,
   루멘텀 520억 달러 전액 주식 인수 추진 — Yahoo Finance·실적 발표
 - 이미지: 데이터 카드 6장(1200×1600, 로컬 PIL), AI 생성 0장.
"""
from brand_bf_common import publish

SLUG = "us-close-december-1-2026-semiconductor-best-december-start-yields-five-percent-anthropic-2026-12-02"
C = "/images/products/mk-1202-cover.jpg"
G1 = "/images/products/mk-1202-chips.jpg"
G2 = "/images/products/mk-1202-rates.jpg"
G3 = "/images/products/mk-1202-data.jpg"
G4 = "/images/products/mk-1202-ai.jpg"
G5 = "/images/products/mk-1202-week.jpg"

KO = """12월의 첫 거래일, 뉴욕의 세 지수는 같이 올랐다. S&P 500은 7,404.20으로 0.81%, 나스닥 종합은 24,800.05로 1.31% 올랐고 다우는 50,935.33으로 0.22% 상승했다. 폭은 넓지 않았다. 11개 섹터 중 오른 곳은 6개였고, 나머지는 내렸다. 그래도 방향은 분명했다. 11월에 가장 많이 빠졌던 반도체가 가장 많이 올랐다. 필라델피아 반도체지수는 4.71% 올라 9,883.19를 기록했다.

S&P 500은 이날로 3거래일 연속 상승했다. 할로윈 이후 처음 나온 연속 상승이다. 직전 한 달이 나빴던 걸 감안해야 한다. 나스닥은 2008년 이후 가장 나쁜 11월을 보냈고, S&P 500은 3개월 연속 하락을 마감한 11월이었다. 12월 첫날의 반등은 그래서 '회복'이라기보다 '되돌림의 시작'이다.

1. 반도체가 하루에 5,500억 달러를 만들었다
야후 파이낸스가 집계한 62개 반도체 종목의 시가총액은 이날 5,500억 달러 넘게 늘었다. 엔비디아가 약 1,000억 달러, 브로드컴이 850억 달러 이상을 만들었고, AMD는 자율주행 계약 소식에 8%대, 마이크론은 6%대 올랐다.
이날 상승은 업종 전체가 아니라 'AI 인프라'에 집중됐다. 팔란티어가 7% 올랐고 메타가 2%, 앤트로픽이 4% 올랐다. 반대로 마이크로소프트는 2.41% 내렸고 애플은 0.79% 내렸다. 두 회사는 하루에 시가총액 1,250억 달러 이상을 잃었다. 같은 기술주 안에서도 사는 곳과 파는 곳이 갈렸다.
필라델피아 반도체지수가 12월을 이렇게 강하게 시작한 것은 1997년 이후 거의 30년 만이다. 1997년에도 첫날 5% 가까이 올랐지만, 그해 연말까지 14% 내렸다. 1997년을 포함해 과거 12월 출발이 강했던 6번 가운데 4번은 연말 종가가 첫날 종가를 밑돌았다. 첫날의 숫자가 한 달을 보장하지 않는다는 뜻이다.

2. 엔비디아, 워싱턴에 서다
엔비디아는 156.67달러로 2.70% 올랐다. 10월 6일 사상최고 종가와 비교하면 여전히 35%가량 낮은 가격이다. 그런데 이날 상승에는 숫자보다 정치가 크게 작용했다.
젠슨 황 최고경영자는 12월 1일 하원 외교위원회와 중국공산당 특별위원회의 비공개 면담에 나왔다. 그는 싱가포르 메가스피드 전 임원 앨리스 황에게 민감하거나 기밀인 정보를 주지 않았다고 밝혔고, 그녀가 중국 정보기관의 자산이나 스파이였다고 생각하지 않는다고 말했다. 혼외관계는 인정했다.
시장은 두 가지를 같이 읽었다. 하나는 Semafor가 보도한 '트럼프 행정부가 엔비디아 지분을 보유하는 방안을 검토했다'는 소식이다. 인텔에 이어 엔비디아까지 정부가 지분을 가질 수 있다는 얘기는 주가에 우호적으로 작용했다. 다른 하나는 남은 청문회 일정이다. 황은 12월 3일 상원 은행위원회에서 공개 증언을 한다.
하원 외교위원회의 브라이언 매스트 위원장은 기자들에게 "전방위적인 피해 평가"를 원한다고 말했다. "중국에 엔비디아 칩을 팔려고 하는 사람은 엔비디아 CEO가 되지 않았으면 좋겠다"는 발언도 했다. 워싱턴이 이번 주 황을 놓아주지 않는다는 뜻이고, 반도체 랠리에 남은 변수라는 뜻이기도 하다.

3. 앤트로픽, MSCI 편입 첫날 4%
앤트로픽은 110.76달러로 4.05% 올랐다. 거래량은 1억7,930만 주였다. 11월 30일 종가가 MSCI 글로벌 스탠다드 대형주 지수 편입 기준가였고, 12월 1일부터 효력이 발생했다. 지수를 추종하는 자금이 실제로 들어온 첫날이다.
최근 5거래일 상승률은 26.38%다. 11월 24일 공모가 83달러 아래인 81.91달러까지 내려갔던 종목이 52주 최고가 115.10달러에 4% 차이로 붙었다. 시가총액은 1조4,800억 달러다.
남은 일정은 두 개다. 12월 11일 종가 기준으로 러셀 미국지수 편입이 결정되고 12월 14일 반영된다. 반대로 12월 15일에는 상장 전 주주 물량 최대 3억300만 주의 보호예수가 풀린다. 이날 종가는 지수 편입 수요가 만든 가격이고, 12월 중순 이후는 그 수요가 빠진 뒤의 가격이다.
시간외에서는 108.98달러로 1.61% 내렸다. 정규장 상승분을 다 지키지 못했다.

4. 마벨, 좋은 실적에 시간외 -6%
마벨 테크놀로지는 장 마감 후 3분기 실적을 냈다. 매출은 31억5,500만 달러로 전년 대비 52% 늘었고, 데이터센터 매출은 75% 늘었다. 4분기 가이던스도 시장 예상을 웃돌았다.
정규장에서는 153.67달러로 6.03% 올랐다. 그런데 실적이 나온 뒤 시간외에서 144.79달러로 5.78% 내렸다. 이유는 숫자가 아니라 눈높이다. AI 반도체 종목의 기대치가 그만큼 높아져 있다는 뜻이고, 520억 달러 규모의 루멘텀 인수(전액 주식 교환)를 두고 주주가 부담을 계산하기 시작했다는 뜻이기도 하다.
이날 반도체 랠리가 '실적이 좋아서'가 아니라 '너무 빠졌으니까'라는 해석에 힘을 실어주는 장면이다.

5. 금리는 5% 위로, 유가는 5% 가까이
주식이 오른 날 채권은 팔렸다. 10년물 금리는 13bp 올라 5.06%가 됐다. 11월 중순 이후 처음으로 5% 위에 다시 올라섰다. 2년물은 10bp 올랐고, 단기 금리가 장기보다 더 오르는 '베어 스티프닝'이 나타났다.
배경은 지표다. 10월 구인건수는 774만 건으로 2024년 5월 이후 가장 많았다. 11월 ISM 제조업지수는 55.4로 확장 국면을 유지했고, 건설지출은 1.7% 늘어 예상의 두 배였다. 경제가 좋다는 뉴스가 이날은 채권에는 악재였다. 다음 주 연준이 금리를 올릴 것이라는 기대가 그대로 남았다는 뜻이다.
달러지수는 0.4% 올라 4거래일 연속 상승했다. 국제유가는 서부텍사스산 원유가 배럴당 86.41달러로 4.87% 뛰며 석 달 만에 가장 큰 상승을 기록했다. 호르무즈 해협 인근에서 유조선이 기뢰에 닿았다는 보도가 직접 재료였다. 금은 0.5% 내린 3,603.50달러였고, 변동성지수(VIX)는 19.26으로 12.3% 떨어졌다. 비트코인은 6만 달러 선까지 올라왔다.
주식이 오르는데 금리와 유가가 같이 오르는 조합은 오래가기 어렵다. 이날 반등이 이어지려면 12월 4일 고용지표가 예상을 크게 웃돌지 않아야 한다.

6. 12월 첫 10일
12월 2일: ADP 민간고용(예상 7만7,500명). 엔비디아는 이날 배당락(주당 0.25달러)이다.
12월 3일: ISM 서비스업(예상 54.6), 젠슨 황의 상원 은행위원회 공개 증언.
12월 4일: 11월 비농업 고용보고서. 시장 예상은 9만 명 안팎이고 실업률은 4.1% 유지 전망이다. 10월 고용이 16만5,000명으로 강했던 만큼 11월 숫자는 눈에 띄게 낮아진다.
12월 9일: FOMC. 11월 27일 CME 페더워치 기준 25bp 인상 확률은 99.2%다. 인상되면 정책금리는 4.00~4.25%가 된다.
12월 10일: 11월 소비자물가지수. 결정 다음 날이라 12월 금리를 바꾸지는 못하고, 내년 1월 기대만 흔든다.
12월 11일: 러셀 지수 편입 결정(12월 14일 반영). 12월 15일에는 앤트로픽 보호예수가 풀린다.

한 줄 정리
12월 1일 미국 증시는 S&P 500 7,404.20(+0.81%)·나스닥 24,800.05(+1.31%)·다우 50,935.33(+0.22%)로 3거래일 연속 상승했다. 필라델피아 반도체지수는 4.71% 올랐고, 62개 반도체 종목의 시가총액은 5,500억 달러 넘게 늘었다. 앤트로픽은 MSCI 편입 첫날 110.76달러(+4.05%), 마벨은 실적 발표 후 시간외에서 5.78% 내렸다. 10년물 금리는 5.06%로 5%대에 복귀했고, 유가는 4.87% 뛰었다. 12월 3일 젠슨 황 공개 증언과 12월 4일 고용보고서가 이번 주 방향을 가른다."""

EN = """New York opened December with all three indexes higher. The S&P 500 rose 0.81% to 7,404.20, the Nasdaq Composite gained 1.31% to 24,800.05 and the Dow added 0.22% to 50,935.33. Breadth was narrow: six of eleven sectors advanced and five fell. The direction, though, was clear. The group that fell hardest in November rose the most. The Philadelphia Semiconductor Index jumped 4.71% to 9,883.19.

It was the S&P 500's third straight gain, its first three-day run since before Halloween. That has to be read against the month before it. The Nasdaq had its worst November since 2008 and the S&P 500 closed out a third consecutive monthly decline. The first day of December was less a recovery than the start of a bounce.

1. Chips added more than 550 billion dollars in a day
A Yahoo Finance basket of 62 semiconductor stocks added more than 550 billion dollars in market value. Nvidia contributed about 100 billion and Broadcom more than 85 billion; AMD rose about 8% after announcing a self-driving deal with Waymo and Micron gained 6% to 8%.
The buying was concentrated in AI infrastructure rather than spread across the sector. Palantir rose 7%, Meta 2% and Anthropic 4%. Microsoft fell 2.41% and Apple 0.79%, shedding more than 125 billion dollars of market value between them in a single session. Even inside technology, the day split between what people bought and what they sold.
This was the strongest start to a December for the chip index in nearly 30 years. The last comparable open was 1997, when the index rose about 5% on day one and then fell 14% by year-end. Four of the six strongest December starts before this year ended the month below their first-day close. One strong session does not promise a strong month.

2. Nvidia goes to Washington
Nvidia rose 2.70% to 156.67 dollars, still about 35% below its record close on 6 October. Politics mattered more than the tape. Chief executive Jensen Huang spent 1 December in closed-door sessions with the House Foreign Affairs Committee and the House Select Committee on the Chinese Communist Party.
Huang said he did not believe he gave sensitive or confidential information to Alice Huang, a former executive at Singapore-based Megaspeed, and did not believe she was a Chinese intelligence asset or spy. He admitted to an extramarital affair.
The market read two things at once. One was a Semafor report that the Trump administration had weighed taking a stake in Nvidia, following a similar move with Intel; government ownership, however tentative, was taken as friendly. The other was the hearing still to come: Huang testifies publicly before the Senate Banking Committee on 3 December.
House Foreign Affairs Chairman Brian Mast told reporters he wants "a damage assessment across the board." He also said: "I don't want anybody to be the CEO of Nvidia that's working to sell Nvidia chips to China." Washington is not finished with Huang this week, and that is the risk sitting under the chip rally.

3. Anthropic gains 4% on its first MSCI day
Anthropic rose 4.05% to 110.76 dollars on volume of 179.3 million shares. The 30 November close was the reference price for its addition to the MSCI Global Standard large-cap indexes, effective 1 December. This was the first session in which index-tracking money actually had to be invested.
The stock is up 26.38% over five sessions. It had fallen to 81.91 dollars on 24 November, below its 83 dollar offer price; it is now 4% from a 52-week high of 115.10. Market value stands at 1.48 trillion dollars.
Two dates remain. FTSE Russell decides on inclusion at the 11 December close, effective 14 December. On 15 December, up to 303 million pre-IPO shares lose their lock-up. Today's price is built on index demand; the price after mid-December will be set without it.
After hours the stock gave back some of the gain, trading at 108.98 dollars, down 1.61%.

4. Marvell: good numbers, a 6% after-hours drop
Marvell reported after the close: record fiscal third-quarter revenue of 3.155 billion dollars, up 52% year over year, with data-centre revenue up 75%. Fourth-quarter guidance came in above consensus.
The stock had closed 6.03% higher at 153.67 and then fell 5.78% to 144.79 in after-hours trading. The problem was not the numbers but the bar. Expectations for AI semiconductor names are that high, and shareholders have started to price the proposed 52 billion dollar all-stock acquisition of Lumentum.
It is a neat illustration of the day's argument: chips rallied not because results were good, but because the sell-off had gone too far.

5. Yields back above 5%, oil up nearly 5%
Bonds sold off while stocks rallied. The 10-year Treasury yield rose 13 basis points to 5.06%, back above 5% for the first time since mid-November. The two-year added 10 basis points, a bear steepening in which short rates rise faster than long ones.
The trigger was data. October job openings came in at 7.74 million, the highest since May 2024. The November ISM manufacturing index held at 55.4 and construction spending rose 1.7%, more than double forecasts. Good economic news was bad news for bonds, and the case for a rate increase next week stayed intact.
The dollar index rose 0.4% for a fourth straight session. West Texas Intermediate jumped 4.87% to 86.41 dollars a barrel, its best day in nearly three months, after reports that tankers struck mines near the Strait of Hormuz. Gold fell 0.5% to 3,603.50 dollars and the VIX dropped 12.3% to 19.26. Bitcoin recovered to around 60,000 dollars.
Stocks rising alongside yields and oil is a combination that rarely lasts. For the bounce to continue, the 4 December payrolls report has to avoid a large upside surprise.

6. The first ten days of December
2 December: ADP private payrolls, 77,500 expected. Nvidia trades ex-dividend at 0.25 dollars a share.
3 December: ISM services, 54.6 expected, and Huang's public testimony before the Senate Banking Committee.
4 December: November payrolls, consensus near 90,000 with unemployment steady at 4.1%. October payrolls were a strong 165,000, so this number should be visibly lower.
9 December: the FOMC. CME FedWatch showed a 99.2% probability of a quarter-point hike as of 27 November, which would take the target range to 4.00% to 4.25%.
10 December: November CPI, the morning after the decision: too late to change December, early enough to move January.
11 December: FTSE Russell's December inclusion decision, effective 14 December. On 15 December Anthropic's lock-up expires.

One line
US stocks rose for a third straight session on 1 December, with the S&P 500 at 7,404.20 (+0.81%), the Nasdaq at 24,800.05 (+1.31%) and the Dow at 50,935.33 (+0.22%). The Philadelphia Semiconductor Index gained 4.71% and a 62-stock chip basket added more than 550 billion dollars in market value. Anthropic closed at 110.76 dollars (+4.05%) on its first MSCI day, while Marvell fell 5.78% after hours despite beating estimates. The 10-year yield returned above 5% at 5.06% and oil jumped 4.87%. Huang's public testimony on 3 December and payrolls on 4 December decide the rest of the week."""

JA = """12月最初の取引日、ニューヨークの3指数はそろって上昇した。S&P500は7,404.20へ0.81%高、ナスダック総合は24,800.05へ1.31%高、ダウは50,935.33へ0.22%高。値幅は広くなかった。11セクターのうち上昇は6つ、残りは下落した。それでも方向は明確だった。11月に最も売られた半導体が最も買われた。フィラデルフィア半導体指数は4.71%高の9,883.19をつけた。

S&P500はこれで3営業日連続の上昇となり、ハロウィン以降で初めての3日続伸となった。直前の1か月が悪かったことを踏まえる必要がある。ナスダックは2008年以来最悪の11月を過ごし、S&P500も3か月連続下落で11月を終えた。12月最初の日の反発は、回復というより戻りの始まりだ。

1. 半導体が1日で5,500億ドルを積み上げた
ヤフーファイナンスが集計する半導体62銘柄の時価総額はこの日5,500億ドル以上増えた。エヌビディアが約1,000億ドル、ブロードコムが850億ドル以上を稼ぎ、AMDは自動運転契約の発表で8%台、マイクロンは6%台上昇した。
買いは業種全体ではなくAIインフラに集中した。パランティアが7%高、メタが2%高、アンソロピックが4%高。逆にマイクロソフトは2.41%安、アップルは0.79%安で、2社は1日で時価総額1,250億ドル以上を失った。同じテックの中でも買う場所と売る場所が分かれた。
半導体指数がこれほど強い12月の出足を見せたのは1997年以来、ほぼ30年ぶりだ。1997年も初日に5%程度上げたが、年末までに14%下落した。今年以前の強い12月の出足6回のうち4回は、年末の終値が初日の終値を下回った。初日の数字は1か月を保証しない。

2. エヌビディア、ワシントンへ
エヌビディアは156.67ドルへ2.70%高。10月6日の最高値終値と比べれば依然として35%ほど低い。だがこの日の上昇には数字より政治が効いた。
ジェンセン・フアンCEOは12月1日、下院外交委員会と中国共産党特別委員会の非公開会合に臨んだ。シンガポールのメガスピード元幹部アリス・フアン氏に機密性の高い情報を渡したとは思わないと述べ、同氏が中国の情報機関の資産やスパイだったとも考えていないと話した。婚外関係は認めた。
市場は二つを同時に読んだ。一つはSemaforが報じた「トランプ政権がエヌビディア株の保有を検討した」という話。インテルに続きエヌビディアでも政府が株を持つ可能性は、株価に好材料と受け止められた。もう一つは残る日程だ。フアン氏は12月3日に上院銀行委員会で公開証言に臨む。
下院外交委員長のブライアン・マスト氏は記者団に「あらゆる面での被害評価」を求めると語った。「中国にエヌビディアのチップを売ろうとする人間にCEOを務めてほしくない」とも言った。ワシントンが今週フアン氏を放さないという意味であり、半導体ラリーに残る変数でもある。

3. アンソロピック、MSCI採用初日に4%高
アンソロピックは110.76ドルへ4.05%高。出来高は1億7,930万株だった。11月30日の終値がMSCIグローバル・スタンダード大型株指数への採用基準価格で、12月1日から発効した。指数連動資金が実際に入った最初の日だ。
直近5営業日で26.38%高い。11月24日には公開価格83ドルを下回る81.91ドルまで下げた銘柄が、52週高値115.10ドルまで4%に迫った。時価総額は1兆4,800億ドル。
残る日程は二つ。12月11日終値基準でラッセル米国指数への採用が決まり、12月14日に反映される。逆に12月15日には上場前株主の最大3億300万株のロックアップが解除される。この日の終値は指数需要が作った価格で、12月中旬以降はその需要が抜けた後の価格になる。
時間外では108.98ドルへ1.61%下げ、通常取引の上昇分をすべては保てなかった。

4. マーベル、好決算でも時間外6%安
マーベル・テクノロジーは引け後に7−9月期決算を発表した。売上高は31億5,500万ドルで前年比52%増、データセンター売上は75%増。10−12月期のガイダンスも市場予想を上回った。
通常取引では153.67ドルへ6.03%高。ところが決算発表後の時間外で144.79ドルへ5.78%下げた。理由は数字ではなく期待値の高さだ。AI半導体銘柄への目線がそこまで上がっているという意味であり、520億ドルのルメンタム買収(全額株式交換)の負担を株主が計算し始めたという意味でもある。
この日の半導体ラリーが「決算が良いから」ではなく「下げすぎたから」だという解釈を裏づける場面だ。

5. 金利は5%台へ、原油は5%近く上昇
株が上がった日、債券は売られた。10年債利回りは13bp上昇して5.06%。11月中旬以来、初めて5%台に戻した。2年債は10bp上昇し、短期金利が長期より速く上がるベア・スティープニングとなった。
きっかけは指標だ。10月の求人件数は774万件で2024年5月以来の高水準。11月ISM製造業は55.4で拡大圏を維持し、建設支出は1.7%増と予想の2倍だった。景気が良いというニュースが、この日は債券には悪材料だった。来週の利上げ観測がそのまま残ったという意味だ。
ドル指数は0.4%高で4営業日連続の上昇。WTI原油は1バレル86.41ドルへ4.87%急騰し、ほぼ3か月ぶりの大幅高となった。ホルムズ海峡付近でタンカーが機雷に触れたという報道が直接の材料だ。金は0.5%安の3,603.50ドル、VIXは19.26へ12.3%低下した。ビットコインは6万ドル台まで戻した。
株が上がる日に金利と原油も上がる組み合わせは長続きしない。反発が続くには、12月4日の雇用統計が大きく上振れしないことが条件になる。

6. 12月最初の10日
12月2日: ADP民間雇用(予想7万7,500人)。エヌビディアはこの日配当落ち(1株0.25ドル)。
12月3日: ISM非製造業(予想54.6)、フアン氏の上院銀行委員会での公開証言。
12月4日: 11月雇用統計。市場予想は9万人前後、失業率4.1%維持の見込み。10月が16万5,000人と強かっただけに、11月は目に見えて低くなる。
12月9日: FOMC。11月27日時点のCMEフェドウォッチで25bp利上げ確率は99.2%。実施なら政策金利は4.00〜4.25%となる。
12月10日: 11月CPI。決定の翌朝で12月の金利は変えられないが、1月の期待は動かす。
12月11日: ラッセル指数の採用決定(12月14日反映)。12月15日にはアンソロピックのロックアップが解除される。

一言まとめ
12月1日の米国株はS&P500 7,404.20(+0.81%)、ナスダック24,800.05(+1.31%)、ダウ50,935.33(+0.22%)で3日続伸。フィラデルフィア半導体指数は4.71%高、半導体62銘柄の時価総額は5,500億ドル以上増えた。アンソロピックはMSCI採用初日に110.76ドル(+4.05%)、マーベルは好決算でも時間外で5.78%安。10年債利回りは5.06%と5%台に復帰し、原油は4.87%上昇した。12月3日のフアン氏公開証言と12月4日の雇用統計が今週の方向を決める。"""

ZH = """12月第一个交易日，纽约三大指数齐涨。标普500涨0.81%至7,404.20，纳指涨1.31%至24,800.05，道指涨0.22%至50,935.33。上涨面并不宽：11个板块中6个上涨、5个下跌。但方向清楚——11月跌得最狠的半导体涨得最多。费城半导体指数大涨4.71%至9,883.19。

标普500由此实现三连涨，为万圣节以来首次。这要放在刚刚过去的11月里看：纳指经历了2008年以来最差的11月，标普500也以连续第三个月下跌收尾。12月第一天的上涨，与其说是复苏，不如说是反弹的开始。

1. 半导体一天增加逾5500亿美元
雅虎财经统计的62只半导体股票市值当天增加逾5500亿美元。英伟达贡献约1000亿，博通超过850亿；AMD宣布与Waymo的自动驾驶合作后涨约8%，美光涨6%至8%。
买盘集中在AI基础设施，而非全板块。Palantir涨7%，Meta涨2%，Anthropic涨4%。微软跌2.41%，苹果跌0.79%，两家一天合计蒸发逾1250亿美元市值。即便在科技板块内部，买与卖也分了家。
这是半导体指数近30年来最强的12月开局。上一次可比的是1997年：首日涨约5%，到年底却跌14%。今年之前六次强势12月开局中有四次，年底收盘低于首日收盘。首日数字并不保证整月。

2. 英伟达走进华盛顿
英伟达涨2.70%至156.67美元，仍比10月6日的历史最高收盘低约35%。当天的上涨中，政治的作用大于行情。CEO黄仁勋12月1日出席众议院外交委员会与中共问题特别委员会的闭门会。
他表示不认为自己向新加坡Megaspeed前高管Alice Huang提供了敏感或机密信息，也不认为她是中国情报资产或间谍。他承认了婚外关系。
市场同时读了两件事。一是Semafor报道特朗普政府曾考虑持有英伟达股份，继英特尔之后再下一城，政府持股被视为利好。二是尚未完成的听证：黄仁勋将于12月3日在参议院银行委员会公开作证。
众议院外交委员会主席布莱恩·马斯特对记者表示，他想要"全面的损害评估"，并称"我不想让任何向中国出售英伟达芯片的人担任英伟达CEO"。华盛顿本周不会放过黄仁勋，这也是芯片反弹之下的风险。

3. Anthropic在MSCI首日涨4%
Anthropic涨4.05%至110.76美元，成交1.793亿股。11月30日收盘为其纳入MSCI全球标准大型股指数的基准价，12月1日生效。这是指数跟踪资金真正入场的第一天。
近五个交易日累计上涨26.38%。该股11月24日曾跌至81.91美元、低于83美元发行价，如今距52周高点115.10美元仅4%。市值1.48万亿美元。
还剩两个日期：富时罗素12月11日收盘决定纳入、12月14日生效；而12月15日最多3.03亿股上市前股份解禁。今天的价格由指数需求支撑，12月中旬之后将是没有这部分需求的定价。
盘后回落至108.98美元，跌1.61%。

4. 迈威尔：业绩不错，盘后跌6%
迈威尔在收盘后公布财报：第三财季营收31.55亿美元，同比增长52%，数据中心收入增长75%，第四财季指引高于市场预期。
正股收涨6.03%至153.67美元，但盘后跌5.78%至144.79美元。原因不是数字，而是预期。AI半导体股的估值门槛已经抬到这么高，同时股东开始为520亿美元全股票收购Lumentum算账。
这正好说明当天的芯片行情不是"业绩好"，而是"跌太多"。

5. 收益率重回5%上方，油价涨近5%
股票上涨的同一天，债券被抛售。10年期美债收益率升13个基点至5.06%，为11月中旬以来首次重回5%上方。2年期升10个基点，短端涨得更快，曲线熊陡。
推动因素在数据：10月职位空缺774万，为2024年5月以来最高；11月ISM制造业55.4，维持扩张；建筑支出增1.7%，是预期的两倍。经济好消息当天是债市坏消息，下周加息的理由原样保留。
美元指数涨0.4%，连续第四个交易日上涨。WTI原油涨4.87%至每桶86.41美元，近三个月最大单日涨幅，起因是霍尔木兹海峡附近油轮触雷的报道。黄金跌0.5%至3603.50美元，VIX跌12.3%至19.26，比特币回升至6万美元附近。
股票与收益率、油价同涨的组合难以持久。反弹若要延续，12月4日的就业报告不能大幅超预期。

6. 12月最初的十天
12月2日：ADP民间就业（预期7.75万人）。英伟达当日除息，每股0.25美元。
12月3日：ISM非制造业（预期54.6），黄仁勋在参议院银行委员会公开作证。
12月4日：11月非农就业，市场预期约9万人，失业率维持4.1%。10月为16.5万人的强势数字，11月应明显回落。
12月9日：FOMC。11月27日CME数据显示加息25个基点概率99.2%，落地后政策利率为4.00%至4.25%。
12月10日：11月CPI，公布于决议次日，改不了12月，但能动摇1月预期。
12月11日：富时罗素12月纳入决定（12月14日生效）。12月15日Anthropic解禁。

一句话总结
12月1日美股三连涨：标普500 7,404.20（+0.81%）、纳指24,800.05（+1.31%）、道指50,935.33（+0.22%）。费半涨4.71%，62只芯片股一天增加逾5500亿美元市值。Anthropic在MSCI首日收110.76美元（+4.05%），迈威尔业绩超预期却在盘后跌5.78%。10年期收益率回到5%上方的5.06%，油价涨4.87%。12月3日黄仁勋公开作证与12月4日就业报告将决定本周方向。"""

POST = {
    "id": SLUG,
    "slug": SLUG,
    "category": "tech",
    "postType": "report",
    "store": "K-Trend Market",
    "priceKrw": 0,
    "releaseDate": "2026-12-02",
    "rating": 5,
    "imageUrl": C,
    "images": [C, G1, G2, G3, G4, G5],
    "affiliateUrl": "https://stock.naver.com/",
    "affiliatePlatform": "Coupang",
    "i18n": {
        "ko": {
            "title": "12월 첫날, 필반도체 4.71% 폭등 — S&P500 7,404.20·나스닥 24,800.05, 앤트로픽 MSCI 첫날 4%",
            "summary": "12월 1일 미국 증시는 S&P500 7,404.20(+0.81%)·나스닥 24,800.05(+1.31%)·다우 50,935.33(+0.22%)로 3거래일 연속 상승했다. 필라델피아 반도체지수는 4.71% 올라 9,883.19, 62개 반도체 종목 시가총액은 5,500억 달러 넘게 늘었다(엔비디아 약 1,000억·브로드컴 850억+). 앤트로픽은 MSCI 편입 첫날 110.76달러(+4.05%), 마벨은 매출 +52%에도 시간외 5.78% 하락했다. 10년물 금리는 5.06%로 5%대에 복귀했고 WTI는 4.87% 뛰었다. 12월 3일 젠슨 황 상원 증언과 12월 4일 고용보고서가 남았다.",
            "description": KO,
            "tasteReview": [
                "12/1 종가: S&P500 7,404.20(+59.47, +0.81%) · 나스닥 24,800.05(+320.84, +1.31%) · 다우 50,935.33(+111.60, +0.22%, 6거래일 연속) · 필반도체 9,883.19(+444.48, +4.71%) · 러셀2000 2,766.06(+14.80, +0.54%)",
                "지수 흐름: S&P500 3거래일 연속 상승(할로윈 이후 처음). 나스닥은 2008년 이후 최악의 11월, S&P500은 3개월 연속 하락 뒤 반등. 연초 이후 S&P500 약 +8%, 나스닥 약 +7%",
                "반도체: 62개 종목 바스켓 시총 +5,500억 달러 이상(NVDA 약 1,000억, AVGO 850억+). SOX 4.71%. AMD +8%대(Waymo 자율주행 계약), MU +6~8%, PLTR +7%, META +2%. NVDA 156.67(+2.70%)로 10/6 최고 종가 대비 약 35% 아래",
                "약한 쪽: MSFT 475.46(-2.41%)·AAPL 351.19(-0.79%) 두 종목 시총 1,250억 달러 이상 감소, WMT -2%, 헬스케어 -1.4%. 11개 섹터 중 6개 상승(산업재 +1.76%, IT +1.66%)",
                "역사: 반도체지수의 12월 첫날 상승률은 1997년 이후 최강. 1997년 첫날 +5% → 연말 -14%. 6번의 강한 12월 출발 중 4번은 연말 종가가 첫날 종가를 밑돌았다",
                "젠슨 황: 12/1 하원 외교위·중국특위 비공개 면담, 앨리스 황에게 민감정보 미제공·스파이 아님 진술, 혼외관계 인정. 12/3 상원 은행위 공개 청문회. 하원 외교위원장 매스트 '전방위 피해 평가'·'중국에 칩 파는 CEO 원치 않아'. 트럼프 행정부의 엔비디아 지분 검토 보도(Semafor·Bloomberg)",
                "앤트로픽(ANT): 110.76(+4.05%, 거래량 1억7,930만 주), 애프터아워 108.98(-1.61%). MSCI 편입 효력 12/1. 5거래일 +26.38%. 52주 최고 115.10, 시총 1조4,800억 달러. 12/11 러셀 결정·12/14 반영, 12/15 보호예수 최대 3억300만 주",
                "마벨(MRVL): 3분기 매출 31억5,500만 달러(+52%), 데이터센터 +75%, 4분기 가이던스 예상 상회, 루멘텀 520억 달러 전액 주식 인수 추진. 정규장 153.67(+6.03%) → 애프터아워 144.79(-5.78%)",
                "금리·원자재: 10년물 5.06%(+13bp, 11월 중순 이후 첫 5%대), 2년물 +10bp, 달러지수 +0.4%(4일 연속), WTI 86.41달러(+4.87%), 금 3,603.50달러(-0.5%), VIX 19.26(-12.3%), 비트코인 약 6만 달러",
                "지표: JOLTS 10월 구인 774만(2024년 5월 이후 최고), ISM 제조업 11월 55.4, 건설지출 +1.7%(예상의 두 배)",
                "일정: 12/2 ADP(예상 7만7,500)·엔비디아 배당락, 12/3 ISM 서비스(54.6)·황 상원 증언, 12/4 비농업(약 9만)·실업률 4.1%, 12/9 FOMC(25bp 인상 99.2%, 11/27 CME), 12/10 CPI",
            ],
            "tips": "본 글은 공개된 시세·보도·지표를 정리한 정보 기록이며 특정 종목의 매수·매도를 권유하지 않습니다. 지수·종목 가격은 2026년 12월 1일 정규장 종가(Yahoo Finance), 애프터아워 가격은 12월 1일 저녁(ET) 기준으로 변동 중 값입니다. 섹터·수급·유가·금리 수치는 Reuters·CNBC·야후 파이낸스 12월 1일 보도, 일정과 예상치는 각 기관 발표 기준이며 변경될 수 있습니다.",
        },
        "en": {
            "title": "December Opens With a 4.71% Chip Surge — S&P 500 7,404.20, Nasdaq 24,800.05, Anthropic Up 4% on MSCI Day",
            "summary": "US stocks rose for a third straight session on 1 December, with the S&P 500 at 7,404.20 (+0.81%), the Nasdaq at 24,800.05 (+1.31%) and the Dow at 50,935.33 (+0.22%). The Philadelphia Semiconductor Index jumped 4.71% to 9,883.19 and a 62-stock chip basket added more than 550 billion dollars in market value, led by Nvidia at about 100 billion and Broadcom at more than 85 billion. Anthropic closed at 110.76 dollars (+4.05%) on its first MSCI day, while Marvell fell 5.78% after hours despite 52% revenue growth. The 10-year yield returned to 5.06% and WTI rose 4.87%. Huang's Senate testimony on 3 December and payrolls on 4 December are next.",
            "description": EN,
            "tasteReview": [
                "1 December close: S&P 500 7,404.20 (+59.47, +0.81%), Nasdaq 24,800.05 (+320.84, +1.31%), Dow 50,935.33 (+111.60, +0.22%, sixth straight gain), SOX 9,883.19 (+444.48, +4.71%), Russell 2000 2,766.06 (+14.80, +0.54%)",
                "Trend: third straight S&P 500 gain, first since before Halloween. The Nasdaq had its worst November since 2008 and the S&P 500 snapped a three-month losing streak. S&P 500 up about 8% in 2026, Nasdaq about 7%",
                "Chips: a 62-stock basket added more than 550 billion dollars (Nvidia about 100 billion, Broadcom 85 billion plus); SOX +4.71%; AMD about +8% on a Waymo self-driving deal, Micron +6% to 8%, Palantir +7%, Meta +2%. Nvidia 156.67 (+2.70%), still about 35% below its 6 October record close",
                "Losers: Microsoft 475.46 (-2.41%) and Apple 351.19 (-0.79%) shed more than 125 billion dollars between them, Walmart -2%, healthcare -1.4%. Six of eleven sectors rose, led by industrials +1.76% and information technology +1.66%",
                "History: the chip index has not opened a December this strongly since 1997, when it rose 5% on day one and fell 14% by year-end. Four of the six strongest December starts ended the month below their first-day close",
                "Huang: closed-door sessions on 1 December with the House Foreign Affairs Committee and the Select Committee on the CCP; said he gave Alice Huang no sensitive information and did not believe she was a spy; admitted an affair. Public Senate Banking testimony on 3 December. Chairman Brian Mast wants 'a damage assessment across the board'. Semafor and Bloomberg reported the Trump administration weighed a stake in Nvidia",
                "Anthropic (ANT): 110.76 (+4.05%, 179.3 million shares), after hours 108.98 (-1.61%), MSCI inclusion effective 1 December, five-day gain 26.38%, 52-week high 115.10, market value 1.48 trillion dollars. Russell decision 11 December, effective 14 December; up to 303 million shares unlock 15 December",
                "Marvell (MRVL): third-quarter revenue 3.155 billion dollars (+52%), data centre +75%, fourth-quarter guidance above consensus, proposed 52 billion dollar all-stock Lumentum deal. Closed 153.67 (+6.03%), after hours 144.79 (-5.78%)",
                "Rates and commodities: 10-year 5.06% (+13bp, first time above 5% since mid-November), two-year +10bp, dollar index +0.4% for a fourth session, WTI 86.41 (+4.87%), gold 3,603.50 (-0.5%), VIX 19.26 (-12.3%), bitcoin around 60,000 dollars",
                "Data: October JOLTS openings 7.74 million, highest since May 2024; November ISM manufacturing 55.4; construction spending +1.7%, more than double forecasts",
                "Calendar: 2 December ADP (77,500 expected) and Nvidia ex-dividend; 3 December ISM services (54.6) and Huang's Senate testimony; 4 December payrolls (about 90,000) with 4.1% unemployment; 9 December FOMC (99.2% hike priced on 27 November, CME); 10 December CPI",
            ],
            "tips": "This is a summary of public market data, reporting and indicators, not investment advice. Index and stock prices are regular-session closes on 1 December 2026 from Yahoo Finance; after-hours prices were taken on the evening of 1 December ET and are still moving. Sector, flow, oil and yield figures are from Reuters, CNBC and Yahoo Finance reporting on 1 December. Calendar dates and consensus forecasts are as published and can change.",
        },
        "ja": {
            "title": "12月最初の日、SOX指数4.71%急騰 — S&P500 7,404.20・ナスダック24,800.05、アンソロピックはMSCI初日4%高",
            "summary": "12月1日の米国株はS&P500 7,404.20(+0.81%)、ナスダック24,800.05(+1.31%)、ダウ50,935.33(+0.22%)で3日続伸。フィラデルフィア半導体指数は4.71%高の9,883.19、半導体62銘柄の時価総額は5,500億ドル以上増えた(エヌビディア約1,000億・ブロードコム850億超)。アンソロピックはMSCI採用初日に110.76ドル(+4.05%)、マーベルは売上52%増でも時間外で5.78%安。10年債利回りは5.06%と5%台に復帰し、WTIは4.87%上昇した。12月3日のフアン氏上院証言と12月4日の雇用統計が残る。",
            "description": JA,
            "tasteReview": [
                "12月1日終値: S&P500 7,404.20(+59.47、+0.81%)、ナスダック24,800.05(+320.84、+1.31%)、ダウ50,935.33(+111.60、+0.22%、6営業日続伸)、SOX 9,883.19(+444.48、+4.71%)、ラッセル2000 2,766.06(+14.80、+0.54%)",
                "流れ: S&P500は3営業日続伸(ハロウィン以降で初)。ナスダックは2008年以来最悪の11月、S&P500は3か月連続下落の後の反発。年初来S&P500約+8%、ナスダック約+7%",
                "半導体: 62銘柄の時価総額が5,500億ドル以上増加(エヌビディア約1,000億、ブロードコム850億超)。SOX +4.71%。AMDは8%台(Waymo自動運転契約)、マイクロン6〜8%、パランティア7%、メタ2%。エヌビディア156.67(+2.70%)で10/6最高値終値比約35%下",
                "弱い側: マイクロソフト475.46(-2.41%)、アップル351.19(-0.79%)で2社合計1,250億ドル超の時価総額減、ウォルマート-2%、ヘルスケア-1.4%。11セクター中6つ上昇(資本財+1.76%、IT+1.66%)",
                "歴史: 半導体指数の12月初日の上げは1997年以来ほぼ30年ぶりの強さ。1997年は初日+5%の後、年末まで-14%。強い12月の出足6回中4回は年末終値が初日終値を下回った",
                "フアン氏: 12/1に下院外交委員会・中国共産党特別委員会と非公開会合。アリス・フアン氏に機密情報を渡しておらずスパイとも思わないと述べ、婚外関係を認めた。12/3に上院銀行委員会で公開証言。マスト外交委員長は「あらゆる面での被害評価」を要求。トランプ政権がエヌビディア株保有を検討したとの報道(Semafor・Bloomberg)",
                "アンソロピック(ANT): 110.76(+4.05%、出来高1億7,930万株)、時間外108.98(-1.61%)。MSCI採用は12/1発効。5営業日+26.38%、52週高値115.10、時価総額1兆4,800億ドル。ラッセルは12/11決定・12/14反映、12/15に最大3億300万株のロックアップ解除",
                "マーベル(MRVL): 7-9月期売上31億5,500万ドル(+52%)、データセンター+75%、10-12月期ガイダンスは予想超え、ルメンタム520億ドルの全額株式買収を推進。通常取引153.67(+6.03%)→時間外144.79(-5.78%)",
                "金利・商品: 10年債5.06%(+13bp、11月中旬以来の5%台)、2年債+10bp、ドル指数+0.4%(4営業日連続)、WTI 86.41ドル(+4.87%)、金3,603.50ドル(-0.5%)、VIX 19.26(-12.3%)、ビットコイン約6万ドル",
                "指標: JOLTS10月求人774万件(2024年5月以来の高水準)、ISM製造業11月55.4、建設支出+1.7%(予想の2倍)",
                "日程: 12/2 ADP(予想7万7,500人)・エヌビディア配当落ち、12/3 ISM非製造業(54.6)・フアン氏上院証言、12/4 雇用統計(約9万人)・失業率4.1%、12/9 FOMC(利上げ確率99.2%、11/27 CME)、12/10 CPI",
            ],
            "tips": "本記事は公開された相場データ・報道・指標を整理した情報記録であり、個別銘柄の売買を推奨するものではありません。指数・株価は2026年12月1日通常取引の終値(Yahoo Finance)、時間外は12月1日夕方(ET)時点の変動中の値です。セクター・資金・原油・金利は12月1日のReuters・CNBC・Yahoo Finance報道、日程と予想は各機関の発表に基づき変更されることがあります。",
        },
        "zh": {
            "title": "12月首个交易日费半暴涨4.71% — 标普500报7,404.20、纳指24,800.05，Anthropic在MSCI首日涨4%",
            "summary": "12月1日美股三连涨：标普500收7,404.20（+0.81%）、纳指24,800.05（+1.31%）、道指50,935.33（+0.22%）。费城半导体指数涨4.71%至9,883.19，62只芯片股一天增加逾5500亿美元市值（英伟达约1000亿、博通超850亿）。Anthropic在MSCI纳入首日收110.76美元（+4.05%），迈威尔营收增52%却在盘后跌5.78%。10年期美债收益率回到5%上方的5.06%，WTI涨4.87%。12月3日黄仁勋参议院作证与12月4日就业报告是接下来的关键。",
            "description": ZH,
            "tasteReview": [
                "12月1日收盘：标普500 7,404.20（+59.47，+0.81%）、纳指24,800.05（+320.84，+1.31%）、道指50,935.33（+111.60，+0.22%，六连涨）、费半9,883.19（+444.48，+4.71%）、罗素2000 2,766.06（+14.80，+0.54%）",
                "走势：标普500三连涨，为万圣节以来首次。纳指经历2008年以来最差11月，标普500结束三个月连跌。年初至今标普500约+8%、纳指约+7%",
                "芯片：62只股票市值增加逾5500亿美元（英伟达约1000亿、博通850亿以上）；费半+4.71%；AMD因与Waymo自动驾驶合作涨约8%，美光+6%至8%，Palantir+7%，Meta+2%。英伟达156.67（+2.70%），仍比10月6日历史最高收盘低约35%",
                "弱侧：微软475.46（-2.41%）、苹果351.19（-0.79%），两家合计蒸发逾1250亿美元市值；沃尔玛-2%、医疗保健-1.4%。11个板块中6个上涨（工业+1.76%、信息技术+1.66%）",
                "历史：费半12月首日涨幅为1997年以来近30年最强。1997年首日涨5%后到年底跌14%。此前六次强势12月开局中有四次年底收盘低于首日收盘",
                "黄仁勋：12月1日与众议院外交委员会及中共问题特别委员会闭门会面，称未向Alice Huang提供敏感信息、不认为她是间谍，承认婚外关系。12月3日在参议院银行委员会公开作证。外交委员会主席马斯特要求'全面损害评估'。Semafor与彭博报道特朗普政府曾考虑持有英伟达股份",
                "Anthropic（ANT）：110.76（+4.05%，成交1.793亿股），盘后108.98（-1.61%）。MSCI纳入12月1日生效，五个交易日+26.38%，52周高点115.10，市值1.48万亿美元。罗素12月11日决定、14日生效；12月15日最多3.03亿股解禁",
                "迈威尔（MRVL）：第三财季营收31.55亿美元（+52%），数据中心+75%，第四财季指引高于预期，推进520亿美元全股票收购Lumentum。正股收153.67（+6.03%），盘后144.79（-5.78%）",
                "利率与商品：10年期5.06%（+13个基点，11月中旬以来首次回到5%上方），2年期+10个基点，美元指数+0.4%（第四个交易日），WTI 86.41美元（+4.87%），黄金3,603.50美元（-0.5%），VIX 19.26（-12.3%），比特币约6万美元",
                "数据：10月JOLTS职位空缺774万（2024年5月以来最高），11月ISM制造业55.4，建筑支出+1.7%（预期的两倍）",
                "日程：12月2日ADP（预期7.75万）与英伟达除息；12月3日ISM非制造业（54.6）与黄仁勋作证；12月4日非农（约9万）、失业率4.1%；12月9日FOMC（11月27日CME显示加息概率99.2%）；12月10日CPI",
            ],
            "tips": "本文为公开行情、报道与指标的整理记录，不构成任何个股买卖建议。指数与股价为2026年12月1日常规交易收盘（Yahoo Finance），盘后价格为12月1日美东晚间时点的变动值。板块、资金、原油与利率数据来自12月1日路透、CNBC及雅虎财经报道；日程与预期以各机构发布为准，可能变动。",
        },
    },
}

if __name__ == "__main__":
    publish(POST)
