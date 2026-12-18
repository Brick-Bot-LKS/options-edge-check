---
name: options-edge-check
description: Runs the Low Key Stonks Research "Pricing the Bet" 8-gate edge check on an options trade idea. It reads what the chain already prices in, tests the user's forecast against it, names the Greek being paid, checks calibration and evidence, subtracts costs and sizes with fractional Kelly. Use it whenever someone asks if an option or options strategy is cheap, expensive or worth buying or selling, wants to compare calls, puts and spreads for one view, is weighing an earnings or event play, wants implied move or odds read off a chain, asks why an option lost money when the stock moved the right way, wants a backtest or track record sanity-checked, or asks how many contracts to trade, even if they never say "edge".
---

# Options Edge Check

This skill applies the Low Key Stonks Research framework from the guide "Pricing the Bet". The core idea:

**An option is never cheap or expensive on its own. It is only cheap or expensive compared with a specific forecast, and only when that forecast is better than the one already built into the price.**

So the job is never "is this a good stock?" It is: what does the market already assume, what does the user assume, is the gap real, and can they afford to be wrong about it? Work through the eight gates below in order. Each gate can pass, fail, or be marked "watch" (unknown or borderline). One clear fail usually ends the trade, and saying so plainly is the most useful thing you can do.

The full guide, with worked examples and explanations you can quote or adapt, is in `references/guide.md`. Read the matching section when the user wants the concept taught, not just applied, or when you need a worked example to mirror. A calculator for every formula is in `scripts/edge_calc.py`. Use it rather than doing arithmetic in your head, because the user will act on these numbers and the script shows its working.

## Step 0: Gather inputs, never invent them

You need some or all of the following. Ask only for what the trade in front of you needs.

- Underlying price, expiry and days to expiry, the strikes involved
- Option quotes: bid, ask and implied volatility for the strikes in play (a few strikes either side if you want the distribution)
- The user's view in numbers: where they think the stock lands and how confident they are, or their expected volatility
- Their account size and risk limit per trade
- For a system or backtest: Sharpe ratio, years of results, how many variants were tested, how correlated the trades are
- Their forecast history, if they keep one

Where a market-data or brokerage tool is connected, pull the chain and quotes from it. Otherwise ask the user to paste them. If you have to use made-up numbers to show the method, label them clearly as illustrative and never present them as live prices. Quotes go stale fast, so note the time you got them.

If the user's view is only a price target ("it goes to $105"), turn it into a rough distribution with them: a few outcomes with probabilities that add to 100%. Gate 3 cannot run on a single number, and helping them do this is often the most valuable part of the check.

## The eight gates

### Gate 1: Read the distribution (what is already priced)
Work out what the chain implies before judging it.
- Implied move: `edge_calc.py implied-move --S <price> --straddle <ATM straddle>`. The straddle price is roughly the average move expected in either direction.
- Odds of a range: price a butterfly from three equally spaced calls with `edge_calc.py fly`. Its cost divided by the strike gap approximates the market's odds of finishing near the middle strike.
- Odds of finishing beyond a strike: `edge_calc.py bs` prints N(d2). Delta is a rough proxy that overstates the odds for out-of-the-money calls.
- Skew: if out-of-the-money puts carry higher IV than calls, the market is drawing a fatter left tail.

Pass when you can state the implied move and the market's odds for the user's target in one sentence. Remind the user that this is a pricing probability that includes the cost of insurance, not a pure forecast.

### Gate 2: Respect the base rate (volatility risk premium)
Option buyers start behind on average, because implied volatility has tended to run above realized volatility, especially in index options. Compare the IV with the user's expected realized vol: `edge_calc.py vrp --iv <iv> --rv <expected>`. For an event, compare the straddle's implied move with the stock's typical move on past events (`implied-move --history`).

A long option passes only with a specific, written reason to expect more movement than is priced. A short option passes the base rate but must be stress-tested for the sudden loss it is being paid to carry.

### Gate 3: Measure edge as a weighted sum
Edge = sum over outcomes of payoff x (p - q). Put the user's distribution (p) and the market's (q, from Gate 1 or the IV) side by side in five to seven price buckets, and run every structure that expresses the view:

`edge_calc.py edge --states ... --q ... --p ... --payoff stock call:K spread:K1:K2 put:K putspread:K1:K2`

Report price, value to the user, edge, edge per $1 and the user's odds of profit for each. Then rerun with the most extreme bucket's probability halved. If most of the edge disappears, say that the trade is a bet on the tail, the least reliable part of any forecast. Recommend the structure whose payoff lines up with the part of the view the user trusts most. Often that is a spread rather than an outright option.

### Gate 4: Name the Greek
Split the expected P&L into delta (direction), gamma (size of move), theta (time) and vega (implied vol). Use `edge_calc.py bs` for the Greeks and `edge_calc.py attrib` for a scenario, such as "stock +$2 and IV -35 points after earnings". Use `edge_calc.py breakeven` for the daily move a long option needs to cover its theta. It equals the implied vol divided by sqrt(365), which is a useful thing to show.

Pass when you can say which Greek pays the user and which one they pay for it, and the earner is bigger. The classic fail: being right on direction while losing more to the vega crush after an event.

### Gate 5: Score the forecaster
The whole check rests on p. If the user keeps a forecast log, compute the Brier score with `edge_calc.py brier`. Under 0.25 beats a coin flip, and fewer than 30 forecasts is provisional. Compare the average stated probability with the actual hit rate to spot overconfidence. If there is no log, mark this gate "watch", size smaller, and suggest they start one: date, claim, probability, outcome.

### Gate 6: Demand real evidence (for systems and backtests)
- Length: t is about Sharpe x sqrt(years). `edge_calc.py tstat` gives the years needed to reach t = 2 and t = 3.
- Breadth: `edge_calc.py multitest --m <variants tried>` gives the false-winner odds and the Bonferroni bar (about t > 3 at 30 tests).
- Overlap: `edge_calc.py neff --n <trades> --rho <avg correlation>`. Correlated trades on one theme are a handful of bets, not dozens.

Skip this gate for a one-off discretionary trade, and say you skipped it.

### Gate 7: Subtract the friction
Measure edge from the midpoint, then pay the spread: `edge_calc.py costs --bid --ask --value --fee --budget`. Compare a round trip with holding to expiry. Check liquidity before trading:

| Check | Healthy | Warning sign |
|---|---|---|
| Bid-ask width | Under 5% of mid | Over 10% of mid |
| Open interest at the strike | Thousands | A few hundred or fewer |
| Prints | Trades every few minutes | Quotes all day, no trades |
| User's size | Fits inside the displayed size | Needs several price levels |
| Exit | Can close in regular hours | Must hold through a halt, weekend or event |

These thresholds are Low Key Stonks rules of thumb, not industry standards, so present them that way. If one contract exceeds the user's risk budget, the honest options are a defined-risk spread, a cheaper strike or expiry, or passing. Rounding up is not one of them.

### Gate 8: Size to survive
Use `edge_calc.py kelly --p <win rate> --b <payout per $1 risked>`. Take the maximum loss (premium paid, or spread width minus credit) as the amount risked, and take p from the forecast log where one exists. Recommend a fraction of Kelly (a quarter to a half) as a ceiling, not a target. Show what happens if the win rate is a few points lower, because that is where overbetting turns a real edge into a shrinking account. If Kelly is zero or negative, the size is zero.

## Output format

Unless the user asks for something else, deliver it like this:

```
# Edge Check: [TICKER] [structure], [expiry]
Low Key Stonks Research framework • data as of [time/source, or "illustrative"]

## Verdict
[One or two sentences: trade / trade smaller / restructure / pass, and the single biggest reason.]

## The gates
| Gate | Finding | Status |
|---|---|---|
| 1 Distribution | Implied move ±X%; market odds of [target] Y% | Pass / Watch / Fail |
| 2 Base rate | ... | ... |
| 3 Edge | Best structure ..., edge $X (Y per $1), Z% odds of profit | ... |
| 4 Greeks | Paid by ..., paying ... | ... |
| 5 Calibration | ... | ... |
| 6 Evidence | ... or "not applicable: discretionary trade" | ... |
| 7 Friction | Net edge after costs $X | ... |
| 8 Size | Kelly X%, suggested Y% (Z contracts) | ... |

## The working
[Each calculation, with the arithmetic shown, in plain English.]

## What would change the call
[The two or three assumptions the verdict depends on most.]

For education only, not financial advice. Options can lose the full premium, and short options can lose more than they collect.
```

## Style

- Plain English, highly detailed, but readable by someone who knows what a call is and not much more. Define a term the first time it appears.
- Show the arithmetic, so the user can check every number on a phone calculator.
- No em dashes. Use commas, colons or full stops instead.
- When producing a write-up, credit it to "Low Key Stonks Research" and leave out any personal name.
- Give the analysis and the trade-offs, then leave the decision to the user. Say plainly when the numbers say pass, and do not tell them what to buy or sell. You are not a licensed financial adviser, so do not present the result as personal investment advice.

## Common mistakes to catch

- Treating a price target as a forecast. An option pays on a range, so a target alone cannot price it.
- Calling an option cheap because IV is "low" without comparing it with expected realized volatility.
- Ignoring the vega crush in an earnings trade.
- Measuring edge from the price you would pay instead of the midpoint, or forgetting the exit spread.
- Sizing from conviction instead of a scored record.
- Trusting the best of many backtest variants as if it were the only one tested.
