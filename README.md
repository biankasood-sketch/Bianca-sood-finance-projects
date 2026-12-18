# Bianca Sood — Projects

Entry-level Consulting / Analyst · LSR '26 · Delhi NCR, India

- **Email:** biankasood@gmail.com
- **LinkedIn:** https://www.linkedin.com/in/bianca-sood
- **GitHub:** https://github.com/biankasood-sketch

Nine portfolio projects in finance, data & analytics, and automation. Each folder is a self-contained piece of analyst work: a clear business question, a documented method, key findings with real numbers from the code, limitations, and how to run it. Each folder has its own `README.md` and `INSIGHTS.md` (findings + takeaways), commented code, sample data, charts, and `requirements.txt`.

## Finance

| Project | What it does | Headline finding |
|---|---|---|
| [DCF Valuation Model](dcf-valuation/) | 5-year FCF projection, WACC, Gordon-growth terminal value, enterprise value → implied share price, WACC × growth sensitivity | Implied share price **$12.52** (EV $145.22); sensitivity $9.59–$17.78 |
| [Comparable Companies Analysis](comparable-companies-analysis/) | EV/Revenue, EV/EBITDA and P/E for 6 peers, median multiples, implied valuation range | Median **12.00x EV/EBITDA**; implied EV $336.0–390.0, midpoint $363.0 |
| [Financial Statement & Ratio Analysis](financial-statement-ratio-analysis/) | Liquidity, profitability and leverage ratios over 3 years, with a trend summary and chart | Current ratio 1.50→1.89, net margin 9.0%→11.2%, ROE 15.0%→17.6% (2023–2025) |
| [LBO Model](lbo-model/) | Entry EV, debt/equity split, interest and debt paydown, exit, IRR / MOIC, sensitivity | **MOIC 2.55x, IRR 20.6%**; sensitivity IRR 7.4%–31.5% |
| [Three-Statement Financial Model](three-statement-financial-model/) | Fully linked Income Statement, Balance Sheet and Cash Flow in Python + Excel, with balance-sheet checks | Revenue $99.0m → $143.6m, net income $10.5m → $21.9m (2023–2027E); balance sheet balances every year |

## Data & Analytics

| Project | What it does | Headline finding |
|---|---|---|
| [Python Data Analysis Dashboard](python-data-analysis-dashboard/) | pandas/matplotlib analysis of sample sales data — OpenRefine-style cleaning, revenue by region/product/channel, monthly trend, charts | Total revenue **₹1,322,678** (123 clean rows); North ₹486,446, Product B ₹750,261 |
| [SQL Business Analytics](sql-business-analytics/) | SQLite database + SQL queries — revenue by region/product, customer segmentation (CTEs), cohort/funnel and window-function analysis | Total revenue **₹2,816,346** (96 orders); East ₹862,248; 11 High / 14 Medium / 11 Low customers |
| [Web Scraping Market Research](web-scraping-market-research/) | Python scraper (requests/BeautifulSoup) with an offline sample-page fallback — company data into CSV, plus a market-research note | 8 fictional companies; Fintech 3, Clean Energy 2; median employees 90.5 |

## Automation

| Project | What it does | Headline finding |
|---|---|---|
| [Automation — Excel Reporting](automation-excel-reporting/) | Python/openpyxl script that builds a formatted Excel dashboard — pivot-style summaries, charts, conditional formatting | Total revenue 55,337; North 25,613; top salesperson Ananya Iyer (16,993) |

Run any project with:

```bash
cd <project-folder>
pip install -r requirements.txt   # LBO and SQL projects need matplotlib only for the charts — skip this step if you only want the model/query output
python3 <script>.py
```

## Technical Skills

- **Python** — pandas, NumPy, matplotlib, openpyxl
- **SQL** — SQLite, joins, window functions, CTEs
- **Advanced Excel** — pivot-style summaries, dashboards, conditional formatting
- **Power BI** · **Tableau** · **OpenRefine** · **Web Scraping** · **CRM** · **Financial Modelling** · **Git & GitHub**

## Note on data

All companies, numbers and assumptions in this repository are **illustrative / sample data** created for learning and portfolio purposes. They are not real valuations or analysis of real companies, and nothing here is investment advice.
