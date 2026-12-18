# Insights — DCF Valuation (ExampleCo, illustrative data)

All figures below are the actual output of `dcf_valuation.py` (base case: WACC 10%, terminal growth 3%). ExampleCo is a made-up company; nothing here is a real valuation.

## Takeaways

- **Implied share price is $12.52** (equity value $125.22m ÷ 10m shares), from an enterprise value of $145.22m less $20m net debt.
- **The terminal value is the valuation.** PV of the terminal value is $107.35m — about 74% of enterprise value — versus only $37.87m for the entire 5-year forecast. Whoever controls the WACC and growth assumptions controls the answer.
- **The answer is fragile to ±1pp moves.** The sensitivity grid runs from **$9.59** (WACC 11%, growth 2%) to **$17.78** (WACC 9%, growth 4%). A 1pp rise in WACC cuts the price ~15% ($12.52 → $10.66); a 1pp rise in growth lifts it ~15% ($12.52 → $14.43).
- **FCF grows steadily but modestly.** Forecast FCF rises from $8.64m in Year 1 to $11.75m in Year 5 on 8% revenue growth and a flat 20% EBIT margin — the model shows DCF mechanics, not a forecast of a real business.
- **Present the range, not the point.** The defensible output of this model is "$9.59–$17.78, centred on $12.52" — a single share price without the sensitivity table would overstate how much we know.

## Base case at a glance

| Item | Value ($m, except per-share) |
|---|---|
| PV of forecast FCF (Years 1–5) | 37.87 |
| Terminal value | 172.89 |
| PV of terminal value | 107.35 |
| Enterprise value | 145.22 |
| Less: net debt | 20.00 |
| Equity value | 125.22 |
| Shares outstanding (m) | 10.0 |
| **Implied share price** | **$12.52** |

## Sensitivity — implied share price

| Terminal growth \ WACC | 9% | 10% | 11% |
|---|---|---|---|
| 2% | $13.02 | $11.09 | $9.59 |
| 3% | $15.00 | **$12.52** | $10.66 |
| 4% | $17.78 | $14.43 | $12.05 |

See `dcf_sensitivity.png` for the same grid as a heatmap. Run `python3 dcf_valuation.py` to reproduce every number above.
