# DCF Valuation Model

A bare-minimum, transparent discounted cash flow (DCF) model in Python.

> **ExampleCo is a made-up company and every number is illustrative.**
> This is a portfolio / learning model — not a real valuation, not investment advice.

## What it does

- Projects free cash flow (FCF) for 5 years from revenue growth, EBIT margin, tax, capex and working-capital assumptions
- Discounts FCF at the WACC
- Terminal value via the Gordon growth model
- Enterprise Value → Equity Value → implied share price
- Sensitivity table: implied share price across WACC × terminal growth rate

## Files

| File | What it is |
|---|---|
| `dcf_valuation.py` | The model — commented, ~120 lines |
| `dcf_inputs.csv` | All assumptions in one editable row |
| `dcf_output.xlsx` | Generated output: FCF projection, valuation summary, sensitivity |
| `requirements.txt` | `pandas`, `openpyxl` |

## How to run

```bash
pip install -r requirements.txt
python3 dcf_valuation.py
```

Edit the assumptions in `dcf_inputs.csv` and re-run — e.g. change `wacc` from `0.10` to `0.12` and see the share price move.

## Base-case assumptions (illustrative)

Revenue (Year 0) $100m · growth 8% · EBIT margin 20% · tax 25% · capex 5% of revenue · WC change 2% of revenue · WACC 10% · terminal growth 3% · net debt $20m · 10m shares.

## Skills shown

Financial modelling, DCF valuation, WACC, terminal value, sensitivity analysis, Python, pandas, Excel output.
