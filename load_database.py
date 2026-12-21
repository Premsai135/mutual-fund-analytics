
import pandas as pd
import sqlite3
from pathlib import Path
from sqlalchemy import create_engine

# --------------------------------
# 1. DATABASE CONNECTION
# --------------------------------

DB_PATH = Path("bluestock_mf.db")
DATA_DIR = Path("data/processed")

# Remove old database and create a fresh one
if DB_PATH.exists():
    DB_PATH.unlink()

engine = create_engine("sqlite:///bluestock_mf.db")

print("Starting database creation...")

# --------------------------------
# 2. CREATE DATABASE TABLES
# --------------------------------

with open("sql/schema.sql", "r", encoding="utf-8") as file:
    schema = file.read()

with sqlite3.connect(DB_PATH) as conn:
    conn.executescript(schema)
    conn.commit()

    tables = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    ).fetchall()

    print("Tables created:", tables)

# --------------------------------
# 3. READ CLEANED DATA
# --------------------------------

funds = pd.read_csv(DATA_DIR / "fund_master.csv")
nav = pd.read_csv(DATA_DIR / "nav_history.csv")
transactions = pd.read_csv(DATA_DIR / "investor_transactions.csv")
performance = pd.read_csv(DATA_DIR / "scheme_performance.csv")
aum = pd.read_csv(DATA_DIR / "aum_by_fund_house.csv")

# --------------------------------
# 4. LOAD FUND DIMENSION
# --------------------------------

fund_columns = [
    "amfi_code",
    "scheme_name",
    "fund_house",
    "category",
    "sub_category",
    "plan",
    "launch_date",
    "benchmark",
    "expense_ratio_pct",
    "exit_load_pct",
    "risk_category"
]

funds_to_load = funds[fund_columns].copy()

funds_to_load.to_sql(
    "dim_fund",
    engine,
    if_exists="append",
    index=False
)

fund_map = pd.read_sql(
    "SELECT amfi_code, fund_key FROM dim_fund",
    engine
)

print("Fund dimension loaded:", len(fund_map))

# --------------------------------
# 5. LOAD FUND HOUSE DIMENSION
# --------------------------------

fund_houses = pd.DataFrame({
    "fund_house": funds["fund_house"].dropna().unique()
})

fund_houses.to_sql(
    "dim_fund_house",
    engine,
    if_exists="append",
    index=False
)

house_map = pd.read_sql(
    "SELECT fund_house, fund_house_key FROM dim_fund_house",
    engine
)

print("Fund house dimension loaded!")

# --------------------------------
# 6. CREATE DATE DIMENSION
# --------------------------------

date_values = pd.concat([
    pd.to_datetime(nav["date"], errors="coerce"),
    pd.to_datetime(transactions["transaction_date"], errors="coerce"),
    pd.to_datetime(aum["date"], errors="coerce")
]).dropna()

date_values = (
    date_values.dt.normalize()
    .drop_duplicates()
    .sort_values()
)

dates = pd.DataFrame({
    "full_date": date_values.dt.strftime("%Y-%m-%d")
})

date_parsed = pd.to_datetime(dates["full_date"])

dates["date_key"] = date_parsed.dt.strftime("%Y%m%d").astype(int)
dates["year"] = date_parsed.dt.year
dates["quarter"] = date_parsed.dt.quarter
dates["month"] = date_parsed.dt.month
dates["month_name"] = date_parsed.dt.month_name()
dates["day"] = date_parsed.dt.day

dates = dates[
    ["date_key", "full_date", "year", "quarter",
     "month", "month_name", "day"]
]

dates.to_sql(
    "dim_date",
    engine,
    if_exists="append",
    index=False
)

date_map = dates[["full_date", "date_key"]]

print("Date dimension loaded:", len(dates))

# --------------------------------
# 7. LOAD NAV FACT TABLE
# --------------------------------

nav["date"] = pd.to_datetime(nav["date"]).dt.strftime("%Y-%m-%d")

nav = nav.merge(fund_map, on="amfi_code", how="inner")
nav = nav.merge(
    date_map,
    left_on="date",
    right_on="full_date",
    how="inner"
)

fact_nav = nav[["fund_key", "date_key", "nav"]]

fact_nav.to_sql(
    "fact_nav",
    engine,
    if_exists="append",
    index=False
)

print("NAV records loaded:", len(fact_nav))

# --------------------------------
# 8. LOAD TRANSACTION FACT TABLE
# --------------------------------

transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"]
).dt.strftime("%Y-%m-%d")

transactions = transactions.merge(
    fund_map,
    on="amfi_code",
    how="inner"
)

transactions = transactions.merge(
    date_map,
    left_on="transaction_date",
    right_on="full_date",
    how="inner"
)

fact_transactions = transactions[
    ["investor_id", "fund_key", "date_key",
     "transaction_type", "amount_inr", "state",
     "city", "city_tier", "age_group", "gender",
     "annual_income_lakh", "payment_mode", "kyc_status"]
]

fact_transactions.to_sql(
    "fact_transactions",
    engine,
    if_exists="append",
    index=False
)

print("Transaction records loaded:", len(fact_transactions))

# --------------------------------
# 9. LOAD PERFORMANCE FACT TABLE
# --------------------------------

performance = performance.merge(
    fund_map,
    on="amfi_code",
    how="inner"
)

performance_columns = [
    "fund_key",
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
    "morningstar_rating",
    "risk_grade"
]

fact_performance = performance[performance_columns]

fact_performance.to_sql(
    "fact_performance",
    engine,
    if_exists="append",
    index=False
)

print("Performance records loaded:", len(fact_performance))

# --------------------------------
# 10. LOAD AUM FACT TABLE
# --------------------------------

aum["date"] = pd.to_datetime(aum["date"]).dt.strftime("%Y-%m-%d")

aum = aum.merge(
    house_map,
    on="fund_house",
    how="inner"
)

aum = aum.merge(
    date_map,
    left_on="date",
    right_on="full_date",
    how="inner"
)

fact_aum = aum[
    ["fund_house_key", "date_key",
     "aum_lakh_crore", "aum_crore", "num_schemes"]
]

fact_aum.to_sql(
    "fact_aum",
    engine,
    if_exists="append",
    index=False
)

print("AUM records loaded:", len(fact_aum))

# --------------------------------
# 11. LOAD OTHER DATASETS
# --------------------------------

other_files = {
    "benchmark_indices.csv": "benchmark_indices",
    "category_inflows.csv": "category_inflows",
    "industry_folio_count.csv": "industry_folio_count",
    "monthly_sip_inflows.csv": "monthly_sip_inflows",
    "portfolio_holdings.csv": "portfolio_holdings"
}

for filename, table_name in other_files.items():

    df = pd.read_csv(DATA_DIR / filename)

    df.to_sql(
        table_name,
        engine,
        if_exists="append",
        index=False
    )

    print(f"{table_name} loaded: {len(df)} rows")

# --------------------------------
# 12. VERIFY DATABASE
# --------------------------------

tables_to_check = [
    "dim_fund",
    "dim_fund_house",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum",
    "benchmark_indices",
    "category_inflows",
    "industry_folio_count",
    "monthly_sip_inflows",
    "portfolio_holdings"
]

print("\nDATABASE ROW COUNT VERIFICATION")

with engine.connect() as connection:

    for table in tables_to_check:

        count = pd.read_sql(
            f"SELECT COUNT(*) AS total FROM {table}",
            connection
        )["total"].iloc[0]

        print(f"{table}: {count} rows")

engine.dispose()

print("\nDATABASE LOADING COMPLETED!")
