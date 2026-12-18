# Comparable Companies Analysis (Trading Comps)

A bare-minimum trading-comps model in Python.

> **All 6 peer companies are made up and every number is illustrative.**
> This is a portfolio / learning model — not a real valuation.

## What it does

- Calculates EV/Revenue, EV/EBITDA and P/E for each peer in `comps.csv`
- Takes the **median** of each multiple (medians are standard for comps — one outlier can't skew them)
- Applies the median multiples to a target company's revenue, EBITDA and earnings
- Gives an implied enterprise-value range and a midpoint

## Files

| File | What it is |
|---|---|
| `comps_analysis.py` | The model — commented, ~60 lines |
| `comps.csv` | 6 illustrative peers: EV, revenue, EBITDA, EPS, share price |
| `requirements.txt` | `pandas` |

## How to run

```bash
pip install -r requirements.txt
python3 comps_analysis.py
```

Edit `comps.csv` (add a peer, change a multiple) or the `TARGET` dict at the top of the script, and re-run.

## Skills shown

Valuation multiples, comparable companies analysis, median multiples, Python, pandas.
