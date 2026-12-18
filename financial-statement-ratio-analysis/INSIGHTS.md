# Insights — Financial Statement & Ratio Analysis (ExampleCo, illustrative data)

All figures below are the actual output of `ratio_analysis.py` on the 2023–2025 illustrative financials in `financials.csv`. ExampleCo is a made-up company; nothing here is analysis of a real business.

## Takeaways

- **Every ratio improved, 2023 → 2025.** Liquidity, profitability and leverage all moved in the right direction at the same time — a clean, unambiguous trend, which is rare in real data and worth flagging as such.
- **Liquidity strengthened.** The current ratio rose from **1.50x to 1.89x** and the quick ratio from 1.00x to 1.33x. Short-term assets cover short-term bills with a growing cushion, and the improvement is not just inventory piling up (the quick ratio rose too).
- **Profitability expanded at every level.** Gross margin 40.0% → 42.3%, operating margin 15.0% → 17.7%, net margin **9.0% → 11.2%**, ROE **15.0% → 17.6%**, ROA 7.2% → 9.4%. Margins widened as the company grew — the story is operating leverage, not just scale.
- **Leverage fell sharply.** Debt-to-equity dropped from **0.67x to 0.42x** while interest coverage nearly doubled, from **6.0x to 11.5x**. Earnings now cover the interest bill almost twice as comfortably as in 2023.
- **The gap to close is explanation, not measurement.** The ratios say *what* happened; they do not say *why* margins widened or debt fell. The next step is the underlying drivers — pricing, mix, cost, or a one-off — and a peer benchmark to judge whether 11.2% net margin is actually good.

## Ratios at a glance

| Ratio | 2023 | 2024 | 2025 |
|---|---|---|---|
| Current ratio | 1.50x | 1.67x | 1.89x |
| Quick ratio | 1.00x | 1.14x | 1.33x |
| Gross margin | 40.0% | 41.3% | 42.3% |
| Operating margin | 15.0% | 16.5% | 17.7% |
| Net margin | 9.0% | 10.0% | 11.2% |
| ROE | 15.0% | 16.4% | 17.6% |
| ROA | 7.2% | 8.2% | 9.4% |
| Debt / equity | 0.67x | 0.54x | 0.42x |
| Interest coverage | 6.0x | 7.6x | 11.5x |

See `ratio_trends.png` for the current ratio, net margin and ROE trends. Run `python3 ratio_analysis.py` to reproduce every number above.
