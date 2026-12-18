#!/usr/bin/env python3
"""Options edge calculator for the Low Key Stonks "Pricing the Bet" framework.

Standard library only. Every subcommand prints plain-English results with the
arithmetic shown, so the numbers can be pasted into a write-up and checked.

Examples
  python3 edge_calc.py bs --S 60 --K 60 --days 30 --vol 0.45
  python3 edge_calc.py fly --strikes 45 50 55 --prices 5.53 2.29 0.68
  python3 edge_calc.py implied-move --S 50 --straddle 4.57
  python3 edge_calc.py vrp --iv 0.36 --rv 0.30
  python3 edge_calc.py edge --states 85 95 105 115 125 --q .15 .35 .30 .15 .05 --p .10 .25 .30 .25 .10 --payoff call:110 spread:100:120 stock
  python3 edge_calc.py attrib --delta .53 --gamma .042 --theta -.13 --vega .047 --dS 2 --dvol -35 --days 1
  python3 edge_calc.py breakeven --gamma .051 --theta -.051 --S 60
  python3 edge_calc.py brier --probs .6 .75 .8 --outcomes 1 1 0
  python3 edge_calc.py tstat --sharpe 1.0 --years 4
  python3 edge_calc.py multitest --m 30
  python3 edge_calc.py neff --n 20 --rho 0.4
  python3 edge_calc.py costs --bid 3.20 --ask 3.60 --value 3.70 --fee 0.65
  python3 edge_calc.py kelly --p 0.40 --b 2
"""
import argparse
from math import log, sqrt, exp, erf, pi

def N(x):
    return 0.5 * (1 + erf(x / sqrt(2)))

def npdf(x):
    return exp(-x * x / 2) / sqrt(2 * pi)

def inv_N(p):
    lo, hi = -10.0, 10.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if N(mid) < p: lo = mid
        else: hi = mid
    return (lo + hi) / 2

def bs(S, K, T, vol, r=0.0, kind="call"):
    d1 = (log(S / K) + (r + vol * vol / 2) * T) / (vol * sqrt(T))
    d2 = d1 - vol * sqrt(T)
    if kind == "call":
        price = S * N(d1) - K * exp(-r * T) * N(d2)
        delta = N(d1); p_itm = N(d2)
        theta = (-S * npdf(d1) * vol / (2 * sqrt(T)) - r * K * exp(-r * T) * N(d2)) / 365
    else:
        price = K * exp(-r * T) * N(-d2) - S * N(-d1)
        delta = N(d1) - 1; p_itm = N(-d2)
        theta = (-S * npdf(d1) * vol / (2 * sqrt(T)) + r * K * exp(-r * T) * N(-d2)) / 365
    gamma = npdf(d1) / (S * vol * sqrt(T))
    vega = S * npdf(d1) * sqrt(T) / 100
    return dict(price=price, delta=delta, gamma=gamma, theta=theta, vega=vega, p_itm=p_itm)

def cmd_bs(a):
    T = a.days / 365
    g = bs(a.S, a.K, T, a.vol, a.r, a.kind)
    print(f"{a.kind.title()} S={a.S} K={a.K} {a.days}d vol={a.vol:.0%} r={a.r}")
    print(f"  Price  {g['price']:.2f}")
    print(f"  Delta  {g['delta']:.3f}   Gamma {g['gamma']:.4f}   Theta {g['theta']:.3f}/day   Vega {g['vega']:.3f}/vol pt")
    print(f"  Risk-neutral odds of finishing in the money: {g['p_itm']:.1%} (delta says {abs(g['delta']):.1%})")
    be = sqrt(2 * abs(g['theta']) / g['gamma'])
    print(f"  Gamma/theta break-even daily move: ${be:.2f} ({be / a.S:.2%}); implied vol / sqrt(365) = {a.vol / sqrt(365):.2%}")

def cmd_fly(a):
    k1, k2, k3 = a.strikes; c1, c2, c3 = a.prices
    if abs((k2 - k1) - (k3 - k2)) > 1e-9:
        print("Warning: strikes are not evenly spaced; the estimate below assumes they are.")
    w = k2 - k1
    cost = c1 - 2 * c2 + c3
    print(f"Butterfly {k1}/{k2}/{k3}: {c1} - 2 x {c2} + {c3} = {cost:.2f}; max payout {w}")
    print(f"Market odds of finishing within about {w / 2:g} of {k2}: {cost:.2f} / {w} = {cost / w:.1%}")
    if cost < 0:
        print("Negative butterfly cost: quotes are stale, crossed or arbitrageable. Re-check the chain before using them.")

def cmd_move(a):
    if a.straddle is not None:
        print(f"Straddle {a.straddle:.2f} on a {a.S} stock: implied move about {a.straddle / a.S:.1%} either way")
    if a.vol is not None and a.days is not None:
        m = 0.8 * a.vol * sqrt(a.days / 365) * a.S
        print(f"Rule of thumb 0.8 x {a.vol:.0%} x sqrt({a.days}/365) x {a.S} = {m:.2f} ({m / a.S:.1%})")
    if a.history is not None and a.straddle is not None:
        imp = a.straddle / a.S
        print(f"Versus average historical move {a.history:.1%}: the straddle prices {imp / a.history - 1:+.0%} relative to history")

def cmd_vrp(a):
    gap = a.iv ** 2 - a.rv ** 2
    di, dr = a.iv / sqrt(252), a.rv / sqrt(252)
    print(f"Variance gap: {a.iv}^2 - {a.rv}^2 = {a.iv ** 2:.4f} - {a.rv ** 2:.4f} = {gap:.4f}")
    print(f"Daily moves (divide by sqrt 252 = 15.87): priced {di:.2%}, expected {dr:.2%}")
    print(f"The price assumes {di / dr - 1:+.0%} {'more' if di > dr else 'less'} daily movement than your forecast")

def payoff(spec, S):
    parts = spec.split(":")
    if parts[0] == "stock": return S
    if parts[0] == "call": return max(S - float(parts[1]), 0)
    if parts[0] == "put": return max(float(parts[1]) - S, 0)
    if parts[0] == "spread":
        lo, hi = float(parts[1]), float(parts[2])
        return min(max(S - lo, 0), hi - lo)
    if parts[0] == "putspread":
        hi, lo = float(parts[1]), float(parts[2])
        return min(max(hi - S, 0), hi - lo)
    raise SystemExit(f"Unknown payoff {spec}: use stock, call:K, put:K, spread:Klow:Khigh, putspread:Khigh:Klow")

def cmd_edge(a):
    S, q, p = a.states, a.q, a.p
    for nm, v in (("q", q), ("p", p)):
        if abs(sum(v) - 1) > 1e-6: print(f"Warning: {nm} sums to {sum(v):.3f}, not 1")
    disc = exp(-a.r * a.days / 365) if a.days else 1.0
    print(f"{'Structure':<22}{'Price(q)':>10}{'Yours(p)':>10}{'Edge':>9}{'Per $1':>9}{'P(profit)':>11}")
    for spec in a.payoff:
        pay = [payoff(spec, s) for s in S]
        vq = disc * sum(x * w for x, w in zip(pay, q)); vp = disc * sum(x * w for x, w in zip(pay, p))
        pp = sum(w for x, w in zip(pay, p) if x * disc > vq)
        per = (vp - vq) / vq if vq else float("nan")
        print(f"{spec:<22}{vq:>10.2f}{vp:>10.2f}{vp - vq:>9.2f}{per:>9.2f}{pp:>11.0%}")
    top = max(range(len(S)), key=lambda i: S[i])
    print(f"Tail check: rerun with your p at {S[top]} cut in half to see how much edge lives in the tail.")

def cmd_attrib(a):
    d = a.delta * a.dS; g = 0.5 * a.gamma * a.dS ** 2; t = a.theta * a.days; v = a.vega * a.dvol
    tot = d + g + t + v
    print(f"Delta  {a.delta} x {a.dS} = {d:+.3f}")
    print(f"Gamma  0.5 x {a.gamma} x {a.dS}^2 = {g:+.3f}")
    print(f"Theta  {a.theta} x {a.days} = {t:+.3f}")
    print(f"Vega   {a.vega} x {a.dvol} = {v:+.3f}")
    print(f"Total  {tot:+.3f} per share ({tot * 100:+.0f} per 100-share contract). Linear approximation: reprice with bs for large moves.")
    big = max((("delta", d), ("gamma", g), ("theta", t), ("vega", v)), key=lambda x: abs(x[1]))
    print(f"Largest driver: {big[0]}")

def cmd_breakeven(a):
    be = sqrt(2 * abs(a.theta) / a.gamma)
    msg = f"Break-even daily move: sqrt(2 x {abs(a.theta)} / {a.gamma}) = {be:.2f}"
    if a.S: msg += f" ({be / a.S:.2%} of the stock; annualized about {be / a.S * sqrt(365):.0%})"
    print(msg)

def cmd_brier(a):
    if len(a.probs) != len(a.outcomes): raise SystemExit("probs and outcomes must be the same length")
    sq = [(p - o) ** 2 for p, o in zip(a.probs, a.outcomes)]
    bs_ = sum(sq) / len(sq)
    print(f"Brier score over {len(sq)} forecasts: {bs_:.3f} ({'beats' if bs_ < 0.25 else 'does not beat'} the 0.25 coin-flip line)")
    if len(sq) < 30: print("Fewer than 30 forecasts: treat the score as provisional.")
    hit = sum(a.outcomes) / len(a.outcomes); avg = sum(a.probs) / len(a.probs)
    print(f"Average stated probability {avg:.0%} vs hit rate {hit:.0%}: {'overconfident' if avg > hit + .05 else 'underconfident' if avg < hit - .05 else 'roughly calibrated'}")

def cmd_tstat(a):
    if a.years is not None:
        print(f"t = {a.sharpe} x sqrt({a.years}) = {a.sharpe * sqrt(a.years):.2f}")
    for t in (2, 3):
        print(f"Years needed for t = {t} at Sharpe {a.sharpe}: ({t} / {a.sharpe})^2 = {(t / a.sharpe) ** 2:.1f}")

def cmd_multitest(a):
    pf = 1 - (1 - a.alpha) ** a.m
    bon = a.alpha / a.m
    print(f"Chance at least one of {a.m} worthless tests passes at {a.alpha:.0%}: 1 - {1 - a.alpha}^{a.m} = {pf:.1%}")
    print(f"Bonferroni bar: {a.alpha} / {a.m} = {bon:.4%}, about t > {inv_N(1 - bon / 2):.2f} (two-sided)")

def cmd_neff(a):
    ne = a.n / (1 + (a.n - 1) * a.rho)
    print(f"Effective independent trades: {a.n} / (1 + {a.n - 1} x {a.rho}) = {ne:.1f}")

def cmd_costs(a):
    mid = (a.bid + a.ask) / 2; half = (a.ask - a.bid) / 2; fee = a.fee / a.multiplier
    edge = a.value - mid
    rt = edge - 2 * half - 2 * fee; hold = edge - half - fee
    print(f"Mid {mid:.2f}, edge vs mid {edge:+.2f}; spread {a.ask - a.bid:.2f} = {(a.ask - a.bid) / mid:.1%} of mid")
    print(f"Round trip: {edge:.2f} - 2 x {half:.2f} - 2 x {fee:.4f} = {rt:+.3f} per share ({rt * a.multiplier:+.2f} per contract)")
    print(f"Hold to expiry: {edge:.2f} - {half:.2f} - {fee:.4f} = {hold:+.3f} per share ({hold * a.multiplier:+.2f} per contract)")
    if a.budget and a.ask:
        per = a.ask * a.multiplier
        print(f"One contract costs {per:.0f}; budget {a.budget:.0f} allows {a.budget / per:.2f} contracts. Below 1: use a spread, a cheaper strike, or pass.")

def cmd_kelly(a):
    b, p = a.b, a.p
    ev = b * p - (1 - p); f = ev / b
    print(f"Expected profit per $1 risked: {b} x {p} - {1 - p:.2f} = {ev:+.3f}")
    if f <= 0:
        print("Kelly fraction <= 0: no edge, the right size is zero."); return
    G = lambda x, pp=p: pp * log(1 + b * x) + (1 - pp) * log(1 - x)
    print(f"Full Kelly f* = {ev:.3f} / {b} = {f:.1%}; half {f / 2:.1%}; quarter {f / 4:.1%}")
    print(f"Growth per trade (log): full {G(f):.3%}, half {G(f / 2):.3%} ({G(f / 2) / G(f):.0%} of max)")
    lo, hi = f, 0.999
    for _ in range(80):
        m = (lo + hi) / 2
        if G(m) > 0: lo = m
        else: hi = m
    print(f"Growth hits zero at a stake of about {lo:.1%} ({lo / f:.1f}x Kelly)")
    for dp in (-0.025, -0.05):
        pp = p + dp
        fk = (b * pp - (1 - pp)) / b
        print(f"If the true win rate is {pp:.1%}: Kelly {max(fk, 0):.1%}, growth at your {f:.1%} stake {G(f, pp):+.3%}")

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    s = sp.add_parser("bs"); s.add_argument("--S", type=float, required=True); s.add_argument("--K", type=float, required=True)
    s.add_argument("--days", type=float, required=True); s.add_argument("--vol", type=float, required=True)
    s.add_argument("--r", type=float, default=0.0); s.add_argument("--kind", choices=["call", "put"], default="call"); s.set_defaults(f=cmd_bs)
    s = sp.add_parser("fly"); s.add_argument("--strikes", type=float, nargs=3, required=True); s.add_argument("--prices", type=float, nargs=3, required=True); s.set_defaults(f=cmd_fly)
    s = sp.add_parser("implied-move"); s.add_argument("--S", type=float, required=True); s.add_argument("--straddle", type=float)
    s.add_argument("--vol", type=float); s.add_argument("--days", type=float); s.add_argument("--history", type=float, help="average historical move, e.g. 0.055"); s.set_defaults(f=cmd_move)
    s = sp.add_parser("vrp"); s.add_argument("--iv", type=float, required=True); s.add_argument("--rv", type=float, required=True); s.set_defaults(f=cmd_vrp)
    s = sp.add_parser("edge"); s.add_argument("--states", type=float, nargs="+", required=True); s.add_argument("--q", type=float, nargs="+", required=True)
    s.add_argument("--p", type=float, nargs="+", required=True); s.add_argument("--payoff", nargs="+", required=True)
    s.add_argument("--r", type=float, default=0.0); s.add_argument("--days", type=float, default=0); s.set_defaults(f=cmd_edge)
    s = sp.add_parser("attrib")
    for k in ("delta", "gamma", "theta", "vega", "dS", "dvol"): s.add_argument(f"--{k}", type=float, required=True)
    s.add_argument("--days", type=float, default=1); s.set_defaults(f=cmd_attrib)
    s = sp.add_parser("breakeven"); s.add_argument("--gamma", type=float, required=True); s.add_argument("--theta", type=float, required=True); s.add_argument("--S", type=float); s.set_defaults(f=cmd_breakeven)
    s = sp.add_parser("brier"); s.add_argument("--probs", type=float, nargs="+", required=True); s.add_argument("--outcomes", type=int, nargs="+", required=True); s.set_defaults(f=cmd_brier)
    s = sp.add_parser("tstat"); s.add_argument("--sharpe", type=float, required=True); s.add_argument("--years", type=float); s.set_defaults(f=cmd_tstat)
    s = sp.add_parser("multitest"); s.add_argument("--m", type=int, required=True); s.add_argument("--alpha", type=float, default=0.05); s.set_defaults(f=cmd_multitest)
    s = sp.add_parser("neff"); s.add_argument("--n", type=int, required=True); s.add_argument("--rho", type=float, required=True); s.set_defaults(f=cmd_neff)
    s = sp.add_parser("costs"); s.add_argument("--bid", type=float, required=True); s.add_argument("--ask", type=float, required=True)
    s.add_argument("--value", type=float, required=True); s.add_argument("--fee", type=float, default=0.65, help="commission per contract, each way")
    s.add_argument("--multiplier", type=float, default=100); s.add_argument("--budget", type=float, help="risk budget in dollars"); s.set_defaults(f=cmd_costs)
    s = sp.add_parser("kelly"); s.add_argument("--p", type=float, required=True); s.add_argument("--b", type=float, required=True); s.set_defaults(f=cmd_kelly)
    a = ap.parse_args(); a.f(a)

if __name__ == "__main__":
    main()
