# Sales Data Analysis Dashboard

A pandas + matplotlib analysis of a sample sales dataset, cleaned with an
OpenRefine-style workflow and presented as a small dashboard of charts and
a printed insights summary.

> **All data is illustrative sample data for a fictional company.**
> It is not from any real company, and none of the results below are real
> business results.

## Business question

A (fictional) sales team wants to know, for January–June 2026:

1. How much revenue did we make, and where did it come from?
2. Which region, product, and channel drive the business?
3. Is revenue growing, flat, or volatile month to month?

## What I did

`analysis.py` loads `sales_data.csv` (126 rows), cleans it, analyses it,
prints an insights summary, and saves four charts to `charts/`.

Step by step:

1. **Load** the CSV with pandas; report the raw row count.
2. **Clean — whitespace and casing:** strip leading/trailing spaces from
   text columns (`" West "` → `"West"`) and standardise casing
   (`"product a"` / `"PRODUCT B"` → `"Product A"` / `"Product B"`), so the
   same value is never counted twice under two spellings.
3. **Clean — duplicates:** drop exact duplicate rows (1 dropped).
4. **Clean — missing values:** drop rows with a blank region (1 dropped).
   Rows are dropped rather than imputed — with only four regions and no
   other signal, guessing a region would invent data.
5. **Clean — invalid values:** drop rows with negative or zero units
   (1 dropped); these are data-entry errors whose correct value cannot be
   recovered from the row.
6. **Clean — dates and derived values:** parse dates to datetime and
   recompute `revenue = units * unit_price` instead of trusting the file's
   derived column.
7. **Analyse:** group and aggregate revenue by region, product, channel,
   and month; find the top product–region combination.
8. **Visualise:** save four charts to `charts/` and print the summary.

**Result of cleaning: 123 of 126 rows survive** (3 rows dropped, one per
issue above).

## Key findings

All figures are from the cleaned 123-row sample dataset (Jan–Jun 2026).

- **Total revenue: ₹1,322,678.**
- **North is the top region — ₹486,446, 36.8% of total revenue.** East
  follows at ₹349,126, then South (₹252,127) and West (₹234,979). The
  North alone is worth almost as much as South and West combined
  (₹487,106).
- **Product B dominates — ₹750,261, 56.7% of total revenue**, ahead of
  Product A (₹321,855) and Product C (₹250,562). The business is
  concentrated in a single product.
- **Online edges out Retail — ₹700,146 (52.9%) vs ₹622,532 (47.1%).**
  The channel split is close; neither channel is a clear winner.
- **The best month was February 2026 (₹273,709); the weakest was June
  2026 (₹191,003).** Monthly revenue ranged from ₹191,003 to ₹273,709
  with no steady upward trend — Jan ₹225,257, Feb ₹273,709, Mar ₹201,479,
  Apr ₹214,191, May ₹217,039, Jun ₹191,003.
- **Top product–region combination: Product B in the North — ₹321,997**,
  nearly a quarter of all revenue from one product in one region.

| Cut | Leader | Revenue | Share |
|---|---|---|---|
| Region | North | ₹486,446 | 36.8% |
| Product | Product B | ₹750,261 | 56.7% |
| Channel | Online | ₹700,146 | 52.9% |
| Month | February 2026 | ₹273,709 | 20.7% |

## Limitations

- **Sample data, six months only.** The dataset covers Jan–Jun 2026 and
  123 clean rows — too small and too short to support claims about
  seasonality, growth, or what caused the February peak.
- **No cost or margin data.** Revenue is not profit; Product B's revenue
  lead says nothing about which product is most profitable.
- **No customer data.** There is no way to tell whether revenue is spread
  across many buyers or dependent on a few large ones.
- **Cleaning choices affect the total.** Dropping 3 rows is small here,
  but the same rules on a dirtier file would move the numbers more.
- **Concentration is a description, not a diagnosis.** The data shows
  Product B and the North dominate; it cannot say why, or whether that
  concentration is a strength or a risk.

## What I'd do next

1. **Add cost/margin data** and repeat the analysis on gross profit, not
   just revenue.
2. **Extend the time range** to at least 12 months to test whether the
   February peak repeats or was a one-off.
3. **Break down by customer** to check concentration risk (top-10
   customers' share of revenue).
4. **Test the channel story** — compare Online vs Retail within each
   region and product, rather than in aggregate.
5. **Track data quality** — log how many rows each cleaning rule drops on
   every run, so a sudden jump in bad rows is caught early.

## How to run

```bash
pip install -r requirements.txt
python3 analysis.py
```

This prints the cleaning log and insights summary and saves four charts
to `charts/`. Re-running is safe — outputs are overwritten, not appended.

## Files in this folder

| File | What it is |
|---|---|
| `analysis.py` | Load → clean → analyse → chart → print summary |
| `sales_data.csv` | 126 rows of illustrative sample sales, Jan–Jun 2026 |
| `INSIGHTS.md` | Short takeaways from the analysis |
| `charts/revenue_by_region.png` | Total revenue per region |
| `charts/monthly_trend.png` | Revenue trend, Jan–Jun 2026 |
| `charts/revenue_by_product.png` | Total revenue per product |
| `charts/revenue_by_channel.png` | Total revenue per channel (Online vs Retail) |
| `requirements.txt` | `pandas`, `matplotlib` |

## Skills used

- Python (pandas, matplotlib)
- Data cleaning — OpenRefine-style workflow: whitespace, casing,
  duplicates, missing and invalid values
- Exploratory analysis: grouping, aggregation, time-series trend
- Data visualisation with matplotlib (Agg backend, headless-safe)
- Writing up findings with their limitations stated

## Why this matters for consulting / analytics

The same workflow — take a messy extract, clean it with documented rules,
cut it three ways, and state what the numbers can and cannot prove — is
the first week of most consulting analytics work. The charts are the easy
part; the cleaning decisions and the limitations are where the judgement
shows.
