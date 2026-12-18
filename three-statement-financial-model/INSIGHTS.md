# Insights — ExampleCo Three-Statement Model

> **Illustrative data — fictional company, not a real company, not investment advice.**

## Takeaways

- **Profitable growth:** revenue grows 9.7% a year (99.0 → 143.6 $m, 2023–2027) while net income more than doubles (10.5 → 21.9 $m), so growth is compounding profit, not just scale.
- **Margins widen every year:** the net margin rises from 10.6% (2023) to 15.3% (2027) as operating expenses fall from 25% to 21% of revenue — operating leverage is the main profit driver.
- **Profit converts to cash:** free cash flow grows every year (8.7 → 18.4 $m) and tracks net income closely, so the earnings are cash-backed, not working-capital or accounting effects.
- **Deleveraging + dividends at the same time:** debt falls from $25m to $5m while dividends rise from $3.1m to $6.6m — operating cash flow funds both, and cash still builds from 12.5 to 29.4 $m.
- **The model is internally consistent:** the balance sheet balances (Assets = Liabilities + Equity) and cash reconciles to the cash-flow statement in every year, 2023–2027 — verified by the Checks sheet and the `assert` in `model.py`.

## Summary table ($m)

| Year | Revenue | Net income | Net margin | Free cash flow | Cash | Equity |
|---|---:|---:|---:|---:|---:|---:|
| 2023A | 99.0 | 10.5 | 10.6% | 8.7 | 12.5 | 37.9 |
| 2024A | 110.9 | 13.3 | 12.0% | 10.7 | 14.3 | 47.1 |
| 2025A | 122.0 | 16.0 | 13.2% | 13.1 | 17.6 | 58.4 |
| 2026E | 132.9 | 18.9 | 14.2% | 15.7 | 22.6 | 71.6 |
| 2027E | 143.6 | 21.9 | 15.3% | 18.4 | 29.4 | 87.0 |

Source: `model.py` output, verified by running it. See `README.md` for method, limitations and how to run.
