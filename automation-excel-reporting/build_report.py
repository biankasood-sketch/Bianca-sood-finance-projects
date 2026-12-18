#!/usr/bin/env python3
"""
automation-excel-reporting
==========================
Builds a formatted Excel sales report (report.xlsx) from sales_input.csv
using openpyxl — no Excel installation needed.

Sheets produced:
  * Data    — the raw sales table, formatted header, filters, frozen panes
  * Summary — pivot-style totals (revenue by region and by product),
              conditional formatting on revenue cells, a bar chart
              (revenue by region) and a line chart (monthly revenue trend)
  * README  — one-line instructions for using the workbook

All data in sales_input.csv is illustrative sample data for a fictional
company — not real sales, not a real employer.

Run:
    pip install -r requirements.txt
    python3 build_report.py
"""

import csv
from collections import defaultdict
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.formatting.rule import ColorScaleRule, DataBarRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

BASE_DIR = Path(__file__).resolve().parent
INPUT_CSV = BASE_DIR / "sales_input.csv"
OUTPUT_XLSX = BASE_DIR / "report.xlsx"

HEADER_FILL = PatternFill("solid", fgColor="1F4E78")
HEADER_FONT = Font(name="Calibri", bold=True, color="FFFFFF", size=11)
TITLE_FONT = Font(name="Calibri", bold=True, color="1F4E78", size=14)
SECTION_FONT = Font(name="Calibri", bold=True, color="1F4E78", size=12)
BODY_FONT = Font(name="Calibri", size=11)
MONEY_FMT = '#,##0'
THIN_BORDER = Border(
    left=Side(style="thin", color="BFBFBF"),
    right=Side(style="thin", color="BFBFBF"),
    top=Side(style="thin", color="BFBFBF"),
    bottom=Side(style="thin", color="BFBFBF"),
)


def load_rows():
    """Read the illustrative sample data from sales_input.csv."""
    rows = []
    with open(INPUT_CSV, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            rows.append(
                {
                    "date": date.fromisoformat(row["date"]),
                    "region": row["region"],
                    "product": row["product"],
                    "salesperson": row["salesperson"],
                    "units": int(row["units"]),
                    "revenue": int(row["revenue"]),
                }
            )
    return rows


def style_header_row(ws, n_cols):
    for col in range(1, n_cols + 1):
        cell = ws.cell(row=1, column=col)
        cell.fill = HEADER_FILL
        cell.font = HEADER_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = THIN_BORDER


def build_data_sheet(wb, rows):
    ws = wb.active
    ws.title = "Data"
    headers = ["Date", "Region", "Product", "Salesperson", "Units", "Revenue"]
    ws.append(headers)
    style_header_row(ws, len(headers))
    for r in rows:
        ws.append(
            [r["date"], r["region"], r["product"], r["salesperson"], r["units"], r["revenue"]]
        )
    for row in ws.iter_rows(min_row=2, max_row=ws.max_row, max_col=len(headers)):
        for cell in row:
            cell.font = BODY_FONT
            cell.border = THIN_BORDER
    for cell in ws["A"][1:]:
        cell.number_format = "yyyy-mm-dd"
    for cell in ws["E"][1:]:
        cell.number_format = "#,##0"
    for cell in ws["F"][1:]:
        cell.number_format = MONEY_FMT
    ws.auto_filter.ref = f"A1:F{ws.max_row}"
    ws.freeze_panes = "A2"
    widths = [12, 10, 16, 16, 8, 12]
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w
    return ws


def pivot_table(ws, start_row, title, items, value_label="Revenue"):
    """Write a small pivot-style table (label | revenue) and return its rows."""
    ws.cell(row=start_row, column=1, value=title).font = SECTION_FONT
    header_row = start_row + 1
    ws.cell(row=header_row, column=1, value="Category").font = HEADER_FONT
    ws.cell(row=header_row, column=1).fill = HEADER_FILL
    ws.cell(row=header_row, column=2, value=value_label).font = HEADER_FONT
    ws.cell(row=header_row, column=2).fill = HEADER_FILL
    ws.cell(row=header_row, column=2).alignment = Alignment(horizontal="right")
    row = header_row + 1
    for label in sorted(items):
        ws.cell(row=row, column=1, value=label).font = BODY_FONT
        cell = ws.cell(row=row, column=2, value=items[label])
        cell.font = BODY_FONT
        cell.number_format = MONEY_FMT
        cell.alignment = Alignment(horizontal="right")
        row += 1
    total_row = row
    ws.cell(row=total_row, column=1, value="Total").font = Font(
        name="Calibri", bold=True, size=11
    )
    total = sum(items.values())
    cell = ws.cell(row=total_row, column=2, value=total)
    cell.font = Font(name="Calibri", bold=True, size=11)
    cell.number_format = MONEY_FMT
    cell.alignment = Alignment(horizontal="right")
    return header_row, total_row


def build_summary_sheet(wb, rows):
    ws = wb.create_sheet("Summary")
    ws["A1"] = "Sales Summary — Illustrative Sample Data"
    ws["A1"].font = TITLE_FONT
    ws["A2"] = "Source: sales_input.csv (60 rows, Jan–Jun 2026). All figures are illustrative."
    ws["A2"].font = Font(name="Calibri", italic=True, color="595959", size=11)

    by_region = defaultdict(int)
    by_product = defaultdict(int)
    by_month = defaultdict(int)
    by_person = defaultdict(int)
    for r in rows:
        by_region[r["region"]] += r["revenue"]
        by_product[r["product"]] += r["revenue"]
        by_month[r["date"].strftime("%Y-%m")] += r["revenue"]
        by_person[r["salesperson"]] += r["revenue"]

    # --- Revenue by region (rows 4-9) ---
    region_header, region_total = pivot_table(ws, 4, "Revenue by Region", by_region)
    region_first_data = region_header + 1
    region_last_data = region_total - 1

    # --- Revenue by product (rows 11-17) ---
    product_header, product_total = pivot_table(ws, 11, "Revenue by Product", by_product)
    product_first_data = product_header + 1
    product_last_data = product_total - 1

    # --- Monthly revenue trend (rows 19-26) ---
    ws.cell(row=19, column=1, value="Monthly Revenue Trend").font = SECTION_FONT
    ws.cell(row=20, column=1, value="Month").font = HEADER_FONT
    ws.cell(row=20, column=1).fill = HEADER_FILL
    ws.cell(row=20, column=2, value="Revenue").font = HEADER_FONT
    ws.cell(row=20, column=2).fill = HEADER_FILL
    ws.cell(row=20, column=2).alignment = Alignment(horizontal="right")
    month_first = 21
    for i, month in enumerate(sorted(by_month)):
        ws.cell(row=month_first + i, column=1, value=month).font = BODY_FONT
        cell = ws.cell(row=month_first + i, column=2, value=by_month[month])
        cell.font = BODY_FONT
        cell.number_format = MONEY_FMT
        cell.alignment = Alignment(horizontal="right")
    month_last = month_first + len(by_month) - 1

    # --- Conditional formatting on the revenue cells ---
    ws.conditional_formatting.add(
        f"B{region_first_data}:B{region_last_data}",
        DataBarRule(start_type="num", start_value=0,
                    end_type="max", color="2E75B6"),
    )
    ws.conditional_formatting.add(
        f"B{product_first_data}:B{product_last_data}",
        ColorScaleRule(start_type="min", start_color="F2F2F2",
                       end_type="max", end_color="2E75B6"),
    )
    ws.conditional_formatting.add(
        f"B{month_first}:B{month_last}",
        DataBarRule(start_type="num", start_value=0,
                    end_type="max", color="548235"),
    )

    # --- Bar chart: revenue by region ---
    bar = BarChart()
    bar.type = "col"
    bar.title = "Revenue by Region"
    bar.y_axis.title = "Revenue"
    bar.x_axis.title = "Region"
    bar.style = 10
    bar.height = 7.5
    bar.width = 14
    bar.shape = 4
    bar.legend = None
    data = Reference(ws, min_col=2, min_row=region_header, max_row=region_last_data)
    cats = Reference(ws, min_col=1, min_row=region_first_data, max_row=region_last_data)
    bar.add_data(data, titles_from_data=True)
    bar.set_categories(cats)
    bar.dataLabels = None
    ws.add_chart(bar, "D4")

    # --- Line chart: monthly revenue trend ---
    line = LineChart()
    line.title = "Monthly Revenue Trend"
    line.y_axis.title = "Revenue"
    line.x_axis.title = "Month"
    line.style = 10
    line.height = 7.5
    line.width = 14
    line.legend = None
    data = Reference(ws, min_col=2, min_row=20, max_row=month_last)
    cats = Reference(ws, min_col=1, min_row=month_first, max_row=month_last)
    line.add_data(data, titles_from_data=True)
    line.set_categories(cats)
    ws.add_chart(line, "D20")

    ws.column_dimensions["A"].width = 22
    ws.column_dimensions["B"].width = 14
    ws.column_dimensions["C"].width = 4
    return ws, by_region, by_product, by_month, by_person


def build_readme_sheet(wb):
    ws = wb.create_sheet("README")
    ws["A1"] = "How to use this workbook"
    ws["A1"].font = TITLE_FONT
    lines = [
        "1. Data — the raw sales table from sales_input.csv (filter and sort it).",
        "2. Summary — pivot-style totals by region and product, monthly trend, and charts.",
        "3. Rebuild it any time: edit sales_input.csv, then run python3 build_report.py.",
        "All data is illustrative sample data for a fictional company.",
    ]
    for i, line in enumerate(lines, start=3):
        ws.cell(row=i, column=1, value=line).font = BODY_FONT
    ws.column_dimensions["A"].width = 90
    return ws


def main():
    rows = load_rows()
    total_revenue = sum(r["revenue"] for r in rows)
    total_units = sum(r["units"] for r in rows)
    by_region = defaultdict(int)
    by_person = defaultdict(int)
    for r in rows:
        by_region[r["region"]] += r["revenue"]
        by_person[r["salesperson"]] += r["revenue"]
    top_region = max(by_region, key=by_region.get)
    top_person = max(by_person, key=by_person.get)

    wb = Workbook()
    build_data_sheet(wb, rows)
    build_summary_sheet(wb, rows)
    build_readme_sheet(wb)
    wb.save(OUTPUT_XLSX)

    print(f"Rows processed: {len(rows)}")
    print(f"Total units:    {total_units:,}")
    print(f"Total revenue:  {total_revenue:,}")
    print(f"Top region:     {top_region} ({by_region[top_region]:,})")
    print(f"Top salesperson: {top_person} ({by_person[top_person]:,})")
    print(f"Workbook written: {OUTPUT_XLSX}")


if __name__ == "__main__":
    main()
