"""
Comparable Companies Analysis — illustrative data only
-------------------------------------------------------
A bare-minimum trading-comps model.

What it does:
  1. Reads comps.csv — 6 illustrative peer companies with
     enterprise value, revenue, EBITDA, earnings and share price.
  2. Calculates EV/Revenue, EV/EBITDA and P/E for each peer.
  3. Takes the MEDIAN of each multiple (medians are standard for
     comps — they are not skewed by one outlier).
  4. Applies the median multiples to a target company's
     revenue / EBITDA / earnings to get an implied valuation range.

All companies and numbers are made up for illustration.
This is NOT a real valuation of real companies.

Run:  python3 comps_analysis.py
Requires: pandas  (see requirements.txt)
"""

import pandas as pd

COMPS = "comps.csv"
# Target company — illustrative figures, in the same units as comps.csv
TARGET = {"revenue": 130.0, "ebitda": 28.0, "earnings": 15.0}


def main():
    comps = pd.read_csv(COMPS)

    # Trading multiples for each peer
    comps["EV / Revenue"] = comps["enterprise_value"] / comps["revenue"]
    comps["EV / EBITDA"] = comps["enterprise_value"] / comps["ebitda"]
    comps["P / E"] = comps["share_price"] / comps["eps"]

    print("Comparable Companies Analysis (ILLUSTRATIVE DATA ONLY)")
    print("=" * 60)
    print(comps.round(2).to_string(index=False))

    medians = {
        "EV / Revenue": comps["EV / Revenue"].median(),
        "EV / EBITDA": comps["EV / EBITDA"].median(),
        "P / E": comps["P / E"].median(),
    }
    print("\nMedian multiples (used for valuation):")
    for k, v in medians.items():
        print(f"  {k:<15} {v:.2f}x")

    # Apply median multiples to the target's fundamentals
    implied_ev_revenue = medians["EV / Revenue"] * TARGET["revenue"]
    implied_ev_ebitda = medians["EV / EBITDA"] * TARGET["ebitda"]
    implied_equity_pe = medians["P / E"] * TARGET["earnings"]

    print(f"\nTarget fundamentals: revenue {TARGET['revenue']}, "
          f"EBITDA {TARGET['ebitda']}, earnings {TARGET['earnings']}")
    print("Implied valuations:")
    print(f"  EV from EV/Revenue  ({medians['EV / Revenue']:.2f}x): {implied_ev_revenue:.1f}")
    print(f"  EV from EV/EBITDA   ({medians['EV / EBITDA']:.2f}x): {implied_ev_ebitda:.1f}")
    print(f"  Equity from P/E     ({medians['P / E']:.2f}x): {implied_equity_pe:.1f}")

    evs = [implied_ev_revenue, implied_ev_ebitda]
    print(f"\nImplied EV range: {min(evs):.1f} – {max(evs):.1f} "
          f"(midpoint {(sum(evs) / 2):.1f})")


if __name__ == "__main__":
    main()
