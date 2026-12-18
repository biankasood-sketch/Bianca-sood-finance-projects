"""
Sales Data Analysis Dashboard
==============================
Loads a sample sales dataset (sales_data.csv), cleans it, analyses it and
saves three charts to charts/.

Cleaning steps (OpenRefine-style workflow, documented inline):
    1. Strip leading/trailing whitespace from text columns.
    2. Standardise casing (e.g. "product a" / "PRODUCT B" -> "Product A" / "Product B").
    3. Drop exact duplicate rows.
    4. Drop rows with blank region.
    5. Drop rows with negative or zero units.
    6. Parse the date column to datetime.
    7. Recompute revenue = units * unit_price (never trust a derived column).

Analysis:
    - total revenue
    - revenue by region
    - revenue by product
    - revenue by channel
    - monthly revenue trend
    - top product-region combination

Run:  python3 analysis.py
"""

import os

import matplotlib

matplotlib.use("Agg")  # headless backend — no display needed
import matplotlib.pyplot as plt
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "sales_data.csv")
CHARTS_DIR = os.path.join(BASE_DIR, "charts")
os.makedirs(CHARTS_DIR, exist_ok=True)

# ---------------------------------------------------------------- load
df = pd.read_csv(DATA_PATH)
print(f"Loaded {len(df)} rows from sales_data.csv")

# ------------------------------------------------------------- cleaning
# 1. Strip whitespace from text columns
for col in ["region", "product", "channel"]:
    df[col] = df[col].astype(str).str.strip()

# 2. Standardise casing: title case for region/product/channel
for col in ["region", "product", "channel"]:
    df[col] = df[col].str.title()

# 3. Drop exact duplicate rows
n_before = len(df)
df = df.drop_duplicates()
print(f"Dropped {n_before - len(df)} duplicate row(s)")

# 4. Drop rows with a blank region ("nan" appears because blank reads as NaN)
df["region"] = df["region"].replace({"Nan": pd.NA, "": pd.NA})
n_before = len(df)
df = df.dropna(subset=["region"])
print(f"Dropped {n_before - len(df)} row(s) with blank region")

# 5. Drop rows with negative or zero units
n_before = len(df)
df = df[df["units"] > 0]
print(f"Dropped {n_before - len(df)} row(s) with negative/zero units")

# 6. Parse dates
df["date"] = pd.to_datetime(df["date"])

# 7. Recompute revenue instead of trusting the file's derived column
df["revenue"] = df["units"] * df["unit_price"]

print(f"Clean dataset: {len(df)} rows\n")

# ------------------------------------------------------------ analysis
total_revenue = df["revenue"].sum()
by_region = df.groupby("region")["revenue"].sum().sort_values(ascending=False)
by_product = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
by_channel = df.groupby("channel")["revenue"].sum().sort_values(ascending=False)
monthly = df.groupby(df["date"].dt.to_period("M"))["revenue"].sum()
monthly.index = monthly.index.to_timestamp()
top_combo = (
    df.groupby(["product", "region"])["revenue"].sum().sort_values(ascending=False)
)

# -------------------------------------------------------------- charts
plt.style.use("ggplot")

# 1. Revenue by region
fig, ax = plt.subplots(figsize=(8, 5))
by_region.plot(kind="bar", ax=ax, color="#2f6f9f")
ax.set_title("Revenue by Region")
ax.set_ylabel("Revenue (INR)")
ax.set_xlabel("Region")
fig.tight_layout()
fig.savefig(os.path.join(CHARTS_DIR, "revenue_by_region.png"))
plt.close(fig)

# 2. Monthly trend
fig, ax = plt.subplots(figsize=(8, 5))
monthly.plot(kind="line", marker="o", ax=ax, color="#2f6f9f")
ax.set_title("Monthly Revenue Trend")
ax.set_ylabel("Revenue (INR)")
ax.set_xlabel("Month")
fig.tight_layout()
fig.savefig(os.path.join(CHARTS_DIR, "monthly_trend.png"))
plt.close(fig)

# 3. Revenue by product
fig, ax = plt.subplots(figsize=(8, 5))
by_product.plot(kind="bar", ax=ax, color="#4c9f70")
ax.set_title("Revenue by Product")
ax.set_ylabel("Revenue (INR)")
ax.set_xlabel("Product")
fig.tight_layout()
fig.savefig(os.path.join(CHARTS_DIR, "revenue_by_product.png"))
plt.close(fig)

# ------------------------------------------------------------- summary
print("=== Insights summary ===")
print(f"Total revenue: INR {total_revenue:,.0f}")
print(f"Top region: {by_region.index[0]} (INR {by_region.iloc[0]:,.0f}, "
      f"{by_region.iloc[0] / total_revenue:.1%} of total)")
print(f"Top product: {by_product.index[0]} (INR {by_product.iloc[0]:,.0f}, "
      f"{by_product.iloc[0] / total_revenue:.1%} of total)")
print(f"Top channel: {by_channel.index[0]} (INR {by_channel.iloc[0]:,.0f}, "
      f"{by_channel.iloc[0] / total_revenue:.1%} of total)")
print(f"Best month: {monthly.idxmax().strftime('%B %Y')} "
      f"(INR {monthly.max():,.0f})")
print(f"Top product-region combo: {top_combo.index[0][0]} in "
      f"{top_combo.index[0][1]} (INR {top_combo.iloc[0]:,.0f})")
print("\nRevenue by region:")
print(by_region.to_string())
print("\nRevenue by product:")
print(by_product.to_string())
print("\nRevenue by channel:")
print(by_channel.to_string())
print("\nMonthly revenue:")
print(monthly.to_string())
print("\nCharts saved to charts/")
