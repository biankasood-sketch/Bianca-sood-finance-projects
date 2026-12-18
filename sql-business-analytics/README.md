# SQL Business Analytics

A SQLite database and a set of SQL queries that answer common business
questions about sales: where revenue comes from, which products and
channels perform best, who the most valuable customers are, and how
customers behave over time.

> **All data is fictional and illustrative, created for this portfolio
> project.** No real customers, orders, or employment records are used.

## Business question

For a (fictional) retailer with 36 customers and 96 orders in 2025:

1. Which regions, products, and channels bring in the most revenue?
2. Who are the most valuable customers, and how concentrated is revenue?
3. How does revenue move across the year, and do customers come back?

## What I did

1. **Designed the schema** (`schema.sql`): two tables, `customers` and
   `orders`, linked by `customer_id` (foreign key). Customers carry a
   region and a segment (Consumer / Corporate / Small Business); orders
   carry a product, channel, amount, and date. The schema loads the
   illustrative sample data: **36 customers, 96 orders**, 4 regions, 3
   products (Laptop, Smartphone, Tablet), 2 channels (Online, In-Store),
   order dates January–December 2025.
2. **Wrote 7 numbered, commented analytical queries** (`queries.sql`),
   each answering one business question — see "The queries, in plain
   English" below.
3. **Built a runner** (`run_queries.py`, standard library `sqlite3`):
   it rebuilds `analytics.db` from scratch on every run so results are
   repeatable, runs each query, prints the results as readable tables,
   and saves a monthly-revenue trend chart (`monthly_revenue.png`) from
   Query 5's output.

## Key findings

All figures are from the sample data (96 orders, 2025).

- **Total revenue: ₹2,816,346 across 96 orders** — an average order
  value of about ₹29,337.
- **East is the top region — ₹862,248 (30.6% of revenue, 28 orders)**,
  followed by West (₹691,747), North (₹633,214) and South (₹629,137).
  The gap between the top and bottom region is about ₹233,000, but no
  region is negligible.
- **Laptops are half the business — ₹1,406,226 (49.9% of revenue).**
  Smartphones add ₹905,971 and Tablets ₹504,149. The strongest
  product–channel pair is Laptop / In-Store (₹821,556, 17 orders) — the
  most expensive product sells best in person, while the cheaper
  products lean Online.
- **Revenue is concentrated in a small group of customers.** The top
  customer, Aditi Kapoor (East), spent ₹188,441 across 5 orders.
  Segmenting by lifetime spend (High ≥ ₹100,000; Medium ≥ ₹50,000; Low
  below that): **11 High-value customers drive ₹1,470,104 — 52.2% of all
  revenue** — vs 14 Medium (₹1,005,159) and 11 Low (₹341,083).
- **April 2025 was the best month — ₹429,830 across 14 orders (15.3%
  of the year's revenue)**; August was the weakest (₹121,657, 4 orders).
  Revenue is lumpy month to month rather than smooth — see
  `monthly_revenue.png`.
- **Customers mostly come back.** 30 of the 36 customers (83.3%) placed
  more than one order. The April 2025 cohort repeated at 100% (9 of 9),
  and February's at 88.9% (8 of 9). The two most recent cohorts in the
  data (September and December, 1 customer each) had not repeated yet —
  which is expected for new customers, not a churn signal.

| Cut | Leader | Revenue | Share |
|---|---|---|---|
| Region | East | ₹862,248 | 30.6% |
| Product | Laptop | ₹1,406,226 | 49.9% |
| Product × Channel | Laptop / In-Store | ₹821,556 | 29.2% |
| Month | April 2025 | ₹429,830 | 15.3% |
| Customer | Aditi Kapoor (East) | ₹188,441 | 6.7% |

## Limitations

- **Sample data, one year, 96 orders.** With this few orders, one or
  two large purchases move the monthly totals a lot — the April peak
  could be a handful of laptop orders, not a seasonal pattern.
- **Segmentation thresholds are my choice, not a business rule.** High
  ≥ ₹100,000 / Medium ≥ ₹50,000 is a round-number cut; different
  thresholds would put different customers in each tier.
- **No cost, margin, or discount data.** The analysis is revenue-only;
  it cannot say which product or channel is most profitable.
- **Cohort rates are noisy for small cohorts.** Several cohorts have
  1–3 customers, so a 0% or 100% repeat rate for one of them means
  almost nothing on its own.
- **No returns, cancellations, or refunds** are modelled — every order
  counts at full amount.

## What I'd do next

1. **Add margin data** and re-rank products, channels, and customers by
   gross profit instead of revenue.
2. **Test the April peak** against a second year of data before calling
   it seasonality.
3. **Replace fixed spend tiers with data-driven ones** (e.g. quartiles,
   or an RFM model using recency and frequency as well as spend).
4. **Analyse repeat behaviour properly** — time to second order, and
   whether early repeaters stay valuable, instead of a single
   repeat-rate percentage per cohort.
5. **Check the Laptop / In-Store story** — is it the product, the
   channel, or the customers in that channel who buy laptops?

## How to run

```bash
pip install -r requirements.txt
python3 run_queries.py
```

This rebuilds `analytics.db` from `schema.sql`, prints all query results,
and saves `monthly_revenue.png`. No third-party packages are needed for
the SQL itself — matplotlib is only used for the chart.

To run the queries directly in SQLite instead:

```bash
sqlite3 analytics.db < schema.sql
sqlite3 analytics.db < queries.sql
```

## Files in this folder

| File | What it is |
|---|---|
| `schema.sql` | Table definitions + sample data (36 customers, 96 orders) |
| `queries.sql` | 7 numbered, commented analytical queries |
| `run_queries.py` | Rebuilds the DB, runs the queries, prints tables, saves the chart |
| `analytics.db` | Generated SQLite database (rebuilt on every run) |
| `monthly_revenue.png` | Monthly revenue trend chart, from Query 5's output |
| `INSIGHTS.md` | Short takeaways from the analysis |
| `requirements.txt` | `matplotlib` (chart only; SQL uses the standard library) |

## The queries, in plain English

1. **Total revenue by region** — Adds up sales and counts orders for
   each region, ranked highest first, to show which part of the business
   brings in the most money.
2. **Revenue by product and channel** — Breaks sales down by product
   and by Online vs In-Store, with average order value, so the
   strongest product-channel combinations stand out.
3. **Top 10 customers by spend** — Ranks customers by lifetime spend,
   with their region, segment and order count — the customer list a
   sales team would prioritise.
4. **Customer segmentation by total spend** — First totals each
   customer's spend in a CTE, then sorts customers into tiers with a
   `CASE` expression (High ≥ ₹100,000; Medium ≥ ₹50,000; Low below
   that) and counts customers and revenue per tier. In this data:
   11 High, 14 Medium, 11 Low.
5. **Monthly revenue trend** — Revenue, order count and average order
   value for each month of 2025, showing seasonality across the year.
6. **Cohort analysis — first-order month and repeat-purchase rate** —
   Groups customers by the month of their first order (their cohort),
   then measures how many in each cohort came back for a second order.
   This is the repeat-purchase / retention view of the business.
7. **Monthly revenue with running total (window function)** — The
   monthly trend again, plus a cumulative running total using
   `SUM() OVER (ORDER BY month)` and each month's share of annual
   revenue using `SUM() OVER ()`.

## Skills used

- SQL: `SELECT`, `JOIN`, `GROUP BY`, `ORDER BY`, aggregation
  (`SUM`, `COUNT`, `AVG`), `CASE` expressions
- SQLite: schema design, foreign keys, date handling with `strftime`
- CTEs (Common Table Expressions) for staged, readable analysis
- Window functions: running totals with `SUM() OVER (...)`
- Cohort / funnel analysis: first-order cohorts and repeat-purchase rate
- Python (standard library + matplotlib): building a SQLite database
  with `sqlite3`, running a SQL script, printing results as formatted
  tables, and charting one query's output

## Why this matters for consulting / analytics

Most consulting analysis starts exactly here: a relational extract, a
set of questions, and SQL that turns rows into a story — where the money
is, who the valuable customers are, and whether they come back. The
queries are written to be read by a non-technical stakeholder, and the
limitations are stated alongside the findings rather than buried.
