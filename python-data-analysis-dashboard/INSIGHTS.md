# Insights — Sales Data Analysis Dashboard

**Basis: illustrative sample data only.** All figures come from the 123
clean rows of `sales_data.csv` (Jan–Jun 2026) for a fictional company.
Nothing here describes a real business.

## Takeaways

- **Revenue is concentrated in one product and one region.** Product B
  brings in ₹750,261 (56.7% of ₹1,322,678 total) and the North brings in
  ₹486,446 (36.8%). The single biggest cell — Product B in the North,
  ₹321,997 — is nearly a quarter of all revenue.
- **The channel split is a near-tie, not a story of dominance.** Online
  (₹700,146, 52.9%) leads Retail (₹622,532, 47.1%) by only 5.8 points, so
  the right question is *where* each channel wins, not which one wins.
- **There is no growth trend in these six months.** Revenue peaked in
  February 2026 (₹273,709) and was lowest in June (₹191,003); the other
  four months sat between ₹201,479 and ₹225,257. With half a year of data,
  the February peak looks like a spike, not a trend.
- **Cleaning barely moved the numbers — and that is worth saying.** Only
  3 of 126 rows were dropped (one duplicate, one blank region, one
  invalid units value), so the headline total is not an artefact of
  aggressive cleaning.
- **The next analysis should be about profit and customers, not more
  revenue cuts.** Without margin or customer data, this dataset cannot say
  which product is most profitable or whether revenue depends on a few
  large buyers.

## Summary table

| Cut | Leader | Revenue | Share of total |
|---|---|---|---|
| Region | North | ₹486,446 | 36.8% |
| Product | Product B | ₹750,261 | 56.7% |
| Channel | Online | ₹700,146 | 52.9% |
| Month | February 2026 | ₹273,709 | 20.7% |
| Product × Region | Product B in North | ₹321,997 | 24.3% |

Full write-up, method, and limitations: see `README.md`.
