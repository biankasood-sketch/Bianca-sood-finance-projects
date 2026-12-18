# Insights — LBO Model (illustrative data)

All figures below are the actual output of `lbo_model.py` (base case: entry 10.0x, 60% debt at 8%, EBITDA growth 8%, exit 10.0x in year 5). Nothing here is a real deal.

## Takeaways

- **Base case: MOIC 2.55x, IRR 20.6%.** $200m of sponsor equity becomes $509.7m of exit equity in 5 years — entry EV $500m, exit EV $734.7m.
- **The return is earned, not bought.** Entry and exit multiples are both 10.0x, so there is no multiple expansion in the base case. The 2.55x comes from EBITDA growing $50m → $73.5m and debt falling $300m → $225m.
- **The exit multiple is the biggest swing factor.** At 8% growth, IRR is 15.6% at an 8x exit, 20.6% at 10x, and 26.8% at 12x — a 2x move in exit multiple is worth ~11pp of IRR. Entry price discipline and exit timing matter more than the operating plan.
- **Even the worst cell in the grid is positive — but the grid never tests a bad case.** The downside cell (exit 8x, growth 5%) still returns **7.4% IRR**; the best cell (exit 12x, growth 11%) returns **31.5%**. The real risk is outside this table: flat or falling EBITDA, which the sensitivity never models.
- **Leverage is doing heavy lifting.** 60% debt turns a $234.7m EV gain into a 2.55x equity return — the same debt would magnify losses just as fast if EBITDA missed plan.

## Base case at a glance

| Item | Value ($m, except multiples/IRR) |
|---|---|
| Entry EV (50.0 EBITDA × 10.0x) | 500.0 |
| Debt at entry (60%) | 300.0 |
| Sponsor equity (40%) | 200.0 |
| Exit EBITDA (5 yrs at 8% growth) | 73.5 |
| Exit EV (73.5 × 10.0x) | 734.7 |
| Debt at exit | 225.0 |
| Exit equity value | 509.7 |
| **MOIC** | **2.55x** |
| **IRR** | **20.6%** |

## Sensitivity — IRR

| Exit multiple \ EBITDA growth | 5% | 8% | 11% |
|---|---|---|---|
| 8x | 7.4% | 12.6% | 17.6% |
| 10x | 15.6% | **20.6%** | 25.3% |
| 12x | 22.0% | 26.8% | 31.5% |

See `lbo_sensitivity.png` for the same grid as a heatmap. Run `python3 lbo_model.py` to reproduce every number above.
