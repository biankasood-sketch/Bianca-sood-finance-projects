"""
DCF Valuation Model — ExampleCo (illustrative data only)
----------------------------------------------------------
A transparent discounted cash flow model: project free cash flow,
discount it at the WACC, add a Gordon-growth terminal value, and
arrive at an implied share price, with a WACC x terminal-growth
sensitivity table.

Method (see "What I did" in README.md for the step-by-step):
  1. Projects free cash flow (FCF) for 5 years from revenue, growth,
     operating margin, tax, capex and working-capital assumptions.
  2. Discounts FCF at the WACC.
  3. Values the terminal year with the Gordon growth model.
  4. Enterprise Value = PV of FCF + PV of terminal value.
  5. Equity Value = EV - net debt; implied share price = equity / shares.
  6. Prints a sensitivity table: WACC vs terminal growth rate.

Key assumptions (all illustrative — see dcf_inputs.csv):
  * Revenue (Year 0) $100m, growing 8% a year; EBIT margin 20%;
    tax rate 25% (so NOPAT = EBIT x 75%).
  * Capex 5% of revenue; change in working capital 2% of revenue.
  * WACC 10% — the discount rate applied to every forecast cash
    flow and to the terminal value. A higher WACC means a lower
    valuation, because future cash is worth less today.
  * Terminal growth (Gordon growth) 3% — the assumed perpetual
    growth of FCF after year 5. It must stay below the WACC, or
    the Gordon formula (FCF x (1+g) / (WACC - g)) breaks down.
  * Net debt $20m; 10m shares outstanding.
  * Forecast FCF is deliberately simple: revenue grows at a flat
    rate and margins are constant, so the model shows the DCF
    mechanics rather than a forecast of any real business.

Inputs live in dcf_inputs.csv (edit them to re-run the model).
Outputs are printed to the console and saved to dcf_output.xlsx
(valuation summary + sensitivity table, one sheet each).

This is a learning / portfolio model. "ExampleCo" is a made-up
company and every number is illustrative — it is NOT a real
valuation of a real company, and it is not investment advice.

Run:  python3 dcf_valuation.py
Requires: pandas, openpyxl  (see requirements.txt)
"""

import pandas as pd

INPUTS = "dcf_inputs.csv"
OUTPUT = "dcf_output.xlsx"


def load_inputs(path=INPUTS):
    """Read the single-row assumptions file into a dict."""
    df = pd.read_csv(path)
    return df.iloc[0].to_dict()


def project_fcf(a):
    """Project revenue, EBIT, NOPAT and FCF for the forecast years."""
    rows = []
    revenue = a["revenue_year0"]
    for year in range(1, int(a["forecast_years"]) + 1):
        revenue *= 1 + a["revenue_growth"]
        ebit = revenue * a["ebit_margin"]
        nopat = ebit * (1 - a["tax_rate"])
        capex = revenue * a["capex_pct_revenue"]
        wc_change = revenue * a["wc_change_pct_revenue"]
        fcf = nopat - capex - wc_change
        rows.append(
            {
                "Year": year,
                "Revenue": round(revenue, 2),
                "EBIT": round(ebit, 2),
                "NOPAT": round(nopat, 2),
                "Less: Capex": round(capex, 2),
                "Less: Change in WC": round(wc_change, 2),
                "Free Cash Flow": round(fcf, 2),
            }
        )
    return pd.DataFrame(rows)


def value_company(fcf_df, a):
    """Discount FCF, compute terminal value, EV, equity and share price."""
    wacc = a["wacc"]
    g = a["terminal_growth"]
    fcf = fcf_df["Free Cash Flow"].tolist()

    pv_fcf = sum(cf / (1 + wacc) ** (i + 1) for i, cf in enumerate(fcf))
    # Gordon growth on the final forecast-year FCF. Terminal value is
    # usually the largest single piece of a DCF — here it is ~74% of
    # enterprise value — which is why the sensitivity table matters.
    terminal_value = fcf[-1] * (1 + g) / (wacc - g)
    pv_terminal = terminal_value / (1 + wacc) ** len(fcf)

    enterprise_value = pv_fcf + pv_terminal
    equity_value = enterprise_value - a["net_debt"]
    share_price = equity_value / a["shares_outstanding_m"]

    return {
        "PV of forecast FCF": round(pv_fcf, 2),
        "Terminal Value": round(terminal_value, 2),
        "PV of Terminal Value": round(pv_terminal, 2),
        "Enterprise Value": round(enterprise_value, 2),
        "Less: Net Debt": round(a["net_debt"], 2),
        "Equity Value": round(equity_value, 2),
        "Shares Outstanding (m)": a["shares_outstanding_m"],
        "Implied Share Price": round(share_price, 2),
    }


def sensitivity(fcf_df, a):
    """Implied share price for WACC x terminal-growth combinations.

    The grid is +/-1pp around the base case (WACC 9/10/11%,
    growth 2/3/4%) — enough to show how sensitive the answer is
    to the two assumptions the model can least pin down.
    """
    waccs = [a["wacc"] - 0.01, a["wacc"], a["wacc"] + 0.01]
    growths = [a["terminal_growth"] - 0.01, a["terminal_growth"], a["terminal_growth"] + 0.01]
    table = {}
    for g in growths:
        row = {}
        for w in waccs:
            b = dict(a, wacc=w, terminal_growth=g)
            row[f"WACC {w:.0%}"] = value_company(fcf_df, b)["Implied Share Price"]
        table[f"g = {g:.0%}"] = row
    return pd.DataFrame(table).T


def main():
    a = load_inputs()
    print("DCF Valuation — ExampleCo (ILLUSTRATIVE DATA ONLY)")
    print(f"WACC {a['wacc']:.1%}  |  Terminal growth {a['terminal_growth']:.1%}")
    print("=" * 60)

    fcf_df = project_fcf(a)
    print(fcf_df.to_string(index=False))

    result = value_company(fcf_df, a)
    print("\nValuation summary (currency units = $m, except per-share):")
    for k, v in result.items():
        print(f"  {k:<28} {v}")

    sens = sensitivity(fcf_df, a)
    print("\nSensitivity — implied share price (rows = terminal growth):")
    print(sens.to_string())

    with pd.ExcelWriter(OUTPUT) as writer:
        fcf_df.to_excel(writer, sheet_name="FCF Projection", index=False)
        pd.DataFrame(list(result.items()), columns=["Item", "Value"]).to_excel(
            writer, sheet_name="Valuation Summary", index=False
        )
        sens.to_excel(writer, sheet_name="Sensitivity")
    print(f"\nSaved: {OUTPUT}")


if __name__ == "__main__":
    main()
