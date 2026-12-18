# Excel Reporting Automation

A Python script that builds a formatted Excel sales dashboard from a CSV —
no Excel installation needed.

> **All data is illustrative sample data for a fictional company.**
> This is a portfolio / learning project — not real sales, not a real employer.

## Business question

A (fictional) sales manager wants a monthly report they can open and read
in under a minute: how much did we sell, which region and product drove
it, who sold the most, and is the trend going up or down?

## What I did

`build_report.py` reads `sales_input.csv` (60 rows, Jan–Jun 2026) and
builds `report.xlsx` with openpyxl.

Step by step:

1. **Load** the CSV — each row becomes one sale with a parsed date and
   integer units/revenue. No cleaning is done: the input is already
   clean, and a malformed row should fail loudly rather than be quietly
   dropped.
2. **Aggregate in Python** — revenue is summed by region, by product,
   by month, and by salesperson (plain `defaultdict` sums), so the
   numbers in the workbook are exactly the numbers the console summary
   prints: one calculation, two views.
3. **Build the Data sheet** — the raw 60-row table with a dark-blue
   header row, thin borders, filters, frozen panes, and number formats
   (`#,##0` for money, `yyyy-mm-dd` for dates).
4. **Build the Summary sheet** — pivot-style totals by region and by
   product (with a bold totals row), a monthly revenue table, and
   conditional formatting: data bars on region and monthly revenue,
   a colour scale on product revenue. (Why each format was chosen is
   documented in the script's module docstring.)
5. **Add charts** — a column chart (revenue by region) and a line chart
   (monthly revenue trend) that point at the Summary tables with live
   references, so they rebuild whenever the data changes.
6. **Add a README sheet** — one-line instructions inside the workbook
   itself.
7. **Print a console summary** — rows, units, total revenue, top region,
   top salesperson — so the run can be checked without opening Excel.

Edit the data in `sales_input.csv` and re-run — e.g. change a region's
revenue and watch the Summary totals and charts update.

## Key findings

All figures are from the 60-row illustrative sample (Jan–Jun 2026).

- **Total revenue: 55,337 across 60 rows (833 units).**
- **North dominates — 25,613, 46.3% of total revenue.** South (10,221),
  West (9,971) and East (9,532) are close to each other and each worth
  roughly a third of the North.
- **Laptop Stand is the top product — 20,081 (36.3%)**, followed by
  Monitor (17,194), Keyboard (10,286) and Wireless Mouse (7,776).
- **June 2026 was by far the best month — 16,220 (29.3% of all revenue)**,
  nearly double the next-best month (January, 9,271). The weakest month
  was March (5,848). Jan 9,271 · Feb 6,605 · Mar 5,848 · Apr 8,639 ·
  May 8,754 · Jun 16,220.
- **The top salesperson is Ananya Iyer — 16,993 (30.7% of revenue)**,
  ahead of Meera Nair (14,078). The top two salespeople together account
  for 31,071 — 56.2% of all revenue — so the result depends heavily on
  two people.

| Cut | Leader | Revenue | Share |
|---|---|---|---|
| Region | North | 25,613 | 46.3% |
| Product | Laptop Stand | 20,081 | 36.3% |
| Month | June 2026 | 16,220 | 29.3% |
| Salesperson | Ananya Iyer | 16,993 | 30.7% |

## Limitations

- **Sample data, 60 rows, six months.** The June spike and the North's
  lead could each be a handful of large orders; the data cannot say
  whether either is a real pattern.
- **Revenue only — no cost, margin, discount, or returns.** The top
  product and top salesperson by revenue may not be the most profitable.
- **No customer data.** There is no way to tell whether sales are spread
  across many buyers or depend on a few accounts.
- **No targets or prior periods** to compare against, so "good" and
  "bad" months are only relative to each other.
- **Aggregations are done in Python, not with Excel formulas.** The
  Summary tables are values, not live formulas — editing a cell in the
  Data sheet will not update them; the intended workflow is to edit the
  CSV and re-run the script.

## What I'd do next

1. **Investigate June** — check whether the 16,220 was broad-based or
   one or two large orders, before treating it as a trend.
2. **Add margin data** and re-rank products and salespeople by profit,
   not revenue.
3. **Add targets** (monthly and per-region) and show variance vs target
   on the Summary sheet.
4. **Use Excel formulas for the Summary totals** (SUMIFS over the Data
   sheet) so the workbook stays live when someone edits a cell — or
   keep the script as the single source of truth and say so clearly.
5. **Extend the data** to 12+ months and add a year-on-year comparison
   once a second period exists.

## How to run

```bash
pip install -r requirements.txt
python3 build_report.py
```

This rebuilds `report.xlsx` from scratch on every run (safe to re-run;
outputs are overwritten, not appended) and prints the console summary.

## How to read the workbook

| Sheet | What's in it | How to use it |
|---|---|---|
| **Data** | The raw 60-row sales table: Date, Region, Product, Salesperson, Units, Revenue | Use the filter arrows in the header row to slice by region, product, or salesperson. The header row stays visible while you scroll (frozen panes). |
| **Summary** | Pivot-style totals — Revenue by Region, Revenue by Product, Monthly Revenue Trend — plus two charts | Read top to bottom: region first (which part of the business is biggest), then product, then the monthly trend. Data bars on the region and monthly tables make the largest values obvious at a glance; the colour scale on the product table ranks the four products. The column chart (revenue by region) and line chart (monthly trend) show the same numbers visually. The bold Total row at the bottom of each table should equal 55,337 — a quick check that nothing is missing. |
| **README** | One-line instructions inside the workbook | The in-file reminder of what each sheet is and how to rebuild the report. |

**A note on the numbers:** the Summary totals are values written by the
script, not live Excel formulas. If you change a cell in the Data sheet
by hand, the Summary will not update — edit `sales_input.csv` and re-run
`python3 build_report.py` instead.

## Files in this folder

| File | What it is |
|---|---|
| `build_report.py` | The script — commented, ~280 lines |
| `sales_input.csv` | 60 rows of illustrative sample sales data |
| `report.xlsx` | Generated output (rebuilt on every run) |
| `INSIGHTS.md` | Short takeaways from the analysis |
| `requirements.txt` | `openpyxl` |

## Skills used

- Python, openpyxl — building a formatted workbook without Excel
- Excel automation: pivot-style summaries, charts, conditional
  formatting (data bars, colour scales), filters, frozen panes
- Choosing formatting to fit the question (bars for "which is biggest",
  colour scale for close-ranked values)
- CSV handling and aggregation
- Writing a report a non-technical reader can use in under a minute

## Why this matters for consulting / analytics

A large share of consulting deliverables are still Excel workbooks, and
the skill is not just producing numbers — it is producing a file a busy
manager can open, trust, and read without instructions. This project is
that skill in miniature: clean aggregation, honest formatting, and a
README sheet so the file explains itself.
