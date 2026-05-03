-- ================================================================
-- FILE: sql/analysis_queries.sql
-- Run these in MySQL Workbench AFTER loading data (step4)
-- These same queries power your Power BI dashboard
-- ================================================================

USE finance_db;

-- ── Query 1: Total Spending by Category ───────────────────────
-- Use in Power BI: Bar chart / Donut chart
SELECT
    category,
    SUM(amount)                            AS total_spent,
    ROUND(COUNT(*), 0)                     AS num_transactions,
    ROUND(AVG(amount), 2)                  AS avg_transaction
FROM transactions
WHERE type = 'Expense'
GROUP BY category
ORDER BY total_spent DESC;


-- ── Query 2: Monthly Income vs Expense ────────────────────────
-- Use in Power BI: Clustered Bar / Line chart
SELECT
    month,
    month_name,
    SUM(CASE WHEN type = 'Income'  THEN amount ELSE 0 END) AS total_income,
    SUM(CASE WHEN type = 'Expense' THEN amount ELSE 0 END) AS total_expense,
    SUM(CASE WHEN type = 'Income'  THEN amount ELSE 0 END) -
    SUM(CASE WHEN type = 'Expense' THEN amount ELSE 0 END) AS net_savings
FROM transactions
GROUP BY month, month_name
ORDER BY month;


-- ── Query 3: Monthly Savings Summary ──────────────────────────
-- Use in Power BI: KPI cards, line chart
SELECT
    month,
    month_name,
    SUM(CASE WHEN type = 'Income'  THEN amount ELSE 0 END) AS income,
    SUM(CASE WHEN type = 'Expense' THEN amount ELSE 0 END) AS expense,
    SUM(CASE WHEN type = 'Income'  THEN amount ELSE 0 END) -
    SUM(CASE WHEN type = 'Expense' THEN amount ELSE 0 END) AS savings,
    ROUND(
        (SUM(CASE WHEN type = 'Income'  THEN amount ELSE 0 END) -
         SUM(CASE WHEN type = 'Expense' THEN amount ELSE 0 END)) /
        NULLIF(SUM(CASE WHEN type = 'Income' THEN amount ELSE 0 END), 0) * 100,
    2) AS savings_pct
FROM transactions
GROUP BY month, month_name
ORDER BY month;


-- ── Query 4: Top 5 Highest Spending Months ────────────────────
SELECT
    month_name,
    SUM(amount) AS total_expense
FROM transactions
WHERE type = 'Expense'
GROUP BY month, month_name
ORDER BY total_expense DESC
LIMIT 5;


-- ── Query 5: Spending by Payment Mode ─────────────────────────
-- Use in Power BI: Pie chart / Donut
SELECT
    payment_mode,
    COUNT(*)        AS num_transactions,
    SUM(amount)     AS total_amount,
    ROUND(AVG(amount), 2) AS avg_amount
FROM transactions
WHERE type = 'Expense'
GROUP BY payment_mode
ORDER BY total_amount DESC;


-- ── Query 6: Daily Spending Trend ─────────────────────────────
-- Use in Power BI: Area chart
SELECT
    date,
    SUM(amount) AS daily_expense
FROM transactions
WHERE type = 'Expense'
GROUP BY date
ORDER BY date;


-- ── Query 7: Quarter-wise Summary ─────────────────────────────
SELECT
    year,
    quarter,
    SUM(CASE WHEN type = 'Income'  THEN amount ELSE 0 END) AS income,
    SUM(CASE WHEN type = 'Expense' THEN amount ELSE 0 END) AS expense,
    SUM(CASE WHEN type = 'Income'  THEN amount ELSE 0 END) -
    SUM(CASE WHEN type = 'Expense' THEN amount ELSE 0 END) AS savings
FROM transactions
GROUP BY year, quarter
ORDER BY year, quarter;


-- ── Query 8: Overall KPI Summary ──────────────────────────────
-- Use in Power BI: Card visuals
SELECT
    SUM(CASE WHEN type = 'Income'  THEN amount ELSE 0 END) AS total_income,
    SUM(CASE WHEN type = 'Expense' THEN amount ELSE 0 END) AS total_expense,
    SUM(CASE WHEN type = 'Income'  THEN amount ELSE 0 END) -
    SUM(CASE WHEN type = 'Expense' THEN amount ELSE 0 END) AS total_savings,
    COUNT(DISTINCT month) AS months_tracked,
    COUNT(*) AS total_transactions
FROM transactions;
