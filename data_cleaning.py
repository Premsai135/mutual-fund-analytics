
import pandas as pd
from pathlib import Path

# Define folders
RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")

# Create processed folder if it does not exist
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def save_cleaned(df, filename):
    """Save cleaned dataset as CSV."""
    output_path = PROCESSED_DIR / filename
    df.to_csv(output_path, index=False)
    print(f"Saved: {filename} | Rows: {len(df)}")


# 1. Clean Fund Master
funds = pd.read_csv(RAW_DIR / "fund_master.csv")

funds["launch_date"] = pd.to_datetime(
    funds["launch_date"], errors="coerce"
)

funds = funds.drop_duplicates()
save_cleaned(funds, "fund_master.csv")


# 2. Clean NAV History
nav = pd.read_csv(RAW_DIR / "_nav_history.csv")

nav["date"] = pd.to_datetime(nav["date"], errors="coerce")
nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")

nav = nav.dropna(subset=["amfi_code", "date"])
nav = nav.sort_values(["amfi_code", "date"])

# Fill missing NAV values within each scheme
nav["nav"] = nav.groupby("amfi_code")["nav"].ffill()

nav = nav.drop_duplicates(subset=["amfi_code", "date"])
nav = nav[nav["nav"] > 0]

save_cleaned(nav, "nav_history.csv")


# 3. Clean Investor Transactions
transactions = pd.read_csv(RAW_DIR / "investor_transactions.csv")

transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"], errors="coerce"
)

transactions["amount_inr"] = pd.to_numeric(
    transactions["amount_inr"], errors="coerce"
)

transactions["transaction_type"] = (
    transactions["transaction_type"].astype(str).str.strip().str.title()
)

transactions["kyc_status"] = (
    transactions["kyc_status"].astype(str).str.strip().str.title()
)

transactions = transactions.dropna(
    subset=["transaction_date", "amount_inr"]
)

transactions = transactions[transactions["amount_inr"] > 0]

transactions = transactions[
    transactions["transaction_type"].isin(
        ["Sip", "Lumpsum", "Redemption"]
    )
]

transactions = transactions[
    transactions["kyc_status"].isin(["Verified", "Pending"])
]

save_cleaned(transactions, "investor_transactions.csv")


# 4. Clean Scheme Performance
performance = pd.read_csv(RAW_DIR / "scheme_performance.csv")

numeric_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct",
]

for column in numeric_columns:
    performance[column] = pd.to_numeric(
        performance[column], errors="coerce"
    )

# Flag expense ratios outside the required range
performance["expense_ratio_flag"] = (
    (performance["expense_ratio_pct"] < 0.1) |
    (performance["expense_ratio_pct"] > 2.5)
)

performance = performance.drop_duplicates()
save_cleaned(performance, "scheme_performance.csv")


# 5. Clean AUM by Fund House
aum = pd.read_csv(RAW_DIR / "aum_by_fund_house.csv")
aum["date"] = pd.to_datetime(aum["date"], errors="coerce")
aum = aum.drop_duplicates()
save_cleaned(aum, "aum_by_fund_house.csv")


# 6. Clean Benchmark Indices
benchmark = pd.read_csv(RAW_DIR / "benchmark_indices.csv")
benchmark["date"] = pd.to_datetime(benchmark["date"], errors="coerce")
benchmark["close_value"] = pd.to_numeric(
    benchmark["close_value"], errors="coerce"
)
benchmark = benchmark.drop_duplicates()
save_cleaned(benchmark, "benchmark_indices.csv")


# 7. Clean Category Inflows
category = pd.read_csv(RAW_DIR / "category_inflows.csv")
category["month"] = pd.to_datetime(category["month"], errors="coerce")
category = category.drop_duplicates()
save_cleaned(category, "category_inflows.csv")


# 8. Clean Industry Folio Count
folios = pd.read_csv(RAW_DIR / "industry_folio_count.csv")
folios["month"] = pd.to_datetime(folios["month"], errors="coerce")
folios = folios.drop_duplicates()
save_cleaned(folios, "industry_folio_count.csv")


# 9. Clean Monthly SIP Inflows
sip = pd.read_csv(RAW_DIR / "monthly_sip_inflows.csv")
sip["month"] = pd.to_datetime(sip["month"], errors="coerce")
sip = sip.drop_duplicates()
save_cleaned(sip, "monthly_sip_inflows.csv")


# 10. Clean Portfolio Holdings
portfolio = pd.read_csv(RAW_DIR / "portfolio_holdings.csv")
portfolio["portfolio_date"] = pd.to_datetime(
    portfolio["portfolio_date"], errors="coerce"
)
portfolio = portfolio.drop_duplicates()
save_cleaned(portfolio, "portfolio_holdings.csv")


print("\nAll 10 datasets cleaned successfully!")
