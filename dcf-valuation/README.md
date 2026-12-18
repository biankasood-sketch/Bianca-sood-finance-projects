# DCF Valuation Model

A transparent discounted cash flow (DCF) model in Python: project free cash flow, discount it at the WACC, add a Gordon-growth terminal value, and arrive at an implied share price — with a sensitivity table showing how much the answer moves.

> **ExampleCo is a made-up company and every number is illustrative.**
> This is a portfolio / learning model — not a real valuation, not investment advice.

## Business question

If a company generates the cash flows in the forecast, what is it worth today — and how sensitive is that value to the discount rate and the long-term growth assumption?

## What I did

1. **Set the assumptions** in `dcf_inputs.csv`: revenue $100m in Year 0, growing 8% a year; EBIT margin 20%; tax 25%; capex 5% of revenue; change in working capital 2% of revenue.
2. **Projected free cash flow for 5 years**: Revenue → EBIT → NOPAT (EBIT × 75%) → minus capex and working-capital investment. FCF grows from **$8.64m (Year 1) to $11.75m (Year 5)**.
3. **Discounted the forecast FCF at the WACC of 10%**, giving a present value of **$37.87m**.
4. **Valued the terminal year with the Gordon growth model** at 3% perpetual growth: terminal value **$172.89m**, present value **$107.35m**.
5. **Built up enterprise value and equity value**: EV **$145.22m** − net debt $20m = equity value **$125.22m**; divided by 10m shares → **implied share price $12.52**.
6. **Stress-tested the answer** with a WACC (9% / 10% / 11%) × terminal growth (2% / 3% / 4%) sensitivity grid (see `dcf_sensitivity.png`).

## Key findings

| Item | Value |
|---|---|
| PV of forecast FCF (Years 1–5) | $37.87m |
| Terminal value / PV of terminal value | $172.89m / $107.35m |
| Enterprise value | $145.22m |
| Equity value (EV − $20m net debt) | $125.22m |
| Implied share price (10m shares) | **$12.52** |

- **The terminal value dominates the answer**: ~74% of enterprise value ($107.35m of $145.22m) comes from the terminal value, not the 5-year forecast — so the growth and WACC assumptions matter more than the near-term forecast.
- **Sensitivity range is wide**: the implied share price moves from **$9.59** (WACC 11%, growth 2%) to **$17.78** (WACC 9%, growth 4%) — a ~85% swing from a ±1pp change in each assumption. The base case ($12.52) sits in the middle of that grid.
- A 1pp rise in WACC alone cuts the share price by roughly 15% (from $12.52 to $10.66 at g = 3%), while a 1pp rise in terminal growth lifts it by roughly 15% (to $14.43).

![DCF sensitivity — implied share price by WACC × terminal growth](dcf_sensitivity.png)

## Limitations

- **Flat, made-up assumptions**: revenue grows at a constant 8% and margins never change — real forecasts have cycles, competition and one-offs.
- **Terminal value concentration**: with ~74% of value in the terminal value, the answer is really an answer about the 3% growth and 10% WACC assumptions, not about the business.
- **No scenario or probability weighting** — a single point forecast, not a range of operating cases.
- **Simplified capital structure**: net debt is a single static figure; no debt schedule, no mid-year discounting, no share-count changes.
- **Illustrative data only** — ExampleCo is not a real company.

## What I'd do next

- Build a 3-statement forecast (income statement, balance sheet, cash flow) so FCF comes from linked statements instead of fixed percentages of revenue.
- Add operating scenarios (base / upside / downside) and probability-weight the valuation.
- Derive the WACC from a real capital structure (cost of equity via CAPM, cost of debt, target weights) instead of assuming 10%.
- Cross-check with trading comps (see the `comparable-companies-analysis` project) and a football-field chart.
- Add mid-year discounting and a stub period.

## How to run it

```bash
pip install -r requirements.txt
python3 dcf_valuation.py
```

Edit the assumptions in `dcf_inputs.csv` and re-run — e.g. change `wacc` from `0.10` to `0.12` and see the share price move. Output is printed to the console and saved to `dcf_output.xlsx` (FCF projection, valuation summary, sensitivity).

## Files in this folder

| File | What it is |
|---|---|
| `dcf_valuation.py` | The model — commented, ~160 lines |
| `dcf_inputs.csv` | All assumptions in one editable row |
| `dcf_output.xlsx` | Generated output: FCF projection, valuation summary, sensitivity |
| `dcf_sensitivity.png` | Chart: implied share price, WACC × terminal growth |
| `INSIGHTS.md` | Takeaways from the base case and sensitivity |
| `requirements.txt` | `pandas`, `openpyxl`, `matplotlib` |

## Skills used

Financial modelling, DCF valuation, WACC, terminal value (Gordon growth), sensitivity analysis, Python, pandas, Excel output, matplotlib.

## Why this matters for consulting / analytics

A DCF is the valuation backbone of most strategy and corporate-finance work — and this project shows the judgement that matters: which assumptions drive the answer, how to stress-test them, and how to communicate a range instead of a single fragile number.
