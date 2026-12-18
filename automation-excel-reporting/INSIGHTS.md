# Insights — Excel Reporting Automation

**Basis: illustrative sample data only.** All figures come from the 60
rows of `sales_input.csv` (Jan–Jun 2026) for a fictional company. Nothing
here describes a real business.

## Takeaways

- **The North is nearly half the business.** North revenue is 25,613
  (46.3% of 55,337 total), while South (10,221), West (9,971) and East
  (9,532) cluster together at roughly a third of the North each. Any
  plan that ignores the North is planning around half the revenue.
- **June was an outlier, not a trend.** June 2026 brought in 16,220
  (29.3% of all revenue) — nearly double January, the next-best month
  (9,271). With only six months of data, the first question is whether
  June was broad-based or one or two large orders.
- **Two salespeople carry the result.** Ananya Iyer (16,993, 30.7%) and
  Meera Nair (14,078) together account for 31,071 — 56.2% of revenue.
  That concentration is the main risk in the sample, and it is invisible
  if you only look at the regional totals.
- **Product ranking is flatter than the regional one.** Laptop Stand
  leads at 20,081 (36.3%), but Monitor is close behind at 17,194, so
  the product story is a two-horse race, not a single dominant product.
- **The workbook is built to be re-run, not edited by hand.** Summary
  totals are values written by the script, not live formulas — the
  correct workflow is to edit `sales_input.csv` and re-run
  `python3 build_report.py`.

## Summary table

| Cut | Leader | Revenue | Share of total |
|---|---|---|---|
| Region | North | 25,613 | 46.3% |
| Product | Laptop Stand | 20,081 | 36.3% |
| Month | June 2026 | 16,220 | 29.3% |
| Salesperson | Ananya Iyer | 16,993 | 30.7% |
| Top 2 salespeople | Ananya Iyer + Meera Nair | 31,071 | 56.2% |

## How to read the workbook

- **Data** — the raw 60-row table; use the header filters to slice by
  region, product, or salesperson.
- **Summary** — pivot-style totals by region and by product, the monthly
  trend table, and two charts (revenue by region, monthly trend). Data
  bars highlight the largest values; each table's bold Total row should
  equal 55,337.
- **README** — one-line instructions inside the workbook.

Full write-up, method, and limitations: see `README.md`.
