#!/usr/bin/env python3
"""Build the analytics database from schema.sql and run every query in queries.sql.

Standard library only (sqlite3). No third-party dependencies.

Usage:
    python3 run_queries.py

This creates (or rebuilds) analytics.db in this folder and prints the
result of each numbered query in queries.sql as a readable table.
"""

import re
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA_FILE = HERE / "schema.sql"
QUERIES_FILE = HERE / "queries.sql"
DB_FILE = HERE / "analytics.db"


def split_queries(sql_text):
    """Split a SQL script into (title, statement) pairs.

    The title comes from the '-- Query N: ...' comment line that precedes
    each statement. Statements are split on ';' -- none of the queries
    in queries.sql contain a semicolon inside a string literal.
    """
    queries = []
    current_title = None
    current_parts = []

    for chunk in sql_text.split(";"):
        # Pull any '-- Query N: ...' comment out of this chunk as its title.
        title_match = re.search(r"--\s*(Query \d+:.*)", chunk)
        if title_match:
            current_title = title_match.group(1).strip()
        statement = chunk.strip()
        # Drop full-line comments so only the SQL remains.
        statement = "\n".join(
            line for line in statement.splitlines()
            if not line.strip().startswith("--")
        ).strip()
        if statement:
            queries.append((current_title or "Query", statement))
            current_title = None
    return queries


def print_table(title, columns, rows):
    """Print one query result as a simple aligned table."""
    print(f"\n{title}")
    print("-" * len(title))
    if not rows:
        print("(no rows)")
        return

    # Column widths: widest of header / values, capped for readability.
    widths = []
    for i, col in enumerate(columns):
        width = max(len(str(col)), *(len(str(row[i])) for row in rows))
        widths.append(min(width, 30))

    header = " | ".join(str(col).ljust(widths[i]) for i, col in enumerate(columns))
    print(header)
    print("-+-".join("-" * w for w in widths))
    for row in rows:
        print(" | ".join(str(value).ljust(widths[i]) for i, value in enumerate(row)))
    print(f"({len(rows)} row(s))")


def main():
    # Rebuild the database from scratch so runs are repeatable.
    if DB_FILE.exists():
        DB_FILE.unlink()

    conn = sqlite3.connect(DB_FILE)
    try:
        conn.executescript(SCHEMA_FILE.read_text(encoding="utf-8"))
        conn.commit()

        counts = conn.execute(
            "SELECT (SELECT COUNT(*) FROM customers), "
            "(SELECT COUNT(*) FROM orders), "
            "ROUND((SELECT SUM(amount) FROM orders), 2)"
        ).fetchone()
        print(f"Database built: {DB_FILE.name}")
        print(f"Customers: {counts[0]} | Orders: {counts[1]} | "
              f"Total revenue: {counts[2]:,.2f}")

        queries = split_queries(QUERIES_FILE.read_text(encoding="utf-8"))
        print(f"\nRunning {len(queries)} queries from {QUERIES_FILE.name}...")
        for title, statement in queries:
            cursor = conn.execute(statement)
            columns = [d[0] for d in cursor.description]
            rows = cursor.fetchall()
            print_table(title, columns, rows)
    finally:
        conn.close()

    print(f"\nDone. Database saved to {DB_FILE}")


if __name__ == "__main__":
    main()
