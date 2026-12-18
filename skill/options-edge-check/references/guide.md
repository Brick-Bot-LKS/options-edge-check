> Reference copy of the Low Key Stonks Research guide "Pricing the Bet". Read the section that matches the gate you are working on.
>
> Contents: The Thesis (edge pipeline) | 01 The Price Is a Forecast (risk-neutral density, butterflies, implied move, skew) | 02 The Base Rate (volatility risk premium, earnings, term structure) | 03 Edge Is a Weighted Sum (p vs q, structure choice, tail sensitivity) | 04 The Greeks Name the Bet (attribution, gamma/theta break-even, structure sign map) | 05 Calibration Beats Conviction (Brier score, forecast log) | 06 Evidence (t-stat, multiple testing, effective N) | 07 Friction (costs, liquidity, size granularity) | 08 Size to Survive (Kelly) | The Punchline (checklist, glossary, references)

# Pricing the Bet

## How Do You Know When an Option Is Actually Mispriced?

A field guide to reading what an option price already assumes, measuring real edge against it, and sizing trades so that being wrong never ends the game.

**LOW KEY STONKS RESEARCH • DECEMBER 2026**

8 principles, 14 charts, every number worked out.

*Risk-Neutral Pricing • Volatility Premium • Greeks • Calibration • Position Sizing*

Written for traders who know what a call is and want to know when one is worth buying.

> **Disclaimer:** This document is for informational and educational purposes only. It is not financial advice or a recommendation to buy or sell any security or option. Options involve substantial risk: buyers can lose the entire premium and sellers can lose more than they collect. Do your own due diligence.

---

## The Thesis

### Being right about the stock is not the same as being right about the option

Most people who buy options are right about the stock more often than their account balance suggests. That gap is not bad luck. It comes from treating an option as a bet on direction when it is really a bet on a whole range of outcomes, priced by a market that has already done the probability math and charged for it.

This guide is built around one idea: **an option is never cheap or expensive on its own. It is only cheap or expensive compared with a specific forecast, and only when that forecast is better than the one already built into the price.**

Each section adds one gate a trade has to pass. Sections 01 to 04 teach you to read the price and compare it with your own view. Sections 05 and 06 test whether your view deserves to be trusted. Sections 07 and 08 decide whether the edge survives contact with a real market, and how much of it you can safely own.

> **How to read this guide**
>
> Every section ends with a rule. Worked examples use round numbers so you can check the arithmetic on a phone calculator, and interest rates are set to zero unless stated, which changes nothing important for short-dated options. Charts marked illustrative show the shape of an idea, not market data.

**[Chart: The Edge Pipeline]**

*Eight gates between a trade idea and a trade worth taking. Source: Low Key Stonks Research.*

- **Gate 01: Read the distribution.** What range of outcomes is the price already paying for?
- **Gate 02: Respect the base rate.** Option buyers start behind. What makes this trade different?
- **Gate 03: Measure edge as a weighted sum.** Does your full forecast beat the market's, outcome by outcome?
- **Gate 04: Name the Greek.** Which risk are you actually being paid to take, and which one are you paying for?
- **Gate 05: Score your forecasts.** Are your probabilities honest, or only confident?
- **Gate 06: Demand real evidence.** Is the track record long enough, and was it tested fairly?
- **Gate 07: Subtract the friction.** Does the edge survive the spread, the fees and a thin market?
- **Gate 08: Size to survive.** How much can you stake so that being wrong is affordable?

---

## 01. The Price Is a Forecast

### Every option chain is a probability map hiding in plain sight

A call with a $55 strike only pays if the stock finishes above $55. So its price is really an answer to a question: how much is the market willing to pay for the chance, and the size, of a finish above $55? Ask that question at every strike on one expiration date and the chain stops being a list of prices. It becomes a complete forecast of where the stock might land.

In 1978, economists Douglas Breeden and Robert Litzenberger showed how to pull that forecast out. The key is curvature. Call prices fall as the strike rises, and how sharply that falling line bends at each strike tells you how much probability the market has placed there.

```
q(K) = e^(rT) × ∂²C ∕ ∂K²
```

*In words: the market's probability of finishing near strike K equals how fast the call price curve bends at K, grossed up for interest.*

#### The butterfly: a probability you can actually trade

You do not need calculus to use this. The second derivative has a tradeable version called a butterfly: buy one call below, sell two at the middle strike, and buy one above. At expiration it pays nothing unless the stock lands between the outer strikes, and it pays the most if the stock lands exactly on the middle one. **A butterfly is a small bucket that only catches outcomes near one price, so its cost tells you how likely the market thinks those outcomes are.**

**[Chart: A butterfly is a probability bucket]**

*Figure 1. $50 stock, 30 days, 40% implied volatility. Source: Low Key Stonks Research (Black-Scholes prices, zero rates).*

> **Worked example: reading one bucket**
>
> A stock trades at $50 with 30 days to expiration. The chain shows these calls:
>
> | Strike | $45 | $50 | $55 |
> |---|---|---|---|
> | Call price | 5.53 | 2.29 | 0.68 |
>
> Butterfly cost = 5.53 − (2 × 2.29) + 0.68 = **$1.63**. Its best case pays $5, the distance between strikes. So the market is charging $1.63 for a ticket that pays up to $5: roughly **1.63 ÷ 5 ≈ 33%** odds that the stock finishes within about $2.50 of $50 a month from now.
>
> Check: a pricing model with the same inputs gives 34% for that range, so the shortcut lands close. The wider the strike spacing, the rougher the estimate.

#### Three faster reads from the same chain

- **The implied move.** The at-the-money straddle (the $50 call plus the $50 put) costs about $4.57, or 9.1% of the stock. A straddle's price is close to the average size of the move the market expects, in either direction. The rule of thumb is 0.8 × volatility × √(time in years) × price: 0.8 × 0.40 × √(30 ∕ 365) × $50 = $4.59.
- **The odds of finishing in the money.** The $55 call has a delta of 0.22, and traders often read that as a 22% chance of finishing above $55. The model's actual probability is 19%. Delta is a fine quick proxy, but it slightly overstates the odds for out-of-the-money calls.
- **The skew.** When out-of-the-money puts carry higher implied volatility than calls, the market is drawing a fatter left tail. Crashes get more probability than a bell curve would give them, and big rallies get less.

**[Chart: What skew does to the curve]**

*Figure 2. Illustrative: a skewed chain versus a simple bell-curve model with the same average. Source: Low Key Stonks Research (illustrative).*

> **Caution: a pricing curve, not a prediction**
>
> The market's curve, q, blends what traders expect with what they will pay to be protected. Because people pay up to insure against crashes, it usually puts more weight on big drops than history would. That gap is not automatically your edge. Part of it is the price of insurance, which is the subject of Section 02.

> **The rule**
>
> Decode the forecast before you argue with it. Every option price is a probability claim, and you cannot beat a claim you have not read.

---

## 02. The Base Rate: The Volatility Risk Premium

### Why the average option buyer starts every trade behind

Implied volatility is the market's price for future movement. Realized volatility is the movement that actually shows up. For broad stock indexes, the first has tended to sit above the second over long stretches of history, a pattern documented in academic work such as Peter Carr and Liuren Wu's 2009 study of variance risk premiums. The gap is called the volatility risk premium, or VRP.

It exists for a plain reason: options are insurance, and insurance is sold at a markup. Pension funds, asset managers and anyone sitting on a large stock portfolio buy puts to cap their losses, and they keep buying whether or not the price is fair. Sellers demand extra pay for standing in front of the rare, violent moves those buyers fear.

```
VRP = σ²_(implied) − E[σ²_(realized)]
```

*Measured in variance (volatility squared), because variance is the unit options are actually priced in. E[ ] means your expected value.*

**[Chart: Paid most of the time, until you are not]**

*Figure 3. Schematic of implied versus realized volatility through a shock. Source: Low Key Stonks Research (schematic, not market data).*

> **Worked example: is this option overpriced?**
>
> A stock's options trade at 36% implied volatility. Your work says the stock will actually move at about 30% over the option's life.
>
> In variance terms: 0.36² − 0.30² = 0.1296 − 0.0900 = **0.0396** of premium you think the buyer is paying.
>
> In daily terms, divide by √252, the number of trading days in a year. The option is priced for daily swings of 36% ÷ 15.87 = **2.27%**. You expect 30% ÷ 15.87 = **1.89%**. On a $100 stock that is $2.27 of typical daily movement priced in, against $1.89 expected.
>
> **If your forecast is right, the price assumes about 20% more daily movement than will show up, and the buyer is overpaying.**

| 2.27% | 1.89% | +20% |
|---|---|---|
| Daily move the option is priced for | Daily move you expect | Extra movement the buyer pays for |

#### The premium is not the same everywhere

- **Indexes versus single stocks.** Index options are the main hedging tool for big portfolios, so they tend to carry a larger and steadier premium. Single-stock options are bought more often to speculate, and their premium is noisier: sometimes rich, sometimes cheap.
- **Around earnings.** Implied volatility climbs into a scheduled report and collapses right after it. Part of that climb is fair, because a real jump is coming. The question is whether the priced jump is bigger than the stock's usual one. Hypothetical: a $120 stock with an at-the-money straddle at $9.60 is pricing an 8.0% move. If its last eight reports averaged 5.5%, the straddle is charging for about 45% more movement than history delivered.
- **Across the calendar.** In calm markets, longer-dated options usually carry higher implied volatility than near-dated ones, so the curve slopes up. In a panic it flips: short-dated protection becomes the most expensive thing on the board.

**[Chart: The shape of fear]**

*Figure 4. Illustrative implied volatility by expiration, calm versus stressed. Source: Low Key Stonks Research (illustrative).*

> **It is not free money**
>
> Selling options collects the premium most of the time and then gives back months of gains in a few days, usually when everything else in your account is falling too. Steady small wins followed by a rare large loss look like skill right up until the loss arrives. That is exactly why the premium exists: sellers are being paid to hold that risk.

> **The rule**
>
> Treat every long option as overpriced until you can name a specific reason the stock will move more than the market is charging for.

---

## 03. Edge Is a Weighted Sum

### A price target is one number. An option pays across hundreds of them.

Most trade ideas arrive as a target: "I think it goes to $105." But an option does not pay on your average outcome. It pays on every outcome above its strike, each by a different amount. So the honest question is not where you think the stock goes. It is what your whole forecast is worth once you run it through the payoff, compared with what the market's forecast is worth.

Call your probabilities p and the market's q. Your edge is the payoff at each possible price, multiplied by how much more (or less) likely you think that price is than the market does, added up across every price.

```
Edge = e^(−rT) ∫ Π(S) × [ p(S) − q(S) ] dS
```

*Π(S) is the payoff at expiration if the stock ends at S. With a handful of outcomes, the integral is just a sum: payoff times probability gap, outcome by outcome.*

**[Chart: Where your view and the market's part ways]**

*Figure 5. Illustrative densities with a $110 call payoff on the right-hand scale. Source: Low Key Stonks Research (illustrative).*

> **Worked example: one view, four ways to trade it**
>
> A $100 stock, zero rates. The table squeezes each forecast into five outcomes, plus the payoff of three option structures at each one.
>
> | Stock at expiry | $85 | $95 | $105 | $115 | $125 |
> |---|---|---|---|---|---|
> | Market, q | 15% | 35% | 30% | 15% | 5% |
> | Yours, p | 10% | 25% | 30% | 25% | 10% |
> | 110 call pays | 0 | 0 | 0 | 5 | 15 |
> | 100 / 120 call spread pays | 0 | 0 | 5 | 15 | 20 |
> | 120 call pays | 0 | 0 | 0 | 0 | 5 |
>
> Take the 110 call. The market values it at (0.15 × 5) + (0.05 × 15) = **$1.50**, which is its fair price under q. You value it at (0.25 × 5) + (0.10 × 15) = **$2.75**. Your edge is **$1.25 a share**, if your p is right. Doing the same sum for every structure:
>
> | Structure | Price (q) | Your value (p) | Edge | Edge per $1 | Your odds of profit |
> |---|---|---|---|---|---|
> | Buy the stock | 101.00 | 105.00 | 4.00 | $0.04 | 65% |
> | 100 / 120 call spread | 4.75 | 7.25 | 2.50 | $0.53 | 65% |
> | 110 call | 1.50 | 2.75 | 1.25 | $0.83 | 35% |
> | 120 call | 0.25 | 0.50 | 0.25 | $1.00 | 10% |

**[Chart: More edge per dollar, paid less often]**

*Figure 6. Edge per $1 of premium or capital, from the worked example. Source: Low Key Stonks Research (worked example).*

#### Three lessons from one table

- **The target misleads.** Your average outcome is $105, and at exactly $105 the 110 call pays nothing. Judged by the target alone you would skip it, yet it is worth $2.75 to you against a $1.50 price.
- **Edge per dollar and hit rate pull in opposite directions.** The further out of the money you go, the more edge each dollar buys and the less often you get paid. The 120 call doubles its money on paper but only pays in one world out of ten.
- **Structure is a choice about which part of your view you trust.** The call spread gives up the far tail in exchange for winning nearly twice as often as the 110 call. If you are surer about the middle of your forecast than its edges, the spread is the more honest way to say so.

#### Where the edge actually lives

Now suppose you were too optimistic about the top outcome: 5% at $125 instead of 10%, with that 5% moved down to $115. The 110 call is now worth (0.30 × 5) + (0.05 × 15) = $2.25 to you, and the edge falls from $1.25 to $0.75. **One number moved, and 40% of the edge disappeared.** Most of the value in an out-of-the-money option sits in the tail, which is exactly the part of any forecast that is hardest to get right.

> **The rule**
>
> Price the whole forecast first, then pick the structure. The best trade is the one whose payoff lines up with the part of your view you trust most.

---

## 04. The Greeks Name the Bet

### One option, four separate wagers

Buying a call feels like one decision. It is really four, bundled together, and each can pay you or cost you on its own. Over a short stretch of time, the change in an option's value splits cleanly into pieces:

```
dV ≈ Δ·dS + ½·Γ·dS² + Θ·dt + ν·dσ
```

*Change in option value ≈ direction + size of the move + time passing + change in implied volatility.*

| Greek | What it measures | A long option gains when | The bet in plain English |
|---|---|---|---|
| Delta, Δ | Value change per $1 move in the stock | The stock moves your way | Direction |
| Gamma, Γ | How fast delta itself changes | The stock moves a lot, either way | Size of the move |
| Theta, Θ | Value lost per day that passes | Never: it is the rent you pay | The calendar |
| Vega, ν | Value change per 1 point of implied volatility | The market gets more nervous | The market's fear level |

**[Chart: Delta is a slope, gamma is the bend]**

*Figure 7. $60 call valued today and at expiration. Source: Low Key Stonks Research (Black-Scholes, zero rates).*

#### Gamma and theta are two sides of one trade

A long option earns from big moves through gamma and pays rent every day through theta. Somewhere between "the stock sat still" and "the stock exploded" is a daily move size where the two exactly cancel:

```
Break-even daily move = √( 2 × |Θ| ÷ Γ )
```

Take the call in Figure 7: one month, $60 strike, $60 stock, 45% implied volatility. Its gamma is 0.051 and its theta is −$0.051 a day. Break-even = √(2 × 0.051 ÷ 0.051) = √2 ≈ **$1.41**, or 2.36% of the stock. Now take the 45% implied volatility and divide by √365 (calendar days, because theta is charged every day, weekends included): you also get 2.36%. **The break-even move is the implied volatility, restated as a daily number.** Buying the option is a bet the stock moves more than that on a typical day. Selling it is a bet that it moves less.

> **Worked example: right on direction, still lost money**
>
> A trader buys a $60 call with 14 days left, the afternoon before earnings, when implied volatility is 80%. The Greeks: Δ = 0.53, Γ = 0.042, Θ = −$0.13 a day, ν = $0.047 per volatility point.
>
> The report is good. The stock rises $2 overnight, and implied volatility collapses to 45%, a 35-point drop. Adding up the pieces:
>
> (0.53 × 2) + (½ × 0.042 × 2²) − 0.13 − (0.047 × 35) = 1.06 + 0.084 − 0.13 − 1.645 ≈ −0.63
>
> That is about −$63 a contract. A full reprice of the option gives −$0.53 a share; the small gap is because the Greeks draw a straight line through a curve. The stock needed to rise about $2.76 just to break even.

**[Chart: The bigger bet was on volatility]**

*Figure 8. Where the money went, per share. Source: Low Key Stonks Research (greek approximation).*

#### Every structure is a different mix of Greeks

Before entering, it helps to see which Greeks a structure leaves you long (+), short (−) or close to flat (≈0). Signs are for the structure as a buyer would usually set it up.

| Structure | Δ | Γ | Θ | ν | What you are really betting on |
|---|---|---|---|---|---|
| Long call | + | + | − | + | Up, soon, with plenty of movement |
| Long put | − | + | − | + | Down, soon, with plenty of movement |
| Bull call spread | + | ≈0 | ≈0 | ≈0 | Up to a target, with little volatility exposure |
| Short straddle | ≈0 | − | + | − | A quiet stock and fading fear |
| Long calendar | ≈0 | − | + | + | Pinned near the strike now, more fear later |
| Covered call | + | − | + | − | A slow drift up, with the upside capped |

> **The rule**
>
> Write down which Greek is supposed to pay you and which one you are paying for it. If the one you pay is bigger, change the structure or skip the trade.

---

## 05. Calibration Beats Conviction

### Your probabilities are inputs. Test them like inputs.

Every number in Section 03 rested on p, your forecast. If p is wrong, the arithmetic is precise and worthless. The fix is not more conviction. It is a record.

You are calibrated when your stated odds match what actually happens: of all the times you said 70%, roughly 70% came true. Overconfident forecasters say 90% about things that happen 65% of the time. In 1950, meteorologist Glenn Brier proposed a way to grade weather forecasts that boils this down to one number, and it works just as well for trades.

```
Brier score = (1 ∕ N) × Σ ( p_i − o_i )²
```

*p<sub>i</sub> is the probability you wrote down. o<sub>i</sub> is 1 if it happened and 0 if not. Lower is better: 0 is perfect, and saying 50% about everything scores 0.25, so 0.25 is the line to beat.*

**[Chart: What overconfidence looks like]**

*Figure 9. Illustrative calibration curve: stated odds versus how often they came true. Source: Low Key Stonks Research (illustrative).*

> **Worked example: same hit rate, different scores**
>
> Three traders each make 100 calls and each is right 65 times. They differ only in what they said beforehand.
>
> Says 90%: 0.65 × (0.10)² + 0.35 × (0.90)² = 0.0065 + 0.2835 = 0.290
>
> Says 50%: 0.65 × (0.50)² + 0.35 × (0.50)² = 0.250
>
> Says 65%: 0.65 × (0.35)² + 0.35 × (0.65)² = 0.0796 + 0.1479 = 0.228
>
> **The confident trader picks winners exactly as well as the others, and still scores worse than someone who says "coin flip" every time.**

**[Chart: Brier scores, lower is better]**

*Figure 10. The three traders from the worked example, all right 65% of the time. Source: Low Key Stonks Research (worked example).*

#### Why calibration decides your size

At even odds, the Kelly rule from Section 08 says to stake 2p − 1 of your bankroll. The trader who believes 90% stakes 80% of the account on each call. The trader who believes 65% stakes 30%. Now run both against the true 65% hit rate. The second trader's account grows about 4.7% per bet in typical (compounded) terms. The first trader's account shrinks about 17% per bet. **Same skill at picking winners, opposite results, caused entirely by overconfidence.**

#### How to keep a forecast log

Write the claim and the probability before you enter, in words specific enough that nobody could argue later about whether it came true. Score each one when it resolves.

| Date | The claim | You said | Happened | (p − o)² |
|---|---|---|---|---|
| Jan 06 | XYZ closes above $110 by the March expiry | 60% | 1 | 0.160 |
| Jan 21 | ABC implied volatility falls 10+ points after earnings | 75% | 1 | 0.063 |
| Feb 03 | QRS holds above its 200-day average through expiry | 80% | 0 | 0.640 |

Tickers here are placeholders. Once you have 30 or more entries, group them into buckets (everything you called 60% to 70%, everything 70% to 80%, and so on) and compare each bucket's label with how often it actually came true. That gap is your personal correction factor, and it is worth more than any indicator.

> **The rule**
>
> Write the probability down before the trade, score it after, and size from the scorecard. Conviction is a feeling. Calibration is a measurement.

---

## 06. Evidence: Sample Size and Multiple Testing

### A great backtest is a hypothesis, not a result

A strategy that made money can still be luck. Two things decide how much a track record actually proves: how long it is, and how many other ideas were tried and quietly thrown away before this one was shown to you. A third, often missed, is whether the trades in it were really separate bets.

#### Length: the square-root problem

```
t ≈ SR × √T
```

*SR is the annual Sharpe ratio (return per unit of risk), T is years of results, and t is the t-statistic: how unlikely the result would be from pure chance. t = 2 is the traditional bar; t = 3 is a stricter one.*

Because evidence grows with the square root of time, a record has to be long before it means much. Solve for T and you get the years needed: T = (t ÷ SR)².

| Annual Sharpe ratio | Years to reach t = 2 | Years to reach t = 3 | Read as |
|---|---|---|---|
| 0.5 | 16.0 | 36.0 | A career |
| 1.0 | 4.0 | 9.0 | A full market cycle |
| 1.5 | 1.8 | 4.0 | Rare, check twice |
| 2.0 | 1.0 | 2.3 | Exceptional, or flawed |

A respectable Sharpe of 1.0 needs four years of live results to clear the basic bar and nine to clear the strict one. **Six great months proves almost nothing, however good they felt.**

#### Breadth: the multiple-testing trap

Test enough ideas and some will look brilliant by accident. At the usual 5% significance level (α = 0.05), if none of m strategies has any real edge, the chance that at least one still passes the test is:

```
P(at least one false winner) = 1 − (1 − α)^m
```

**[Chart: The more you test, the more you find]**

*Figure 11. Chance of a false winner when every strategy tested is worthless, 5% level. Source: Low Key Stonks Research (1 − 0.95^m).*

> **Worked example: thirty settings of a dud**
>
> You backtest a strategy with no edge across 30 combinations of entry and exit settings. The chance at least one looks significant is 1 − 0.95³⁰ = **79%**. The "best settings" you end up trading were very likely chosen by noise.
>
> The simplest fix, the Bonferroni correction, divides the 5% bar by the number of tests: 0.05 ÷ 30 ≈ 0.17%, which works out to a t-statistic of about 3.1. That matches the argument made by Campbell Harvey, Yan Liu and Heqing Zhu in 2016 that new return factors should clear t > 3, because the field as a whole has already tested hundreds of them.

#### Overlap: twenty trades can be worth two

```
N_(effective) = N ÷ ( 1 + (N − 1) × ρ )
```

*N is the number of trades and ρ (rho) is their average correlation with each other.*

Positions that move together are not independent evidence. Twenty short-put trades on tech names during the same quarter, with an average correlation of 0.4, carry the information of 20 ÷ (1 + 19 × 0.4) = 20 ÷ 8.6 ≈ **2.3** independent trades. A record that looks like twenty wins may really be two bets on one theme that happened to work.

| 20 | 0.4 | 2.3 |
|---|---|---|
| Trades on the record | Average correlation between them | Independent trades they are worth |

> **The rule**
>
> Count every test you ran, not just the one you kept, and judge a record by its independent bets, not its trade count.

---

## 07. Friction: The Filters That Kill Paper Edge

### An edge on paper still has to survive the order ticket

Three filters sit between a good idea and a profitable trade: what it costs to get in and out, whether the market is deep enough to trade at all, and whether you can buy the size your risk rules allow. Most retail option edges that look real in a spreadsheet die at the first one.

#### Filter 1: costs

```
Net edge = Edge − (half-spread × crossings + fees + slippage)
```

*Measure edge from the midpoint. Each time you buy at the ask or sell at the bid, you give up half the spread.*

> **Worked example: same idea, opposite result**
>
> A call is quoted **$3.20 bid, $3.60 ask**. The midpoint is $3.40 and you value it at $3.70, so your edge is $0.30 a share, or $30 a contract. Assume commissions of $0.65 a contract each way, about $0.0065 a share (check your own broker).
>
> **Trade in and out:** $0.30 − $0.20 at entry − $0.20 at exit − $0.013 in fees = **−$0.11 a share**.
>
> **Hold to expiration** (no exit trade): $0.30 − $0.20 − $0.0065 = **+$0.09 a share**.
>
> The spread alone is 12% of the option's price. Whether this trade makes money was decided by how you planned to leave it.

**[Chart: Where 30 cents of edge goes]**

*Figure 12. Per share, from the worked example. Source: Low Key Stonks Research (worked example).*

The same spread hurts far more on a cheap option. A market that is $0.10 wide costs 2% of a $5.00 option to trade in and out, and half of a $0.20 option. **Lottery-ticket options are the most expensive things on the board to actually trade.**

**[Chart: Cheap options, expensive spreads]**

*Figure 13. Round-trip cost of a $0.10-wide market as a share of the option's price. Source: Low Key Stonks Research (arithmetic).*

#### Filter 2: liquidity

A quote is not the same as a market. Before trading, check that there is real size behind it and that you will be able to get out when you need to. These are Low Key Stonks rules of thumb, not industry standards:

| Check | Healthy | Warning sign |
|---|---|---|
| Bid-ask width | Under 5% of the midpoint | Over 10% of the midpoint |
| Open interest at your strike | Thousands of contracts | A few hundred or fewer |
| Prints | Trades every few minutes | Quotes all day, no trades |
| Your size | Fits inside the displayed size | Needs several price levels to fill |
| Your exit | Can close in regular hours | Must hold through a halt, weekend or event |

Spreads tend to widen in the first minutes after the open, near the close, around news and outside regular hours. Re-check the quote right before you send the order, because filter 1 changes every minute the market is open.

#### Filter 3: size granularity

US equity options usually cover 100 shares a contract, so position sizes come in big steps. With a $25,000 account and a 1% risk limit, your budget is $250. A $4.20 option costs $420 a contract, 1.7 times the budget, and you cannot buy 0.6 of a contract. There are three honest choices:

- **Use a defined-risk spread.** A spread that costs $1.50 risks $150 a contract and fits the budget.
- **Change strike or expiration** to a cheaper contract that still expresses the same view.
- **Pass.** Rounding up to one contract is how a 1% rule quietly becomes a 1.7% habit.

> **The rule**
>
> Measure the edge after costs, at the size you can actually afford. If it does not survive both, it was never an edge.

---

## 08. Size to Survive

### The goal is to still be at the table when the edge shows up

Even a real edge loses on plenty of individual trades. Sizing decides whether you are still around when the averages catch up. In 1956, John Kelly, a researcher at Bell Labs, worked out the stake that makes a bankroll grow fastest over the long run for a bet that wins b times the amount risked with probability p:

```
f* = ( b × p − (1 − p) ) ÷ b
```

*f* is the fraction of capital to risk. The top line is the expected profit per $1 risked; dividing by b scales it to the payout.*

> **Worked example: risk $1 to make $2**
>
> A trade risks $1 to make $2 (b = 2), and your log says setups like this win about 40% of the time. Expected profit per $1 risked: (2 × 0.40) − 0.60 = **$0.20**.
>
> f* = 0.20 ÷ 2 = **10% of capital**. Half Kelly is 5%, quarter Kelly 2.5%.

**[Chart: Too small is slow. Too big is fatal.]**

*Figure 14. Long-run growth per trade by stake size, b = 2. Source: Low Key Stonks Research (kelly growth curve).*

#### Three facts that fall out of the curve

- **Half Kelly is the bargain.** Staking 5% instead of 10% keeps about 76% of the maximum growth rate while cutting the swings in your account roughly in half.
- **Double Kelly is the cliff.** At about 20% per trade, long-run growth falls to zero, even though every single bet still has a positive expected value. Past that point, a winning strategy shrinks the account.
- **The peak moves with your estimate.** If the true win rate is 35% instead of 40%, full Kelly is 2.5%, and a 10% stake now loses money over time. At 33.3% the edge is gone entirely and the right size is zero.

| True win rate | Full Kelly stake | Growth per trade at a 10% stake | Verdict at 10% |
|---|---|---|---|
| 40.0% | 10.0% | +0.97% | Optimal |
| 37.5% | 6.25% | +0.25% | Overbet, still growing |
| 35.0% | 2.5% | −0.47% | Shrinking |
| 33.3% | 0% | −0.95% | No edge at all |

Growth is the average log return per trade, the rate that compounds over many trades.

#### Why options make Kelly harder

An option rarely pays a simple win-or-lose amount, and your p is an estimate with error bars. So treat f* as a ceiling, never a target. Use the maximum loss as the amount risked (the premium paid, or a spread's width minus any credit), plug in a win rate from your scored log in Section 05 rather than from your gut, and stake a fraction of the result. **Fractional Kelly, somewhere between a quarter and a half, is common practice for exactly this reason.**

> **The rule**
>
> Size every trade so that being wrong is boring. Overbetting a real edge can lose money just as reliably as having no edge at all.

---

## The Punchline

### Eight sections, one checklist, three habits

None of this makes options easy. It makes them honest. The market has already priced the obvious view, buyers start behind, and the arithmetic punishes both overconfidence and oversized bets. What is left is a short list of questions that, answered truthfully before every trade, filter out most of the trades that lose.

#### The pre-trade checklist

| # | Gate | The question | What a pass looks like |
|---|---|---|---|
| 01 | Distribution | What does the chain already assume? | You can state the implied move and the market's odds for your target range |
| 02 | Base rate | Why is this option not overpriced like most? | A specific catalyst or mispricing, written down, not a feeling |
| 03 | Edge | What is my whole forecast worth against the price? | Positive across a range of sensible p values, not just your favorite one |
| 04 | Greeks | Which Greek pays me, and which do I pay? | Named, and the earner is bigger than the payer |
| 05 | Calibration | How good are my odds at this confidence level? | A Brier score under 0.25 across 30 or more logged calls |
| 06 | Evidence | Is the track record real? | Enough years, an honest count of tests, independent bets |
| 07 | Friction | Does the edge survive the trip? | Still positive after spread, fees and slippage, in a liquid strike |
| 08 | Size | Can I afford to be wrong? | A fraction of Kelly, inside your risk budget, without rounding up |

#### The three habits

1. **Price the whole forecast.** Read the price as a forecast, then weigh your full view against it, tails included. Direction alone is never the trade.
2. **Assume you are paying the premium.** Until your own scored record says otherwise, the base rate wins. Evidence is long, counted honestly and made of independent bets.
3. **Make being wrong boring.** Subtract every cost, then size so the worst realistic outcome is an inconvenience, not an ending.

## Glossary

- **Risk-neutral density (q).** The probability curve implied by option prices. It includes the cost of insurance, so it is not a pure forecast.
- **Implied volatility.** The yearly movement an option's price assumes, backed out of a pricing model.
- **Realized volatility.** The yearly movement the stock actually delivers, measured after the fact.
- **Volatility risk premium.** The typical gap between implied and realized volatility, earned by sellers for carrying crash risk.
- **Straddle.** A call and a put at the same strike and expiry. Its price is roughly the market's expected move.
- **Butterfly.** Long one call below, short two in the middle, long one above. Its cost reveals the odds of landing near the middle strike.
- **Brier score.** The average squared gap between stated probabilities and outcomes. Lower is better; 0.25 is a coin flip.
- **Sharpe ratio.** Average excess return divided by its volatility, usually stated per year.
- **t-statistic.** How many standard errors a result sits from zero. Higher means less likely to be luck.
- **Kelly fraction.** The stake that maximizes long-run compounded growth for a given edge and payout.

## References

- Breeden, D. and Litzenberger, R. (1978). Prices of State-Contingent Claims Implicit in Option Prices. *Journal of Business*.
- Brier, G. (1950). Verification of Forecasts Expressed in Terms of Probability. *Monthly Weather Review*.
- Carr, P. and Wu, L. (2009). Variance Risk Premiums. *Review of Financial Studies*.
- Harvey, C., Liu, Y. and Zhu, H. (2016). ... and the Cross-Section of Expected Returns. *Review of Financial Studies*.
- Kelly, J. (1956). A New Interpretation of Information Rate. *Bell System Technical Journal*.

All worked examples are hypothetical and built for teaching. Option prices in Sections 01 and 04 come from the Black-Scholes model with zero interest rates; charts marked illustrative or schematic show shapes, not market data.

LOW KEY STONKS RESEARCH • DECEMBER 2026

**DISCLAIMER:** This document is for informational and educational purposes only. It is not financial advice or a recommendation to buy or sell any security or option. Options involve substantial risk: buyers can lose the entire premium and sellers can lose more than they collect. Do your own due diligence.

---
