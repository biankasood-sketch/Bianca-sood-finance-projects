#!/usr/bin/env python3
"""
Web Scraping + Market Research — Bianca Sood
----------------------------------------------
Scrapes a company directory page and turns it into a small
market-research dataset (companies.csv) plus a printed summary.

Behaviour
---------
* If --url is given, it tries to fetch that URL with requests.
* If no URL is given, the fetch fails, or the page has no
  company blocks, it ALWAYS falls back to parsing the local
  sample_page.html, so the script runs offline with no network.
* No real website is scraped by default. The sample page contains
  8 fictional companies, clearly labelled SAMPLE / illustrative.

Usage
-----
    pip install -r requirements.txt
    python3 scraper.py
    python3 scraper.py --url https://example.com/companies
"""

import argparse
import csv
import statistics
from collections import Counter
from pathlib import Path

import requests
from bs4 import BeautifulSoup

BASE_DIR = Path(__file__).resolve().parent
SAMPLE_PAGE = BASE_DIR / "sample_page.html"
OUTPUT_CSV = BASE_DIR / "companies.csv"

FIELDS = ["name", "sector", "location", "funding_stage", "employees", "founded"]


def parse_companies(html: str) -> list[dict]:
    """Parse <div class="company"> blocks into a list of dicts."""
    soup = BeautifulSoup(html, "html.parser")
    companies = []
    for block in soup.select("div.company"):
        def text(cls: str) -> str:
            el = block.select_one(f".{cls}")
            return el.get_text(strip=True) if el else ""

        try:
            employees = int(text("employees"))
        except ValueError:
            employees = 0
        try:
            founded = int(text("founded"))
        except ValueError:
            founded = 0

        companies.append({
            "name": text("name"),
            "sector": text("sector"),
            "location": text("location"),
            "funding_stage": text("funding_stage"),
            "employees": employees,
            "founded": founded,
        })
    return companies


def load_html(url: str | None) -> tuple[str, str]:
    """Return (html, source_description), falling back to the sample page."""
    if url:
        try:
            response = requests.get(url, timeout=10,
                                    headers={"User-Agent": "bianca-sood-portfolio-scraper/1.0"})
            response.raise_for_status()
            companies = parse_companies(response.text)
            if companies:
                return response.text, f"live URL: {url}"
            print(f"Note: {url} returned no company blocks; "
                  "falling back to local sample page.")
        except requests.RequestException as exc:
            print(f"Note: could not fetch {url} ({exc}); "
                  "falling back to local sample page.")
    return SAMPLE_PAGE.read_text(encoding="utf-8"), f"local sample page: {SAMPLE_PAGE.name}"


def write_csv(companies: list[dict]) -> None:
    with OUTPUT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(companies)


def print_analysis(companies: list[dict]) -> None:
    print(f"\nCompanies scraped: {len(companies)}")
    print("\nCount by sector:")
    for sector, count in Counter(c["sector"] for c in companies).most_common():
        print(f"  {sector}: {count}")
    print("\nCount by funding stage:")
    for stage, count in Counter(c["funding_stage"] for c in companies).most_common():
        print(f"  {stage}: {count}")
    employees = [c["employees"] for c in companies if c["employees"] > 0]
    if employees:
        print(f"\nMedian employees: {statistics.median(employees):g}")
    locations = Counter(c["location"] for c in companies)
    if locations:
        top_location, top_count = locations.most_common(1)[0]
        print(f"Most common location: {top_location} ({top_count} companies)")


def main() -> int:
    parser = argparse.ArgumentParser(description="Scrape a company directory into companies.csv")
    parser.add_argument("--url", default=None,
                        help="Optional URL to scrape; falls back to sample_page.html offline")
    args = parser.parse_args()

    html, source = load_html(args.url)
    companies = parse_companies(html)
    if not companies:
        print("Error: no companies found in the sample page either.")
        return 1

    write_csv(companies)
    print(f"Source: {source}")
    print(f"Wrote {len(companies)} companies to {OUTPUT_CSV.name}")
    print_analysis(companies)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
