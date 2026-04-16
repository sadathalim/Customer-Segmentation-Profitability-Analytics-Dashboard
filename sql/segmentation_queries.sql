
WITH customer_profit AS (
    SELECT
        customer_id,
        year_month,
        SUM(revenue) AS monthly_revenue,
        SUM(service_cost) AS monthly_cost,
        SUM(revenue) - SUM(service_cost) AS monthly_profit
    FROM transactions
    GROUP BY customer_id, year_month
),
annual_profit AS (
    SELECT
        customer_id,
        SUM(monthly_revenue) AS annual_revenue,
        SUM(monthly_cost) AS annual_cost,
        SUM(monthly_profit) AS annual_profit
    FROM customer_profit
    GROUP BY customer_id
)
SELECT
    c.customer_id,
    c.customer_name,
    c.branch,
    c.segment_hint,
    a.annual_revenue,
    a.annual_cost,
    a.annual_profit
FROM customers c
JOIN annual_profit a
    ON c.customer_id = a.customer_id
ORDER BY a.annual_profit DESC;

SELECT
    branch,
    COUNT(*) AS customer_count,
    SUM(annual_profit) AS total_profit
FROM customer_profitability_summary
GROUP BY branch
ORDER BY total_profit DESC;

SELECT
    customer_segment,
    COUNT(*) AS customer_count,
    AVG(profit_margin_pct) AS avg_profit_margin
FROM customer_profitability_summary
GROUP BY customer_segment
ORDER BY customer_count DESC;
