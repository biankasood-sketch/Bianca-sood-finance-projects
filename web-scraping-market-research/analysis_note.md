# Market-Research Note — Illustrative Company Sample

**Basis: illustrative sample data only.** This note is based on the 8
fictional companies in `sample_page.html` / `companies.csv` in this
project. It is a demonstration of a scraping-to-analysis workflow, not a
description of any real market, company, or funding round. No conclusions
here should be treated as real market findings. This file serves as this
project's insights document (the role `INSIGHTS.md` plays in the other
projects).

## Business question

Which sectors and funding stages show up in a small company directory,
how big are the companies, and where are they based — and how much can
8 companies actually tell us?

## What I did

`scraper.py` parsed the 8 company blocks from the sample directory page
into `companies.csv` (name, sector, location, funding stage, employees,
founded year), then counted companies by sector and funding stage,
computed the median headcount, and found the most common location. See
`README.md` for the method and the scraping-ethics notes.

## Key findings

- **Companies:** 8, founded 2018–2024
- **Median headcount:** 90.5 employees (range 18–320)
- **Most common location:** Bengaluru, India (3 of 8)

### Which sectors dominate

Fintech leads the sample with 3 of 8 companies (Northwind Analytics,
PayBridge Systems, CloudLedger AI), followed by Clean Energy with 2
(GreenGrid Energy, SolarNest Power). HealthTech, E-commerce, and AgriTech
have 1 company each. In a real dataset this would suggest fintech is the
most active sector in the sample — but with n = 8, one or two companies
either way would change the picture completely, so this is a pattern to
test, not a finding to rely on.

### Funding-stage mix

- Series A: 3
- Seed: 2
- Series B: 2
- Pre-Seed: 1

The mix is weighted toward early-to-mid stage (6 of 8 at Seed or Series
A), with the two Series B companies also the two largest employers
(PayBridge Systems, 320; MediLoop Health, 210). That headcount gap is
consistent with later-stage companies having scaled teams — again, a
hypothesis to check on real data, not a proven relationship.

### Geography

Bengaluru accounts for 3 companies, Pune for 2, and Mumbai, Gurugram,
and Hyderabad for 1 each. The Bengaluru tilt is driven entirely by the
fintech companies (2 of the 3 Bengaluru entries are fintech), so sector
and location are confounded in this small sample.

| Cut | Leader | Count / value |
|---|---|---|
| Sector | Fintech | 3 of 8 |
| Funding stage | Series A | 3 of 8 |
| Location | Bengaluru, India | 3 of 8 |
| Median employees | — | 90.5 (range 18–320) |
| Founded | — | 2018–2024 |

## Limitations

- **n = 8.** Every share in this note is one company away from looking
  different.
- **The sample is invented.** No conclusion transfers to any real market.
- **Directory data is self-reported and often stale** — funding stage and
  headcount are claims, not verified facts.
- **Coverage bias is unknown** — a directory may over-represent funded,
  urban, tech companies and miss bootstrapped or non-metro ones.
- **No time dimension** — there is no record of when rounds closed or
  how headcount changed.

## What a researcher would check next

1. **Scale up the sample** — scrape a larger, defined universe (e.g. all
   companies in a directory meeting stated criteria) so sector and stage
   shares are not driven by a handful of entries.
2. **Verify the fields** — cross-check funding stage and headcount
   against a second source (company filings, LinkedIn, funding
   databases), since directory listings are often stale or self-reported.
3. **Add a time dimension** — track when funding rounds closed and how
   headcount changed, to separate growing companies from ones that have
   stalled since their last round.
4. **Segment properly** — compare headcount and stage *within* each
   sector rather than across the whole sample, and control for founding
   year (the oldest companies here are also the largest).
5. **Check the source's coverage bias** — a directory may over-represent
   funded, urban, tech companies and miss bootstrapped or non-metro ones.

## How to run it

```bash
pip install -r requirements.txt
python3 scraper.py
```

Re-running regenerates `companies.csv` and reprints the summary above.
Full project write-up: see `README.md`.

## Skills used

Python, `requests`, BeautifulSoup, structuring scraped data into CSV,
descriptive analysis, and writing a market note that states its own
limits.

## Why this matters for consulting / analytics

Market maps and competitor screenings start with gathering messy public
data into a structured table. The scraping is the easy part — the
judgement is in knowing that 8 companies cannot support a market
conclusion, and saying so in the note instead of dressing the sample up
as a finding.
