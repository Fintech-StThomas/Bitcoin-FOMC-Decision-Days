# 1. Introduction

<!-- Target: about 1¼ pages (~600 words). Every claim about a paper below was
     checked against its abstract or open full text (see docs/literature_candidates.md). -->

## 1.1 Question and motivation

Scheduled Federal Open Market Committee (FOMC) decisions are among the few
market-moving events whose dates are known months in advance. For a Bitcoin
investor, that predictability matters: if prices swing more on decision days,
a trader can reduce leverage, widen stop-loss limits or delay a large purchase
ahead of time. If they do not, Fed days need no special treatment. We ask a
simple question: **did Bitcoin's price move more on scheduled FOMC decision
days than on comparable days without a decision, from 2016 to 2025?**

## 1.2 Related literature

FOMC days are special for traditional risky assets. Lucca and Moench (2015) show
that U.S. stocks earned large average excess returns in the 24 hours before
scheduled FOMC announcements, a pattern standard asset-pricing theory struggles
to explain. Whether Bitcoin behaves in a similar way is less clear, and the
evidence depends on the time window studied.

Studies with daily data reach mixed conclusions. Pyo and Lee (2020) test
whether FOMC and other macroeconomic announcements affect Bitcoin prices, using
daily data and indicator variables for announcement days. Corbet et al. (2020)
study the volatility of 58 digital assets over the 50 days after each of eight
Fed rate and quantitative-easing announcements from 2013 to 2017, using EGARCH
models. They find that currency-type assets such as Bitcoin were the group most
exposed to policy spillovers. In contrast, Vidal-Tomás and Ibañez (2018) run a
daily event study of major central-bank policy actions from 2011 to 2017 and
find that Bitcoin does not respond to monetary policy news, although it does
respond to negative news about Bitcoin itself.

High-frequency studies find consistent volatility reactions but mixed evidence on returns.
Using a 30-minute window around announcements from 2017 to 2022, Benigno and
Rosa (2023) find that Bitcoin's returns, unlike those of stocks, gold and
exchange rates, show a weak and mostly insignificant response to monetary
policy news. Among the macroeconomic releases they study, only CPI has a significant
effect. They also note that daily-window studies have much larger standard
errors. In contrast, Karau (2023), whose comparison is closest to ours, finds
that Bitcoin's realized volatility in short windows around FOMC statements and
press conferences from 2014 to 2021 is higher than in the same windows on days
without monetary news. Kroner, Mohammed and Vega (2026) find that volatility,
trading volume and bid-ask spreads in crypto markets jump at U.S. monetary
policy, inflation and labor market announcements and stay elevated for up to
30 minutes. Crypto prices react more like U.S. equities than like currencies or
commodities. Surprises that raise yields cause substantial crypto price
declines, which the authors see as a possible strengthening of U.S. monetary
policy transmission to the real economy in recent years.

## 1.3 What this study adds

We take the perspective of an investor who holds Bitcoin over a full day rather
than for 30 minutes. Our sample covers all 79 scheduled FOMC decisions from 2016
to 2025, including the 2022–2023 tightening cycle and the period after U.S. spot
Bitcoin ETFs launched, neither of which the daily studies above cover. We study
the *size* of daily moves rather than their direction, and we compare each
decision day with the same weekday one week before and one week after. This
design needs no model of expected returns and can be reproduced from free public
data in a few lines of code. Finally, we apply the same comparison to one-minute
prices around each statement, which lets us connect our daily answer to the
intraday studies.

## 1.4 Hypothesis

If Bitcoin trades as a risk asset that responds to interest-rate news, as
Corbet et al. (2020) and Kroner, Mohammed and Vega (2026) suggest, its absolute
daily move should be larger on decision days than on comparison days. We
therefore expect a positive gap. Two considerations point the other way. First,
Benigno and Rosa (2023) find little reaction at all. Second, even a real reaction
that lasts 30 minutes may be small compared with Bitcoin's typical daily swing
of two to three percent, so it may not show up at the daily frequency. A gap
near zero is therefore a plausible outcome, and we report it as such.
