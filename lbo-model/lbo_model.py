"""
LBO Model — Leveraged Buyout (illustrative data only)
------------------------------------------------------
A bare-minimum LBO model.

What it does:
  1. Buys a company at an entry EV (entry multiple x EBITDA).
  2. Funds the purchase with debt and sponsor equity.
  3. Projects EBITDA growth, pays cash interest on the debt,
     and repays a fixed share of debt each year from cash flow.
  4. Exits after 5 years at an exit multiple x exit EBITDA.
  5. Returns sponsor proceeds, MOIC and IRR.
  6. Prints a sensitivity table: IRR across exit multiple
     vs EBITDA growth.

All numbers are made up for illustration. This is NOT a real
deal and is not investment advice.

Run:  python3 lbo_model.py
Requires: no third-party packages (standard library only).
"""

# --- Assumptions (illustrative) -------------------------------------------
ENTRY_EBITDA = 50.0        # $m, EBITDA at entry
ENTRY_MULTIPLE = 10.0      # x EBITDA paid at entry
DEBT_PCT = 0.60            # 60% of the purchase funded with debt
INTEREST_RATE = 0.08       # 8% cash interest on debt, per year
DEBT_REPAY_PCT = 0.05      # 5% of original debt repaid per year
EXIT_YEAR = 5
EBITDA_GROWTH = 0.08       # 8% EBITDA growth per year
EXIT_MULTIPLE = 10.0       # x EBITDA received at exit


def run_lbo(entry_multiple=ENTRY_MULTIPLE, ebitda_growth=EBITDA_GROWTH,
            exit_multiple=EXIT_MULTIPLE):
    """Run one LBO case; return a dict of headline results."""
    entry_ev = ENTRY_EBITDA * entry_multiple
    debt = entry_ev * DEBT_PCT
    equity = entry_ev - debt

    remaining_debt = debt
    ebitda = ENTRY_EBITDA
    for _ in range(EXIT_YEAR):
        ebitda *= 1 + ebitda_growth
        interest = remaining_debt * INTEREST_RATE
        # Cash available after interest is used to repay debt (simplified:
        # assume all cash after interest goes to debt paydown, capped
        # at the scheduled repayment).
        repayment = min(debt * DEBT_REPAY_PCT, remaining_debt)
        remaining_debt -= repayment
        _ = interest  # interest is paid in cash; it does not add to debt

    exit_ev = ebitda * exit_multiple
    exit_equity = exit_ev - remaining_debt
    moic = exit_equity / equity
    irr = moic ** (1 / EXIT_YEAR) - 1

    return {
        "Entry EV": round(entry_ev, 1),
        "Debt at entry": round(debt, 1),
        "Sponsor equity": round(equity, 1),
        "Exit EBITDA": round(ebitda, 1),
        "Exit EV": round(exit_ev, 1),
        "Debt at exit": round(remaining_debt, 1),
        "Exit equity value": round(exit_equity, 1),
        "MOIC": round(moic, 2),
        "IRR": round(irr, 4),
    }


def main():
    print("LBO Model (ILLUSTRATIVE DATA ONLY)")
    print("=" * 60)
    base = run_lbo()
    for k, v in base.items():
        label = f"{v:.1%}" if k == "IRR" else f"{v}x" if k == "MOIC" else v
        print(f"  {k:<20} {label}")
    print(f"\n  (Entry: {ENTRY_EBITDA} EBITDA x {ENTRY_MULTIPLE:.0f}x, "
          f"{DEBT_PCT:.0%} debt at {INTEREST_RATE:.0%} interest, "
          f"exit in year {EXIT_YEAR})")

    print("\nSensitivity — IRR (rows = exit multiple, cols = EBITDA growth):")
    print(f"{'':<14}" + "".join(f"{g:>10.0%}" for g in [0.05, 0.08, 0.11]))
    for mult in [8.0, 10.0, 12.0]:
        row = "".join(
            f"{run_lbo(exit_multiple=mult, ebitda_growth=g)['IRR']:>10.1%}"
            for g in [0.05, 0.08, 0.11]
        )
        print(f"  Exit {mult:.0f}x      {row}")


if __name__ == "__main__":
    main()
