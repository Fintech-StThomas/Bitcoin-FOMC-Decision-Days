# 1. Introduction, related literature and hypothesis

<!-- Owner: Yuepheng. AI-assisted draft (Claude, 2026-12-14) for Yuepheng to check
     and revise. Target: about 1¼ pages (~600 words).
     Sources: docs/literature_candidates.md. Each citation has a VERIFIED or CHECK
     comment; a team member must still read each paper before submission. -->

## 1.1 Question and motivation

Scheduled Federal Open Market Committee (FOMC) statements are released on dates
announced well in advance, so investors know when a possible source of news will
arrive. For someone holding Bitcoin, the size of the price move on such a day
matters more than its direction. A large swing in either direction can trigger
margin calls on leveraged positions, breach risk limits, or make a position
larger or smaller than intended. If Bitcoin tends to move more on decision days,
investors could reduce leverage or position size ahead of them. If it does not,
there is little reason to treat these dates differently. Our question is whether
Bitcoin's absolute daily price move is larger on scheduled FOMC decision days
than on comparable days nearby.

## 1.2 Related literature

Pyo and Lee (2020) ask whether FOMC and macroeconomic announcements affect
Bitcoin prices. As Benigno and Rosa (2023) describe it, they use daily data and
dummy variables for announcement days. <!-- CHECK: Pyo and Lee full text not opened (closed access); only the abstract was seen (it states the question but no method or finding), and the "daily data, dummy variables" description comes from Benigno and Rosa (2023), printed pp. 3–4. Confirm the method, sample period and finding before submitting. -->
Corbet et al. (2020) study daily closing prices of 58 digital assets after
eight Federal Reserve rate changes and quantitative easing announcements between
May 2013 and June 2017. They use EGARCH models of volatility spillovers and treat
the 50 days after each announcement as the announcement period. <!-- VERIFIED by AI: accepted manuscript (DCU repository, doras.dcu.ie/25046), data section, printed pp. 8–9 (50-day announcement period, p. 9); team must still read -->
They find that assets used mainly for payments, which they call currencies,
showed volatility spillovers after these announcements, while protocol and
application tokens were largely unaffected. <!-- VERIFIED by AI: accepted manuscript, abstract and Section 5.1, printed pp. 10–12; team must still read -->
Benigno and Rosa (2023) use intraday data from 2017 to 2022 and measure Bitcoin's
return in a 30-minute window around each announcement. They find that Bitcoin,
unlike stocks, gold and exchange rates, does not respond to the macroeconomic
news they study except CPI releases. It is also unresponsive to surprises in the
policy rate, and its response to news about the future path of policy is not
robust. <!-- VERIFIED by AI: NY Fed Staff Report 1052, abstract and Section 1, printed p. 3; 30-minute window in equation (5), printed p. 15; team must still read -->
Karau (2023) asks a question close to ours with intraday data: in short windows
around FOMC statements and, when there is one, the press conference that follows,
Bitcoin's realized volatility is higher than in the same windows on days without
monetary news. <!-- CHECK: read in the open working-paper version (Deutsche Bundesbank Discussion Paper 41/2021, pp. 4–5 and footnote 6 for the window); confirm in the published JIMF version; team must still read -->
The evidence is therefore mixed: volatility studies find a response over short
intraday windows and, for some assets, over the weeks after policy changes, while
a high-frequency study of signed returns finds almost none. Whether an effect
shows up in a daily move, which also includes many hours of other news, is the
open question we address.

## 1.3 What this study adds

We cover a full decade of scheduled decisions, 2016–2025, which runs well past
the samples of Corbet et al. (2020) and Benigno and Rosa (2023). Where Corbet et
al. (2020) use only rate changes and quantitative easing announcements, we
include every scheduled statement, including decisions to leave rates unchanged,
because a meeting can surprise markets even when the rate does not move. Our
comparison is simple: each decision day is matched with the same weekday one
week before and one week after, so anyone can reproduce it from public FRED
prices and the Fed's calendar. Finally, we look at the size of moves rather than
their direction, which matches the risk question in Section 1.1 and differs from
the return-based design of Benigno and Rosa (2023).

## 1.4 Hypothesis

We expect Bitcoin to move more on decision days than on comparison days. FOMC
statements can change expectations about interest rates, and Benigno and Rosa
(2023) argue that news about current and future rates should in principle affect
Bitcoin's price, since it depends on discounted expected future prices. <!-- VERIFIED by AI: NY Fed Staff Report 1052, Section 1, printed pp. 2–3; team must still read -->
For U.S. stocks, Lucca and Moench (2015) report that realized volatility and
trading volume are lower than usual in the hours before scheduled FOMC
announcements and then jump when the statement is released, a sign that these
days are unusual for risky assets. <!-- VERIFIED by AI: working-paper version only (NY Fed Staff Report 512, revised August 2013), Introduction, p. 2; confirm in the published Journal of Finance version; team must still read -->
The data could still show no difference, as Benigno and Rosa's (2023) intraday
results would suggest, or even a smaller move if trading is quiet for much
of the day before the statement is out. Section 3 finds no clear difference at
the daily frequency.
