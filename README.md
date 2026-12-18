# Options Edge Check

**Pricing the Bet: How Do You Know When an Option Is Actually Mispriced?**
Low Key Stonks Research • December 2026

This repo holds the "Pricing the Bet" options guide and a Claude skill that applies it to real trades. The idea behind both: an option is never cheap or expensive on its own. It is only cheap or expensive compared with a specific forecast, and only when that forecast is better than the one already built into the price.

![The Edge Pipeline](guide/images/edge-pipeline.png)

## What is in here

| Path | What it is |
|---|---|
| `guide/pricing-the-bet.pdf` | The full guide as one continuous page: 8 principles, 14 charts, every number worked out |
| `guide/pricing-the-bet.md` | The same guide in Markdown, with charts in `guide/images/` |
| `skill/options-edge-check/` | The Claude skill: instructions (`SKILL.md`), the guide as a reference, and a calculator script |
| `dist/options-edge-check.skill` | The skill packaged as one file, ready to upload |

## The eight gates

| # | Gate | The question |
|---|---|---|
| 01 | Distribution | What range of outcomes is the price already paying for? |
| 02 | Base rate | Option buyers start behind. What makes this trade different? |
| 03 | Edge | Does your full forecast beat the market's, outcome by outcome? |
| 04 | Greeks | Which Greek pays you, and which one are you paying for? |
| 05 | Calibration | Are your probabilities honest, or only confident? |
| 06 | Evidence | Is the track record long enough, and was it tested fairly? |
| 07 | Friction | Does the edge survive the spread, the fees and a thin market? |
| 08 | Size | How much can you stake so that being wrong is affordable? |

## Using the skill

**In Claude (web, desktop or mobile):** upload `dist/options-edge-check.skill` where you manage skills in Claude, if your plan and organization allow custom skills.

**In Claude Code:** copy the folder into your skills directory:

```bash
cp -r skill/options-edge-check ~/.claude/skills/
```

Then ask things like "is the 110 call on XYZ worth buying before earnings?" or "how many contracts should I trade if this setup wins 40% of the time at 2 to 1?" The skill gathers the quotes and your view, runs the eight gates and returns an Edge Check report with a pass, watch or fail for each gate. It uses live quotes when a market-data or brokerage connector is available. Otherwise it asks for them and labels any example numbers as illustrative.

## The calculator

`skill/options-edge-check/scripts/edge_calc.py` covers every formula in the guide. It needs Python 3 and no packages.

```bash
cd skill/options-edge-check/scripts
python3 edge_calc.py fly --strikes 45 50 55 --prices 5.53 2.29 0.68
python3 edge_calc.py vrp --iv 0.36 --rv 0.30
python3 edge_calc.py edge --states 85 95 105 115 125 \
  --q .15 .35 .30 .15 .05 --p .10 .25 .30 .25 .10 \
  --payoff stock spread:100:120 call:110 call:120
python3 edge_calc.py attrib --delta .53 --gamma .042 --theta -.13 --vega .047 --dS 2 --dvol -35
python3 edge_calc.py kelly --p 0.40 --b 2
```

Run `python3 edge_calc.py --help` for all 13 commands: `bs`, `fly`, `implied-move`, `vrp`, `edge`, `attrib`, `breakeven`, `brier`, `tstat`, `multitest`, `neff`, `costs` and `kelly`.

## Disclaimer

This material is for informational and educational purposes only. It is not financial advice or a recommendation to buy or sell any security or option. Options involve substantial risk: buyers can lose the entire premium and sellers can lose more than they collect. All worked examples are hypothetical. Do your own due diligence.
