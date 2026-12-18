# Excel Reporting Automation

A Python script that builds a formatted Excel sales dashboard from a CSV — no Excel installation needed.

> **All data is illustrative sample data for a fictional company.**
> This is a portfolio / learning project — not real sales, not a real employer.

## What it does

- Loads `sales_input.csv` (60 rows of sample sales, Jan–Jun 2026)
- Builds `report.xlsx` with three sheets:
  - **Data** — the raw sales table, formatted header row, filters, frozen panes
  - **Summary** — pivot-style totals (revenue by region and by product), conditional formatting (data bars and a colour scale on revenue cells), a bar chart (revenue by region) and a line chart (monthly revenue trend)
  - **README** — one-line instructions for using the workbook
- Prints a console summary: total revenue, top region, top salesperson

## Files

| File | What it is |
|---|---|
| `build_report.py` | The script — commented, ~230 lines |
| `sales_input.csv` | 60 rows of illustrative sample sales data |
| `report.xlsx` | Generated output (rebuilt on every run) |
| `requirements.txt` | `openpyxl` |

## How to run

```bash
pip install -r requirements.txt
python3 build_report.py
```

Edit the data in `sales_input.csv` and re-run — e.g. change a region's revenue and watch the Summary totals and charts update.

## Headline numbers (illustrative sample data)

Total revenue **55,337** across 60 rows · Top region **North (25,613)** · Top salesperson **Ananya Iyer (16,993)**.

## Skills shown

Python, openpyxl, Excel automation, pivot-style summaries, charts, conditional formatting, CSV handling.
