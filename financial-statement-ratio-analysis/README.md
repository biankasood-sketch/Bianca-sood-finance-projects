# Financial Statement & Ratio Analysis

A ratio-analysis tool in Python: turn three years of financial statements into a small set of ratios, then read the trend.

> **ExampleCo is a made-up company and every number is illustrative.**
> This is a portfolio / learning model — not analysis of a real company.

## Business question

Is this company getting healthier or weaker — is it more liquid, more profitable, and less leveraged than it was two years ago?

## What I did

1. **Read 3 years of simplified financials (2023–2025)** from `financials.csv` — revenue, gross profit, EBIT, net income, current assets/liabilities, inventory, equity, total assets, total debt and interest expense.
2. **Calculated 9 ratios per year**, in three groups:
   - *Liquidity:* current ratio, quick ratio
   - *Profitability:* gross margin, operating margin, net margin, ROE, ROA
   - *Leverage:* debt-to-equity, interest coverage
3. **Compared the first year with the last** and labelled each ratio improved / weakened / flat (for debt-to-equity, a fall counts as an improvement).
4. **Plotted the headline trends** — current ratio, net margin and ROE over 2023–2025 (see `ratio_trends.png`).

## Key findings

| Ratio | 2023 | 2024 | 2025 | Direction |
|---|---|---|---|---|
| Current ratio | 1.50x | 1.67x | 1.89x | Improved |
| Quick ratio | 1.00x | 1.14x | 1.33x | Improved |
| Gross margin | 40.0% | 41.3% | 42.3% | Improved |
| Operating margin | 15.0% | 16.5% | 17.7% | Improved |
| Net margin | 9.0% | 10.0% | **11.2%** | Improved |
| ROE | 15.0% | 16.4% | **17.6%** | Improved |
| ROA | 7.2% | 8.2% | 9.4% | Improved |
| Debt / equity | 0.67x | 0.54x | **0.42x** | Improved |
| Interest coverage | 6.0x | 7.6x | **11.5x** | Improved |

- **Every ratio improved over the three years** — liquidity, profitability and leverage all moved in the right direction at the same time.
- **Liquidity strengthened**: the current ratio rose from **1.50x to 1.89x** and the quick ratio from 1.00x to 1.33x, so short-term assets cover short-term bills with a growing cushion.
- **Profitability expanded at every level**: gross margin 40.0% → 42.3%, operating margin 15.0% → 17.7%, net margin **9.0% → 11.2%**, and ROE **15.0% → 17.6%** — margins widened as the company grew, not just in absolute terms.
- **Leverage fell sharply**: debt-to-equity dropped from **0.67x to 0.42x** while interest coverage nearly doubled, from **6.0x to 11.5x** — earnings now cover the interest bill almost twice as comfortably.

![Liquidity and profitability trends, 2023–2025](ratio_trends.png)

## Limitations

- **Only 3 years and one company** — no peer benchmark, no industry average, and no way to tell whether 11.2% net margin is good or bad for the sector.
- **Illustrative, simplified statements** — no cash-flow statement, no segment detail, no notes; ratios are only as honest as the underlying (made-up) numbers.
- **Ratios describe, they don't explain**: the numbers show margins widening and leverage falling, but not *why* — pricing, mix, cost cuts, or a one-off gain could all be behind it.
- **Year-end snapshots**: balance-sheet ratios use year-end figures, so intra-year swings (e.g. seasonal working capital) are invisible.
- **No DuPont breakdown** — ROE is reported, not decomposed into margin × asset turnover × leverage.

## What I'd do next

- Add a peer/industry benchmark column so each ratio can be judged, not just trended.
- Build a DuPont decomposition of ROE to show whether the improvement came from margin, turnover or leverage.
- Add a cash-flow-based check (operating cash flow / debt, free cash flow) — accrual ratios alone can hide cash problems.
- Extend to 5 years and add common-size statements (every line as % of revenue / assets).
- Pull real statements for a listed company and run the same analysis on them.

## How to run it

```bash
pip install -r requirements.txt
python3 ratio_analysis.py
```

Edit `financials.csv` (change a year's numbers, add a year) and re-run.

## Files in this folder

| File | What it is |
|---|---|
| `ratio_analysis.py` | The analysis — commented, ~110 lines |
| `financials.csv` | 3 years of illustrative financials (2023–2025) |
| `ratio_trends.png` | Chart: current ratio, net margin and ROE, 2023–2025 (dual axis) |
| `INSIGHTS.md` | Takeaways from the ratio trends |
| `requirements.txt` | `pandas`, `matplotlib` |

## Skills used

Financial statement analysis, ratio analysis, trend analysis, Python, pandas, matplotlib.

## Why this matters for consulting / analytics

Ratio analysis is the first pass on any company a consultant meets — it turns a wall of financial statements into a one-page story about liquidity, profitability and leverage, and it is the fastest way to spot where to dig deeper in a case or a due-diligence.
