# Comparable Companies Analysis (Trading Comps)

A trading-comps model in Python: value a target company by looking at what the market pays for similar listed peers.

> **All 6 peer companies are made up and every number is illustrative.**
> This is a portfolio / learning model — not a real valuation.

## Business question

What would the market pay for this target company, based on the multiples at which comparable companies trade?

## What I did

1. **Assembled a peer set** of 6 illustrative companies in `comps.csv`, each with enterprise value, revenue, EBITDA, EPS and share price.
2. **Calculated three multiples for each peer**: EV/Revenue, EV/EBITDA and P/E (share price ÷ EPS).
3. **Took the median of each multiple** — the median is the standard choice in comps work because one outlier peer cannot skew it the way a mean can.
4. **Applied the median multiples to the target's fundamentals** (revenue $130m, EBITDA $28m, earnings $15m) to get implied valuations.
5. **Built an enterprise-value range** from the two EV multiples and reported the midpoint.

## Key findings

| Multiple | Median | Applied to target | Implied value |
|---|---|---|---|
| EV / Revenue | **3.00x** | Revenue $130m | EV **$390.0m** |
| EV / EBITDA | **12.00x** | EBITDA $28m | EV **$336.0m** |
| P / E | **20.00x** | Earnings $15m | Equity **$300.0m** |

- **Implied EV range: $336.0m – $390.0m, midpoint $363.0m.**
- The EV/Revenue multiple gives the higher answer ($390.0m) and EV/EBITDA the lower ($336.0m) — a ~16% gap between the two methods, which is the honest spread of a comps valuation.
- The P/E-based equity value ($300.0m) sits below the EV range, as expected: it is an equity value (after debt), while the other two are enterprise values.
- Peer multiples are tightly clustered (EV/Revenue 2.89x–3.00x, P/E 20.0x–22.0x), so the medians are stable — the range comes from the target's own fundamentals, not from peer disagreement.

![Median multiples across 6 illustrative peers](comps_multiples.png)

## Limitations

- **Illustrative peers**: the 6 companies are made up; in real work, choosing a genuinely comparable peer set is the hardest judgement call in the exercise.
- **Only 6 peers and 3 multiples** — no EV/EBIT, EV/FCF, or growth-adjusted multiples, and no adjustment for differences in growth, margins or size between peers and target.
- **No control premium or illiquidity discount** — trading multiples reflect minority stakes in listed companies, not a change-of-control purchase.
- **Point-in-time multiples**: a single snapshot; multiples move with the market, so the answer is only as current as the peer prices.
- **No outlier treatment beyond the median** — Peer D trades at 14.00x EV/EBITDA and 22.0x P/E, the richest in the set; the median handles it, but a real analysis would ask why.

## What I'd do next

- Build the peer set from real listed companies with a documented screening rationale (sector, size, growth, geography).
- Add EV/EBIT and a growth-adjusted multiple (e.g. PEG), and show the full distribution of peer multiples, not just the median.
- Apply a control premium and sanity-check the range against a DCF (see the `dcf-valuation` project) in a football-field chart.
- Track multiples over time so the valuation is not hostage to one day's prices.
- Add a peer-by-peer commentary: why each company is in or out of the set.

## How to run it

```bash
pip install -r requirements.txt
python3 comps_analysis.py
```

Edit `comps.csv` (add a peer, change a multiple) or the `TARGET` dict at the top of the script, and re-run.

## Files in this folder

| File | What it is |
|---|---|
| `comps_analysis.py` | The model — commented, ~90 lines |
| `comps.csv` | 6 illustrative peers: EV, revenue, EBITDA, EPS, share price |
| `comps_multiples.png` | Chart: median multiples bar chart |
| `INSIGHTS.md` | Takeaways from the multiples and the EV range |
| `requirements.txt` | `pandas`, `matplotlib` |

## Skills used

Valuation multiples, comparable companies analysis, median multiples, Python, pandas, matplotlib.

## Why this matters for consulting / analytics

Comps is the fastest sanity check in any deal or strategy discussion — it turns "what is this worth?" into a market-anchored range in minutes, and it teaches the core consulting skill of triangulating an answer from imperfect comparables rather than trusting a single method.
