# Three-Statement Financial Model — ExampleCo

A fully linked 3-statement financial model (Income Statement, Balance Sheet, Cash Flow Statement) built in Python and exported to a formatted Excel workbook.

> **Illustrative data — fictional company, not a real company, not investment advice.**
> "ExampleCo" is made up. Every number in this model is a sample assumption chosen to demonstrate how the three statements link together. Nothing here describes a real business, and nothing here is investment advice.

## Business question

Can a growing company fund its own growth — expanding revenue, investing in plant and equipment, paying down debt and paying dividends — while staying cash-positive and keeping its balance sheet in balance? This model answers that question for ExampleCo over 2023–2025 (historicals) and 2026–2027 (forecasts).

## What I did

### Method

I built the model from a single set of clearly labelled assumptions and linked all three statements so that every line is driven by those assumptions — no hard-coded results anywhere in the statements.

### Step-by-step

1. **Assumptions** — revenue growth, COGS and operating-expense ratios, depreciation, capex, interest, tax, dividend payout, working-capital ratios and a fixed debt-repayment schedule, all on one sheet.
2. **Income Statement** — Revenue → COGS → Gross profit → operating expenses → EBITDA → depreciation → EBIT → interest → tax → Net income.
3. **Balance Sheet** — Cash, receivables, inventory and PP&E on the asset side; payables and debt on the liability side; share capital plus retained earnings as equity.
4. **Cash Flow Statement** — Net income + depreciation − working-capital change (operating), − capex (investing), − debt repaid − dividends (financing).

### How the 3 statements link

| Link | From | To |
|---|---|---|
| Net income | Income Statement | Retained earnings (Balance Sheet) and the top line of the Cash Flow Statement |
| Depreciation | Income Statement | Added back in operating cash flow; reduces PP&E on the Balance Sheet |
| Capex | Cash Flow Statement (investing) | Increases PP&E on the Balance Sheet |
| Working capital | Balance Sheet (receivables, inventory, payables) | Drives the working-capital adjustment in operating cash flow |
| Debt repayment & dividends | Cash Flow Statement (financing) | Reduce Debt and Retained Earnings on the Balance Sheet |
| Closing cash | Cash Flow Statement | **Is** the Cash line on the Balance Sheet |

### Checks

Every year is verified three ways, in the code (`assert`) and on the workbook's **Checks** sheet:

- **Balance sheet balances:** Total Assets = Total Liabilities + Equity
- **Cash reconciles:** Balance-sheet cash = closing cash from the cash-flow statement
- **Cash flow adds up:** Change in cash = CFO + CFI + CFF

All three checks read **PASS in every year, 2023–2027**. The balance-sheet check row is exactly 0.0 in every year.

## Key findings

All figures in $m, from the model output (verified by running `model.py`).

| | 2023A | 2024A | 2025A | 2026E | 2027E |
|---|---:|---:|---:|---:|---:|
| Revenue | 99.0 | 110.9 | 122.0 | 132.9 | 143.6 |
| Net income | 10.5 | 13.3 | 16.0 | 18.9 | 21.9 |
| Free cash flow | 8.7 | 10.7 | 13.1 | 15.7 | 18.4 |
| Cash | 12.5 | 14.3 | 17.6 | 22.6 | 29.4 |
| Equity | 37.9 | 47.1 | 58.4 | 71.6 | 87.0 |

- **Growth is profitable, not just bigger.** Revenue grows at a 9.7% CAGR (99.0 → 143.6), while net income more than doubles (10.5 → 21.9, +109%). The net margin widens every year, from 10.6% in 2023 to 15.3% in 2027, because operating expenses fall as a share of revenue (25% → 21%).
- **Cash generation keeps up with profit.** Free cash flow grows every year (8.7 → 18.4) and stays close to net income, so the profit is real cash, not accounting. Operating cash flow reaches $25.6m in 2027.
- **The company deleverages while paying shareholders.** Debt falls from $25m at end-2023 to $5m at end-2027 ($5m repaid each year), while dividends still rise from $3.1m to $6.6m — the model funds both from operating cash flow, with cash still building.
- **The balance sheet strengthens.** Cash more than doubles (12.5 → 29.4) and equity more than doubles (37.9 → 87.0), driven by retained earnings after a 30% dividend payout.

![Net income vs free cash flow](charts/net_income_and_fcf.png)

## Limitations

- **All data is illustrative.** ExampleCo is fictional; the assumptions are chosen for clarity, not drawn from any real company's filings.
- **Simple, linear assumptions.** COGS, opex, capex and working capital are fixed percentages of revenue/COGS; real businesses have step costs, seasonality and lumpier capex.
- **No debt refinancing or new equity.** Debt is repaid on a fixed schedule and no new shares are issued; a real forecast would model refinancing risk and capital raises.
- **No scenarios or sensitivity.** This is a single base case — no upside/downside cases, no sensitivity table on growth or margins.
- **Tax is simplified.** A flat 25% on positive pre-tax profit, with no loss carry-forwards, deferred tax or jurisdictional detail.
- **Depreciation is a flat 10% of opening PP&E**, rather than an asset-by-asset schedule.

## What I'd do next

1. Add upside / downside / base-case scenarios with a toggle on the Assumptions sheet.
2. Add a sensitivity table (net income and FCF vs revenue growth × operating-expense ratio).
3. Build a proper PP&E roll-forward with asset vintages and a debt schedule with refinancing and covenants.
4. Add ratio analysis on top of the model (ROCE, interest cover, cash-conversion cycle).
5. Extend the forecast horizon and add a DCF valuation on the projected free cash flow.

## How to run it

```bash
pip install -r requirements.txt
python3 model.py
```

This regenerates `three_statement_model.xlsx` and `charts/net_income_and_fcf.png`, prints the summary table to the console, and asserts that all balance-sheet and cash checks pass. To change the story, edit the `ASSUMPTIONS` dictionary at the top of `model.py` and re-run.

## Files in this folder

| File | What it is |
|---|---|
| `model.py` | The model — assumptions, linked statements, checks, Excel export, chart |
| `three_statement_model.xlsx` | Generated workbook: Assumptions, Income Statement, Balance Sheet, Cash Flow, Checks |
| `charts/net_income_and_fcf.png` | Net income vs free cash flow by year (illustrative data) |
| `README.md` | This write-up |
| `INSIGHTS.md` | Short takeaways and summary table |
| `requirements.txt` | `pandas`, `openpyxl`, `matplotlib` |

## Skills used

Three-statement financial modelling, linking income statement / balance sheet / cash flow, working capital, depreciation and debt schedules, balance-sheet checks and reconciliation, Python, pandas, openpyxl (formatted Excel output), matplotlib.

## Why this matters for consulting / analytics

A 3-statement model is the core of most consulting and corporate-finance analysis: it turns a set of operating assumptions into a checkable story about profit, cash and solvency, and it breaks loudly — via the balance-sheet check — the moment an assumption is inconsistent.
