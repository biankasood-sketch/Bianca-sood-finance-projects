# LBO Model (Leveraged Buyout)

A leveraged buyout model in Python — standard library only, no packages to install for the model itself.

> **Every number is illustrative.** This is a portfolio / learning model — not a real deal, not investment advice.

## Business question

If a sponsor buys this company mostly with debt, grows EBITDA, pays down debt, and sells after 5 years — what return does the equity earn, and what has to go right for it to be a good deal?

## What I did

1. **Set the entry**: EBITDA $50m × entry multiple 10.0x → entry EV **$500m**.
2. **Funded the purchase** with 60% debt (**$300m**) and 40% sponsor equity (**$200m**).
3. **Projected the hold period (5 years)**: EBITDA grows 8% a year to **$73.5m**; the debt pays 8% cash interest each year and 5% of the original debt is repaid annually from cash flow, leaving **$225m** of debt at exit.
4. **Exited at year 5** at the same 10.0x multiple → exit EV **$734.7m**; minus $225m of remaining debt → exit equity value **$509.7m**.
5. **Calculated sponsor returns**: MOIC **2.55x** and IRR **20.6%**.
6. **Stress-tested the return** with an exit-multiple (8x / 10x / 12x) × EBITDA-growth (5% / 8% / 11%) sensitivity grid (see `lbo_sensitivity.png`).

## Key findings

| Item | Value |
|---|---|
| Entry EV (50.0 EBITDA × 10.0x) | $500.0m |
| Debt at entry (60%) / sponsor equity (40%) | $300.0m / $200.0m |
| Exit EBITDA (5 yrs at 8% growth) | $73.5m |
| Exit EV (73.5 × 10.0x) | $734.7m |
| Debt at exit / exit equity value | $225.0m / $509.7m |
| **MOIC** | **2.55x** |
| **IRR** | **20.6%** |

- **The return comes from growth and deleveraging, not multiple expansion**: entry and exit multiples are both 10.0x, so the 2.55x MOIC is built from EBITDA growing $50m → $73.5m and debt falling $300m → $225m.
- **The deal is sensitive to the exit multiple**: at 8% growth, IRR is 15.6% if the exit multiple is 8x, 20.6% at 10x, and 26.8% at 12x — a 2x swing in exit multiple is worth ~11pp of IRR.
- **Downside is still positive in this grid**: the worst cell (exit 8x, growth 5%) still returns **7.4% IRR**, while the best cell (exit 12x, growth 11%) returns **31.5%**. The spread — 7.4% to 31.5% — is the risk/reward of the deal in one table.
- **Leverage cuts both ways**: 60% debt amplifies the equity return when EBITDA grows, but the same debt would magnify losses if EBITDA fell — this model only shows the growth cases.

![LBO sensitivity — IRR by exit multiple × EBITDA growth](lbo_sensitivity.png)

## Limitations

- **Simplified cash flow**: the model assumes all cash after interest goes to scheduled debt paydown (5% of original debt per year) — no free-cash-flow build, no cash sweep, no revolver, no minimum cash balance.
- **No fees or taxes**: no transaction fees, financing fees, management fees, carried interest, or tax on the exit gain — real sponsor returns are lower.
- **Fixed 8% interest, no refinancing**: the debt is a single tranche at a flat rate; real deals have term loans, bonds, floating rates and covenants.
- **Growth-only scenarios**: the sensitivity grid only tests 5–11% EBITDA growth — it never asks what happens if EBITDA falls.
- **Illustrative data only** — this is not a real deal.

## What I'd do next

- Build a full sources & uses, a debt schedule (mandatory + optional paydown, cash sweep), and a 3-statement operating model so FCF, not an assumption, drives paydown.
- Add downside cases (flat or falling EBITDA) and a break-even analysis: what growth is needed to hit a 15% IRR?
- Layer in transaction/financing fees, taxes and carried interest for a net sponsor return.
- Add multiple debt tranches with different rates and a refinancing / dividend-recap option.
- Compare the LBO return with a DCF value for the same company (see the `dcf-valuation` project) to test whether the entry price is defensible.

## How to run it

```bash
python3 lbo_model.py
```

Edit the assumptions at the top of `lbo_model.py` (entry multiple, debt %, interest rate, growth, exit multiple) and re-run. The model itself needs no third-party packages; `matplotlib` in `requirements.txt` is only for regenerating `lbo_sensitivity.png`.

## Files in this folder

| File | What it is |
|---|---|
| `lbo_model.py` | The model — commented, ~110 lines, standard library only |
| `lbo_sensitivity.png` | Chart: IRR, exit multiple × EBITDA growth |
| `INSIGHTS.md` | Takeaways from the base case and sensitivity |
| `requirements.txt` | `matplotlib` (chart only — the model has no dependencies) |

## Skills used

LBO modelling, leverage, IRR / MOIC, exit valuation, sensitivity analysis, Python.

## Why this matters for consulting / analytics

LBO maths is the language of private equity and of any "should we buy this?" discussion — it shows how leverage, growth and exit timing combine into a return, and it trains the habit of answering a deal question with a sensitivity table rather than a single number.
