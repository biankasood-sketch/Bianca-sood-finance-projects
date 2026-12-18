"""
Financial Statement & Ratio Analysis — illustrative data only
--------------------------------------------------------------
A bare-minimum ratio-analysis tool.

What it does:
  1. Reads financials.csv — 3 years of simplified, illustrative
     financial statements for a made-up company ("ExampleCo").
  2. Calculates, for each year:
       Liquidity:    current ratio, quick ratio
       Profitability: gross margin, operating margin, net margin,
                      return on equity (ROE), return on assets (ROA)
       Leverage:     debt-to-equity, interest coverage
  3. Prints a ratio table plus a one-paragraph trend summary
     (which ratios improved / weakened, year on year).

All numbers are made up for illustration. This is NOT analysis
of a real company and is not investment advice.

Run:  python3 ratio_analysis.py
Requires: pandas  (see requirements.txt)
"""

import pandas as pd

FINANCIALS = "financials.csv"


def calculate_ratios(df):
    """Return a DataFrame with one row per year and one column per ratio."""
    rows = []
    for _, r in df.iterrows():
        # Liquidity — can the company pay short-term bills?
        current = r["current_assets"] / r["current_liabilities"]
        quick = (r["current_assets"] - r["inventory"]) / r["current_liabilities"]
        # Profitability — how much of each rupee/dollar of sales is kept?
        gross_margin = r["gross_profit"] / r["revenue"]
        operating_margin = r["ebit"] / r["revenue"]
        net_margin = r["net_income"] / r["revenue"]
        roe = r["net_income"] / r["equity"]
        roa = r["net_income"] / r["total_assets"]
        # Leverage — how much debt, and can earnings cover the interest?
        debt_to_equity = r["total_debt"] / r["equity"]
        interest_coverage = r["ebit"] / r["interest_expense"]
        rows.append(
            {
                "Year": int(r["year"]),
                "Current Ratio": round(current, 2),
                "Quick Ratio": round(quick, 2),
                "Gross Margin": round(gross_margin, 3),
                "Operating Margin": round(operating_margin, 3),
                "Net Margin": round(net_margin, 3),
                "ROE": round(roe, 3),
                "ROA": round(roa, 3),
                "Debt / Equity": round(debt_to_equity, 2),
                "Interest Coverage": round(interest_coverage, 2),
            }
        )
    return pd.DataFrame(rows)


def trend_summary(ratios):
    """One line per ratio: improved, weakened, or flat over the period."""
    # For Debt / Equity, a FALL is an improvement (less leverage).
    lower_is_better = {"Debt / Equity"}
    first, last = ratios.iloc[0], ratios.iloc[-1]
    print("\nTrend summary (first year vs last year):")
    for col in ratios.columns[1:]:
        change = last[col] - first[col]
        improved = change < 0 if col in lower_is_better else change > 0
        direction = "improved" if improved else "weakened" if change != 0 else "flat"
        print(f"  {col:<20} {first[col]:>6} -> {last[col]:>6}  ({direction})")


def main():
    df = pd.read_csv(FINANCIALS)
    ratios = calculate_ratios(df)

    print("Financial Statement & Ratio Analysis — ExampleCo")
    print("(ILLUSTRATIVE DATA ONLY)")
    print("=" * 60)
    print(ratios.to_string(index=False))
    trend_summary(ratios)

    print("\nReading the results:")
    print("  - Liquidity above 1.0x means current assets cover current")
    print("    liabilities; a rising current ratio is generally healthier.")
    print("  - Margins and ROE/ROA show whether profitability is holding")
    print("    up as revenue grows.")
    print("  - Debt/Equity falling + interest coverage rising = leverage")
    print("    is becoming more comfortable.")


if __name__ == "__main__":
    main()
