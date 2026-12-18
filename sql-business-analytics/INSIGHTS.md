# Insights — SQL Business Analytics

**Basis: illustrative sample data only.** All figures come from the 36
customers and 96 orders in `analytics.db` (2025) for a fictional retailer.
Nothing here describes a real business.

## Takeaways

- **Half the revenue comes from laptops, and a third of it from 11
  customers.** Laptops are ₹1,406,226 of ₹2,816,346 total (49.9%), and the
  11 High-value customers (spend ≥ ₹100,000) account for ₹1,470,104
  (52.2%). The business depends on a narrow base of products and people.
- **The channel story depends on the product.** Laptop / In-Store is the
  top pair (₹821,556), while Smartphones and Tablets sell more Online
  than In-Store. A single "Online vs In-Store" verdict would hide this.
- **April 2025 looks like a spike, not a season.** It was the best month
  (₹429,830, 15.3% of the year) with 14 orders, but August — only four
  months later — was the weakest (₹121,657). One year of 96 orders
  cannot establish seasonality.
- **Retention is strong where it can be measured.** 30 of 36 customers
  (83.3%) ordered more than once; the April 2025 cohort repeated at 100%
  (9 of 9). The two cohorts showing 0% repeat have one customer each and
  are the newest — not a churn signal.
- **The East leads, but not by enough to ignore the rest.** East
  (₹862,248, 30.6%) is ahead of West (₹691,747), North (₹633,214) and
  South (₹629,137), but the bottom three regions together are more than
  two-thirds of revenue.

## Summary table

| Cut | Leader | Revenue | Share of total |
|---|---|---|---|
| Region | East | ₹862,248 | 30.6% |
| Product | Laptop | ₹1,406,226 | 49.9% |
| Product × Channel | Laptop / In-Store | ₹821,556 | 29.2% |
| Month | April 2025 | ₹429,830 | 15.3% |
| Customer | Aditi Kapoor (East) | ₹188,441 | 6.7% |
| Segment | High-value (11 customers) | ₹1,470,104 | 52.2% |

Full write-up, method, and limitations: see `README.md`. Monthly trend
chart: `monthly_revenue.png`.
