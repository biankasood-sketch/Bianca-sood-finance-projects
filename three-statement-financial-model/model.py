"""
Three-Statement Financial Model — ExampleCo (fictional company)
================================================================

A fully linked 3-statement model in Python: Income Statement, Balance Sheet
and Cash Flow Statement, built for a fictional company ("ExampleCo") using
clearly labelled illustrative/sample data. NOT a real company, NOT real
financials, NOT investment advice.

Years: 2023-2025 are treated as historicals, 2026-2027 as forecasts.
All figures in $m unless stated otherwise.

How the three statements link
-----------------------------
1. Net income (Income Statement) flows into Retained Earnings (Balance Sheet)
   and is the starting point of the Cash Flow Statement.
2. Depreciation (Income Statement) is added back in the Cash Flow Statement
   and reduces PP&E on the Balance Sheet.
3. Capex (Cash Flow Statement, investing) increases PP&E on the Balance Sheet.
4. Working-capital movements (Balance Sheet) drive the operating cash flow.
5. Debt repayments and dividends (Cash Flow Statement, financing) reduce Debt
   and Retained Earnings on the Balance Sheet.
6. Closing cash (Cash Flow Statement) IS the Cash line on the Balance Sheet.

Checks (every year):
- Balance Sheet balances: Total Assets = Total Liabilities + Equity
- Cash reconciles: BS cash = opening cash + CFO + CFI + CFF
- Change in cash = CFO + CFI + CFF

Run:  python3 model.py
Output: three_statement_model.xlsx  +  charts/net_income_and_fcf.png
"""

import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

HERE = os.path.dirname(os.path.abspath(__file__))
YEARS = [2023, 2024, 2025, 2026, 2027]
LABELS = {2023: "2023A", 2024: "2024A", 2025: "2025A", 2026: "2026E", 2027: "2027E"}

# ---------------------------------------------------------------- assumptions
ASSUMPTIONS = {
    "Revenue 2022 ($m)": 90.0,
    "Revenue growth 2023": 0.10,
    "Revenue growth 2024": 0.12,
    "Revenue growth 2025": 0.10,
    "Revenue growth 2026": 0.09,
    "Revenue growth 2027": 0.08,
    "COGS (% of revenue)": 0.55,
    "Operating expenses (% of revenue) 2023": 0.25,
    "Operating expenses (% of revenue) 2024": 0.24,
    "Operating expenses (% of revenue) 2025": 0.23,
    "Operating expenses (% of revenue) 2026": 0.22,
    "Operating expenses (% of revenue) 2027": 0.21,
    "Depreciation (% of opening PP&E)": 0.10,
    "Capex (% of revenue)": 0.05,
    "Interest rate on debt": 0.06,
    "Tax rate": 0.25,
    "Dividend payout (% of net income)": 0.30,
    "Accounts receivable (% of revenue)": 0.10,
    "Inventory (% of COGS)": 0.08,
    "Accounts payable (% of COGS)": 0.09,
    "Debt repayment per year ($m)": 5.0,
    "Opening cash, end-2022 ($m)": 12.0,
    "Opening PP&E, end-2022 ($m)": 40.0,
    "Opening debt, end-2022 ($m)": 30.0,
    "Share capital ($m)": 20.0,
}

# ---------------------------------------------------------------- build model
rev_2022 = ASSUMPTIONS["Revenue 2022 ($m)"]
cogs_pct = ASSUMPTIONS["COGS (% of revenue)"]
tax_rate = ASSUMPTIONS["Tax rate"]
payout = ASSUMPTIONS["Dividend payout (% of net income)"]
int_rate = ASSUMPTIONS["Interest rate on debt"]
depr_pct = ASSUMPTIONS["Depreciation (% of opening PP&E)"]
capex_pct = ASSUMPTIONS["Capex (% of revenue)"]
repay = ASSUMPTIONS["Debt repayment per year ($m)"]

# Opening (end-2022) balance sheet — retained earnings is the plug so it
# balances exactly; every later year is then driven purely by the model.
open_cash = ASSUMPTIONS["Opening cash, end-2022 ($m)"]
open_ar = ASSUMPTIONS["Accounts receivable (% of revenue)"] * rev_2022
open_inv = ASSUMPTIONS["Inventory (% of COGS)"] * cogs_pct * rev_2022
open_ppe = ASSUMPTIONS["Opening PP&E, end-2022 ($m)"]
open_ap = ASSUMPTIONS["Accounts payable (% of COGS)"] * cogs_pct * rev_2022
open_debt = ASSUMPTIONS["Opening debt, end-2022 ($m)"]
share_cap = ASSUMPTIONS["Share capital ($m)"]
open_assets = open_cash + open_ar + open_inv + open_ppe
open_re = open_assets - open_ap - open_debt - share_cap  # balancing plug

rows_is, rows_bs, rows_cf = [], [], []
prev = {
    "revenue": rev_2022,
    "cash": open_cash,
    "ar": open_ar,
    "inv": open_inv,
    "ppe": open_ppe,
    "ap": open_ap,
    "debt": open_debt,
    "re": open_re,
}

for y in YEARS:
    growth = ASSUMPTIONS[f"Revenue growth {y}"]
    revenue = prev["revenue"] * (1 + growth)
    cogs = cogs_pct * revenue
    gross = revenue - cogs
    opex = ASSUMPTIONS[f"Operating expenses (% of revenue) {y}"] * revenue
    ebitda = gross - opex
    depreciation = depr_pct * prev["ppe"]
    ebit = ebitda - depreciation
    interest = int_rate * prev["debt"]
    ebt = ebit - interest
    tax = tax_rate * ebt if ebt > 0 else 0.0
    net_income = ebt - tax
    dividends = payout * net_income if net_income > 0 else 0.0

    capex = capex_pct * revenue
    ar = ASSUMPTIONS["Accounts receivable (% of revenue)"] * revenue
    inv = ASSUMPTIONS["Inventory (% of COGS)"] * cogs
    ap = ASSUMPTIONS["Accounts payable (% of COGS)"] * cogs
    ppe = prev["ppe"] + capex - depreciation
    debt = max(prev["debt"] - repay, 0.0)
    debt_repaid = prev["debt"] - debt
    re = prev["re"] + net_income - dividends

    # --- cash flow statement ---
    d_wc = (ar - prev["ar"]) + (inv - prev["inv"]) - (ap - prev["ap"])
    cfo = net_income + depreciation - d_wc
    cfi = -capex
    cff = -debt_repaid - dividends
    d_cash = cfo + cfi + cff
    cash = prev["cash"] + d_cash
    fcf = cfo - capex  # free cash flow to the firm (pre-financing)

    # --- balance sheet ---
    total_assets = cash + ar + inv + ppe
    total_liab = ap + debt
    equity = share_cap + re
    bs_diff = total_assets - (total_liab + equity)

    rows_is.append({
        "Year": y, "Revenue": revenue, "COGS": -cogs, "Gross profit": gross,
        "Operating expenses": -opex, "EBITDA": ebitda,
        "Depreciation & amortisation": -depreciation, "EBIT": ebit,
        "Interest expense": -interest, "Profit before tax": ebt,
        "Tax": -tax, "Net income": net_income,
    })
    rows_bs.append({
        "Year": y, "Cash & equivalents": cash, "Accounts receivable": ar,
        "Inventory": inv, "PP&E": ppe, "Total assets": total_assets,
        "Accounts payable": ap, "Debt": debt, "Total liabilities": total_liab,
        "Share capital": share_cap, "Retained earnings": re,
        "Total equity": equity, "Total L+E": total_liab + equity,
        "Check (Assets - L+E)": bs_diff,
    })
    rows_cf.append({
        "Year": y, "Net income": net_income,
        "Add: Depreciation & amortisation": depreciation,
        "Less: Change in working capital": -d_wc,
        "Cash flow from operations": cfo,
        "Capex": -capex, "Cash flow from investing": cfi,
        "Debt repaid": -debt_repaid, "Dividends paid": -dividends,
        "Cash flow from financing": cff,
        "Change in cash": d_cash,
        "Opening cash": prev["cash"], "Closing cash": cash,
        "Free cash flow (CFO - capex)": fcf,
    })
    prev = {"revenue": revenue, "cash": cash, "ar": ar, "inv": inv,
            "ppe": ppe, "ap": ap, "debt": debt, "re": re}

is_df = pd.DataFrame(rows_is).set_index("Year")
bs_df = pd.DataFrame(rows_bs).set_index("Year")
cf_df = pd.DataFrame(rows_cf).set_index("Year")

# ---------------------------------------------------------------- checks
TOL = 1e-6
checks = []
for y in YEARS:
    bs_ok = abs(bs_df.loc[y, "Check (Assets - L+E)"]) < TOL
    cash_ok = abs(bs_df.loc[y, "Cash & equivalents"]
                  - cf_df.loc[y, "Closing cash"]) < TOL
    flow_ok = abs(cf_df.loc[y, "Change in cash"]
                  - (cf_df.loc[y, "Cash flow from operations"]
                     + cf_df.loc[y, "Cash flow from investing"]
                     + cf_df.loc[y, "Cash flow from financing"])) < TOL
    checks.append({"Year": y,
                   "Balance sheet balances (A = L+E)": "PASS" if bs_ok else "FAIL",
                   "Cash reconciles (BS = CF)": "PASS" if cash_ok else "FAIL",
                   "Change in cash = CFO+CFI+CFF": "PASS" if flow_ok else "FAIL"})
checks_df = pd.DataFrame(checks).set_index("Year")

assert all(v == "PASS" for row in checks_df.values for v in row), \
    "Balance-sheet / cash checks FAILED — see Checks sheet"
print("All balance-sheet and cash checks: PASS (every year, 2023-2027)")

# ---------------------------------------------------------------- Excel output
wb = Workbook()
wb.remove(wb.active)

TITLE = Font(bold=True, size=13)
HDR_FILL = PatternFill("solid", fgColor="1F3864")
HDR_FONT = Font(bold=True, color="FFFFFF")
SEC_FILL = PatternFill("solid", fgColor="D9E2F3")
SEC_FONT = Font(bold=True)
TOT_FILL = PatternFill("solid", fgColor="FFF2CC")
TOT_FONT = Font(bold=True)
PASS_FILL = PatternFill("solid", fgColor="C6EFCE")
THIN = Side(style="thin", color="B0B0B0")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
MONEY = '#,##0.0'
PCT = '0.0%'


def style_header(ws, row, ncols):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=row, column=c)
        cell.fill = HDR_FILL
        cell.font = HDR_FONT
        cell.border = BORDER
        cell.alignment = Alignment(horizontal="center")


def write_df_sheet(ws, title, note, df, sections=None, totals=None):
    """Write a labelled dataframe (years as columns) to a worksheet."""
    ws["A1"] = title
    ws["A1"].font = TITLE
    ws["A2"] = note
    ws["A2"].font = Font(italic=True, size=10, color="595959")
    headers = ["Item"] + [LABELS[y] for y in df.columns]
    ws.append([])  # row 3 blank
    ws.append(headers)  # row 4
    style_header(ws, 4, len(headers))
    r = 5
    for item in df.index:
        ws.cell(row=r, column=1, value=item)
        for j, y in enumerate(df.columns):
            cell = ws.cell(row=r, column=2 + j, value=round(df.loc[item, y], 2))
            cell.number_format = MONEY
            cell.border = BORDER
        if sections and item in sections:
            for c in range(1, len(headers) + 1):
                ws.cell(row=r, column=c).fill = SEC_FILL
                ws.cell(row=r, column=c).font = SEC_FONT
        if totals and item in totals:
            for c in range(1, len(headers) + 1):
                ws.cell(row=r, column=c).fill = TOT_FILL
                ws.cell(row=r, column=c).font = TOT_FONT
        r += 1
    ws.column_dimensions["A"].width = 42
    for j in range(len(df.index)):
        ws.column_dimensions[get_column_letter(2 + j)].width = 14
    ws.freeze_panes = "B5"
    return r


# Assumptions sheet
ws = wb.create_sheet("Assumptions")
ws["A1"] = "ExampleCo — Three-Statement Model: Assumptions"
ws["A1"].font = TITLE
ws["A2"] = ("Illustrative data — fictional company, not a real company, "
            "not investment advice. All figures in $m unless stated.")
ws["A2"].font = Font(italic=True, size=10, color="595959")
ws.append([])
ws.append(["Assumption", "Value"])
style_header(ws, 4, 2)
r = 5
for k, v in ASSUMPTIONS.items():
    ws.cell(row=r, column=1, value=k)
    cell = ws.cell(row=r, column=2, value=v)
    cell.number_format = PCT if 0 < abs(v) < 1 and "($m)" not in k else MONEY
    cell.border = BORDER
    r += 1
ws.column_dimensions["A"].width = 46
ws.column_dimensions["B"].width = 16
ws.freeze_panes = "A5"

# Income statement
ws = wb.create_sheet("Income Statement")
write_df_sheet(
    ws, "ExampleCo — Income Statement ($m)",
    "Illustrative data — fictional company. 2023-2025 historical, 2026-2027 forecast.",
    is_df.T,
    sections={"Gross profit", "EBITDA", "EBIT", "Profit before tax"},
    totals={"Net income"})

# Balance sheet
ws = wb.create_sheet("Balance Sheet")
write_df_sheet(
    ws, "ExampleCo — Balance Sheet ($m)",
    "Illustrative data — fictional company. 2023-2025 historical, 2026-2027 forecast.",
    bs_df.T,
    sections={"Total assets", "Total liabilities", "Total equity", "Total L+E"},
    totals={"Check (Assets - L+E)"})

# Cash flow
ws = wb.create_sheet("Cash Flow")
write_df_sheet(
    ws, "ExampleCo — Cash Flow Statement ($m)",
    "Illustrative data — fictional company. 2023-2025 historical, 2026-2027 forecast.",
    cf_df.T,
    sections={"Cash flow from operations", "Cash flow from investing",
              "Cash flow from financing"},
    totals={"Change in cash", "Closing cash",
            "Free cash flow (CFO - capex)"})

# Checks sheet
ws = wb.create_sheet("Checks")
ws["A1"] = "ExampleCo — Model Checks"
ws["A1"].font = TITLE
ws["A2"] = "Every check must read PASS in every year. A FAIL means the model is broken."
ws["A2"].font = Font(italic=True, size=10, color="595959")
ws.append([])
ws.append(["Check"] + [LABELS[y] for y in YEARS])
style_header(ws, 4, len(YEARS) + 1)
r = 5
for item in checks_df.columns:
    ws.cell(row=r, column=1, value=item)
    for j, y in enumerate(YEARS):
        cell = ws.cell(row=r, column=2 + j, value=checks_df.loc[y, item])
        cell.fill = PASS_FILL if checks_df.loc[y, item] == "PASS" else PatternFill("solid", fgColor="FFC7CE")
        cell.font = Font(bold=True)
        cell.border = BORDER
        cell.alignment = Alignment(horizontal="center")
    r += 1
ws.column_dimensions["A"].width = 42
for j in range(len(YEARS)):
    ws.column_dimensions[get_column_letter(2 + j)].width = 14
ws.freeze_panes = "B5"

xlsx_path = os.path.join(HERE, "three_statement_model.xlsx")
wb.save(xlsx_path)

# ---------------------------------------------------------------- chart
fig, ax = plt.subplots(figsize=(9, 5))
x = range(len(YEARS))
w = 0.38
ni = is_df["Net income"].tolist()
fcf = cf_df["Free cash flow (CFO - capex)"].tolist()
ax.bar([i - w / 2 for i in x], ni, w, label="Net income", color="#1F3864")
ax.bar([i + w / 2 for i in x], fcf, w, label="Free cash flow", color="#2E75B6")
ax.set_xticks(list(x))
ax.set_xticklabels([LABELS[y] for y in YEARS])
ax.set_ylabel("$m")
ax.set_title("ExampleCo — Net Income vs Free Cash Flow")
ax.legend()
ax.grid(axis="y", alpha=0.3)
for i, (a, b) in enumerate(zip(ni, fcf)):
    ax.text(i - w / 2, a + 0.4, f"{a:.1f}", ha="center", fontsize=8)
    ax.text(i + w / 2, b + 0.4, f"{b:.1f}", ha="center", fontsize=8)
fig.text(0.99, 0.01, "Illustrative data — fictional company, not investment advice.",
         ha="right", fontsize=8, style="italic", color="grey")
fig.tight_layout(rect=[0, 0.03, 1, 1])
chart_path = os.path.join(HERE, "charts", "net_income_and_fcf.png")
fig.savefig(chart_path, dpi=150)
plt.close(fig)

# ---------------------------------------------------------------- console summary
print()
print("ExampleCo — Three-Statement Model summary ($m, illustrative data)")
print(f"{'Year':<8}{'Revenue':>10}{'Net income':>13}{'FCF':>10}{'Cash':>10}{'Equity':>10}")
for y in YEARS:
    print(f"{LABELS[y]:<8}{is_df.loc[y, 'Revenue']:>10.1f}"
          f"{is_df.loc[y, 'Net income']:>13.1f}"
          f"{cf_df.loc[y, 'Free cash flow (CFO - capex)']:>10.1f}"
          f"{bs_df.loc[y, 'Cash & equivalents']:>10.1f}"
          f"{bs_df.loc[y, 'Total equity']:>10.1f}")
print()
print(f"Excel workbook saved: {xlsx_path}")
print(f"Chart saved:          {chart_path}")
