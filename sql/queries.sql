
-- ==========================================
-- 1. TOP 5 FUNDS BY AUM
-- ==========================================

SELECT
    f.scheme_name,
    f.fund_house,
    p.aum_crore
FROM fact_performance p
JOIN dim_fund f ON p.fund_key = f.fund_key
ORDER BY p.aum_crore DESC
LIMIT 5;


-- ==========================================
-- 2. AVERAGE NAV PER MONTH
-- ==========================================

SELECT
    strftime('%Y-%m', d.full_date) AS month,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_date d ON n.date_key = d.date_key
GROUP BY month
ORDER BY month;


-- ==========================================
-- 3. SIP INFLOW YEAR-ON-YEAR GROWTH
-- ==========================================

SELECT
    current.month,
    current.sip_inflow_crore AS current_inflow,
    previous.sip_inflow_crore AS previous_year_inflow,
    ROUND(
        (current.sip_inflow_crore -
         previous.sip_inflow_crore) * 100.0 /
         NULLIF(previous.sip_inflow_crore, 0), 2
    ) AS calculated_yoy_growth_pct
FROM monthly_sip_inflows current
JOIN monthly_sip_inflows previous
    ON date(previous.month, '+1 year') = date(current.month)
ORDER BY current.month;


-- ==========================================
-- 4. TRANSACTIONS BY STATE
-- ==========================================

SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;


-- ==========================================
-- 5. FUNDS WITH EXPENSE RATIO BELOW 1%
-- ==========================================

SELECT
    f.scheme_name,
    f.fund_house,
    p.expense_ratio_pct
FROM fact_performance p
JOIN dim_fund f ON p.fund_key = f.fund_key
WHERE p.expense_ratio_pct < 1
ORDER BY p.expense_ratio_pct ASC;


-- ==========================================
-- 6. TRANSACTIONS BY TYPE
-- ==========================================

SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount DESC;


-- ==========================================
-- 7. TOP 10 FUNDS BY 3-YEAR RETURNS
-- ==========================================

SELECT
    f.scheme_name,
    f.fund_house,
    p.return_3yr_pct
FROM fact_performance p
JOIN dim_fund f ON p.fund_key = f.fund_key
ORDER BY p.return_3yr_pct DESC
LIMIT 10;


-- ==========================================
-- 8. CATEGORY-WISE MONTHLY INFLOWS
-- ==========================================

SELECT
    month,
    category,
    net_inflow_crore
FROM category_inflows
ORDER BY month, net_inflow_crore DESC;


-- ==========================================
-- 9. SECTOR-WISE PORTFOLIO HOLDINGS
-- ==========================================

SELECT
    sector,
    COUNT(*) AS number_of_holdings,
    ROUND(AVG(weight_pct), 2) AS average_weight_pct,
    ROUND(SUM(market_value_cr), 2) AS total_market_value_cr
FROM portfolio_holdings
GROUP BY sector
ORDER BY total_market_value_cr DESC;


-- ==========================================
-- 10. AUM BY FUND HOUSE
-- ==========================================

SELECT
    h.fund_house,
    d.full_date,
    a.aum_crore,
    a.num_schemes
FROM fact_aum a
JOIN dim_fund_house h
    ON a.fund_house_key = h.fund_house_key
JOIN dim_date d
    ON a.date_key = d.date_key
WHERE d.full_date = (
    SELECT MAX(d2.full_date)
    FROM fact_aum a2
    JOIN dim_date d2
        ON a2.date_key = d2.date_key
)
ORDER BY a.aum_crore DESC;
