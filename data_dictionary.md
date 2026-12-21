
# Mutual Fund Analytics – Data Dictionary

## 1. Project Overview

This project analyses mutual fund data using Python, Pandas, SQL and SQLite.

The database contains fund information, NAV history, investor transactions, scheme performance, AUM and portfolio holdings.

## 2. Cleaned Datasets

### 2.1 fund_master.csv

Contains basic information about mutual fund schemes.

| Column | Description |
|---|---|
| amfi_code | Unique AMFI scheme code |
| fund_house | Mutual fund company name |
| scheme_name | Name of the mutual fund scheme |
| category | Fund category |
| sub_category | Fund sub-category |
| plan | Direct or Regular plan |
| launch_date | Scheme launch date |
| benchmark | Benchmark index |
| expense_ratio_pct | Annual expense ratio (%) |
| exit_load_pct | Exit load (%) |
| min_sip_amount | Minimum SIP amount |
| min_lumpsum_amount | Minimum lump sum amount |
| fund_manager | Fund manager name |
| risk_category | Risk classification |
| sebi_category_code | SEBI category code |

### 2.2 nav_history.csv

Contains historical Net Asset Value data.

| Column | Description |
|---|---|
| amfi_code | Unique scheme code |
| date | NAV date |
| nav | Net Asset Value |

### 2.3 investor_transactions.csv

Contains investor transaction details.

| Column | Description |
|---|---|
| investor_id | Unique investor ID |
| transaction_date | Transaction date |
| amfi_code | Mutual fund scheme code |
| transaction_type | SIP, Lumpsum or Redemption |
| amount_inr | Transaction amount in INR |
| state | Investor state |
| city | Investor city |
| city_tier | City classification |
| age_group | Investor age group |
| gender | Investor gender |
| annual_income_lakh | Annual income in lakh |
| payment_mode | Payment method |
| kyc_status | KYC verification status |

### 2.4 scheme_performance.csv

Contains mutual fund performance metrics.

| Column | Description |
|---|---|
| amfi_code | Scheme code |
| scheme_name | Scheme name |
| fund_house | Fund company |
| category | Fund category |
| plan | Direct or Regular plan |
| return_1yr_pct | One-year return (%) |
| return_3yr_pct | Three-year return (%) |
| return_5yr_pct | Five-year return (%) |
| benchmark_3yr_pct | Benchmark three-year return |
| alpha | Excess return measure |
| beta | Market sensitivity |
| sharpe_ratio | Risk-adjusted return measure |
| sortino_ratio | Downside risk-adjusted return |
| std_dev_ann_pct | Annualised standard deviation |
| max_drawdown_pct | Maximum observed drawdown |
| aum_crore | Assets under management |
| expense_ratio_pct | Expense ratio (%) |
| morningstar_rating | Morningstar rating |
| risk_grade | Risk grade |

### 2.5 aum_by_fund_house.csv

Contains AUM details by fund house.

| Column | Description |
|---|---|
| date | Reporting date |
| fund_house | Fund company |
| aum_lakh_crore | AUM in lakh crore |
| aum_crore | AUM in crore |
| num_schemes | Number of schemes |

### 2.6 benchmark_indices.csv

Contains benchmark index information.

| Column | Description |
|---|---|
| date | Index date |
| index_name | Name of benchmark index |
| close_value | Closing index value |

### 2.7 category_inflows.csv

Contains monthly mutual fund category inflows.

| Column | Description |
|---|---|
| month | Reporting month |
| category | Mutual fund category |
| net_inflow_crore | Net inflow in crore |

### 2.8 industry_folio_count.csv

Contains mutual fund industry folio statistics.

| Column | Description |
|---|---|
| month | Reporting month |
| total_folios_crore | Total folios |
| equity_folios_crore | Equity folios |
| debt_folios_crore | Debt folios |
| hybrid_folios_crore | Hybrid folios |
| others_folios_crore | Other folios |

### 2.9 monthly_sip_inflows.csv

Contains monthly SIP industry statistics.

| Column | Description |
|---|---|
| month | Reporting month |
| sip_inflow_crore | Monthly SIP inflow |
| active_sip_accounts_crore | Active SIP accounts |
| new_sip_accounts_lakh | New SIP accounts |
| sip_aum_lakh_crore | SIP AUM |
| yoy_growth_pct | Year-on-year growth (%) |

### 2.10 portfolio_holdings.csv

Contains mutual fund portfolio stock holdings.

| Column | Description |
|---|---|
| amfi_code | Mutual fund scheme code |
| stock_symbol | Stock ticker |
| stock_name | Company name |
| sector | Industry sector |
| weight_pct | Portfolio weight (%) |
| market_value_cr | Market value in crore |
| current_price_inr | Current stock price |
| portfolio_date | Portfolio reporting date |

## 3. Database Tables

The SQLite database is named `bluestock_mf.db`.

| Table | Purpose |
|---|---|
| dim_fund | Mutual fund scheme details |
| dim_date | Date dimension |
| dim_fund_house | Fund house details |
| fact_nav | Historical NAV records |
| fact_transactions | Investor transactions |
| fact_performance | Scheme performance metrics |
| fact_aum | Fund house AUM records |
| benchmark_indices | Benchmark index data |
| category_inflows | Category-wise inflows |
| industry_folio_count | Industry folio statistics |
| monthly_sip_inflows | Monthly SIP statistics |
| portfolio_holdings | Stock portfolio holdings |

## 4. Data Cleaning Operations

The following cleaning operations were performed:

1. Converted date columns into date format.
2. Sorted NAV records by scheme and date.
3. Forward-filled missing NAV values within each scheme.
4. Removed duplicate records.
5. Removed NAV values less than or equal to zero.
6. Standardised transaction types.
7. Standardised KYC status values.
8. Removed invalid transaction amounts.
9. Converted performance metrics into numeric format.
10. Checked expense ratios against the 0.1%–2.5% range.

## 5. Database Relationships

- dim_fund connects with fact_nav through fund_key.
- dim_date connects with fact_nav through date_key.
- dim_fund connects with fact_transactions through fund_key.
- dim_date connects with fact_transactions through date_key.
- dim_fund connects with fact_performance through fund_key.
- dim_fund_house connects with fact_aum through fund_house_key.
- dim_date connects with fact_aum through date_key.

## 6. Tools and Technologies

- Python
- Pandas
- NumPy
- SQL
- SQLite
- SQLAlchemy
- Jupyter Notebook
- Git and GitHub
