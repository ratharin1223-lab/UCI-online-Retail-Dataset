
-- 1. Basic aggregates
SELECT COUNT(DISTINCT CustomerID) AS num_customers, SUM(Quantity*UnitPrice) AS total_revenue FROM online_retail;

-- 2. Top 10 customers by revenue
SELECT CustomerID, SUM(Quantity*UnitPrice) AS revenue
FROM online_retail
GROUP BY CustomerID
ORDER BY revenue DESC
LIMIT 10;

-- 3. RFM calculation (example)
-- R: days since last purchase (use CURRENT_DATE)
-- F: frequency (count of invoices)
-- M: monetary (sum of spend)
