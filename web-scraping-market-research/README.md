# Web Scraping + Market Research

A Python web scraper that collects a small company directory and turns it
into a structured dataset (`companies.csv`) plus a short summary analysis —
the first step of a market-research workflow: gather, structure, then
analyse.

> **All data is illustrative sample data for fictional companies.**
> Nothing here describes a real company, market, or funding round.

## Business question

A researcher wants a first cut at a market map: which sectors and funding
stages are represented in a company directory, how big are the companies,
and where are they based?

## What I did

`scraper.py` fetches a company directory page with `requests`, parses it
with BeautifulSoup, and writes the results to `companies.csv`, then prints
a short descriptive analysis.

Step by step:

1. **Fetch** — if a `--url` is given, fetch it once (10-second timeout,
   identifying User-Agent). If no URL is given, the fetch fails, or the
   page has no company blocks, fall back to the local
   `sample_page.html`.
2. **Parse** — extract each `<div class="company">` block into a record:
   name, sector, location, funding stage, employees, founded year.
   Non-numeric `employees` / `founded` values become 0 rather than
   crashing the run.
3. **Write** — save the records to `companies.csv`.
4. **Analyse** — count companies by sector and by funding stage, compute
   the median headcount (using only rows with employees > 0), and find
   the most common location.
5. **Write up** — `analysis_note.md` is the one-page market-research
   note based on the sample: it serves as this project's insights
   document, with the same structure as the other projects'
   `INSIGHTS.md` files.

## Key findings

From the 8 fictional companies in the sample:

- **Fintech leads the sample with 3 of 8 companies** (Northwind
  Analytics, PayBridge Systems, CloudLedger AI), followed by Clean
  Energy with 2 (GreenGrid Energy, SolarNest Power). HealthTech,
  E-commerce, and AgriTech have 1 each.
- **The funding mix is early-to-mid stage:** Series A 3, Seed 2,
  Series B 2, Pre-Seed 1 — 6 of 8 companies at Seed or Series A.
- **Median headcount is 90.5 employees** (range 18–320). The two Series
  B companies are also the two largest employers (PayBridge Systems,
  320; MediLoop Health, 210).
- **Bengaluru is the most common location (3 of 8)**, followed by Pune
  (2), with Mumbai, Gurugram, and Hyderabad at 1 each. The Bengaluru
  tilt is driven entirely by fintech (2 of the 3 Bengaluru entries are
  fintech), so sector and location are confounded in this small sample.

| Cut | Leader | Count / value |
|---|---|---|
| Sector | Fintech | 3 of 8 |
| Funding stage | Series A | 3 of 8 |
| Location | Bengaluru, India | 3 of 8 |
| Median employees | — | 90.5 (range 18–320) |
| Founded | — | 2018–2024 |

See `analysis_note.md` for the full discussion.

## Limitations

- **n = 8.** One or two companies either way would change every share in
  this note. Nothing here is a market finding — it is a demonstration of
  the workflow.
- **The sample is invented.** The companies, sectors, stages, and
  headcounts are fictional, so no conclusion transfers to any real
  market.
- **Directory data is self-reported and often stale.** Funding stage and
  headcount in a listing are claims, not verified facts.
- **Coverage bias is unknown.** A directory may over-represent funded,
  urban, tech companies and miss bootstrapped or non-metro ones.
- **No time dimension.** There is no record of when rounds closed or how
  headcount changed, so growth cannot be separated from size.

## What I'd do next

1. **Scale up the sample** — scrape a larger, defined universe (e.g. all
   companies in a directory meeting stated criteria) so sector and stage
   shares are not driven by a handful of entries.
2. **Verify the fields** — cross-check funding stage and headcount
   against a second source (company filings, LinkedIn, funding
   databases).
3. **Add a time dimension** — track when funding rounds closed and how
   headcount changed, to separate growing companies from ones that have
   stalled since their last round.
4. **Segment properly** — compare headcount and stage *within* each
   sector rather than across the whole sample, and control for founding
   year (the oldest companies here are also the largest).
5. **Check the source's coverage bias** — state who the directory
   includes and who it misses before drawing conclusions.

## How to run

```bash
pip install -r requirements.txt
python3 scraper.py
```

To try a live page instead (optional — the script falls back to the
sample page if the fetch fails or finds no company blocks):

```bash
python3 scraper.py --url https://example.com/companies
```

Sample output:

```
Companies scraped: 8

Count by sector:
  Fintech: 3
  Clean Energy: 2
  HealthTech: 1
  E-commerce: 1
  AgriTech: 1

Count by funding stage:
  Series A: 3
  Seed: 2
  Series B: 2
  Pre-Seed: 1

Median employees: 90.5
Most common location: Bengaluru, India (3 companies)
```

## Files in this folder

| File | Purpose |
|---|---|
| `scraper.py` | The scraper + analysis (requests + BeautifulSoup) |
| `sample_page.html` | Fictional sample directory — 8 invented companies, clearly labelled SAMPLE |
| `companies.csv` | Output dataset generated by running the scraper |
| `analysis_note.md` | One-page market-research note / insights document for this project |
| `requirements.txt` | `requests`, `beautifulsoup4` |

## Respectful scraping

- Check a site's `robots.txt` and terms of use before scraping it, and
  only scrape public data you are allowed to use.
- Rate-limit requests, identify your scraper with a clear User-Agent,
  and never scrape behind a login or paywall, or personal data.
- This project is designed to be safe by default: it uses a local,
  fictional sample page, so it runs offline and scrapes no real site.

## Skills used

- Python, `requests`, BeautifulSoup — fetching and parsing HTML
- Structuring unstructured data into a clean CSV dataset
- Descriptive analysis: counts, medians, most-common values
- Market-research write-up: stating what a small sample can and cannot
  support
- Responsible scraping: `robots.txt`, User-Agent, rate limits, no
  logins or personal data

## Why this matters for consulting / analytics

Market maps, competitor lists, and company screenings all start with
gathering messy public data and turning it into a structured table. The
scraping is the easy part — the judgement is in knowing the sample is too
small to conclude anything, and saying so in the note instead of dressing
up 8 fictional companies as a market finding.
