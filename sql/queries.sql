-- 1 Top 5 funds by AUM
SELECT fund_house,aum_crore
FROM fact_aum
ORDER BY aum_crore DESC
LIMIT 5;

-- 2 Average NAV per month
SELECT substr(date,1,7) AS month,
AVG(nav)
FROM fact_nav
GROUP BY month;

-- 3 Transactions by State
SELECT state,
COUNT(*) AS transactions
FROM fact_transactions
GROUP BY state;

-- 4 Funds with Expense Ratio < 1%
SELECT amfi_code,
expense_ratio_pct
FROM fact_performance
WHERE expense_ratio_pct < 1;

-- 5 Highest 5Y Returns
SELECT amfi_code,
return_5yr_pct
FROM fact_performance
ORDER BY return_5yr_pct DESC
LIMIT 5;

-- 6 Average Transaction Amount
SELECT AVG(amount_inr)
FROM fact_transactions;

-- 7 Count SIP Transactions
SELECT COUNT(*)
FROM fact_transactions
WHERE transaction_type='Sip';

-- 8 Fund Count by Category
SELECT category,
COUNT(*)
FROM dim_fund
GROUP BY category;

-- 9 Average Expense Ratio
SELECT AVG(expense_ratio_pct)
FROM fact_performance;

-- 10 Total NAV Records
SELECT COUNT(*)
FROM fact_nav;