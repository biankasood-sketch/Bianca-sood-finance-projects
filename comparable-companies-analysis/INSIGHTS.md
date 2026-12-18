# Insights — Comparable Companies Analysis (illustrative data)

All figures below are the actual output of `comps_analysis.py`. The 6 peers and the target are made up; nothing here is a real valuation.

## Takeaways

- **Median multiples: 3.00x EV/Revenue, 12.00x EV/EBITDA, 20.00x P/E.** These are the market anchors the target is valued off — and because they are medians, one expensive peer cannot drag them up.
- **Implied EV range is $336.0m–$390.0m (midpoint $363.0m).** The EV/EBITDA multiple gives the low end ($336.0m) and EV/Revenue the high end ($390.0m) — a ~16% spread that is the honest uncertainty of a comps valuation.
- **The P/E answer is a different number on purpose.** 20.00x × $15m earnings = $300.0m of *equity* value, which sits below the EV range because enterprise value includes debt. Comparing it directly with the EV figures would be a category error.
- **Peer multiples are tightly clustered.** EV/Revenue runs only 2.89x–3.00x and P/E 20.0x–22.0x across the six peers, so the medians are stable — the range comes from the target's own fundamentals, not peer disagreement.
- **Watch Peer D.** It is the richest peer in the set (14.00x EV/EBITDA, 22.0x P/E). The median absorbs it, but in a real analysis the first question would be *why* Peer D trades rich — and whether it belongs in the set at all.

## Numbers at a glance

| Multiple | Median | Target fundamental | Implied value |
|---|---|---|---|
| EV / Revenue | 3.00x | Revenue $130m | EV $390.0m |
| EV / EBITDA | 12.00x | EBITDA $28m | EV $336.0m |
| P / E | 20.00x | Earnings $15m | Equity $300.0m |
| **Implied EV range** | — | — | **$336.0m – $390.0m (midpoint $363.0m)** |

See `comps_multiples.png` for the median multiples as a bar chart. Run `python3 comps_analysis.py` to reproduce every number above.
